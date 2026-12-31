import os, re, html, shutil, hashlib
LV=hashlib.md5(open('logo.svg','rb').read()).hexdigest()[:8]
VER=hashlib.md5((open('style.css').read()+open('site.js').read()).encode()).hexdigest()[:8]
OUT='site'; P='ext/phosphor-icons-core-2.1.1/assets/regular'
EMAIL='prasantirkey96@gmail.com'
SEARCH='<meta name="claude:search" content="Fourth Adam website: a light, friendly landing page for two Android apps in closed testing, CashDesk (cash counter and shift close) and SafarPot (group trip money: plan, pool a trip pot, split bills, settle up by UPI). Visitors read the features, see phone screenshots and join a free closed test by email.">'
BASE='https://prasantirkey96-cell.github.io/Fourth-Adam/'
def I(n):
    s=open(f'{P}/{n}.svg').read()
    return re.sub(r'<svg ', '<svg aria-hidden="true" fill="currentColor" ', s, 1)
E=html.escape
JOIN_SP=f'mailto:{EMAIL}?subject=SafarPot%20tester&body=Hi%20Fourth%20Adam%2C%0A%0AI%20would%20like%20to%20test%20SafarPot.%0AMy%20Gmail%20for%20Google%20Play%3A%20%0AMy%20phone%3A%20%0ANext%20trip%20(where%20and%20when)%3A%20%0A'
JOIN=f'mailto:{EMAIL}?subject=CashDesk%20tester&body=Hi%20Fourth%20Adam%2C%0A%0AI%20would%20like%20to%20test%20CashDesk.%0AMy%20Gmail%20for%20Google%20Play%3A%20%0AMy%20phone%3A%20%0AWhere%20I%20handle%20cash%20(shop%2C%20pump%2C%20counter...)%3A%20%0A'
def head(title, desc, root='', canonical=''):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>{SEARCH if not root and not canonical else ''}<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="website">
<meta property="og:image" content="{BASE}img/og.png?v={LV}"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{BASE}{canonical}">
<meta name="theme-color" content="#A61E58">
<link rel="icon" type="image/png" href="{root}img/favicon-64.png?v={LV}"><link rel="apple-touch-icon" href="{root}img/apple-touch-icon.png?v={LV}">
<link rel="preload" href="{root}fonts/manrope-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}style.css?v={VER}"></head><body>
<a class="skip" href="#main">Skip to content</a>'''
def nav(root='', current='', join=None, jl='Join a test'):
    home=root or './'
    join=join or f'{home}#apps'
    links=[('Apps',f'{home}#apps'),('CashDesk',f'{root}cashdesk.html'),('SafarPot',f'{root}safarpot.html'),('FAQ',f'{home}#faq')]
    lis=''.join(f'<li><a class="title-4" href="{h}"{" aria-current=\"page\"" if n==current else ""}>{n}</a></li>' for n,h in links)
    pan=''.join(f'<a href="{h}">{n}</a>' for n,h in links)+f'<a href="{join}">{jl}</a>'
    return f'''<header><nav class="nav" aria-label="Main">
<a class="brand" href="{home}"><img src="{root}img/logo.svg?v={LV}" alt="" width="32" height="32"><span class="title-3">Fourth Adam</span></a>
<ul>{lis}</ul><a class="btn button-sm nav-cta" href="{join}">{jl}</a>
<button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="panel"><span></span><span></span><span></span></button></nav>
<div class="panel" id="panel">{pan}</div></header>'''
def foot(root=''):
    return f'''<footer><div class="wrap foot"><a class="brand" href="{root or './'}"><img src="{root}img/logo.svg?v={LV}" alt="" width="32" height="32"><span class="title-3">Fourth Adam</span></a>
<nav aria-label="Footer"><a class="body-6" href="{root}privacy/cashdesk.html">CashDesk privacy policy</a><a class="body-6" href="{root}privacy/safarpot.html">SafarPot privacy policy</a><a class="body-6" href="{root}terms.html">Terms</a><a class="body-6" href="mailto:{EMAIL}">Contact</a></nav>
<p class="caption-2 muted">© 2026 Fourth Adam</p></div></footer>
<script src="{root}site.js?v={VER}" defer></script></body></html>'''
os.makedirs(f'{OUT}/privacy',exist_ok=True)
for f in ('style.css','site.js'): shutil.copy(f,f'{OUT}/{f}')
tag_words=[('Every',0),('rupee',1),('counted.',0),('Every',0),('shift',1),('closed.',0),('Nothing',0),('leaves',0),('your',0),('phone.',1)]
tag=''.join(f'<span class="w{" r" if r else ""}">{w}</span> ' + ('<br>' if w.endswith('.') else '') for w,r in tag_words)
faq=[('Is CashDesk free?','Yes. CashDesk is free to download and has no ads. Pro and Business features are unlocked for everyone while CashDesk is in early access.'),
('Do I need to make an account?','No. There is no sign up and no login. Open the app and start counting.'),
('Where is my data kept?','Only on your phone, inside the app. CashDesk has no cloud and does not send your counts anywhere. Phone backup is turned off, so uninstalling the app deletes its records.'),
('Does it work without internet?','Yes. Everything works offline, at the counter, in the back office or on the road.'),
('What does a tester have to do?','Join with your Gmail, install CashDesk from Google Play, and keep it installed for 14 days. Use it whenever you count cash and tell us what felt slow or confusing.'),
('Why 14 days?','Google Play asks new apps to run a closed test with real people for 14 days before the public launch. Your help gets CashDesk onto Play for everyone.'),
('Which phones are supported?','Android phones running Android 7.0 or newer. An iPhone version is planned.'),
('How do I leave the test?','Uninstall the app or use the leave link on the Google Play testing page. No questions asked.')]
faqh=''.join(f'<details class="rv"><summary class="title-2">{E(q)}{I("plus")}</summary><p class="body-3 muted">{E(a)}</p></details>' for q,a in faq)
faqld='{"@context":"https://schema.org","@type":"FAQPage","mainEntity":['+','.join('{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}'%(__import__('json').dumps(q),__import__('json').dumps(a)) for q,a in faq)+']}'
idx=head('CashDesk, the cash counter for India · Fourth Adam','CashDesk counts your cash drawer by note and coin, closes shifts and gives the right change. No ads, no account, works offline. Join the free test.','','cashdesk.html')
idx+=nav(current='CashDesk',join=JOIN,jl='Join the test')
idx+=f'''<main id="main">
<section class="hero"><div class="wrap hero-grid"><div>
<span class="pill rv"><img src="img/cashdesk-icon.png" alt=""><span class="title-4">Now testing: CashDesk for Android</span></span>
<h1 class="heading-1 grad rv">Count your cash<br>drawer in seconds,<br>not minutes</h1>
<p class="lead title-2 muted rv">CashDesk counts notes, coins and UPI in one total, closes every shift and tells you the exact change to give. Help us test it before it launches on Google Play.</p>
<div class="cta-row rv"><a class="btn lg button-md" href="{JOIN}">{I("envelope-simple")}Join the free test</a><a class="btn ghost lg button-md" href="#cashdesk">See what it does</a></div>
<div class="proof rv"><span class="body-5 title-4">{I("check-circle")}No ads</span><span class="title-4">{I("check-circle")}Works offline</span><span class="title-4">{I("check-circle")}No sign up</span></div>
</div>
<div class="phones rv" aria-hidden="true"><div class="phone a"><img src="img/count.webp" alt="" width="540" height="960"></div><div class="phone b"><img src="img/shift.webp" alt="" width="540" height="960"></div></div>
</div></section>

<section class="sec" id="cashdesk"><div class="wrap">
<div class="sec-head rv"><p class="caption-3">CashDesk</p><h2 class="heading-2">Everything a cash counter needs, nothing it doesn't</h2>
<p class="title-2 muted">Built for shops, petrol pumps, pharmacies, restaurants and collection agents who count cash every day.</p></div>
<div class="bento">
<article class="tile big rv"><div class="ic">{I("calculator")}</div><h3 class="heading-5">Count by note and coin</h3>
<p class="body-3 muted">Tap plus and minus for ₹500 down to ₹1. Add UPI and card amounts, see the total in words, and check it against what you expected.</p>
<img class="shot" src="img/count.webp" alt="CashDesk count screen showing a total of ₹48,887, balanced against the expected amount" loading="lazy" width="540" height="960"></article>
<article class="tile ras rv"><div class="ic">{I("cash-register")}</div><h3 class="heading-6">Close every shift</h3><p class="body-6 muted">Opening float, cash sales, payouts and the expected cash, all in one place.</p></article>
<article class="tile rv"><div class="ic">{I("coins")}</div><h3 class="heading-6">Give the right change</h3><p class="body-6 muted">Type the bill and what the customer gave. CashDesk shows which notes to hand over.</p></article>
<article class="tile wide gold rv"><div class="ic">{I("stack")}</div><h3 class="heading-6">Bundles and packets in one tap</h3><p class="body-6 muted">Switch each tap to 100 or 1000 notes for bank cash and big counts.</p>
<div class="chips"><span class="chip" style="background:#8E9384;color:#fff">₹500</span><span class="chip" style="background:#F2B63A">₹200</span><span class="chip" style="background:#A59AD1;color:#fff">₹100</span><span class="chip" style="background:#2FB7D9;color:#fff">₹50</span><span class="chip" style="background:#B8C34A">₹20</span><span class="chip" style="background:#8B5A3C;color:#fff">₹10</span></div></article>
<article class="tile rv"><div class="ic">{I("share-network")}</div><h3 class="heading-6">Share clean slips</h3><p class="body-6 muted">Send a count slip, shift report or pay in slip as text, image or PDF.</p></article>
<article class="tile rv"><div class="ic">{I("lock-simple")}</div><h3 class="heading-6">Private by design</h3><p class="body-6 muted">No account, no cloud, no ads. Optional PIN lock keeps counts to yourself.</p></article>
<article class="tile wide rv"><div class="ic">{I("wifi-slash")}</div><h3 class="heading-6">Works without internet</h3><p class="body-6 muted">Count at the counter, in the back office or on the road. Every count is saved on the phone and listed in History.</p></article>
</div></div></section>


<section class="tagline"><div class="wrap"><p class="heading-2" aria-label="Every rupee counted. Every shift closed. Nothing leaves your phone.">{tag}</p></div></section>

<section class="sec" id="join"><div class="wrap">
<div class="sec-head rv"><p class="caption-3">How the test works</p><h2 class="heading-2">Three steps, about two minutes</h2>
<p class="title-2 muted">Google Play needs real people to try a new app for 14 days before launch. That's where you come in.</p></div>
<div class="steps">
<div class="step rv"><div class="n">1</div><h3 class="heading-6">Send us your Gmail</h3><p class="body-3 muted">Tap Join the free test and send the email. We add your Gmail to the tester list.</p></div>
<div class="step rv"><div class="n">2</div><h3 class="heading-6">Install from Google Play</h3><p class="body-3 muted">We reply with a Play link. Accept the invite and install CashDesk like any other app.</p></div>
<div class="step rv"><div class="n">3</div><h3 class="heading-6">Use it for 14 days</h3><p class="body-3 muted">Count your cash with it and tell us what to fix. Keep it installed until the test ends.</p></div>
</div></div></section>

<section class="sec" id="faq"><div class="wrap"><div class="sec-head rv"><p class="caption-3">Questions</p><h2 class="heading-2">Before you join</h2></div>
<div class="faq">{faqh}</div></div></section>

<section class="sec"><div class="wrap"><div class="final rv"><div><h2 class="heading-3">Help us launch CashDesk</h2>
<p class="title-2 muted">Free, no ads and no account. Leave the test any time.</p></div>
<a class="btn lg button-md" href="{JOIN}">{I("envelope-simple")}Join the free test</a></div></div></section>
</main>
<script type="application/ld+json">{faqld}</script>'''
idx+=foot()
open(f'{OUT}/cashdesk.html','w').write(idx)

# ---------------------------------------------------------------- home: the apps
gfaq=[('Are the apps free?','Yes. CashDesk and SafarPot are free to download and have no ads.'),
('How do I join a test?','Open the app you want, tap Join the free test and send the email. We add your Gmail to the tester list and reply with a Google Play link.'),
('Why 14 days?','Google Play asks new apps to run a closed test with real people for 14 days before the public launch. Your help gets our apps onto Play for everyone.'),
('Where is my data kept?','Both apps keep your data only on your phone. Each app has its own privacy policy, linked at the bottom of every page.'),
('Which phones are supported?','Android phones running Android 7.0 or newer. iPhone versions are planned.'),
('How do I leave a test?','Uninstall the app or use the leave link on the Google Play testing page. No questions asked.')]
gfaqh=''.join(f'<details class="rv"><summary class="title-2">{E(q)}{I("plus")}</summary><p class="body-3 muted">{E(a)}</p></details>' for q,a in gfaq)
gfaqld='{"@context":"https://schema.org","@type":"FAQPage","mainEntity":['+','.join('{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}'%(__import__('json').dumps(q),__import__('json').dumps(a)) for q,a in gfaq)+']}'
home=head('Fourth Adam · Small apps that do one job well','Fourth Adam makes free Android apps for everyday India: CashDesk, the cash counter, and SafarPot, trip money for friends. Join the free tests.')
home+=nav()
home+=f'''<main id="main">
<section class="hero home-hero"><div class="wrap">
<span class="pill rv"><img src="img/logo-512.png" alt=""><span class="title-4">Fourth Adam · Android apps</span></span>
<h1 class="heading-1 grad rv">Small apps that do<br>one job well</h1>
<p class="lead title-2 muted rv">Free, no ads, and your data stays on your phone. Pick an app to see what it does and join its test.</p>
<div class="cta-row rv"><a class="btn lg button-md" href="#apps">{I("squares-four")}See the apps</a></div>
</div></section>

<section class="sec apps-sec" id="apps"><div class="wrap">
<div class="sec-head rv"><p class="caption-3">Our apps</p><h2 class="heading-2">Two apps, now in testing</h2></div>
<div class="apps">
<a class="app-card cd rv" href="cashdesk.html" aria-label="CashDesk: open details">
<div class="app-top"><img src="img/cashdesk-icon.png" alt="" width="64" height="64"><div><h3 class="heading-5">CashDesk</h3><p class="body-6 muted">Cash counter and shift close</p></div></div>
<p class="body-3">Count your cash drawer by note and coin, close every shift and give the right change. Works offline.</p>
<ul class="body-6"><li>{I("check-circle")}Notes, coins and UPI in one total</li><li>{I("check-circle")}Shift reports and pay in slips</li><li>{I("check-circle")}No account, no cloud</li></ul>
<div class="app-shot"><img src="img/count.webp" alt="" width="540" height="960" loading="lazy"></div>
<span class="app-go button-md">Open CashDesk{I("arrow-right")}</span></a>
<a class="app-card sp-app rv" href="safarpot.html" aria-label="SafarPot: open details">
<div class="app-top"><img src="img/safarpot-icon.png" alt="" width="64" height="64"><div><h3 class="heading-5">SafarPot</h3><p class="body-6">Trip money for friends</p></div></div>
<p class="body-3">Plan a group trip, pool one pot, split every bill and settle up by UPI. In 30+ currencies.</p>
<ul class="body-6"><li>{I("check-circle")}Day by day trip plan</li><li>{I("check-circle")}Fewest payments to settle up</li><li>{I("check-circle")}Free, no ads, no account</li></ul>
<div class="app-shot"><img src="img/sp-home.webp" alt="" width="540" height="960" loading="lazy"></div>
<span class="app-go button-md">Open SafarPot{I("arrow-right")}</span></a>
</div></div></section>

<section class="sec" id="join"><div class="wrap">
<div class="sec-head rv"><p class="caption-3">How the tests work</p><h2 class="heading-2">Three steps, about two minutes</h2>
<p class="title-2 muted">Google Play needs real people to try a new app for 14 days before launch. That's where you come in.</p></div>
<div class="steps">
<div class="step rv"><div class="n">1</div><h3 class="heading-6">Pick an app</h3><p class="body-3 muted">Open CashDesk or SafarPot and tap Join the free test. Send the email with your Gmail.</p></div>
<div class="step rv"><div class="n">2</div><h3 class="heading-6">Install from Google Play</h3><p class="body-3 muted">We reply with a Play link. Accept the invite and install the app like any other.</p></div>
<div class="step rv"><div class="n">3</div><h3 class="heading-6">Use it for 14 days</h3><p class="body-3 muted">Use it for real and tell us what to fix. Keep it installed until the test ends.</p></div>
</div></div></section>

<section class="sec" id="faq"><div class="wrap"><div class="sec-head rv"><p class="caption-3">Questions</p><h2 class="heading-2">Before you join</h2></div>
<div class="faq">{gfaqh}</div></div></section>
</main>
<script type="application/ld+json">{gfaqld}</script>'''
home+=foot()
open(f'{OUT}/index.html','w').write(home)

# ---------------------------------------------------------------- SafarPot page
sfaq=[('Is SafarPot free?','Yes, completely. No ads, no paid plan and no account. You are already paying for the trip.'),
('Does SafarPot move my money?','No. SafarPot opens your own UPI app (GPay, PhonePe, Paytm or any other) with the amount filled in. You pay there with your PIN. SafarPot never sees your PIN or bank details.'),
('Can my friends use it too?','In this first version the organiser adds friends by name and keeps the trip on one phone. Friends joining from their own phones with a link comes in a later update.'),
('Does it work abroad?','Yes. Log bills in 30+ currencies and SafarPot converts them to your trip currency. The converter keeps saved rates, so it works without internet.'),
('What stops a double payment?','Pay buttons lock after one tap, paying the same friend again soon asks you first, and a UPI payment only counts once you confirm it went through.'),
('What does a tester have to do?','Join with your Gmail, install SafarPot from Google Play and keep it installed for 14 days. Plan a trip, or try the sample trip, and tell us what felt confusing.')]
sfaqh=''.join(f'<details class="rv"><summary class="title-2">{E(q)}{I("plus")}</summary><p class="body-3">{E(a)}</p></details>' for q,a in sfaq)
sp=head('SafarPot, trip money for friends · Fourth Adam','SafarPot plans group trips, pools a trip pot, splits bills and settles up by UPI. Free, no ads, no account. Join the free test.','','safarpot.html')
sp=sp.replace('<body>','<body class="spp">')
sp+=nav(current='SafarPot',join=JOIN_SP,jl='Join the test')
sp+=f'''<main id="main">
<section class="hero sp-hero"><div class="wrap hero-grid"><div>
<span class="sp-pill rv"><img src="img/safarpot-icon.png" alt="" width="28" height="28"><span class="title-4">Now testing: SafarPot for Android</span></span>
<h1 class="sp-word rv" aria-label="SafarPot">SAFAR<span>POT</span></h1>
<p class="heading-3 rv">Trip money for friends</p>
<p class="lead title-2 rv">Plan the trip, pool one pot, split every bill and settle up by UPI. Free, no ads, no account.</p>
<div class="cta-row rv"><a class="btn lg button-md" href="{JOIN_SP}">{I("envelope-simple")}Join the free test</a><a class="btn ghost lg button-md" href="#features">See what it does</a></div>
</div>
<div class="sp-phones rv" aria-hidden="true"><img src="img/sp-home.webp" alt="" width="540" height="960"><img src="img/sp-settle.webp" alt="" width="540" height="960"></div>
</div></section>

<section class="sec" id="features"><div class="wrap">
<div class="sec-head rv"><p class="caption-3">What it does</p><h2 class="heading-2">Plan it. Pool it. Settle it.</h2></div>
<div class="sp-cards three">
<article class="sp-card rv"><div class="ic">{I("calendar-dots")}</div><h3 class="heading-6">Plan every day</h3><p class="body-6">Day by day plan with times, places and how you travel, plus a shared to do list.</p></article>
<article class="sp-card pink rv"><div class="ic">{I("piggy-bank")}</div><h3 class="heading-6">One trip pot</h3><p class="body-6">Everyone pays in before you leave. Big bills come out of the pot, so nobody pays alone.</p></article>
<article class="sp-card rv"><div class="ic">{I("receipt")}</div><h3 class="heading-6">Split any way</h3><p class="body-6">Equally, by exact amounts or by shares. Rounding is fair to the paisa.</p></article>
<article class="sp-card green rv"><div class="ic">{I("handshake")}</div><h3 class="heading-6">Settle in the fewest payments</h3><p class="body-6">SafarPot works out who pays whom, then opens your UPI app with the amount filled in.</p></article>
<article class="sp-card rv"><div class="ic">{I("currency-inr")}</div><h3 class="heading-6">Any currency</h3><p class="body-6">Log bills abroad in 30+ currencies. A converter with saved rates works even offline.</p></article>
<article class="sp-card rv"><div class="ic">{I("shield-check")}</div><h3 class="heading-6">No double payments</h3><p class="body-6">Pay buttons lock after one tap, repeat payments get a warning and unfinished UPI payments are checked before they count.</p></article>
</div></div></section>

<section class="sec sp-band"><div class="wrap">
<div class="sec-head rv"><p class="caption-3">Inside the app</p><h2 class="heading-2">Every screen, one tap away</h2></div>
<div class="sp-strip rv" aria-label="SafarPot screens">
<figure><img src="img/sp-pot.webp" alt="Trip pot screen with a jar filling as friends pay in" width="540" height="960" loading="lazy"><figcaption class="title-4">Trip pot</figcaption></figure>
<figure><img src="img/sp-exp.webp" alt="Add expense screen with currency, category, payer and split options" width="540" height="960" loading="lazy"><figcaption class="title-4">Add expense</figcaption></figure>
<figure><img src="img/sp-plan.webp" alt="Day by day trip plan" width="540" height="960" loading="lazy"><figcaption class="title-4">Trip plan</figcaption></figure>
<figure><img src="img/sp-conv.webp" alt="Currency converter from Thai baht to rupees" width="540" height="960" loading="lazy"><figcaption class="title-4">Converter</figcaption></figure>
</div></div></section>

<section class="sec" id="join"><div class="wrap">
<div class="sec-head rv"><p class="caption-3">How the test works</p><h2 class="heading-2">Three steps, about two minutes</h2></div>
<div class="sp-cards three">
<div class="sp-card rv"><div class="n">1</div><h3 class="heading-6">Send us your Gmail</h3><p class="body-6">Tap Join the free test and send the email. We add your Gmail to the tester list.</p></div>
<div class="sp-card rv"><div class="n">2</div><h3 class="heading-6">Install from Google Play</h3><p class="body-6">We reply with a Play link. Accept the invite and install SafarPot.</p></div>
<div class="sp-card rv"><div class="n">3</div><h3 class="heading-6">Use it for 14 days</h3><p class="body-6">Plan a trip or try the sample trip, and tell us what to fix.</p></div>
</div></div></section>

<section class="sec" id="faq"><div class="wrap"><div class="sec-head rv"><p class="caption-3">Questions</p><h2 class="heading-2">Before you join</h2></div>
<div class="faq">{sfaqh}</div></div></section>

<section class="sec"><div class="wrap"><div class="sp-final rv"><div><h2 class="heading-3">Help us launch SafarPot</h2>
<p class="title-2">Free, no ads and no account. Leave the test any time.</p></div>
<a class="btn lg button-md" href="{JOIN_SP}">{I("envelope-simple")}Join the free test</a></div>
<p class="body-6" style="margin-top:20px"><a href="privacy/safarpot.html">SafarPot privacy policy</a> · <a href="./">All Fourth Adam apps</a></p></div></section>
</main>'''
sp+=foot()
open(f'{OUT}/safarpot.html','w').write(sp)

priv=[('What the app stores',"Your counts, shift records, cashier names you type, bank deposit details you type (bank name and account label) and your settings. All of it is saved only on your phone, in the app's own storage."),
('What we collect','Nothing. CashDesk has no account, no cloud and no ads. It does not collect analytics, crash reports or any personal data, and we cannot see your counts. The app does not send your data over the internet.'),
('Permissions','CashDesk asks for no special permissions: no microphone, camera, contacts, location or storage access.'),
('Sharing',"A slip, report or pay in slip leaves the phone only when you tap Share and pick an app such as WhatsApp or email. What happens next is governed by that app's own policy."),
('App lock','If you set a PIN, only a salted hash of it is stored on the phone. After several wrong tries the app makes you wait before trying again.'),
('Backups and deletion',"Android cloud backup is turned off for CashDesk, so your data is not copied to Google Drive. You can delete your records at any time by clearing the app's data or uninstalling the app. Once deleted they cannot be recovered."),
('Children','CashDesk is a business tool for adults and is not meant for children.'),
('Changes','If a later version adds sign in, cloud sync or anything that collects data, this page will be updated before that version is released.')]
p=head('CashDesk privacy policy · Fourth Adam','How the CashDesk app by Fourth Adam handles your data.','../','privacy/cashdesk.html')+nav('../')
p+='<main id="main" class="wrap doc"><h1 class="heading-3">CashDesk privacy policy</h1><p class="body-6 muted">Fourth Adam · Last updated 17 December 2026</p><div class="box">'
p+='<p class="body-3">This policy covers the CashDesk app (package com.fourthadam.cashdesk), published on Google Play by the developer Fourth Adam.</p>'
p+=''.join(f'<h2 class="heading-6">{E(t)}</h2><p class="body-3 muted">{E(d)}</p>' for t,d in priv)
p+=f'<h2 class="heading-6">Contact</h2><p class="body-3 muted">Questions or requests: <a href="mailto:{EMAIL}">{EMAIL}</a></p></div><p class="body-3" style="margin-top:24px"><a href="../">Back to Fourth Adam</a></p></main>'+foot('../')
open(f'{OUT}/privacy/cashdesk.html','w').write(p)

priv_sp=[('What the app stores',"Your name and UPI ID if you add them, your trips, the names and UPI IDs of friends you add, plans, to do items, expenses, pot payments and settle up payments. All of it is saved only on your phone, in the app's own storage."),
('What we collect','Nothing. This version of SafarPot has no account, no cloud and no ads. It does not collect analytics, crash reports or any personal data, and we cannot see your trips.'),
('Internet use','SafarPot goes online only to download currency exchange rates from open.er-api.com (ExchangeRate-API) and, as a backup, api.frankfurter.dev. These requests contain no personal data; like any website, those services can see your IP address. Rates are saved on the phone so the converter works offline.'),
('UPI payments',"When you tap Pay by UPI, SafarPot opens a UPI app on your phone (such as GPay, PhonePe or Paytm) with the receiver's UPI ID, name and amount filled in. You complete the payment in that app. SafarPot does not process payments, never sees your UPI PIN or bank details, and cannot confirm a payment by itself, so it asks you."),
('Permissions','SafarPot only asks for internet access, for exchange rates. No camera, microphone, contacts, location or storage access.'),
('Backups and deletion',"If you have turned on your phone's own Google backup, Android may include SafarPot's data in it; that backup is handled by Google, not by us. You can delete everything at any time by deleting a trip, clearing the app's data or uninstalling the app."),
('Children','SafarPot is meant for adults planning trips and is not directed at children.'),
('Changes','A later version will let friends join a trip from their own phones, which needs sign in and cloud sync. This page will be updated, and the app will ask you, before any version that collects data is released.')]
p=head('SafarPot privacy policy · Fourth Adam','How the SafarPot app by Fourth Adam handles your data.','../','privacy/safarpot.html')+nav('../')
p+='<main id="main" class="wrap doc"><h1 class="heading-3">SafarPot privacy policy</h1><p class="body-6 muted">Fourth Adam · Last updated 31 December 2026</p><div class="box">'
p+='<p class="body-3">This policy covers the SafarPot app (package com.fourthadam.safarpot), published on Google Play by the developer Fourth Adam.</p>'
p+=''.join(f'<h2 class="heading-6">{E(t)}</h2><p class="body-3 muted">{E(d)}</p>' for t,d in priv_sp)
p+=f'<h2 class="heading-6">Contact</h2><p class="body-3 muted">Questions or requests: <a href="mailto:{EMAIL}">{EMAIL}</a></p></div><p class="body-3" style="margin-top:24px"><a href="../">Back to Fourth Adam</a></p></main>'+foot('../')
open(f'{OUT}/privacy/safarpot.html','w').write(p)

t=head('Terms of use · Fourth Adam','Terms for using Fourth Adam apps.','','terms.html')+nav()
t+=f'''<main id="main" class="wrap doc"><h1 class="heading-3">Terms of use</h1><p class="body-6 muted">Fourth Adam · Last updated 31 December 2026</p><div class="box">
<h2 class="heading-6">Using our apps</h2><p class="body-3 muted">Fourth Adam apps are tools to help you keep track of your own work. You are responsible for checking the amounts you record and for how you use the results.</p>
<h2 class="heading-6">Test versions</h2><p class="body-3 muted">Test versions may contain mistakes. Always double check important counts and balances before you rely on them.</p>
<h2 class="heading-6">Payments</h2><p class="body-3 muted">SafarPot only opens your own UPI app with details filled in. Payments are made and governed by your UPI app and bank, and Fourth Adam is not a party to them.</p>
<h2 class="heading-6">No warranty</h2><p class="body-3 muted">The apps are provided as they are, without any warranty. To the extent the law allows, Fourth Adam is not liable for losses caused by using them.</p>
<h2 class="heading-6">Contact</h2><p class="body-3 muted"><a href="mailto:{EMAIL}">{EMAIL}</a></p></div><p class="body-3" style="margin-top:24px"><a href="./">Back to Fourth Adam</a></p></main>'''+foot()
open(f'{OUT}/terms.html','w').write(t)

n=head('Page not found · Fourth Adam','This page does not exist.','/Fourth-Adam/')+nav('/Fourth-Adam/')
n+='''<main id="main" class="wrap doc" style="text-align:center"><img src="/Fourth-Adam/img/logo.svg?v={LV}" alt="" width="120" height="120" style="margin:0 auto 24px;border-radius:28px">
<h1 class="heading-3">This page went missing</h1><p class="title-2 muted" style="margin-top:12px">The link may be old or mistyped.</p>
<p style="margin-top:32px"><a class="btn lg button-md" href="/Fourth-Adam/">Go to the home page</a></p></main>'''+foot('/Fourth-Adam/')
open(f'{OUT}/404.html','w').write(n)
open(f'{OUT}/.nojekyll','w').write('')
open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
open(f'{OUT}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{u}</loc></url>' for u in ['','cashdesk.html','safarpot.html','privacy/cashdesk.html','privacy/safarpot.html','terms.html'])+'</urlset>\n')
print('built')
