#!/usr/bin/env python3
"""Publish approved demo previews to their live URL and update monday.com.

Finds leads on the monday board whose "Muneera task" is "Approved" and whose
Demo link points at a preview (/preview/<slug>-<code>/). For each one it:
  1. copies preview/<slug>-<code>/ to <slug>/ (the live demo URL),
  2. commits and pushes to gh-pages (GitHub Pages redeploys),
  3. sets Demo link to the live URL, Stage to "Demo built" (moves the item to
     the Demo built group) and Muneera task to "Website ready".

Needs the MONDAY_API_TOKEN environment variable. Stdlib only.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request

BOARD_ID = 18443726451
COL_TASK = "color_mm9y6x59"      # Muneera task
COL_STAGE = "color_mm9ya2zg"     # Stage
COL_DEMO = "link_mm9yz1mj"       # Demo link
GROUP_DEMO_BUILT = "group_mm9ywxtc"
APPROVED_INDEX = 0               # "Approved" label index in Muneera task
SITE = "https://demo.kingdombusinessaustralia.com"
PREVIEW_RE = re.compile(r"/preview/([a-z0-9-]+?)-([a-z0-9]{4,8})/?$")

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
      items{ id name group{id} column_values(ids:["%s"]){ id value text } } } } }""" % (
        COL_TASK, APPROVED_INDEX, COL_DEMO)
    return monday(q, {"b": [BOARD_ID]})["boards"][0]["items_page"]["items"]


def demo_url(item):
    cv = item["column_values"][0]
    if cv.get("value"):
        try:
            return json.loads(cv["value"]).get("url") or ""
        except ValueError:
            pass
    return (cv.get("text") or "").split(" - ")[-1].strip()


def git(*args):
    subprocess.run(["git", *args], check=True)


def main():
    if not TOKEN:
        print("MONDAY_API_TOKEN is not set; nothing to do.")
        return 0
    todo = []
    for item in approved_items():
        url = demo_url(item)
        path = url.split("kingdombusinessaustralia.com", 1)[-1]
        m = PREVIEW_RE.search(path)
        if not m:
            print(f"skip {item['name']}: Demo link is not a preview ({url!r})")
            continue
        slug, code = m.group(1), m.group(2)
        src = os.path.join("preview", f"{slug}-{code}")
        if not os.path.isfile(os.path.join(src, "index.html")):
            print(f"skip {item['name']}: {src}/index.html not in repo")
            continue
        if os.path.exists(slug):
            shutil.rmtree(slug)
        shutil.copytree(src, slug)
        todo.append((item, slug))
        print(f"publish {item['name']}: {src}/ -> {slug}/")

    if not todo:
        print("No approved previews waiting.")
        return 0

    git("add", "-A")
    if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode != 0:
        names = ", ".join(i["name"] for i, _ in todo)
        git("commit", "-q", "-m", f"Publish approved demo: {names}")
        git("push", "-q", "origin", "HEAD:gh-pages")

    for item, slug in todo:
        live = f"{SITE}/{slug}/"
        values = {
            COL_DEMO: {"url": live, "text": f"Live demo - {live}"},
            COL_STAGE: {"label": "Demo built"},
            COL_TASK: {"label": "Website ready"},
        }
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
