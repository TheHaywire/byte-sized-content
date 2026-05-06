# BYTE SIZED — Master Brief for AI Sessions

Read this file at the start of every session. This is the source of truth.
Everything here overrides any assumption you might have from training data.

---

## WHO I AM

Manan Kharbanda. I run **Byte Sized** — a weekly newsletter about the mechanics of thought.
Systems, neuroscience, psychology, decision-making. Not motivation. Not hacks. The actual wiring.

- **Substack:** bytesizedbymanan.substack.com
- **Medium:** medium.com/@manankharbanda99 (check this — may need confirming)
- **Email:** manankharbanda99@gmail.com

---

## BRAND IDENTITY

**Name:** Byte Sized
**Tagline:** SYSTEM · SOUL · SIGNAL
**Aesthetic:** Neural Archaeology — neural network motifs (left) + geometric grid (right)
**Voice:** Intelligent, direct, zero fluff. Write like a scientist who reads Hemingway.
**NOT:** motivation porn, hustle culture, listicle garbage, vague inspiration

**Colors:**
- Background: `#0e0e12`
- Text: `#f0ead6` (cream)
- Accent: `#d79b32` (amber gold)

**Typography feel:** Serif titles (authority), monospace labels (diagnostic)

---

## WRITING RULES — ALWAYS FOLLOW

1. **Research before writing.** Search Medium for trending angles. Find 2-3 real studies. Never write from memory alone.
2. **Structure every piece:** Hook → mechanism → so-what. No exceptions.
3. **Substack structure:** Hook → THE BIG IDEA → THE INSIGHT → THE RULE → "— Manan"
4. **Medium structure:** Same topic as Substack, different angle. Ends with CTA to subscribe to Substack.
5. **Write like top Medium writers** (Tim Denning pace, Mark Manson directness) but grounded in actual science.
6. **Short paragraphs.** Max 2-3 sentences. White space is not wasted space.
7. **Every claim needs a mechanism.** Don't just say what happens — explain the system underneath.
8. **End Medium articles with:** "Subscribe to Byte Sized on Substack — bytesizedbymanan.substack.com"

---

## PUBLISHING WORKFLOW (every Wednesday)

1. Research trending Medium topics + find latest science on the topic
2. Write Substack issue → save to `substack/issue-XX-slug.md`
3. Write Medium article (different angle) → save to `medium/article-XX-slug.md`
4. Generate 640×360 GIF using Python/PIL → save to `assets/gifs/`
5. Publish Substack
6. Publish Medium via Claude in Chrome MCP
7. Git commit: `git commit -m "issue-XX: [topic slug]"`

---

## MEDIUM PUBLISHING — KNOWN ISSUES & FIXES

- Medium's editor uses ProseMirror/React. DOM manipulation breaks save state.
- **Safe paste method:** Use `ClipboardEvent` paste dispatch on body paragraph — works reliably.
- **Section dividers:** Use `* * *` — add via `insertParagraph` + `insertText` after target paragraph. Do NOT use `selectAll` or `selectNode` on the editor — this wipes content.
- **Save error fix:** If "Something is wrong and we cannot save" appears → reload page (F5) → content restores from autosave → click Publish.
- **Unsplash:** Built into Medium editor. Requires cursor on empty line + clicking + button → Unsplash icon. Opens search modal. Cannot reliably trigger via JS — user does this manually (10 seconds).
- **Publish button:** Appears only when save state is clean. If stuck on "Saving..." → reload.

---

## GIF STYLE GUIDE

Every article gets a 640×360 animated GIF. Python/PIL only. Save to `assets/gifs/article-XX.gif`.

```python
# Standard setup
W, H = 640, 360
FPS = 18
BG     = (14, 14, 18)
AMBER  = (215, 155, 50)
AMBER2 = (255, 195, 80)
CREAM  = (240, 234, 214)
```

**Animation phases (standard template):**
1. Idle — dim network, subtle pulse
2. Activation wave — nodes fire left → right  
3. Key word FLASH — large serif, amber glow
4. Subtext fade in — monospace, cream
5. Hold → loop

Use `sys.path.insert(0, '/path/to/skills/slack-gif-creator')` for GIFBuilder.

---

## ASSETS

All assets in `assets/` folder in this repo. Always copy finals to Desktop too.

| File | Description |
|------|-------------|
| `assets/headers/email-header-1100x220.png` | Substack email header |
| `assets/gifs/article-01-brain-decided.gif` | GIF for article #1 |
| `scripts/gen_pixel_banner.py` | Generates email header |
| `scripts/gen_article_gif_169.py` | Template for article GIFs |

---

## PUBLISHED CONTENT

### Substack
| Issue | Title | Date | Status |
|-------|-------|------|--------|
| #1 | Most People Think They're Making Decisions. They're Not. | 2026-05-06 | ✅ Published |

### Medium
| # | Title | Draft ID | Status |
|---|-------|----------|--------|
| 1 | Your Brain Has Already Decided. You're Just Writing the Justification. | 1934d5d372a7 | ✅ Published |
| 2 | The Self-Help Industry Built Its Empire on a Lie. Science Just Burned It Down. | 397127ab7780 | ⏳ Needs publish (F5 → click Publish) |

---

## CONTENT PIPELINE

### Next up
- **Substack Issue #2:** "The psychology of why smart people make the worst financial decisions"
- **Medium Article #3:** Contrarian AI + cognition angle (trending hard May 2026)

### Backlog (researched, ready to write)
1. "You Don't Have a Discipline Problem. You Have an Environment Problem."
2. "Why High-IQ People Make Terrible Investors"
3. "The Emotional Architecture of Every Bad Financial Decision"
4. "Your Personality Isn't Fixed. It's a Strategy You Stopped Questioning."
5. "Why the Most Self-Aware People Are Often the Least Self-Aware"
6. "Therapy Won't Fix What Systems Design Can"
7. "The Quiet Life Trend Is Smarter Than It Looks" (trending May 2026)
8. "AI Is Coming For Your Job. It Can't Touch This." (emotional intelligence angle)
9. "Stop Tracking Everything. The Science of Overquantification"
10. "The Introspection Illusion: Why You Don't Know Yourself As Well As You Think"

### Trending on Medium (May 2026 — refresh each session)
- Cognitive bias breakdowns (highest engagement)
- Self-improvement fatigue / anti-hustle takes
- AI + what makes humans irreplaceable
- Overtracking / quantification anxiety
- Neuroscience of habits and decisions

---

## SESSION START CHECKLIST

Every new session, do this first:
1. Read this file
2. Check `substack/` and `medium/` folders for any drafts marked ⏳
3. Search Medium for what's trending this week
4. Check if anything needs publishing
5. Then ask Manan what he wants to work on — or proceed with next pipeline item

---

## REPO SETUP (for new machines)

```bash
git clone https://github.com/manankharbanda/byte-sized-content  # private repo
cd byte-sized-content
```

Push this repo:
```bash
cd "C:\Users\manan\OneDrive\Desktop\byte-sized-content"
git init
git add .
git commit -m "init: byte sized content repo"
git remote add origin https://github.com/manankharbanda/byte-sized-content.git
git push -u origin main
```
