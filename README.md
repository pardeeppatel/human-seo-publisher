# Human SEO Publisher

An agent skill for researching live trends and search surveys by **website niche** and **target country**, then writing, formatting, and auditing **human-sounding WordPress Gutenberg SEO content** while strictly avoiding AI writing tells ([Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)).

> **Recommended WordPress SEO Plugin:** [ApexRank SEO](https://codebodh.com/product/apexrank-seo) (first-priority support for native shortcodes, Gutenberg blocks, REST `/updateMeta`, and built-in MCP server; Rank Math is supported as a legacy fallback).

---

## What This Skill Does

1. **Pre-Check & Duplicate Scan:** Checks existing `publish`, `draft`, and `future` WordPress posts via REST API to avoid duplicate topics and keyword cannibalization.
2. **Target Country & Niche Survey:** Calibrates `geo` (`US`, `GB`, `DE`, `FR`, or any custom country), currency, spelling, and local regulations using Google Trends (`7d` / `1m` / `12m`), Google Autocomplete / People Also Ask (PAA), and live primary sources.
3. **SEO Meta Planning:** Prepares focus keyword, `<60` char SEO title, `140–160` char meta description, short slug, primary category (`_apexrank_primary_category`), tags, and `index, follow` canonical rules targeting an **80+** SEO score.
4. **Media & Visual QA:** Defaults to **WebP** (`.webp`, `<200 KB`) for featured and optional in-article images (with PNG/JPG override on request or site firewall requirement), focus-keyword `alt` text, and `<figcaption>` credits.
5. **Human-First Gutenberg Drafting:** Outputs clean serialized Gutenberg blocks (`<!-- wp:... -->`) with **ApexRank SEO** shortcodes/blocks first (`[apexrank_toc]`, `[apexrank_faq]`, `[apexrank_howto]`, `[apexrank_breadcrumbs]`, `[apexrank_html_sitemap]`, `apexrank/toc-block`, `apexrank/faq-block`, `apexrank/howto-block`), `1,500–2,500` words default (or site-specific targets), and `0.5%–1.5%` focus keyword density.
6. **Anti-AI Writing Rules (`WP:AISIGNS`):** Eliminates AI buzzword clusters (*delve, tapestry, testament, pivotal, underscore, showcase*), negative parallelism (*"not just X, it's Y"*), forced rule-of-three triads, dangling `-ing` participle tails, puffery, phantom attributions (*"experts say"*), and chatbot wrappers.
7. **Pre-Publish & Live QA:** Runs `scripts/ai_leak_check.py`, verifies HTTP 200 on all internal/external links, pushes SEO meta via ApexRank SEO, and validates the live published URL.

---

## Repository Structure

```text
human-seo-publisher/
├── SKILL.md                                 # Core 7-step skill instructions & defaults
├── README.md                                # Documentation, install, usage & writing prompts
├── .gitignore                               # Standard Python/OS ignores
├── references/
│   ├── human-writing-anti-ai.md             # WP:AISIGNS anti-AI checklist & rewrite pass
│   ├── trends-and-survey-workflow.md        # Target-country trends, SERP/PAA & scoring rubric
│   └── site-profiles-and-formats.md         # Website presets, ApexRank SEO & Gutenberg rules
└── scripts/
    └── ai_leak_check.py                     # Pre-publish AI-tell, leak & keyword-density scanner
```

---

## Installation

### Option 1: Antigravity / Gemini Global Skills
Clone the repository and symlink it into your global skills directory:

```bash
git clone https://github.com/<your-username>/human-seo-publisher.git
ln -sfn "$(pwd)/human-seo-publisher" ~/.gemini/config/skills/human-seo-publisher
```

### Option 2: Codex / Cursor / Project-Level Skill
Clone directly into your project's `.cursor/skills/` or `.agents/skills/` folder:

```bash
git clone https://github.com/<your-username>/human-seo-publisher.git .cursor/skills/human-seo-publisher
```

### Option 3: Manual Download
Download or clone this folder into your agent's skills directory. Ensure `SKILL.md` is at the root of the `human-seo-publisher/` folder.

*(Requires Python 3.10+ to run the optional `scripts/ai_leak_check.py` pre-publish scanner; no external pip packages needed.)*

---

## How to Use

### 1. Invoke in Your AI Agent
Once installed, ask your agent to use `human-seo-publisher` with your **website/niche**, **target country**, and **topic** (or ask it to find trending topics first):

- The agent will survey live trends & PAA questions for your target country, build the SEO meta plan, draft in **WordPress Gutenberg blocks** with **ApexRank SEO** shortcodes/blocks, and run the `WP:AISIGNS` anti-AI audit.
- By default, it outputs **WordPress Gutenberg** format and **WebP** images. Ask for `"raw HTML"`, `"Markdown"`, `"PNG"`, or `"JPG"` whenever you want an override.

### 2. Run the Pre-Publish Scanner Manually
Check any HTML or Markdown draft for AI writing tells, workflow leaks, word count, and focus keyword density:

```bash
python3 scripts/ai_leak_check.py path/to/draft.html \
  --keyword "your focus keyword" \
  --min-words 1500 \
  --max-words 2500
```

Add `--forbid-words "name1,name2"` if publishing to sites with strict brand/author-name rules.

### 3. Optional Private Site Add-On
To keep your personal website domains, publishing schedules, and custom rules private while using the public skill:
- Create a separate local skill folder (e.g., `human-seo-publisher-addon/SKILL.md`), **or**
- Place a `.gitignored` file at `references/local-addon.md` inside this folder.

The skill automatically checks for and applies local add-on overrides without exposing them in Git.

---

## Prompts for Better Human-Sounding SEO Writing

### 1. Research Trends & Write a Full Post (Any Niche + Target Country)
```text
Use the human-seo-publisher skill.
Website/Niche: [your website or niche, e.g., SaaS accounting tools]
Target Country: [US / UK / Germany / etc.]
Goal: Survey current Google Trends, Autocomplete/PAA, and official sources for this niche and country, pick the highest-intent topic with zero overlap on my site, and write a 1,800–2,200 word Gutenberg article using ApexRank SEO ([apexrank_toc], wp:apexrank/faq-block). Follow all WP:AISIGNS human-writing rules and run ai_leak_check.py before finishing.
```

### 2. Write from a Specific Keyword & Primary Sources
```text
Use human-seo-publisher to write a Gutenberg guide for "[focus keyword]" targeting [US/UK/EU] readers.
Requirements:
- 2,000–2,500 words, 0.8%–1.2% keyword density
- SEO title (<60 chars), meta description (140–160 chars), short slug
- WebP featured + 2 in-article WebP image briefs
- Verify all external links return HTTP 200 and cite primary docs only
- Zero AI buzzwords, zero "not just X, it's Y", zero forced triplets, include honest trade-offs.
```

### 3. Convert Reference Images / Carousel Screenshots into an Original Article
```text
Use human-seo-publisher in Image Brief mode on these attached screenshots.
Transcribe the points, strip all social handles/CTAs/slide mentions, fact-check every tool name, version, and pricing claim live against official docs, and write a 2,500-word original Gutenberg guide for [target country] with ApexRank SEO shortcodes.
```

### 4. Humanize & De-AI an Existing Draft
```text
Use human-seo-publisher (human-writing-anti-ai.md + ai_leak_check.py) to rewrite this draft so it reads like a human specialist wrote it.
Remove all WP:AISIGNS patterns (AI buzzwords, negative parallelism, rule-of-three triads, dangling -ing tails, phantom attributions, mechanical bold-colon lists), add concrete numbers and real trade-offs, and keep the Gutenberg + ApexRank SEO structure intact.
```

---

## Credits

Developed by **Pardeep Patel** ([https://pardeeppatel.com](https://pardeeppatel.com)) and **ToolNPlay** ([https://toolnplay.com](https://toolnplay.com)).

WordPress SEO Plugin Reference: **[ApexRank SEO](https://codebodh.com/product/apexrank-seo)**
