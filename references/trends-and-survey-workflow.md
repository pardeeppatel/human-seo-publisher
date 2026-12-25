# Trends, Survey & Target Country Research Workflow

Before writing a single heading, run a structured survey of **live search trends**, **audience intent**, and **primary sources** tailored to the website's **niche** and **target country**.

---

## 1. Target Country Calibration

Always lock the target country/region before keyword research:

| Target Region | Geo Codes | Currency & Units | Spelling & Regulatory Lens |
| --- | --- | --- | --- |
| **US / UK / EU (Tier-1 AdSense)** | `US`, `GB`, `DE`, `FR` | USD (`$`), GBP (`£`), EUR (`€`); never INR/lakh/crore unless India-specific | Note regional differences (US sales tax vs UK/EU VAT; US `MM/DD/YYYY` vs EU `DD.MM.YYYY`; decimal comma vs dot in Excel; ETIAS/Schengen/EU AI Act). |
| **Single Country (e.g., Germany, UK, US, India, Canada, Australia)** | Country ISO code | Local currency + primary international equivalent if expat/travel | Match local legal terms, official government portals, tax/visa rules, and local English/spelling convention. |

---

## 2. Multi-Signal Trends & Survey Protocol

Gather signals from **at least 3 independent sources** (never rely on a single keyword tool or invent search volumes):

1. **Google Trends (Live Signal):**
   - Check rising and top queries over `now 7-d` (breaking/newsy), `today 1-m` (seasonal/product), and `today 12-m` (evergreen validation) for the target `geo`.
   - Treat Google Trends numbers as **relative interest / % growth**, never as raw monthly search volume.
   - Compare 2–3 natural keyword phrasings (e.g., `"germany health insurance"` vs `"public health insurance germany"` vs `"expat health insurance germany"`) to pick the phrasing real readers search.
2. **SERP, Autocomplete & People Also Ask (PAA):**
   - Inspect live `google.com` / `google.co.uk` / local Google SERP results for the candidate keyword.
   - Extract real PAA questions to shape H2/H3 subheadings and the FAQ block.
3. **Niche Primary & Community Signals:**
   - **Tech / Dev:** Hacker News, GitHub Trending/Releases, InfoQ, The Hacker News, official cloud/security blogs (last 7–14 days).
   - **Spreadsheets / SaaS / Business:** Microsoft 365 / Google Workspace / Apple release notes, `r/excel`, `r/googlesheets`.
   - **Travel / Relocation / Visas:** Official government/immigration/rail/city tourism portals (no hearsay).
   - **Entertainment / Fashion:** Studio/streamer press rooms (Netflix Tudum, Marvel, Apple TV+, BBC), TMDB, Variety, Deadline, IGN.
   - **Vedic / Wellness / Culture:** `vedicheritage.gov.in`, IIT Kanpur Gita Supersite, Drik Panchang, peer-reviewed papers, diaspora coverage.

---

## 3. Candidate Scoring Rubric (1–5 Each)

When choosing between topic candidates, score each 1–5 across:
1. **Target-Country Search Intent & RPM:** High commercial or high-retention informational intent in the target geo.
2. **Freshness / Timeliness:** Dated spike (last 7–14 days) or confirmed year-round evergreen demand.
3. **Source Verifiability:** Official primary docs, pricing, dates, and URLs are accessible live (HTTP 200).
4. **Zero Overlap / Cannibalization:** Checked against all `publish`, `draft`, and `future` posts on the target WordPress site.
5. **AdSense & Brand Safety:** No exploits/malware/attack PoCs (defensive-only for security), no graphic/suggestive topics, no fabricated personal experiences.
6. **Feasibility in One Cycle:** All required extras (`.xlsx` workbook, GitHub repo + `pytest`, or real press images) can be completed and verified in one run.

---

## 4. Two Input Modes

### Mode A: Topic / Brief / Trends-Driven
1. Check existing site posts for overlap & internal link targets.
2. Run Target Country Trends & SERP/PAA survey above.
3. Research primary sources live -> build outline -> draft -> QA -> publish/draft.

### Mode B: User-Supplied Images (Carousels, Infographics, Screenshots)
Treat images strictly as a **research brief**, never as assets to copy or re-upload:
1. **Transcribe in logical order** (even if uploaded out of order): extract all headings, tools, metrics, and claims.
2. **Strip & blacklist source artifacts:** Remove creator handles, watermarks, `"Swipe ->"` / `"DM"` CTAs, phone numbers, and any mention of Instagram, slides, or carousels.
3. **Check site overlap & pick real search-intent keyword:** Correct inaccurate counts or clickbait hooks (e.g., `"30 Skills"` -> `"40 Skills"` if 40 are listed).
4. **Claim-by-claim live fact-check:** Update outdated product names (e.g., `"Google SGE"` -> Google AI Overviews), correct wrong descriptions, soften/replace unverified claims, and expand short bullets into actionable steps/formulas.
5. **Generate original visuals & run leak scan** before upload.
