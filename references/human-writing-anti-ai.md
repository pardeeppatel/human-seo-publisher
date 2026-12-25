# Human Writing & Anti-AI Guide (`Wikipedia:Signs of AI writing`)

Based on English Wikipedia's **Wikipedia:Signs of AI writing (`WP:AISIGNS`)** maintained by WikiProject AI Cleanup. No single word proves AI authorship, but **clustering and density** of these patterns immediately signal machine-generated text to readers and search engines.

---

## 1. AI Vocabulary ("The Statistical Middle")

Avoid clustering overused, pseudo-elevated words and formulaic transitions. Replace them with concrete, plain verbs and nouns.

### Words & Phrases to Avoid or Flag
- **Verbs:** *delve, underscore, showcase, foster, garner, elevate, leverage, navigate, streamline, harness, revolutionize, embark, spearhead, bolster, cultivate*
- **Nouns:** *tapestry, testament, beacon, realm, landscape, interplay, synergy, paradigm, milestone, cornerstone, trajectory, nuance, ecosystem* (when used metaphorically)
- **Adjectives/Adverbs:** *pivotal, intricate, seamless, vibrant, groundbreaking, meticulous, holistic, transformative, multifaceted, bustling, nestled* (e.g., *"nestled in the heart of"*), *undeniably, arguably, notably*
- **Formulaic Transitions:** Starting consecutive paragraphs with *Moreover, Furthermore, In addition, Consequently, Additionally, Ultimately, In conclusion, Overall*.

### Human Replacement
- Instead of *"delve into the intricate landscape of..."* -> *"Here is how..."* or *"Let's look at..."*
- Instead of *"serves as a testament to..."* -> *"shows"* or *"proves"* with a specific number or fact.
- Instead of *"seamless integration"* -> *"connects directly"* or name the exact API/protocol.

---

## 2. Structural & Rhetorical Tells

### A. Negative Parallelism ("Not Just X, It's Y")
AI overuses corrective contrasts to sound profound:
- ❌ *"It's not just about saving time; it's about transforming how your team works."*
- ❌ *"This isn't merely a trend—it's a fundamental shift."*
- ✅ **Fix:** State the actual point directly: *"Automating the weekly export cuts reporting time from three hours to ten minutes."*

### B. The Rule of Three (Forced Triads)
LLMs compulsively group adjectives, nouns, and clauses into threes (*"fast, flexible, and secure"*; *"economic, social, and cultural impact"*).
- ✅ **Fix:** Use 1–2 precise descriptors or 4+ when genuinely listing items. Vary rhythm across paragraphs.

### C. Dangling Participle Tails (`-ing` Clauses)
LLMs tack empty interpretive `-ing` clauses onto the end of factual sentences:
- ❌ *"...launched in 2025, highlighting the company's commitment to innovation and reflecting broader industry trends."*
- ❌ *"...passed the bill, marking a pivotal moment in..."*
- ✅ **Fix:** End the sentence at the fact, or add a second sentence with a real, sourced consequence.

### D. Puffery & Inflated Significance
- ❌ *"breathtaking," "world-class," "game-changer," "leaving an enduring legacy," "a must-have for anyone looking to..."*
- ✅ **Fix:** Let verified numbers, benchmarks, prices, and trade-offs carry the weight. Include honest limitations and downsides.

### E. Vague Attribution (Phantom Authorities)
- ❌ *"Some critics argue," "experts believe," "observers have noted," "industry reports suggest," "many users find."*
- ✅ **Fix:** Name and link the exact source (e.g., *"According to Microsoft's March 2026 release notes..."* or *"In a 2025 Stanford study..."*).

### F. False Ranges ("From X to Y")
- ❌ *"From beginners to seasoned pros, from startups to Fortune 500 enterprises..."*
- ✅ **Fix:** Name the exact audience or use case once, plainly.

---

## 3. Formatting & Chatbot Artifacts

- **Mechanical Bold-Colon Lists:** Avoid lists where every bullet follows `**Bold Label:** One-sentence restatement of the label.` Mix plain bullets, short prose, and tables; only bold when scanning genuinely benefits.
- **Punctuation Balance:** Don't spam em dashes (`—`) in every paragraph, and don't swing to rigid comma-only flatness. Use parentheses, colons, semicolons, and occasional dashes naturally.
- **Zero Chatbot Wrappers:** Never leave `"Here is..."`, `"I hope this helps!"`, `"Sure, let's..."`, markdown code fences around the whole article, or `Keywords:` dumps at the end.
- **Emoji Restraint:** Avoid decorative emojis in headings or bullet lists unless a site explicitly uses a specific icon convention.

---

## 4. Humanization Rewrite Protocol (Before Finalizing)

Run this 5-point pass on every draft before saving or publishing:

1. **Substance Check:** Does every paragraph contain at least one concrete fact, step, number, example, or trade-off? Cut any paragraph that only summarizes or hypes.
2. **Rhythm & Voice Check:** Read the opening 3 paragraphs aloud. Mix short punchy sentences (6–10 words) with medium explanatory ones (15–22 words).
3. **Specificity Upgrade:** Replace every generic adjective (*great, powerful, comprehensive, robust*) with a measurable detail (price, latency, version, file size, or exact behavior).
4. **Honest Trade-Offs:** Add at least one real caveat, limitation, or "when NOT to use this" note—human experts always mention what breaks or costs extra.
5. **Automated Scan:** Run `python3 scripts/ai_leak_check.py <draft_file>` and fix every flagged AI tell or workflow leak.
