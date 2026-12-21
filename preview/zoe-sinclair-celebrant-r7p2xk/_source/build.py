import os, sys
OUT = sys.argv[1]
BASE_URL = "https://demo.kingdombusinessaustralia.com/preview/zoe-sinclair-celebrant-r7p2xk/"
IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Dosis:wght@500;600&family=Fraunces:ital,opsz,wght,SOFT,WONK@0,9..144,300..600,0..100,0..1;1,9..144,300..600,0..100,0..1&family=Inter:wght@400;500;600&family=Pinyon+Script&display=swap" rel="stylesheet">'

def head(p, title, desc):
    return f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="claude:search" content="Private demo website for a Brisbane marriage celebrant, prepared by Kingdom Business Australia. Retro 70s pink pattern, arch-shaped package card, step-by-step process and an enquiry form.">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#fbf4ee">
{FONTS}
<link rel="stylesheet" href="{p}assets/site.css?v=8">
</head>
<body>
<div class="demo-note">Private demo preview for Zoe Sinclair, prepared by Kingdom Business Australia.</div>
'''

def header(p, cur):
    def a(href, label, key):
        c = ' aria-current="page"' if key == cur else ''
        return f'<a href="{p}{href}"{c}>{label}</a>'
    return f'''<header class="top"><div class="wrap">
<a class="brand" href="{p}index.html" aria-label="Zoe Sinclair, Marriage Celebrant, home"><img src="{p}assets/zoe2-logo.png" alt="Zoe Sinclair, Marriage Celebrant" width="600" height="198"></a>
<button class="menu" aria-label="Open menu" aria-expanded="false" onclick="var n=document.querySelector('.nav');n.classList.toggle('open');this.setAttribute('aria-expanded',n.classList.contains('open'))"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<nav class="nav">
{a("index.html","Home","home")}
{a("packages/index.html","Packages","packages")}
{a("how-it-works/index.html","How it works","how")}
<a class="ig" href="https://www.instagram.com/zoemarriesyou_/" target="_blank" rel="noopener" aria-label="Instagram">{IG}</a>
<a class="btn" href="{p}enquire/index.html">Check my date</a>
</nav>
</div></header>
'''

def footer(p):
    return f'''<footer><div class="wrap">
<div class="grid">
<div><img class="logo" src="{p}assets/zoe-logo.png" alt="Zoe Sinclair, Marriage Celebrant" width="600" height="198"><p>Warm, joyful ceremonies.<br>Brisbane based, happy to travel.</p></div>
<div><h4>Say hello</h4><ul>
<li><a href="{p}enquire/index.html">Send an enquiry</a></li>
<li><a href="tel:0408181528">0408 181 528</a></li>
<li><a href="https://www.instagram.com/zoemarriesyou_/" target="_blank" rel="noopener">Instagram @zoemarriesyou_</a></li>
</ul></div>
<div><h4>Find me</h4><div class="shop"><img src="{p}assets/mimish.jpg" alt="Drawing of The Mimish Collective shopfront with its pink door"><p style="margin:0">The Mimish Collective<br>2/36 Cole Street<br>Alderley QLD</p></div></div>
</div>
<div class="legal"><span>&copy; 2026 Zoe Sinclair, Marriage Celebrant</span><a href="https://kingdombusinessaustralia.com/small-business-website-build-offer" target="_blank" rel="noopener">Website by Kingdom Business Australia</a></div>
</div></footer>
<script>
var io=new IntersectionObserver(function(e){{e.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add('in');io.unobserve(x.target)}}}})}},{{threshold:.12}});
document.querySelectorAll('.rv').forEach(function(el){{io.observe(el)}});
</script>
</body></html>
'''

def band(p):
    return f'''<section class="band"><div class="wrap">
<div class="txt rv"><span class="label">Enquiries</span>
<h2>Got a date <em>in mind?</em></h2>
<p>Tell me your date, where you’re thinking of getting married and anything you’re wondering about. I’ll let you know if I’m free.</p>
<a class="btn light" href="{p}enquire/index.html">Check my availability</a></div>
<div class="pat" aria-hidden="true"><div class="disc"><img src="{p}assets/heart.png" alt=""></div></div>
</div></section>
'''

PK = [
 ("Just the legals","$800","The legal bit, done properly.",
  ["All of your paperwork prepared and lodged with Queensland Births, Deaths and Marriages",
   "You bring two witnesses and I say the legal words",
   "You sign, and you’re married!"]),
 ("Sweet &amp; simple","$1,000","Short and sweet, and still all about you.",
  ["All of your paperwork prepared and lodged for you",
   "One meeting before your day",
   "A simple, sweet ceremony",
   "Feedback on your vows",
   "Your ceremony designed with you and delivered by me"]),
 ("The full ceremony","$1,200","Your story, told your way.",
  [   "All of your paperwork prepared and lodged for you",
   "At least two face-to-face meetings",
   "Feedback on your vows",
   "Your ceremony designed with you and delivered by me",
   "Phone and email support whenever you need it"]),
]

def write(rel, html):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(html)

# ---------- HOME ----------
p = ""
teaser = "".join(f'''<div class="pk rv"><span class="dot"></span><h3>{n}</h3><div class="price">{pr}<small>plus travel</small></div><p>{t}</p></div>''' for n,pr,t,_ in PK)
home = head(p, "Zoe Sinclair · Marriage Celebrant, Brisbane (private demo)", "Warm, joyful wedding ceremonies in Brisbane with marriage celebrant Zoe Sinclair. Three simple packages and an easy enquiry form.") + header(p, "home") + f'''
<main>
<section class="hero" style="padding:0">
<img class="photo" src="assets/hero-v7.jpg" alt="A couple kissing under a floral arbour on a hilltop overlooking the valley" width="1836" height="1024" fetchpriority="high">
<img class="heart" src="assets/heart.png" alt="" aria-hidden="true">
<div class="wrap">
<span class="label">Brisbane marriage celebrant</span>
<h1>Warm, <em>joyful</em> ceremonies in Brisbane</h1>
<p class="sub">I’m Zoe. I look after the legal bits and help you make a ceremony that sounds like the two of you.</p>
<div class="ctas"><a class="btn" href="enquire/index.html">Check my availability</a><a class="btn ghost" href="packages/index.html">See packages</a></div>
</div>
</section>

<section><div class="wrap intro">
<div class="arch rv"><img src="assets/zoe.jpg" alt="Zoe Sinclair smiling, with long blonde hair and gold hoop earrings" width="652" height="978" loading="lazy"></div>
<div class="rv">
<span class="label">Hello</span>
<h2>Hi, I’m Zoe.</h2>
<p>Getting married shouldn’t feel like a pile of paperwork and a hundred decisions. I keep it simple. I take care of the legal side, we have a chat about your story and your wishes, and on the day I help you say “I do” in a way that feels warm, joyful and completely yours.</p>
<p>Whether you want the full ceremony with everyone you love, or just the legal bit with your two witnesses, there’s a package for it.</p>
<div class="sign"><span class="script">Zoe</span><img src="assets/heart.png" alt="" aria-hidden="true"></div>
<div class="facts"><span><b>Brisbane based</b>, happy to travel</span><span>Find me at <b>The Mimish Collective</b>, Alderley</span></div>
</div>
</div></section>

<section class="retro-bg"><div class="wrap">
<div class="head rv"><span class="label">Packages</span><h2>Three simple options</h2><p>One price each, so you know where you stand. Travel is quoted separately.</p></div>
<div class="pk-row">{teaser}</div>
<div class="center"><a class="btn" href="packages/index.html">See what’s included</a></div>
</div></section>

<section><div class="wrap">
<div class="head rv"><span class="label">How it works</span><h2>From hello to “I do”</h2><p>Never planned a wedding before? Here’s how I work.</p></div>
<div class="steps">
<div class="step rv"><div class="n">01</div><h3>Send me your date</h3><p>Fill in the enquiry form and I’ll let you know if I’m free.</p></div>
<div class="step rv"><div class="n">02</div><h3>We have a chat</h3><p>Ask me anything and see if we click. No obligation.</p></div>
<div class="step rv"><div class="n">03</div><h3>I sort the paperwork</h3><p>We lodge your paperwork at least one month before your wedding day.</p></div>
<div class="step rv"><div class="n">04</div><h3>You get married</h3><p>A relaxed, joyful ceremony, then I lodge the paperwork for you.</p></div>
</div>
<div class="center"><a class="btn ghost" href="how-it-works/index.html">The full step-by-step</a></div>
</div></section>
''' + band(p) + "</main>" + footer(p)
write("index.html", home)

# ---------- PACKAGES ----------
p = "../"
items = ""
for n,pr,t,lis in PK:
    li = "".join(f"<li>{x}</li>" for x in lis)
    items += f'''<div class="pkg"><h2><span class="dot"></span><span>{n}</span><span class="pr">{pr}</span></h2><p class="tag">{t}</p><ul>{li}</ul></div>'''
pk = head(p, "Packages · Zoe Sinclair, Marriage Celebrant (private demo)", "Three wedding ceremony packages from Brisbane celebrant Zoe Sinclair: $800, $1,000 and $1,200, plus travel.") + header(p, "packages") + f'''
<main>
<section class="retro-bg retro-strong arch-wrap"><div class="wrap">
<div class="big-arch rv">
<div class="title"><span class="w">Ceremony</span><span class="s">packages</span></div>
{items}
<p class="travel"><b>Every package</b> starts with a no-obligation chat to see if we click. <b>Plus travel</b>, quoted when you send me your date and location.</p>
</div>
</div></section>
<section><div class="wrap" style="text-align:center;max-width:640px">
<span class="label">Not sure which one?</span>
<h2 style="font-size:clamp(34px,4vw,50px);margin:14px 0 16px">Tell me about your day and I’ll help you choose</h2>
<p style="color:var(--brown-2);font-size:18px;margin-bottom:28px">Send me your date, where you’re thinking and any questions. There’s no obligation.</p>
<a class="btn" href="../enquire/index.html">Check my availability</a>
</div></section>
</main>''' + footer(p)
write("packages/index.html", pk)

# ---------- HOW IT WORKS ----------
steps = [
 ("Send me your date","Fill in the enquiry form with your date, where you’d like to get married and any questions. I’ll let you know if I’m free."),
 ("Let’s have a chat","We catch up in person or on a call. You can ask me anything, and we can see if we click. There’s no obligation."),
 ("Lock in your date","Once you’re happy, choose your package and we lock in your date."),
 ("The paperwork","Together we fill in your Notice of Intended Marriage paperwork. It has to be with me at least one month before your wedding, so the sooner the better. I’ll tell you exactly which ID to bring. This meeting is also when you pay the 20% deposit."),
 ("Your ceremony","With the full ceremony package, we talk about your story, your style and what’s important to you both, so I can shape the words and flow of your day. I can give you feedback on your vows in both the Sweet &amp; simple and full ceremony packages."),
 ("The big day","I guide you through the ceremony, you say your vows, and you sign with your two witnesses. Then the fun part starts."),
 ("After the wedding","I lodge your marriage with Queensland Births, Deaths and Marriages, so you don’t have to think about it."),
]
tl = "".join(f'<div class="tl rv"><div class="n">{i+1:02d}</div><div><h2>{h}</h2><p>{t}</p></div></div>' for i,(h,t) in enumerate(steps))
how = head(p, "How it works · Zoe Sinclair, Marriage Celebrant (private demo)", "How getting married with Brisbane celebrant Zoe Sinclair works, from your first enquiry to the paperwork after the day.") + header(p, "how") + f'''
<main>
<section class="phero retro-bg"><div class="wrap">
<span class="label">How it works</span>
<h1>From hello to <em>“I do”</em></h1>
<p>Never planned a wedding before? Here’s exactly how I work, step by step.</p>
</div></section>
<section><div class="wrap timeline">{tl}</div></section>
<section class="retro-bg retro-soft"><div class="wrap legalbits">
<div class="rv"><span class="label">The legal bits</span><h2>What the law asks for (in plain English)</h2><p style="color:var(--brown-2);font-size:18px">You don’t need to know all of this. I’ll walk you through all of it when we meet, but it helps to know the basics early.</p></div>
<div class="docket rv">
<div><span class="k">Notice</span><span>Your Notice of Intended Marriage must be with me at least one month, and no more than 18 months, before the wedding.</span></div>
<div><span class="k">Witnesses</span><span>Two witnesses, both aged 18 or over.</span></div>
<div><span class="k">ID</span><span>Proof of birth and identity, such as a birth certificate or passport. I’ll confirm what you need.</span></div>
<div><span class="k">Married before?</span><span>Proof that the last marriage has ended, such as a divorce certificate. A digital copy is fine, it doesn’t need to be a hard copy.</span></div>
<div><span class="k">After the day</span><span>I lodge your marriage with Queensland Births, Deaths and Marriages.</span></div>
</div>
</div></section>
''' + band(p) + "</main>" + footer(p)
write("how-it-works/index.html", how)

# ---------- ENQUIRE ----------
enq = head(p, "Enquire · Zoe Sinclair, Marriage Celebrant (private demo)", "Check Zoe Sinclair’s availability for your wedding date in Brisbane.") + header(p, "enquire") + f'''
<main>
<section><div class="wrap form-wrap">
<div class="form-side rv">
<div class="arch"><img src="../assets/zoe.jpg" alt="Zoe Sinclair smiling" width="652" height="978"></div>
<h2>Tell me about your day</h2>
<p>Pop in your date and any questions. Every enquiry comes straight to me (or give me a call), and if I’m already booked I’ll let you know quickly.</p>
<div class="contact"><a href="tel:0408181528">0408 181 528</a><a href="https://www.instagram.com/zoemarriesyou_/" target="_blank" rel="noopener">See my weddings on Instagram</a></div>
</div>
<form id="enq" class="rv" novalidate>
<div class="fields">
<span class="label">Enquiry</span>
<h1 style="font-size:clamp(34px,4vw,48px);margin:12px 0 28px;font-weight:400">Check my availability</h1>
<div class="f"><label for="names">Your names</label><input id="names" name="names" autocomplete="name" placeholder="e.g. Sam and Alex" required></div>
<div class="row">
<div class="f"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required></div>
<div class="f"><label for="phone">Phone <span>(optional)</span></label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>
</div>
<div class="row">
<div class="f"><label for="date">Wedding date</label><input id="date" name="date" type="date"></div>
<div class="f"><label for="where">Where <span>(venue or suburb)</span></label><input id="where" name="where"></div>
</div>
<label class="check"><input type="checkbox" name="flexible"> We’re flexible or haven’t picked a date yet</label>
<div class="f"><label for="pkg">Package you’re interested in</label><select id="pkg" name="pkg"><option>Not sure yet</option><option>Just the legals ($800)</option><option>Sweet &amp; simple ($1,000)</option><option>The full ceremony ($1,200)</option></select></div>
<div class="f"><label for="msg">Your questions <span>(optional)</span></label><textarea id="msg" name="msg" placeholder="Anything you’d like to ask"></textarea></div>
<button class="btn" type="submit">Send my enquiry</button>
<p class="small">Demo preview: on the live site this goes straight to Zoe’s inbox.</p>
</div>
<div class="thanks" role="status"><img src="../assets/heart.png" alt=""><h3>Thank you!</h3><p>Your enquiry is on its way. I’ll be in touch soon.</p><p class="small">Demo preview: nothing was sent.</p></div>
</form>
</div></section>
</main>
<script>
document.getElementById('enq').addEventListener('submit',function(e){{
e.preventDefault();var f=this,ok=true;
['names','email'].forEach(function(id){{var el=f.querySelector('#'+id);if(!el.value.trim()||(id==='email'&&!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(el.value))){{el.style.borderColor='#c2366f';ok=false}}else el.style.borderColor=''}});
if(!ok){{f.querySelector('[style*="c2366f"]').focus();return}}
f.classList.add('sent');f.scrollIntoView({{behavior:'smooth',block:'center'}});
}});
</script>
''' + footer(p)
write("enquire/index.html", enq)
print("built")
