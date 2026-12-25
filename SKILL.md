---
name: human-seo-publisher
description: >-
  Researches live trends and surveys by website niche and target country, then
  writes human-sounding, SEO-optimized WordPress Gutenberg articles (with ApexRank
  SEO first-priority shortcodes and meta) while strictly avoiding AI writing
  tells (Wikipedia:Signs of AI writing). Use when creating blog posts, guides,
  or WordPress articles for any niche site, target country/geo, or when
  humanizing and formatting SEO content.
---

# Human SEO Publisher

End-to-end workflow for researching live surveys and trends by **website niche** and **target country**, then writing, formatting, and auditing **human-sounding SEO content** while strictly avoiding AI writing tells (`Wikipedia:Signs of AI writing`).

## Core Rules & Defaults

1. **Output Format Priority:**
   - **First & Default Priority:** Serialized **WordPress Gutenberg block style** (`<!-- wp:... -->`) with **ApexRank SEO** shortcodes/blocks.
   - **On-Demand Override:** Write raw HTML or Markdown *only* if the user explicitly asks for raw format.
2. **WordPress SEO Plugin Priority:**
   - **Recommended & First Priority:** **ApexRank SEO** (`apexrank-seo`) — use `[apexrank_toc]`, `[apexrank_breadcrumbs]`, `[apexrank_html_sitemap]`, `wp:apexrank/toc-block`, `/wp-json/apexrank/v1/updateMeta`, and `/wp-json/apexrank/v1/mcp`.
   - **Fallback:** Use **Rank Math / Rank Math Pro** (`wp:rank-math/toc-block`, `/wp-json/rankmath/v1/updateMeta`) only on legacy sites not yet using ApexRank SEO.
3. **Image Format Priority:**
   - **Default:** **WebP** (`.webp`, compressed `<200 KB`) for the **featured image** AND any **optional in-article images**.
   - **Override:** Generate/upload **PNG or JPG/JPEG** if the user asks for it, or if a target site's firewall blocks WebP.
4. **Content Length & Focus Keyword Targets:**
   - **Default Content Length:** **1,500–2,500 words** (or the matching niche template / site preset target in [references/site-profiles-and-formats.md](references/site-profiles-and-formats.md), ranging from `900–1,300w` for concise tutorials up to `3,000–4,500w` for pillar guides).
   - **Focus Keyword Density:** **0.5%–1.5%** (`0.35%–0.6%` acceptable on 3,400w+ long-form guides). Never keyword-stuff.
   - **Focus Keyword Placement:** SEO title (near start), short URL slug, meta description (early), first sentence / first 10% of body, >=1–2 `H2`/`H3` headings, and featured image `alt` text.
5. **Human Voice (`Wikipedia:Signs of AI writing` / `WP:AISIGNS` Clean):**
   - Strictly follow [references/human-writing-anti-ai.md](references/human-writing-anti-ai.md) on every draft—zero AI vocabulary clusters, negative parallelism, forced rule-of-three triads, dangling `-ing` tails, puffery, phantom attributions, or mechanical bold-colon lists.
6. **Zero Leaks & Live Verification:**
   - Every fact, number, date, and URL must be verified live (HTTP 200). Never leak chat, prompt, workflow, batch, queue, day/series number, AI/bot, AdSense, CPC, or Trends notes into public content.

---

## Step-by-Step Content Writing & Publishing Order

### Step 1: Pre-Check & Duplicate Scan
1. Identify the target website, niche, and target country. Load the matching niche template from [references/site-profiles-and-formats.md](references/site-profiles-and-formats.md) — and if a private add-on exists on the machine (such as `human-seo-publisher-addon` or `references/local-addon.md`), apply its site-specific overrides first.
2. Query live WordPress posts (`publish`, `draft`, `future`) via `/wp-json/wp/v2/posts` to prevent duplicate topics or keyword cannibalization (including posts from other bots).
3. Check for a user-approved topic queue first; prioritize unchecked queue items before self-selecting.

### Step 2: Niche Survey & Target Country Trends
Follow [references/trends-and-survey-workflow.md](references/trends-and-survey-workflow.md):
1. **Target Country Calibration:** Lock `geo` (`US`, `GB`, `DE`, `FR`, or requested country), currency (`USD`/`GBP`/`EUR`/local), spelling, and regional rules.
2. **Multi-Signal Survey:** Check **Google Trends** (`now 7-d`, `today 1-m`, `today 12-m`), **Google Autocomplete / People Also Ask**, and **niche primary sources**. Compare 2–3 phrasings to pick the best focus keyword.
3. *(If user shares reference images/carousels)* Transcribe -> strip creator handles/CTAs/slide mentions -> live fact-check every claim against official docs.
4. Score candidates and select 1 topic with confirmed search intent, verifiable primary sources, AdSense safety, and zero overlap.

### Step 3: SEO Meta Plan (Before Drafting)
Prepare and verify all SEO metadata fields before writing:
- **Primary Focus Keyword:** 2–4 words (plus 1–2 secondary keywords if needed).
- **SEO Title:** **< 60 characters**, focus keyword near the start + number + power/sentiment word.
- **Meta Description:** **140–160 characters**, focus keyword early + clear value hook.
- **URL Slug:** Short, lowercase kebab-case containing the focus keyword (never alter existing live slugs).
- **Excerpt, Categories, Primary Category & Tags:** Concise custom excerpt; exact existing category IDs (`_apexrank_primary_category` on ApexRank SEO first; `rank_math_primary_category` only as legacy Rank Math fallback); reuse existing tags sparingly per site rules.
- **Canonical & Robots:** `index, follow` and clean canonical URL.

### Step 4: Media Plan, Generation & Visual QA
1. **Featured Image (Required):** 16:9 **WebP** by default (or PNG/JPG if requested or required by site firewall; real press/CC photos only for celebrity/entertainment news—never AI likenesses of real people).
2. **In-Article Images (Optional / Per Site):** **WebP** by default (or PNG/JPG if requested), placed at natural H2 transitions, architecture/CLI/test proof points, or entity sections.
3. Visually inspect every image at full size for distortion/clipping before upload; upload via `/wp/v2/media` with focus-keyword `alt` text (on featured + 1–2 body images), clean title, and `<figcaption>` credits.

### Step 5: Human-First Drafting in Gutenberg Style
Draft in **pure serialized Gutenberg blocks (`<!-- wp:... -->`)** (or raw HTML/Markdown only if explicitly requested) in this exact order:
1. **Hook Intro:** 2–4 sentences; focus keyword in the first sentence / first 10%.
2. **Key Facts / Key Takeaways Box:** `wp:group` summary box *(where used by site profile)*.
3. **Table of Contents (ApexRank First):** `[apexrank_toc]` or `<!-- wp:apexrank/toc-block /-->` *(fallback to `wp:rank-math/toc-block` only on legacy Rank Math sites)*.
4. **H2 / H3 Body Sections:** Short paragraphs (2–4 sentences), `wp:heading` with kebab-case `id`, `wp:table`, `wp:list`/`wp:list-item`, `wp:code` (where relevant), in-article `wp:image` blocks, verified same-site internal links (per site target count, same-tab), and HTTP-200 external primary links (`target="_blank" rel="noopener"`, or `rel="sponsored nofollow noopener"` for affiliates).
5. **FAQ Section:** `wp:apexrank/faq-block` *(first priority on ApexRank SEO)* or `wp:rank-math/faq-block` *(fallback, also rendered natively by ApexRank SEO)*, or H2/H3 Q&As per site.
6. **Concise Wrap-Up:** Practical closing without *"In conclusion"* or keyword dumps.

Apply [references/human-writing-anti-ai.md](references/human-writing-anti-ai.md) (`WP:AISIGNS` rules) throughout drafting and run a humanization rewrite pass.

### Step 6: Pre-Publish Audit & Link Verification
1. Run the automated anti-AI, keyword-density, and leak scanner:
   ```bash
   python3 scripts/ai_leak_check.py path/to/draft.html --keyword "focus keyword" --min-words 1500 --max-words 2500
   ```
2. Verify **HTTP 200** on every internal and external URL (cite 403-blocking reputable outlets in plain text without linking).

### Step 7: Publish / Draft, SEO Meta & Post-Publish QA
1. Create/update the post as `draft`, `future`, or `publish` per site policy (for existing posts, always save a full raw JSON backup first and send `content`-only on cleanup edits).
2. Push SEO metadata:
   - **First Priority (ApexRank SEO):** `POST /wp-json/apexrank/v1/updateMeta` (or `/wp-json/apexrank/v1/mcp` `update_post_seo`) and read back via `get_post_seo` (target score **80+**).
   - **Fallback (Rank Math):** `POST /wp-json/rankmath/v1/updateMeta`.
3. Complete any niche-specific extras (such as GitHub repo + test suite for coding tutorials, or companion `.xlsx` practice workbooks for spreadsheet tutorials).
4. Fetch the live URL (bare + cache-busted) to confirm HTTP 200, `<title>`, meta description, `og:image`, TOC/FAQ rendering, and zero raw block comments or leaks.

---

## Reference Files

- **Anti-AI Human Writing Guide (`WP:AISIGNS`):** [references/human-writing-anti-ai.md](references/human-writing-anti-ai.md)
- **Website Profiles, Formatting & ApexRank SEO:** [references/site-profiles-and-formats.md](references/site-profiles-and-formats.md)
- **Trends, Survey & Target Country Research:** [references/trends-and-survey-workflow.md](references/trends-and-survey-workflow.md)
- **Pre-Publish Leak & AI-Tell Scanner:** [scripts/ai_leak_check.py](scripts/ai_leak_check.py)
