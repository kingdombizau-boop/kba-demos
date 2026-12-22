#!/usr/bin/env python3
"""Publish approved demo previews to their live URL and update monday.com.

Finds leads on the monday board whose "Muneera task" is "Approved by Bec".
Rebecca gives the final approval (22 Dec), so plain "Approved" is not enough.

Rule (Rebecca, 18 Dec): a rebuild never overwrites the old Demo link, so the old
and new sites can be compared. The newest build lives in "Updated demo link".

For each approved lead:
  * Rebuild (Updated demo link points at a preview /preview/<slug>-<code>/):
      - if Demo link points at the live /<slug>/ folder, that old site is first
        copied to preview/<slug>-v1-<code>/ and Demo link is pointed there,
      - the new preview is copied to <slug>/ (the live demo URL),
      - Updated demo link is set to the live URL. Demo link is not touched.
  * First build (no Updated demo link, Demo link points at a preview):
      - the preview is copied to <slug>/ and Demo link is set to the live URL.
Then it commits and pushes to gh-pages (GitHub Pages redeploys), sets Stage to
"Demo built" (moves the item to the Demo built group) and Muneera task to
"Website ready".

Two repos run this same script (Rebecca, 18 Dec):
  * kba-demos      -> https://demo.kingdombusinessaustralia.com (non-tradie demos)
  * adminute-demos -> https://demo.adminute.com.au (tradie demos)
DEMO_SITE (env) sets this repo's site. An item is only handled by the repo whose
site its link points at, so each demo is published in the repo that hosts it.

Needs the MONDAY_API_TOKEN environment variable. Stdlib only.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from urllib.parse import urlparse

BOARD_ID = 18443726451
COL_TASK = "color_mm9y6x59"      # Muneera task
COL_STAGE = "color_mm9ya2zg"     # Stage
COL_DEMO = "link_mm9yz1mj"       # Demo link (first/old build, kept for comparing)
COL_UPDATED = "link_mma514jg"    # Updated demo link (newest rebuild)
GROUP_DEMO_BUILT = "group_mm9ywxtc"
APPROVED_INDEX = 8               # "Approved by Bec" label index in Muneera task
SITE = os.environ.get("DEMO_SITE", "https://demo.kingdombusinessaustralia.com").rstrip("/")
HOST = urlparse(SITE).netloc
PREVIEW_RE = re.compile(r"/preview/([a-z0-9-]+?)-([a-z0-9]{4,8})/?$")
LIVE_RE = re.compile(r"^/([a-z0-9-]+)/?$")

TOKEN = os.environ.get("MONDAY_API_TOKEN", "").strip()


def monday(query, variables=None):
    req = urllib.request.Request(
        "https://api.monday.com/v2",
        data=json.dumps({"query": query, "variables": variables or {}}).encode(),
        headers={"Authorization": TOKEN, "Content-Type": "application/json",
                 "API-Version": "2024-10"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        out = json.load(r)
    if out.get("errors"):
        raise RuntimeError(json.dumps(out["errors"]))
    return out["data"]


def approved_items():
    q = """query($b:[ID!]){ boards(ids:$b){ items_page(limit:100, query_params:{
      rules:[{column_id:"%s", compare_value:[%d], operator:any_of}]}){
      items{ id name group{id} column_values(ids:["%s","%s"]){ id value text } } } } }""" % (
        COL_TASK, APPROVED_INDEX, COL_DEMO, COL_UPDATED)
    return monday(q, {"b": [BOARD_ID]})["boards"][0]["items_page"]["items"]


def link_url(item, col):
    cv = next((c for c in item["column_values"] if c["id"] == col), None)
    if not cv:
        return ""
    if cv.get("value"):
        try:
            return json.loads(cv["value"]).get("url") or ""
        except ValueError:
            pass
    return (cv.get("text") or "").split(" - ")[-1].strip()


def path_of(url):
    """Path of a link on THIS repo's site; "" for any other site (or an artifact link)."""
    if not url:
        return ""
    u = urlparse(url.strip())
    return u.path if u.netloc == HOST else ""


def git(*args):
    subprocess.run(["git", *args], check=True)


def main():
    if not TOKEN:
        print("MONDAY_API_TOKEN is not set; nothing to do.")
        return 0
    todo = []
    for item in approved_items():
        demo = link_url(item, COL_DEMO)
        updated = link_url(item, COL_UPDATED)
        upath = path_of(updated)
        rebuild = bool(PREVIEW_RE.search(upath))
        if not (path_of(updated) or path_of(demo)):
            continue  # hosted on the other demo site; that repo publishes it
        if updated and not rebuild:
            # Already published, or not a hosted preview (e.g. an artifact
            # link): never fall back to publishing the old Demo link.
            print(f"skip {item['name']}: Updated demo link is not a preview ({updated!r})")
            continue
        url = updated if rebuild else demo
        m = PREVIEW_RE.search(path_of(url))
        if not m:
            print(f"skip {item['name']}: no preview link to publish ({demo!r} / {updated!r})")
            continue
        slug, code = m.group(1), m.group(2)
        src = os.path.join("preview", f"{slug}-{code}")
        if not os.path.isfile(os.path.join(src, "index.html")):
            print(f"skip {item['name']}: {src}/index.html not in repo")
            continue
        values = {}
        if rebuild:
            lm = LIVE_RE.match(path_of(demo))
            if lm and lm.group(1) == slug and os.path.isfile(os.path.join(slug, "index.html")):
                arch = os.path.join("preview", f"{slug}-v1-{code}")
                if not os.path.exists(arch):
                    shutil.copytree(slug, arch)
                old = f"{SITE}/{arch}/"
                values[COL_DEMO] = {"url": old, "text": f"Old demo - {old}"}
                print(f"archive {item['name']}: {slug}/ -> {arch}/")
        if os.path.exists(slug):
            shutil.rmtree(slug)
        shutil.copytree(src, slug)
        live = f"{SITE}/{slug}/"
        values[COL_UPDATED if rebuild else COL_DEMO] = {"url": live, "text": f"Live demo - {live}"}
        todo.append((item, slug, values))
        print(f"publish {item['name']}: {src}/ -> {slug}/")

    if not todo:
        print("No approved previews waiting.")
        return 0

    git("add", "-A")
    if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode != 0:
        names = ", ".join(i["name"] for i, _, _ in todo)
        git("commit", "-q", "-m", f"Publish approved demo: {names}")
        git("push", "-q", "origin", "HEAD:gh-pages")

    for item, slug, values in todo:
        live = f"{SITE}/{slug}/"
        values[COL_STAGE] = {"label": "Demo built"}
        values[COL_TASK] = {"label": "Website ready"}
        monday("""mutation($b:ID!,$i:ID!,$v:JSON!){
          change_multiple_column_values(board_id:$b,item_id:$i,column_values:$v){id} }""",
               {"b": BOARD_ID, "i": item["id"], "v": json.dumps(values)})
        if item["group"]["id"] != GROUP_DEMO_BUILT:
            monday("""mutation($i:ID!,$g:String!){
              move_item_to_group(item_id:$i, group_id:$g){id} }""",
                   {"i": item["id"], "g": GROUP_DEMO_BUILT})
        print(f"updated monday: {item['name']} -> {live}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
