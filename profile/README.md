<div align="center">

<a href="https://scrapier.io?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=banner"><img src="https://raw.githubusercontent.com/get-scrapier/.github/main/profile/assets/banner.svg" alt="Scrapier: web scraping API for AI agents and developers" width="100%"></a>

<br><br>

<a href="https://app.scrapier.io/dashboard/api-keys?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=cta-key"><img src="https://img.shields.io/badge/Get_Free_API_Key-F4511E?style=for-the-badge" alt="Get Free API Key"></a>
<a href="https://docs.scrapier.io/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=cta-docs"><img src="https://img.shields.io/badge/Documentation-111110?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Documentation"></a>
<a href="https://docs.scrapier.io/ai/mcp/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=cta-mcp"><img src="https://img.shields.io/badge/MCP_Server-111110?style=for-the-badge" alt="MCP Server"></a>
<a href="https://scrapier.io/pricing?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=cta-pricing"><img src="https://img.shields.io/badge/Pricing-111110?style=for-the-badge" alt="Pricing"></a>

<h3>Turn public web pages into structured JSON with one HTTPS request.<br>No proxies to rent, no parsers to maintain, no browsers to run.</h3>

</div>

## &#9889; How it works

<img src="https://raw.githubusercontent.com/get-scrapier/.github/main/profile/assets/steps.svg" alt="Get a key, send one request, read the JSON" width="100%">

## &#128640; Quickstart

```bash
curl -G "https://api.scrapier.io/api/v2/instagram-profile/" \
  -H "X-API-Key: $SCRAPIER_API_KEY" \
  --data-urlencode "usernames=mrbeast" \
  --max-time 210
```

<details>
<summary><b>Same call in Python</b></summary>

```python
import os
import httpx

r = httpx.get(
    "https://api.scrapier.io/api/v2/instagram-profile/",
    headers={"X-API-Key": os.environ["SCRAPIER_API_KEY"]},
    params={"usernames": "mrbeast"},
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

Also works with Claude Desktop, Cursor, Codex, Gemini CLI, VS Code and Windsurf. [Setup for each client &#8594;](https://docs.scrapier.io/ai/mcp/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=mcp-setup)

## &#127757; Platforms

<table>
<tr><td>&#128722; <b>E-commerce</b></td><td><a href="https://docs.scrapier.io/api-reference/amazon/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=amazon"><img src="https://img.shields.io/badge/Amazon-FF9900?style=flat-square" alt="Amazon"></a> <a href="https://docs.scrapier.io/api-reference/walmart/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=walmart"><img src="https://img.shields.io/badge/Walmart-0071CE?style=flat-square" alt="Walmart"></a> <a href="https://docs.scrapier.io/api-reference/ebay/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=ebay"><img src="https://img.shields.io/badge/eBay-E53238?style=flat-square&logo=ebay&logoColor=white" alt="eBay"></a> <a href="https://docs.scrapier.io/api-reference/etsy/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=etsy"><img src="https://img.shields.io/badge/Etsy-F16521?style=flat-square&logo=etsy&logoColor=white" alt="Etsy"></a> <a href="https://docs.scrapier.io/api-reference/target/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=target"><img src="https://img.shields.io/badge/Target-CC0000?style=flat-square&logo=target&logoColor=white" alt="Target"></a> <a href="https://docs.scrapier.io/api-reference/aliexpress/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=aliexpress"><img src="https://img.shields.io/badge/AliExpress-FF4747?style=flat-square&logo=aliexpress&logoColor=white" alt="AliExpress"></a></td></tr>
<tr><td>&#128241; <b>Social</b></td><td><a href="https://docs.scrapier.io/api-reference/instagram/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=instagram"><img src="https://img.shields.io/badge/Instagram-E4405F?style=flat-square&logo=instagram&logoColor=white" alt="Instagram"></a> <a href="https://docs.scrapier.io/api-reference/tiktok/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=tiktok"><img src="https://img.shields.io/badge/TikTok-000000?style=flat-square&logo=tiktok&logoColor=white" alt="TikTok"></a> <a href="https://docs.scrapier.io/api-reference/facebook/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=facebook"><img src="https://img.shields.io/badge/Facebook-0866FF?style=flat-square&logo=facebook&logoColor=white" alt="Facebook"></a> <a href="https://docs.scrapier.io/api-reference/youtube/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=youtube"><img src="https://img.shields.io/badge/YouTube-FF0000?style=flat-square&logo=youtube&logoColor=white" alt="YouTube"></a> <a href="https://docs.scrapier.io/api-reference/linkedin/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=linkedin"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square" alt="LinkedIn"></a> <a href="https://docs.scrapier.io/api-reference/reddit/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=reddit"><img src="https://img.shields.io/badge/Reddit-FF4500?style=flat-square&logo=reddit&logoColor=white" alt="Reddit"></a> <a href="https://docs.scrapier.io/api-reference/twitter/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=twitter"><img src="https://img.shields.io/badge/X_/_Twitter-000000?style=flat-square&logo=x&logoColor=white" alt="X / Twitter"></a> <a href="https://docs.scrapier.io/api-reference/threads/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=threads"><img src="https://img.shields.io/badge/Threads-000000?style=flat-square&logo=threads&logoColor=white" alt="Threads"></a> <a href="https://docs.scrapier.io/api-reference/pinterest/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=pinterest"><img src="https://img.shields.io/badge/Pinterest-BD081C?style=flat-square&logo=pinterest&logoColor=white" alt="Pinterest"></a> <a href="https://docs.scrapier.io/api-reference/bluesky/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=bluesky"><img src="https://img.shields.io/badge/Bluesky-0285FF?style=flat-square&logo=bluesky&logoColor=white" alt="Bluesky"></a></td></tr>
<tr><td>&#128270; <b>Search</b></td><td><a href="https://docs.scrapier.io/api-reference/google/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=google"><img src="https://img.shields.io/badge/Google-4285F4?style=flat-square&logo=google&logoColor=white" alt="Google"></a> <a href="https://docs.scrapier.io/api-reference/bing/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=bing"><img src="https://img.shields.io/badge/Bing-258FFA?style=flat-square" alt="Bing"></a> <a href="https://docs.scrapier.io/api-reference/duckduckgo/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=duckduckgo"><img src="https://img.shields.io/badge/DuckDuckGo-DE5833?style=flat-square&logo=duckduckgo&logoColor=white" alt="DuckDuckGo"></a> <a href="https://docs.scrapier.io/api-reference/baidu/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=baidu"><img src="https://img.shields.io/badge/Baidu-2932E1?style=flat-square&logo=baidu&logoColor=white" alt="Baidu"></a></td></tr>
<tr><td>&#127968; <b>Travel and property</b></td><td><a href="https://docs.scrapier.io/api-reference/airbnb/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=airbnb"><img src="https://img.shields.io/badge/Airbnb-FF5A5F?style=flat-square&logo=airbnb&logoColor=white" alt="Airbnb"></a> <a href="https://docs.scrapier.io/api-reference/zillow/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=zillow"><img src="https://img.shields.io/badge/Zillow-006AFF?style=flat-square&logo=zillow&logoColor=white" alt="Zillow"></a> <a href="https://docs.scrapier.io/api-reference/realtor/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=realtor"><img src="https://img.shields.io/badge/Realtor-D92228?style=flat-square" alt="Realtor"></a> <a href="https://docs.scrapier.io/api-reference/idealista/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=idealista"><img src="https://img.shields.io/badge/Idealista-5B7A00?style=flat-square" alt="Idealista"></a></td></tr>
</table>

<p align="center"><a href="https://docs.scrapier.io/api-reference/?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=all-endpoints"><b>Browse every endpoint &#8594;</b></a></p>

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
<details><summary><b>How much does a call cost?</b></summary><br>Most endpoints cost 10 credits, heavier ones up to 30. See <a href="https://scrapier.io/pricing?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=faq-pricing">pricing</a>.</details>
<details><summary><b>Can I try it free?</b></summary><br>Yes. You can get an API key and start without a credit card.</details>
<details><summary><b>Do I need proxies or a headless browser?</b></summary><br>No. You send one HTTPS request and get JSON back.</details>

<br>

<a href="https://app.scrapier.io/dashboard/api-keys?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=footer"><img src="https://raw.githubusercontent.com/get-scrapier/.github/main/profile/assets/footer.svg" alt="Get your free Scrapier API key" width="100%"></a>

<div align="center">
<br>

<a href="https://scrapier.io?utm_source=github&utm_medium=referral&utm_campaign=org-profile&utm_content=social-site"><img src="https://img.shields.io/badge/Website-F4511E?style=for-the-badge" alt="Website"></a>
<a href="https://x.com/scrapier_io"><img src="https://img.shields.io/badge/X-000000?style=for-the-badge&logo=x&logoColor=white" alt="X"></a>
<a href="https://www.linkedin.com/company/scrapierio/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge" alt="LinkedIn"></a>
<a href="mailto:support@scrapier.io"><img src="https://img.shields.io/badge/Email_Support-111110?style=for-the-badge" alt="Email Support"></a>

<br>
<sub>Collect public data responsibly and follow the laws and terms that apply to you.</sub>
</div>
