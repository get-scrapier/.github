"""Builds profile/README.md and its SVG art.  python make_profile.py"""
import pathlib
import re
import xml.dom.minidom

HERE = pathlib.Path(__file__).parent
OUT = HERE / "profile"
ART = OUT / "assets"
BRAND = pathlib.Path(r"D:\Central API\Scrapier Website\scrapier_app\src\assets\brand")
RAW = "https://raw.githubusercontent.com/get-scrapier/.github/main/profile/assets/"
# colours measured on scrapier.io
ORANGE, INK, MUTED, LINE, PAPER = "#F4511E", "#111110", "#6F6D68", "#DCD9D3", "#FAFAF8"
SANS = "font-family=\"'Segoe UI',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif\""
MONO = "font-family=\"ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',Menlo,monospace\""
KEY = "https://app.scrapier.io/dashboard/api-keys"
DOCS = "https://docs.scrapier.io"

paths = re.findall(r"<path [^>]+/>", (BRAND / "scrapier-logo-horizontal-color.svg").read_text(encoding="utf-8"))
LOGO = ("".join(p.replace("<path ", f'<path class="b{i}" ') for i, p in enumerate(paths[:3])) + "".join(paths[3:])).replace("#FF4F00", ORANGE)


def text(x, y, s, size, fill, weight=400, font=SANS, extra=""):
    return f'<text x="{x}" y="{y}" {font} font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{s}</text>'


def banner():
    w_, h_ = 1280, 520
    names = ["Amazon", "TikTok", "Instagram", "YouTube", "LinkedIn", "Google", "Reddit",
             "Facebook", "X / Twitter", "Airbnb", "Walmart", "Zillow"]
    chips, x = "", 0
    for n in names:
        w = 48 + len(n) * 10
        chips += (f'<rect x="{x}" y="0" width="{w}" height="38" rx="19" fill="#FFFFFF" stroke="{LINE}"/>'
                  f'<circle cx="{x+18}" cy="19" r="4" fill="{ORANGE}"/>' + text(x + 30, 25, n, 16, INK, 600))
        x += w + 14

    def k(s): return f'<tspan fill="#6F6D68">"{s}"</tspan>'
    def v(s): return f'<tspan fill="#17803D">"{s}"</tspan>'
    def num(s): return f'<tspan fill="#C2410C">{s}</tspan>'
    code = [f'<tspan fill="#6F6D68">GET</tspan> /api/v2/{num("amazon-product")}/',
            "{",
            f'  {k("success")}: {num("true")},',
            f'  {k("title")}: {v("Wireless Earbuds Pro")},',
            f'  {k("rating")}: {{ {k("value")}: {num("4.8")} }},',
            f'  {k("brand")}: {v("Acme")}',
            "}"]
    lines = "".join(
        f'<g class="l" style="animation-delay:{0.3 + i * 0.28:.2f}s">'
        + text(748, 168 + i * 30, s, 16, INK, font=MONO, extra='xml:space="preserve"') + "</g>"
        for i, s in enumerate(code))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w_} {h_}" width="{w_}" height="{h_}" role="img" aria-label="Scrapier: web scraping API for AI agents and developers">
<style>
.b0,.b1,.b2{{animation:beam 1.8s ease-in-out infinite}}.b1{{animation-delay:.2s}}.b2{{animation-delay:.4s}}
@keyframes beam{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
.l{{animation:in .5s ease-out backwards}}@keyframes in{{from{{opacity:0;transform:translateY(8px)}}}}
.run{{animation:run 34s linear infinite}}@keyframes run{{to{{transform:translateX(-{x}px)}}}}
.glow{{animation:g 6s ease-in-out infinite}}@keyframes g{{50%{{opacity:.55}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs>
<radialGradient id="o"><stop offset="0" stop-color="{ORANGE}" stop-opacity=".16"/><stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.4" fill="{ORANGE}" opacity=".22"/></pattern>
<clipPath id="card"><rect width="{w_}" height="{h_}" rx="24"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="{w_}" height="{h_}" fill="#FFFFFF"/><rect width="{w_}" height="{h_}" fill="url(#dots)"/>
<ellipse class="glow" cx="1060" cy="40" rx="520" ry="360" fill="url(#o)"/><ellipse class="glow" cx="40" cy="520" rx="420" ry="260" fill="url(#o)"/>
<g transform="translate(72,100) scale(.062)">{LOGO}</g>
{text(70, 214, "Web scraping API", 58, INK, 800, extra='textLength="520" lengthAdjust="spacingAndGlyphs"')}
{text(70, 282, f'for <tspan fill="{ORANGE}">AI agents</tspan> &amp; devs', 58, INK, 800, extra='textLength="540" lengthAdjust="spacingAndGlyphs"')}
{text(72, 332, "One request in. Structured JSON out.", 22, MUTED)}
{text(72, 366, "180+ endpoints &#183; 35+ platforms &#183; REST + MCP", 22, MUTED)}
<rect x="720" y="78" width="500" height="298" rx="16" fill="{PAPER}" stroke="{LINE}"/>
<circle cx="746" cy="104" r="6" fill="#FF5F57"/><circle cx="766" cy="104" r="6" fill="#FEBC2E"/><circle cx="786" cy="104" r="6" fill="#28C840"/>
<line x1="720" y1="128" x2="1220" y2="128" stroke="{LINE}"/>
{text(1196, 109, "simplified example", 13, MUTED, extra='text-anchor="end"')}
{lines}
<g transform="translate(0,438)"><g class="run">{chips}<g transform="translate({x},0)">{chips}</g></g></g>
</g><rect x=".75" y=".75" width="{w_-1.5}" height="{h_-1.5}" rx="23" fill="none" stroke="{LINE}" stroke-width="1.5"/></svg>'''


def steps():
    items = [("1", "Get a key", "Free to start.", "No credit card."),
             ("2", "Send one request", "Pick an endpoint,", "pass your input."),
             ("3", "Read the JSON", "Structured data back.", "Failed calls are free.")]
    g = ""
    for i, (n, t, a, b) in enumerate(items):
        x = i * 434
        g += (f'<rect x="{x+1}" y="1" width="410" height="188" rx="18" fill="{PAPER}" stroke="{LINE}" stroke-width="2"/>'
              f'<rect x="{x+30}" y="28" width="48" height="48" rx="12" fill="{ORANGE}"/>'
              + text(x + 54, 61, n, 26, "#fff", 800, extra='text-anchor="middle"')
              + text(x + 30, 116, t, 28, INK, 700)
              + text(x + 30, 146, a, 19, MUTED) + text(x + 30, 171, b, 19, MUTED))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 190" role="img" '
            f'aria-label="How it works: get a key, send one request, read the JSON">{g}</svg>')


def footer():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 200" role="img" aria-label="Get your free Scrapier API key">'
            '<rect width="1280" height="200" rx="24" fill="#F4511E"/>'
            + text(640, 88, "Stop maintaining scrapers. Start shipping.", 42, "#fff", 800, extra='text-anchor="middle"')
            + '<rect x="495" y="122" width="290" height="48" rx="24" fill="#111110"/>'
            + text(640, 153, "Get your free API key &#8594;", 19, "#fff", 700, extra='text-anchor="middle"') + "</svg>")


def u(url, content):
    return f"{url}?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content={content}"


def badge(label, color, url, logo="", style="for-the-badge"):
    extra = f"&logo={logo}&logoColor=white" if logo else ""
    alt = label.replace("%20", " ").replace("_", " ")
    return f'<a href="{url}"><img src="https://img.shields.io/badge/{label}-{color}?style={style}{extra}" alt="{alt}"></a>'


PLATFORMS = [
    ("&#128722; <b>E-commerce</b>", [("Amazon", "FF9900", "", "amazon"), ("Walmart", "0071CE", "", "walmart"),
        ("eBay", "E53238", "ebay", "ebay"), ("Etsy", "F16521", "etsy", "etsy"),
        ("Target", "CC0000", "target", "target"), ("AliExpress", "FF4747", "aliexpress", "aliexpress")]),
    ("&#128241; <b>Social</b>", [("Instagram", "E4405F", "instagram", "instagram"), ("TikTok", "000000", "tiktok", "tiktok"),
        ("Facebook", "0866FF", "facebook", "facebook"), ("YouTube", "FF0000", "youtube", "youtube"),
        ("LinkedIn", "0A66C2", "", "linkedin"), ("Reddit", "FF4500", "reddit", "reddit"),
        ("X_/_Twitter", "000000", "x", "twitter"), ("Threads", "000000", "threads", "threads"),
        ("Pinterest", "BD081C", "pinterest", "pinterest"), ("Bluesky", "0285FF", "bluesky", "bluesky")]),
    ("&#128270; <b>Search</b>", [("Google", "4285F4", "google", "google"), ("Bing", "258FFA", "", "bing"),
        ("DuckDuckGo", "DE5833", "duckduckgo", "duckduckgo"), ("Baidu", "2932E1", "baidu", "baidu")]),
    ("&#127968; <b>Travel and property</b>", [("Airbnb", "FF5A5F", "airbnb", "airbnb"), ("Zillow", "006AFF", "zillow", "zillow"),
        ("Realtor", "D92228", "", "realtor"), ("Idealista", "5B7A00", "", "idealista")]),
]


def readme():
    table = "\n".join(
        f"<tr><td>{cat}</td><td>" + " ".join(
            badge(n, c, u(f"{DOCS}/api-reference/{slug}/", slug), logo, "flat-square") for n, c, logo, slug in ps)
        + "</td></tr>" for cat, ps in PLATFORMS)
    return f'''<div align="center">

<a href="{u("https://scrapier.io", "banner")}"><img src="{RAW}banner.svg" alt="Scrapier: web scraping API for AI agents and developers" width="100%"></a>

<br><br>

{badge("Get_Free_API_Key", "F4511E", u(KEY, "cta-key"))}
{badge("Documentation", "111110", u(DOCS + "/", "cta-docs"), "readthedocs")}
{badge("MCP_Server", "111110", u(DOCS + "/ai/mcp/", "cta-mcp"))}
{badge("Pricing", "111110", u("https://scrapier.io/pricing", "cta-pricing"))}

<h3>Turn public web pages into structured JSON with one HTTPS request.<br>No proxies to rent, no parsers to maintain, no browsers to run.</h3>

</div>

## &#9889; How it works

<img src="{RAW}steps.svg" alt="Get a key, send one request, read the JSON" width="100%">

## &#128640; Quickstart

```bash
curl -G "https://api.scrapier.io/api/v2/instagram-profile/" \\
  -H "X-API-Key: $SCRAPIER_API_KEY" \\
  --data-urlencode "usernames=mrbeast" \\
  --max-time 210
```

<details>
<summary><b>Same call in Python</b></summary>

```python
import os
import httpx

r = httpx.get(
    "https://api.scrapier.io/api/v2/instagram-profile/",
    headers={{"X-API-Key": os.environ["SCRAPIER_API_KEY"]}},
    params={{"usernames": "mrbeast"}},
    timeout=210,
)
r.raise_for_status()
print(r.json()["data"])
```

</details>

## &#129302; Give your AI agent live web data

Add the Scrapier MCP server to Claude Code in one command:

```bash
claude mcp add --transport http --scope user scrapier https://mcp.scrapier.io/mcp --header "X-API-Key: YOUR_API_KEY"
```

Also works with Claude Desktop, Cursor, Codex, Gemini CLI, VS Code and Windsurf. [Setup for each client &#8594;]({u(DOCS + "/ai/mcp/", "mcp-setup")})

## &#127757; Platforms

<table>
{table}
</table>

<p align="center"><a href="{u(DOCS + "/api-reference/", "all-endpoints")}"><b>Browse every endpoint &#8594;</b></a></p>

## &#128230; Open-source scrapers

| Repository | What you get |
|---|---|
| [**Amazon Products Scraper**](https://github.com/get-scrapier/Amazon-Products-Scraper) | Python client: titles, ratings, attributes, bestseller ranks and A+ content. Sync, async, bulk jobs, CLI. |

## &#128161; What you can build

<table>
<tr>
<td width="33%" valign="top"><h3>&#128200; Price tracking</h3>Watch listings, ranks and deals across marketplaces.</td>
<td width="33%" valign="top"><h3>&#127919; Lead generation</h3>Enrich your pipeline with public business and profile data.</td>
<td width="33%" valign="top"><h3>&#129504; AI and RAG</h3>Ground agents in fresh web data instead of stale training sets.</td>
</tr>
<tr>
<td valign="top"><h3>&#128227; Creator research</h3>Compare posts, views and engagement across social platforms.</td>
<td valign="top"><h3>&#11088; Review analysis</h3>Collect product and place reviews for sentiment work.</td>
<td valign="top"><h3>&#128269; SEO monitoring</h3>Pull search results and suggestions from major engines.</td>
</tr>
</table>

## &#10067; FAQ

<details><summary><b>Do I pay for failed requests?</b></summary><br>No. Credits are charged per successful call only.</details>
<details><summary><b>How much does a call cost?</b></summary><br>Most endpoints cost 10 credits, heavier ones up to 30. See <a href="{u("https://scrapier.io/pricing", "faq-pricing")}">pricing</a>.</details>
<details><summary><b>Can I try it free?</b></summary><br>Yes. You can get an API key and start without a credit card.</details>
<details><summary><b>Do I need proxies or a headless browser?</b></summary><br>No. You send one HTTPS request and get JSON back.</details>

<br>

<a href="{u(KEY, "footer")}"><img src="{RAW}footer.svg" alt="Get your free Scrapier API key" width="100%"></a>

<div align="center">
<br>

{badge("Website", "F4511E", u("https://scrapier.io", "social-site"))}
{badge("X", "000000", "https://x.com/scrapier_io", "x")}
{badge("LinkedIn", "0A66C2", "https://www.linkedin.com/company/scrapierio/")}
{badge("Email_Support", "111110", "mailto:support@scrapier.io")}

<br>
<sub>Collect public data responsibly and follow the laws and terms that apply to you.</sub>
</div>
'''


ART.mkdir(parents=True, exist_ok=True)
for name, body in (("banner.svg", banner()), ("steps.svg", steps()), ("footer.svg", footer())):
    (ART / name).write_text(body, encoding="utf-8")
md = readme()
(OUT / "README.md").write_text(md, encoding="utf-8")

# self-check: valid XML, and every local image the README names exists
for f in ART.glob("*.svg"):
    xml.dom.minidom.parse(str(f))
for n in re.findall(re.escape(RAW) + r"([\w.-]+)", md):
    assert (ART / n).exists(), n
print("ok")
