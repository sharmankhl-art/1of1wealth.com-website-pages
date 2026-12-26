#!/usr/bin/env python3
"""Builds the static pages of 1of1wealth.com. Edit CONFIG and the content below, then run:
    python3 build.py
Every page is written next to this file. Shared look lives in assets/styles.css, behaviour in assets/site.js."""
import html, os

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- Fill these in before going live. Empty values are left off the site. ----
CONFIG = {
    "name": "1OF1 Wealth",
    "legal_name": "",              # registered business name, e.g. "One of One Wealth LLP"
    "email": "khushboo@1of1wealth.com",  # Khushboo Gupta, Managing Partner
    "phone": "",                   # e.g. "+91 98xxx xxxxx"
    "address": "",                 # office address, city
    "arn": "ARN-317626",
    "aprn": "",                    # APMI registration for PMS distribution, once confirmed
    "year": "2026",
}
e = html.escape

NAV = [("index.html", "Home"), ("about.html", "About"), ("services.html", "Services"),
       ("approach.html", "Our approach"), ("insights.html", "Insights")]


def head(title, desc, page):
    nav = "".join(
        f'<a href="{h}"{" aria-current=page" if h == page else ""}>{e(t)}</a>' for h, t in NAV)
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="Website page for 1OF1 Wealth (One of One Wealth), a private wealth services firm for families in India. {e(desc)} Cream, charcoal and gold design with serif headings.">
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<link rel="icon" type="image/png" href="assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html"><img src="assets/logo-lockup.png" alt="1OF1 One of One Wealth" width="132" height="60"></a>
    <button class="menu" id="menu-btn" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Main">{nav}<a class="btn" href="contact.html">Book a conversation</a></nav>
  </div>
</header>
<main id="main">
"""


def foot(extra_script=""):
    c = CONFIG
    contact = [f'<li><a href="mailto:{e(c["email"])}">{e(c["email"])}</a></li>']
    if c["phone"]:
        contact.append(f'<li><a href="tel:{e(c["phone"].replace(" ", ""))}">{e(c["phone"])}</a></li>')
    if c["address"]:
        contact.append(f"<li>{e(c['address'])}</li>")
    regs = [f"AMFI-registered Mutual Fund Distributor, {e(c['arn'])}",
            "APMI-registered PMS Distributor" + (f", {e(c['aprn'])}" if c["aprn"] else ""),
            "Registered SIF Distributor"]
    owner = e(c["legal_name"] or c["name"])
    return f"""</main>
<footer class="site-foot">
  <div class="wrap foot-top">
    <div><img src="assets/logo-full-reversed.png" alt="1OF1 One of One Wealth. One family, one office." width="220" height="162"></div>
    <div><h4>Explore</h4><ul>{"".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in NAV)}<li><a href="contact.html">Contact</a></li></ul></div>
    <div><h4>Information</h4><ul><li><a href="disclosures.html">Disclosures</a></li><li><a href="disclosures.html#how-we-are-paid">How we are paid</a></li><li><a href="disclosures.html#privacy">Privacy</a></li></ul></div>
    <div><h4>Contact</h4><ul>{"".join(contact)}<li><a href="contact.html">Book a conversation</a></li></ul></div>
  </div>
  <div class="wrap foot-legal">
    <p>{" · ".join(regs)}. We are a distributor, not a SEBI-registered investment adviser.</p>
    <p>Mutual fund investments are subject to market risks. Read all scheme-related documents carefully. Past performance is not an indication of future returns.</p>
    <p>© {e(c["year"])} {owner}. All rights reserved.</p>
  </div>
</footer>
<script src="assets/site.js"></script>
{extra_script}
</body>
</html>
"""


def table(cols, rows, cls="stack"):
    th = "".join(f"<th scope=col>{e(c)}</th>" for c in cols)
    body = ""
    for r in rows:
        body += "<tr>" + "".join(
            f'<td data-l="{e(cols[i])}"{" class=num" if isinstance(cell, tuple) and cell[1] == "num" else ""}>{cell[0] if isinstance(cell, tuple) else cell}</td>'
            for i, cell in enumerate(r)) + "</tr>"
    return f'<div class="scroll"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def cta(title="Start with a conversation about your family.",
        text="Tell us what you would like to plan for. We will listen first, and explain how we can help and how we are paid before anything else."):
    return f"""<section class="band dark"><div class="wrap split" style="align-items:center">
  <h2>{e(title)}</h2>
  <div><p class="lede">{e(text)}</p><div class="btns"><a class="btn" href="contact.html">Book a conversation</a><a class="btn ghost" href="services.html">Our services</a></div></div>
</div></section>"""


def write(name, content):
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", name)


# ======================= Content =======================
STEPS = [
    ("Start with the family, not the product", "We first map goals, obligations, and how the family's wealth is held across generations."),
    ("Plan for tax and legacy", "Tax, estate and succession planning come before any product choice."),
    ("Present options, with disclosures", "Mutual funds, PMS, AIFs and other products are shown as options, with how we are paid for each."),
    ("Review together", "A consolidated view of the family's holdings, reviewed with you on a regular schedule."),
]


def steps_html(items):
    return '<ol class="steps">' + "".join(
        f'<li><span class="n">{i + 1}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (t, d) in enumerate(items)) + "</ol>"


SERVICES = [
    ("Tax planning", "Structuring income and investments for the whole family, within the law.", "Fee agreed in advance"),
    ("Estate and succession", "Wills, trusts and succession planning, with legal professionals for execution.", "Fee agreed in advance"),
    ("Family governance", "Family constitutions and clear decision-making across generations.", "Fee agreed in advance"),
    ("Consolidated reporting", "One view of all family assets, including mutual funds, PMS, AIFs and other holdings.", "Included for families we serve"),
    ("Philanthropy planning", "Structuring giving across generations.", "Fee agreed in advance"),
]

PRODUCTS = [
    ("Mutual funds", "AMFI-registered distributor (ARN)", "Commission from fund houses"),
    ("Portfolio management services (PMS)", "APMI-registered distributor, NISM-certified", "Commission from PMS providers"),
    ("Alternative investment funds (AIF)", "ARN, with NISM certification", "Commission from fund managers"),
    ("Specialised investment funds (SIF)", "Registered SIF distributor, NISM-certified", "Commission from fund houses"),
    ("Bonds, NCDs and fixed deposits", "Distribution through approved channels", "Commission from issuers or platforms"),
    ("GIFT City products", "Through registered partners", "Commission from product providers"),
    ("Tax and estate planning", "Direct service", "Fee agreed in advance"),
]

MARKET = [
    ("7.5%", "India's expected GDP growth this year (FY27): the economy is still strong."),
    ("6.0%", "RBI repo rate after the 4 December hike: borrowing is getting costlier."),
    ("6.1%", "Consumer inflation (October): above the RBI's comfort level."),
    ("−0.7%", "Nifty 50 this year, while small caps rose about 9.6%."),
]

VIEW_CLS = {"Positive": "v-pos", "Mildly positive": "v-mild", "Neutral": "v-neu", "Cautious": "v-cau"}
CAT_EQUITY = [
    ("Large Cap", "Positive", "Prices have cooled while profits keep growing", "Lumpsum + SIP"),
    ("Flexi Cap", "Positive", "Manager can shift between big and small companies", "Lumpsum + SIP"),
    ("Large & Mid Cap", "Mildly positive", "Stability plus growth; fund choice matters", "SIP / STP over 3–6 months"),
    ("Contra", "Mildly positive", "Buys out-of-favour stocks as leadership rotates", "Small SIP (new funds)"),
    ("Mid Cap", "Neutral", "Good growth, but prices are already high", "SIP / STP only"),
    ("Infrastructure", "Neutral", "Strong order books, but a crowded theme", "SIP, max 10%"),
    ("Pharma & Health", "Neutral", "Up 25–40% last year; a good diversifier, don't chase it", "SIP only"),
    ("Global", "Neutral", "Most funds closed to new money (overseas limit)", "Keep existing SIPs"),
    ("Small Cap", "Cautious", "Near record highs; 20%+ falls are common after such runs", "SIP only, small share"),
]
CAT_STABLE = [
    ("Multi Asset", "Positive", "Equity + debt + gold suits high inflation and a weak rupee", "Lumpsum + SIP"),
    ("Balanced Advantage", "Positive", "Cuts equity automatically when markets get expensive", "Lumpsum + SIP"),
    ("Equity Savings", "Positive", "FD alternative with low swings and equity taxation", "Lumpsum"),
    ("Arbitrage", "Positive", "For parking money; returns rose with RBI hikes", "Lumpsum / parking"),
    ("Aggressive Hybrid", "Mildly positive", "Mostly equity, with a debt cushion for falls", "SIP or lumpsum"),
    ("Conservative Hybrid", "Neutral", "Mostly debt; rising rates favour shorter bonds", "Lumpsum"),
    ("Short Duration Debt", "Neutral", "Good yields for 2–3 year goals; avoid long bonds now", "Lumpsum"),
]

# fund, manager, tenure, manager alpha, rating, score, category, 3y return, vs index, why
FUNDS = {
    "core": ("Core equity", "The foundation of every portfolio", [
        ("HDFC Flexi Cap Fund", "Amit Ganatra", "0.9 yrs", "new team", "Top Pick", "8.7", "Flexi Cap", "14.3%", "+5.7%", "Beat its index by 5.7% a year with smaller falls; new manager team in 2026, so we watch it closely"),
        ("Invesco India Large & Mid Cap Fund", "Aditya Khemani", "3.1 yrs", "+10.7%/yr", "Top Pick", "7.5", "Large & Mid Cap", "20.7%", "+11.2%", "Among the highest returns in its group; enter via SIP/STP"),
        ("WhiteOak Capital Flexi Cap Fund", "Piyush Baranwal", "4.4 yrs", "+3.4%/yr", "Top Pick", "7.4", "Flexi Cap", "11.7%", "+3.2%", "Ahead of its index in every 3-year period we checked"),
        ("Nippon India Large Cap Fund", "Sailesh Raj Bhan", "19.5 yrs", "+7.8%/yr", "Recommended", "6.8", "Large Cap", "9.8%", "+1.8%", "Steady large-company fund; ahead of its index 90% of the time"),
        ("ICICI Prudential Large Cap Fund", "Vaibhav Dusad", "5.9 yrs", "+2.5%/yr", "Recommended", "6.6", "Large Cap", "9.2%", "+1.2%", "Consistent: ahead of its index in every 3-year period checked"),
        ("Motilal Oswal Large and Midcap Fund", "Rakesh Shetty", "4.1 yrs", "+7.5%/yr", "Recommended", "6.0", "Large & Mid Cap", "16.6%", "+7.1%", "Strong returns but a bumpier ride; keep the share moderate"),
    ], ""),
    "growth": ("Growth equity", "Mid and small caps: for long horizons, through SIPs", [
        ("WhiteOak Capital Mid Cap Fund", "Ramesh Mantri", "4.3 yrs", "+3.3%/yr", "Top Pick", "7.6", "Mid Cap", "15.9%", "+5.1%", "Beat its index in every 3-year period, with smaller falls"),
        ("Invesco India Small Cap Fund", "Taher Badshah", "8.2 yrs", "+4.1%/yr", "Top Pick", "7.5", "Small Cap", "19.2%", "+9.9%", "Best in its group for return per unit of risk"),
        ("HSBC Midcap Fund", "Cheenu Gupta", "4.1 yrs", "+4.9%/yr", "Recommended", "6.8", "Mid Cap", "18.0%", "+7.2%", "High, consistent returns; expect bigger swings"),
        ("Bandhan Small Cap Fund", "Manish Gunwani", "3.9 yrs", "+7.1%/yr", "Recommended", "6.7", "Small Cap", "16.5%", "+7.2%", "Good returns; falls slightly smaller than the market"),
        ("Edelweiss Mid Cap Fund", "Trideep Bhattacharya", "5.2 yrs", "+1.4%/yr", "Recommended", "6.2", "Mid Cap", "14.3%", "+3.5%", "Steady outperformer at a moderate risk level"),
    ], "On our watchlist: Carnelian Small Cap, WhiteOak Capital Contra and Motilal Oswal Contra are under one year old. Small SIPs only until they build a track record."),
    "theme": ("Sector and theme", "Themes add growth, but stay a small slice", [
        ("HDFC Pharma and Healthcare Fund", "Nikhil Mathur", "3.3 yrs", "+20.7%/yr", "Top Pick", "7.9", "Pharma & Healthcare", "30.9%", "+22.3%", "Top performer and defensive; avoid lumpsums after a big run"),
        ("Bank of India Manufacturing & Infrastructure Fund", "Nitin Gosar", "4.2 yrs", "+8.8%/yr", "Top Pick", "7.5", "Infrastructure", "16.0%", "+7.4%", "Beat its index in every 3-year period checked"),
        ("DSP India T.I.G.E.R. Fund", "Rohit Singhania", "1.4 yrs", "+5.6%/yr", "Recommended", "6.6", "Infrastructure", "14.2%", "+5.6%", "Long-running infra fund; good returns, bumpier ride"),
    ], "Keep all sector and theme funds together to 10% or less of your portfolio. One sector can fall hard even when the wider market is fine."),
    "balance": ("Hybrid", "Balanced funds: growth with a smoother ride", [
        ("WhiteOak Capital Multi Asset Allocation Fund", "Piyush Baranwal", "3.6 yrs", "+1.1%/yr", "Top Pick", "8.7", "Multi Asset", "13.6%", "+3.4%", "Equity, debt and gold; took only 24% of market falls"),
        ("DSP Multi Asset Allocation Fund", "Ravi Gehani", "3.3 yrs", "+3.5%/yr", "Top Pick", "8.0", "Multi Asset", "14.2%", "+4.1%", "Strong returns; worst fall was under 10%"),
        ("ICICI Prudential Aggressive Hybrid Active FOF", "Manish Banthia", "9.5 yrs", "+3.2%/yr", "Top Pick", "7.6", "Aggressive Hybrid", "11.4%", "+4.1%", "Ahead of its index in every 3-year period checked"),
        ("Nippon India Multi Asset Allocation Fund", "Sushil Hari Prasad Budhia", "5.7 yrs", "+2.2%/yr", "Top Pick", "7.2", "Multi Asset", "13.9%", "+3.7%", "Good all-rounder for moderate investors"),
        ("HSBC Equity Savings Fund", "Cheenu Gupta", "5.5 yrs", "+4.7%/yr", "Top Pick", "7.1", "Equity Savings", "11.3%", "+4.1%", "Low-risk, equity-taxed; took only 42% of market falls"),
        ("WhiteOak Capital Balanced Advantage Fund", "Trupti Agrawal", "3.9 yrs", "+2.9%/yr", "Recommended", "6.4", "Balanced Advantage", "9.9%", "+2.5%", "Shifts between equity and debt for you; good for lumpsums"),
    ], ""),
    "safety": ("Conservative", "Low-risk funds for safety, parking and income", [
        ("Nippon India Conservative Hybrid Fund", "Sushil Hari Prasad Budhia", "6.9 yrs", "", "Top Pick", "8.4", "Conservative Hybrid", "7.6%", "+0.4%", "Mostly debt with a little equity; worst fall only −1.8%"),
        ("Kotak Arbitrage Fund", "Hiten Shah", "7.2 yrs", "", "Top Pick", "7.9", "Arbitrage", "6.8%", "−0.1%", "For parking money; taxed like equity, which beats FDs in higher slabs"),
        ("HDFC Short Term Fund", "Anil Bamboli", "16.5 yrs", "", "Top Pick", "7.3", "Short Duration", "6.8%", "−0.3%", "High-quality bonds for 2–3 year goals; limited rate risk"),
    ], "Low-risk funds are judged mainly on safety and steadiness, so a small gap to the index is normal. The index has no costs, while every fund does."),
}

MIXES = [
    ("Aggressive", "7+ years, comfortable with swings. About 85–90% equity.",
     [("Flexi, Large & Large-Mid Cap", 50, "c1"), ("Mid & Small Cap (SIP)", 30, "c2"), ("Sector / theme", 5, "c3"), ("Multi Asset / hybrid", 10, "c4"), ("Arbitrage / short debt", 5, "c5")]),
    ("Moderate", "5+ years, want growth with a cushion. About 65–70% equity.",
     [("Flexi, Large & Large-Mid Cap", 40, "c1"), ("Mid & Small Cap (SIP)", 12, "c2"), ("Sector / theme", 3, "c3"), ("Multi Asset, BAF, hybrid", 30, "c4"), ("Arbitrage / short debt", 15, "c5")]),
    ("Conservative", "Safety first, or money needed in 1–3 years. About 25–30% equity.",
     [("Flexi & Large Cap", 15, "c1"), ("Multi Asset, BAF, Equity Savings", 35, "c4"), ("Conservative Hybrid, Arbitrage, short debt", 50, "c5")]),
]

TESTS = [
    ("Beats its peers and its index", "Returns over 1, 3 and 5 years, compared with similar funds and with the market index it tracks."),
    ("Does it consistently", "We check every 3-year period in the last 5 years. A good fund wins most of the time, not in one lucky year."),
    ("Protects you in falls", "How much it swings, how far it fell at its worst, and how much of each market fall it took."),
    ("Fits what lies ahead", "Our view on valuations, interest rates and fund size, plus our own research on the fund house and its fund managers."),
]

TEAM = [
    ("KG", "Khushboo Gupta", "Managing Partner",
     "MBA in Finance from Golden Gate University. Fifteen years in private banking and wealth services, working with families on their investments and long-term plans."),
    ("NS", "CA Nikhil Sharma", "Board",
     "Chartered Accountant with two decades in taxation and succession planning, including estate, will and trust planning. Researches and decodes complex wealth products. Has led a personal wealth practice, worked as a fintech domain leader and served as a virtual CFO."),
]


# ======================= Pages =======================
def page_home():
    pillars = [
        ("Wealth", "Mutual funds, PMS, AIFs and bonds, presented as options for your family, with how we are paid for each disclosed before you invest."),
        ("Tax", "Income and investments structured for the whole family, within the law, so that every decision is made with its tax effect in view."),
        ("Legacy", "Wills, trusts, succession and family governance, planned with you and carried out with legal professionals."),
    ]
    figs = "".join(f'<div class="fig"><b>{e(n)}</b><span>{e(t)}</span></div>' for n, t in MARKET)
    return head("1OF1 Wealth · One family. One office.",
                "Private wealth services for families: investments, tax and legacy planned together across generations.",
                "index.html") + f"""
<section class="wrap hero">
  <div class="hero-copy">
    <p class="label">Wealth · Tax · Legacy</p>
    <h1>One family.<br>One office.</h1>
    <p class="lede">1OF1 Wealth brings a family's investments, tax and legacy planning together in one place. We plan across generations, explain every choice in plain language, and tell you how we are paid before you invest.</p>
    <div class="btns"><a class="btn" href="contact.html">Book a conversation</a><a class="btn ghost" href="services.html">Our services</a></div>
  </div>
  <div class="hero-art"><img src="assets/icon-reversed.png" alt="1F monogram: 1OF1 One of One Wealth, one family, one office" width="340" height="306"></div>
</section>

<section class="band dark"><div class="wrap">
  <div class="head-row"><h2>Three parts of one plan</h2><p class="lede" style="max-width:46ch;margin:0">Most families handle investments, tax and inheritance with different people who never speak. We hold them together.</p></div>
  <div class="grid g3">{"".join(f'<div class="pillar"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in pillars)}</div>
</div></section>

<section class="band"><div class="wrap">
  <div class="head-row"><div><p class="label">How we work</p><h2>The family first, the product last</h2></div><a class="btn ghost" href="approach.html">Our approach</a></div>
  {steps_html(STEPS)}
</div></section>

<section class="band champ"><div class="wrap split">
  <div><p class="label">Paid in the open</p><h2>You will always know how we are paid</h2></div>
  <div>
    <p class="callout">We disclose how we are paid for every product before you invest.</p>
    <p class="lede" style="margin-top:24px">Planning work for tax, estate and succession is charged as a fee agreed in advance. For mutual funds, PMS, AIFs and other products we are paid a commission by the product provider, and we show you this for each one.</p>
    <div class="btns"><a class="btn ghost" href="services.html#how-we-are-paid">See the full list</a></div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="head-row"><div><p class="label">Insights · December 2026</p><h2>A growing economy, rising rates and stretched small caps</h2></div><a class="btn" href="insights.html">Read the outlook</a></div>
  <div class="figs">{figs}</div>
  <p class="lede" style="margin-top:32px">What it means: large companies now look better value than small ones. We favour quality flexi-cap and large-cap funds, balanced funds that also hold debt and gold, and steady SIPs over big one-time investments in smaller companies.</p>
  <p class="small muted">Market data to late November and early December 2026.</p>
</div></section>
""" + cta() + foot()


def page_about():
    team = "".join(f"""<article class="person"><div class="mono" aria-hidden="true">{e(i)}</div><div>
      <h3>{e(n)}</h3><p class="role">{e(r)}</p><p>{e(b)}</p></div></article>""" for i, n, r, b in TEAM)
    diff = [
        "We start with the family's goals, obligations and structure, not with a product.",
        "Tax, estate and succession are planned before any investment is chosen.",
        "Every product is shown as an option, with how we are paid for it.",
        "One consolidated view of the family's holdings, reviewed together.",
        "Research-led fund selection, with every fund re-checked each month.",
    ]
    return head("About · 1OF1 Wealth", "Who we are: a private wealth services firm for families, planning across tax, estate and generations.", "about.html") + f"""
<section class="wrap page-hero">
  <p class="label">About us</p>
  <h1>Built for families who plan in generations</h1>
  <p class="lede">1OF1 Wealth, One of One Wealth, is a private wealth services firm for families. We help families plan their wealth across tax, estate and generations, and distribute mutual funds, portfolio management services and alternative investment funds with full disclosure.</p>
</section>

<section class="band dark"><div class="wrap split">
  <div><p class="label">The name</p><h2>One of one</h2></div>
  <div><p class="lede">Every family is one of one: its own people, its own obligations, its own idea of what wealth is for. Our tagline, One family. One office., is our promise that all of it is looked after together, in one place, by people who know the whole picture.</p></div>
</div></section>

<section class="band"><div class="wrap split">
  <div><p class="label">What sets us apart</p><h2>Calm, precise and personal</h2></div>
  <ul class="ticks">{"".join(f"<li>{e(d)}</li>" for d in diff)}</ul>
</div></section>

<section class="band paper" id="team"><div class="wrap">
  <div class="head-row"><div><p class="label">Our people</p><h2>The team</h2></div></div>
  <div class="grid g2">{team}</div>
</div></section>

<section class="band champ"><div class="wrap split">
  <div><p class="label">Clear about our role</p><h2>What we are, and what we are not</h2></div>
  <div>
    <ul class="ticks">
      <li>We are an AMFI-registered Mutual Fund Distributor ({e(CONFIG["arn"])}).</li>
      <li>We are licensed to distribute portfolio management services (PMS) and specialised investment funds (SIF), with the NISM certifications for each.</li>
      <li>We are a distributor, not a SEBI-registered investment adviser.</li>
      <li>We do not provide portfolio management or personalised investment advice.</li>
      <li>Tax and estate planning are fee-based services, with the fee agreed in advance.</li>
      <li>Legal documents such as wills and trusts are executed with qualified legal professionals.</li>
    </ul>
    <div class="btns"><a class="btn ghost" href="disclosures.html">Read our disclosures</a></div>
  </div>
</div></section>
""" + cta() + foot()


def page_services():
    svc = table(["Service", "What it covers", "How it is charged"], [(e(a), e(b), e(c)) for a, b, c in SERVICES])
    prod = table(["Product", "How we distribute", "How we are paid"], [(e(a), e(b), e(c)) for a, b, c in PRODUCTS])
    return head("Services · 1OF1 Wealth", "Tax planning, estate and succession, family governance, consolidated reporting and product distribution with full disclosure.", "services.html") + f"""
<section class="wrap page-hero">
  <p class="label">Services</p>
  <h1>Everything a family's wealth needs, in one place</h1>
  <p class="lede">Planning services for tax, estate and the family itself, and access to investment products presented as options, each with its costs and our payment disclosed.</p>
</section>

<section class="band dark"><div class="wrap">
  <div class="grid g3">
    <div class="pillar"><h3>Wealth</h3><p>Mutual funds, PMS, AIFs, specialised investment funds, bonds, NCDs, fixed deposits and GIFT City products, chosen through our research process.</p></div>
    <div class="pillar"><h3>Tax</h3><p>Structuring income and investments for each family member and entity, within the law, with tax in view before any product is chosen.</p></div>
    <div class="pillar"><h3>Legacy</h3><p>Wills, trusts, succession, family constitutions and philanthropy, so wealth passes on the way the family intends.</p></div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="head-row"><div><p class="label">Planning services</p><h2>Planning for the whole family</h2></div></div>
  {svc}
  <p class="small muted" style="margin-top:20px">Tax and estate planning are fee-based services. We do not provide portfolio management or personalised investment advice.</p>
</div></section>

<section class="band paper" id="how-we-are-paid"><div class="wrap">
  <div class="head-row"><div><p class="label">Products and how we are paid</p><h2>Every product, every payment, disclosed</h2></div><p class="lede" style="max-width:40ch;margin:0">We disclose how we are paid for every product before you invest.</p></div>
  {prod}
</div></section>

<section class="band"><div class="wrap split">
  <div><p class="label">Who we work with</p><h2>Families, across generations</h2></div>
  <div>
    <ul class="ticks">
      <li>Business-owning families planning succession and the next generation's role.</li>
      <li>Professionals and senior executives building wealth alongside a career.</li>
      <li>Families with members in India and abroad who want one consolidated view.</li>
      <li>Families who want their giving structured to last.</li>
    </ul>
  </div>
</div></section>
""" + cta() + foot()


def page_approach():
    return head("Our approach · 1OF1 Wealth", "How we work with families and how we choose every fund: four tests, a score out of 10 and a monthly re-check.", "approach.html") + f"""
<section class="wrap page-hero">
  <p class="label">Our approach</p>
  <h1>Plan first. Choose carefully. Review together.</h1>
  <p class="lede">We begin with the family, plan for tax and legacy, then present options with full disclosure. Every fund we put forward has passed four tests, not just high returns.</p>
</section>

<section class="band"><div class="wrap">
  <div class="head-row"><div><p class="label">How we work with families</p><h2>Four steps, in this order</h2></div></div>
  {steps_html(STEPS)}
</div></section>

<section class="band dark"><div class="wrap">
  <div class="head-row"><div><p class="label">How we choose funds</p><h2>Every fund passes four tests, not just “high returns”</h2></div></div>
  <div class="grid g4">{"".join(f'<div class="pillar"><h3>{i + 1}. {e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(TESTS))}</div>
</div></section>

<section class="band champ"><div class="wrap split">
  <div><p class="label">The score</p><h2>Compared with about 450 funds, scored out of 10</h2></div>
  <div>
    <p class="lede">Each fund is compared with every fund in its category, about 450 funds in all, and gets a score out of 10 from our research model.</p>
    <div class="figs" style="margin-top:28px">
      <div class="fig"><b>7+</b><span>Top Pick</span></div>
      <div class="fig"><b>5.5–7</b><span>Recommended</span></div>
      <div class="fig"><b>Monthly</b><span>Every fund on our list is re-checked</span></div>
    </div>
    <p class="small muted" style="margin-top:20px">Only funds scoring 5.5 or more make our list. Scores come from 1OF1's own model and are not a guarantee of future performance.</p>
  </div>
</div></section>

<section class="band"><div class="wrap split">
  <div><p class="label">Reviews</p><h2>One view, on a regular schedule</h2></div>
  <div><p class="lede">We bring the family's mutual funds, PMS, AIFs and other holdings into one consolidated view, and review it with you on an agreed schedule: what has changed, what still fits the plan, and what needs a decision.</p>
  <div class="btns"><a class="btn" href="insights.html">See our latest outlook</a></div></div>
</div></section>
""" + cta() + foot()


def fund_table(rows):
    out = []
    for f, mgr, ten, alpha, rating, score, cat, ret, vs, why in rows:
        mline = f"Manager: {mgr} · {ten}" + (f" · {alpha}" if alpha else "")
        rc = "top" if rating == "Top Pick" else "rec"
        vcls = "down" if vs.startswith("−") else "up"
        out.append((f'{e(f)}<span class="sub">{e(mline)}</span>',
                    f'<span class="rate {rc}">{e(rating)} · {e(score)}/10</span><span class="sub">{e(cat)}</span>',
                    (e(ret), "num"), (f'<span class="{vcls}">{e(vs)}</span>', "num"), e(why)))
    return table(["Fund", "Our rating · category", "3-yr return", "vs index", "Why we picked it"], out)


def cat_table(rows):
    return table(["Category", "Our view", "Why", "How to invest"],
                 [(e(c), f'<span class="pill {VIEW_CLS[v]}">{e(v)}</span>', e(w), e(h)) for c, v, w, h in rows])


def page_insights():
    figs = "".join(f'<div class="fig"><b>{e(n)}</b><span>{e(t)}</span></div>' for n, t in MARKET)
    funds = ""
    for key, (lab, title, rows, note) in FUNDS.items():
        funds += f"""<div style="margin-top:72px" id="funds-{key}"><p class="label">Our funds · {e(lab)}</p><h3 style="font-size:clamp(28px,3vw,38px);margin-bottom:28px">{e(title)}</h3>{fund_table(rows)}{f'<p class="note" style="margin-top:20px">{e(note)}</p>' if note else ''}</div>"""
    mixes = ""
    for name, desc, parts in MIXES:
        bar = "".join(f'<i class="{c}" style="width:{p}%" title="{e(l)} {p}%"></i>' for l, p, c in parts)
        keys = "".join(f'<li><s class="{c}"></s>{e(l)} <b>{p}%</b></li>' for l, p, c in parts)
        mixes += f'<div class="mix"><div class="mix-head"><h3>{e(name)}</h3><span class="muted">{e(desc)}</span></div><div class="bar" role="img" aria-label="{e(name)} mix: {e(", ".join(f"{l} {p}%" for l, p, c in parts))}">{bar}</div><ul class="keys">{keys}</ul></div>'
    sec = [("market", "Market"), ("categories", "Category views"), ("funds", "Our funds"), ("mixes", "Which mix suits you"), ("important", "Important information")]
    return head("Mutual fund outlook, December 2026 · 1OF1 Wealth", "Our December 2026 mutual fund outlook: market view, category views, the funds on our list and indicative mixes.", "insights.html") + f"""
<section class="wrap page-hero">
  <p class="label">Mutual fund outlook · December 2026</p>
  <h1>Our mutual fund picks for the months ahead</h1>
  <p class="lede">Which fund categories we like, the funds on our list, and the reasons behind each choice, in plain language. A short monthly update for clients.</p>
  <p class="small muted">Data as of 16 December 2026 · {e(CONFIG["arn"])}</p>
</section>
<nav class="subnav" aria-label="On this page"><div class="wrap">{"".join(f'<a href="#{i}">{e(t)}</a>' for i, t in sec)}</div></nav>

<section class="band dark" id="market"><div class="wrap">
  <div class="head-row"><div><p class="label">Market in one look</p><h2>A growing economy, rising rates and stretched small caps</h2></div></div>
  <div class="figs">{figs}</div>
  <p class="callout" style="margin-top:40px">What it means for you: large companies now look better value than small ones.</p>
  <p class="lede" style="margin-top:16px">We favour quality flexi-cap and large-cap funds, balanced funds that also hold debt and gold, and steady SIPs over big one-time investments in smaller companies.</p>
  <p class="small" style="opacity:.75">Market data to late November and early December 2026.</p>
</div></section>

<section class="band" id="categories"><div class="wrap">
  <div class="head-row"><div><p class="label">Category view · Equity funds</p><h2>Where we see growth, and where we are careful</h2></div></div>
  {cat_table(CAT_EQUITY)}
  <p class="small muted" style="margin-top:16px">STP = moving money in monthly from a low-risk fund.</p>
  <div class="head-row" style="margin-top:88px"><div><p class="label">Category view · Hybrid and debt funds</p><h2>Where we see stability and steady income</h2></div></div>
  {cat_table(CAT_STABLE)}
  <p class="note" style="margin-top:20px">With the RBI raising rates and inflation above 6%, we prefer debt funds that hold shorter-term, high-quality bonds. Next RBI policy meeting: 3–5 February 2027.</p>
</div></section>

<section class="band paper" id="funds"><div class="wrap">
  <div class="head-row" style="margin-bottom:0"><div><p class="label">The funds on our list</p><h2>The funds we favour, and why</h2></div><a class="btn ghost" href="approach.html">How we choose</a></div>
  {funds}
  <p class="small muted" style="margin-top:32px">3-yr return is per year. “vs index” is the extra return a year over the category benchmark; the manager figure is the same, since they took over. Returns are for Regular-Growth plans.</p>
</div></section>

<section class="band" id="mixes"><div class="wrap">
  <div class="head-row"><div><p class="label">Putting it together</p><h2>Which mix suits you</h2></div><p class="lede" style="max-width:44ch;margin:0">Indicative mixes. Your 1OF1 relationship team tailors the final plan to your goals, timeline and tax position.</p></div>
  {mixes}
</div></section>

<section class="band champ" id="important"><div class="wrap split">
  <div><p class="label">Important information</p><h2>Please read before investing</h2></div>
  <div class="small" style="font-size:15px">
    <p>1OF1 Wealth is an AMFI-registered Mutual Fund Distributor ({e(CONFIG["arn"])}). The funds shown are suggestions based on our research and are reviewed monthly. They do not take your personal situation into account. Please speak to us before acting.</p>
    <p>Returns shown are for Regular-Growth plans, using AMFI NAV data to 16 December 2026. Benchmarks are tracked through low-cost index funds. Scores come from 1OF1's own model and are not a guarantee of future performance.</p>
    <p><b>Mutual fund investments are subject to market risks; read all scheme-related documents carefully. Past performance may or may not be sustained in future.</b></p>
    <div class="btns"><a class="btn" href="contact.html">Speak to us</a></div>
  </div>
</div></section>
""" + foot()


def page_contact():
    c = CONFIG
    lines = [f'<li><b>Email</b><br><a href="mailto:{e(c["email"])}">{e(c["email"])}</a></li>']
    if c["phone"]:
        lines.append(f'<li><b>Phone</b><br><a href="tel:{e(c["phone"].replace(" ", ""))}">{e(c["phone"])}</a></li>')
    if c["address"]:
        lines.append(f"<li><b>Office</b><br>{e(c['address'])}</li>")
    topics = ["Investments", "Tax planning", "Estate and succession", "Family governance", "Consolidated reporting", "Philanthropy"]
    checks = "".join(f'<label><input type="checkbox" id="t-{i}" name="topics" value="{e(t)}">{e(t)}</label>' for i, t in enumerate(topics))
    restore = """<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>"""
    return head("Contact · 1OF1 Wealth", "Book a conversation with 1OF1 Wealth about your family's investments, tax and legacy planning.", "contact.html") + f"""
<section class="wrap page-hero">
  <p class="label">Contact</p>
  <h1>Book a conversation</h1>
  <p class="lede">Tell us a little about your family and what you would like to plan for. We will reply to arrange a first conversation, in person or by video.</p>
</section>

<section class="band" style="padding-top:0"><div class="wrap split">
  <div>
    <ul class="ticks" style="margin-bottom:40px">{"".join(lines)}</ul>
    <p class="label">What happens next</p>
    <ol class="steps" style="grid-template-columns:minmax(0,1fr)">
      <li style="padding-left:0;border-left:0"><span class="n">1</span><h3>A first conversation</h3><p>We listen: your family, your goals and what is already in place.</p></li>
      <li style="padding-left:0;border-left:0"><span class="n">2</span><h3>A clear proposal</h3><p>What we would do, what it costs, and how we are paid for any product.</p></li>
      <li style="padding-left:0;border-left:0"><span class="n">3</span><h3>Your decision</h3><p>Nothing proceeds until you have agreed, in writing.</p></li>
    </ol>
  </div>
  <form id="enquiry" class="paper" style="padding:clamp(20px,4vw,40px)" novalidate data-endpoint="">
    <div class="two">
      <div class="field"><label for="f-name">Full name</label><input id="f-name" name="name" autocomplete="name" required></div>
      <div class="field"><label for="f-city">City</label><input id="f-city" name="city" autocomplete="address-level2"></div>
    </div>
    <div class="two">
      <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
    </div>
    <fieldset><legend>What would you like to discuss?</legend><div class="checks">{checks}</div></fieldset>
    <div class="field"><label for="f-msg">Anything you would like us to know</label><textarea id="f-msg" name="message"></textarea></div>
    <div class="field"><label for="f-when">Best time to reach you</label>
      <select id="f-when" name="when"><option>Weekday mornings</option><option>Weekday afternoons</option><option>Weekday evenings</option><option>Weekends</option></select></div>
    <p class="small muted" style="margin:0">We use your details only to reply to this enquiry. See our <a href="disclosures.html#privacy">privacy note</a>.</p>
    <div><button class="btn" type="submit">Send enquiry</button></div>
    <div class="note" id="form-msg" role="status" hidden></div>
  </form>
</div></section>
""" + foot(restore)


def page_disclosures():
    c = CONFIG
    regs = [f"AMFI-registered Mutual Fund Distributor, {c['arn']}.",
            "APMI-registered PMS Distributor" + (f", {c['aprn']}." if c["aprn"] else ", NISM-certified for portfolio management services."),
            "Registered distributor of Specialised Investment Funds (SIF), NISM-certified.",
            "NISM-certified for the distribution of alternative investment funds.",
            "We are a distributor, not a SEBI-registered investment adviser. We do not provide portfolio management or personalised investment advice."]
    prod = table(["Product", "How we distribute", "How we are paid"], [(e(a), e(b), e(x)) for a, b, x in PRODUCTS])
    return head("Disclosures · 1OF1 Wealth", "Registrations, how we are paid, risk statements and privacy for 1OF1 Wealth.", "disclosures.html") + f"""
<section class="wrap page-hero">
  <p class="label">Disclosures</p>
  <h1>Registrations, payments and risks</h1>
  <p class="lede">The facts you should have before you work with us, in one place.</p>
</section>
<section class="band" style="padding-top:0"><div class="wrap split">
  <div><h2>Registrations</h2></div>
  <ul class="ticks">{"".join(f"<li>{e(r)}</li>" for r in regs)}</ul>
</div></section>
<section class="band paper" id="how-we-are-paid"><div class="wrap">
  <div class="head-row"><h2>How we are paid</h2><p class="lede" style="max-width:44ch;margin:0">We disclose how we are paid for every product before you invest. Planning fees are agreed in advance and in writing.</p></div>
  {prod}
</div></section>
<section class="band"><div class="wrap split">
  <div><h2>Risk statements</h2></div>
  <ul class="ticks">
    <li>Mutual fund investments are subject to market risks. Read all scheme-related documents carefully.</li>
    <li>Past performance is not an indication of future returns, and may or may not be sustained in future.</li>
    <li>Fund lists and scores on this site come from our own research model. They are general information, do not take your personal situation into account and are not a guarantee of future performance.</li>
    <li>PMS, AIF and SIF products carry higher minimum investments and specific risks. Read the disclosure document and offer documents before investing.</li>
  </ul>
</div></section>
<section class="band champ" id="privacy"><div class="wrap split">
  <div><h2>Privacy</h2></div>
  <div><p class="lede">We collect only the details you give us, use them to respond to you and to serve your family, and do not sell them. To see, correct or delete what we hold about you, write to <a href="mailto:{e(c["email"])}">{e(c["email"])}</a>.</p></div>
</div></section>
""" + foot()


if __name__ == "__main__":
    write("index.html", page_home())
    write("about.html", page_about())
    write("services.html", page_services())
    write("approach.html", page_approach())
    write("insights.html", page_insights())
    write("contact.html", page_contact())
    write("disclosures.html", page_disclosures())
