# CLAUDE CODE KICKOFF BRIEF — BYTE SIZED NEWSLETTER

Paste this entire file at the start of a Claude Code session to fully onboard it.

---

## STEP 1 — PULL THE REPO

```bash
cd "C:\Users\manan\OneDrive\Desktop\byte-sized-content"
git pull
```

If not cloned yet:
```bash
git clone https://github.com/TheHaywire/byte-sized-content "C:\Users\manan\OneDrive\Desktop\byte-sized-content"
```

## STEP 2 — READ THESE FILES IN ORDER

1. `CLAUDE.md` — master brief, brand identity, writing rules, workflow
2. `substack/` — all published Substack issues
3. `medium/` — all published Medium articles
4. `assets/` — GIFs and headers

## STEP 3 — UNDERSTAND THE FULL CONTEXT

**WHO:** Manan Kharbanda. Newsletter: Byte Sized (bytesizedbymanan.substack.com).
**Cross-posts to Medium:** medium.com/@manankharbanda99
**GitHub:** github.com/TheHaywire/byte-sized-content

**BRAND:** Neural Archaeology aesthetic. Dark bg (#0e0e12), amber gold (#d79b32), cream text (#f0ead6).
Voice: scientist who reads Hemingway. Zero fluff. Every claim needs a mechanism.

**PUBLISHED SO FAR:**
- Substack Issue #1: "Most People Think They're Making Decisions. They're Not." ✅
- Medium Article #1: "Your Brain Has Already Decided. You're Just Writing the Justification." ✅ (draft: 1934d5d372a7)
- Medium Article #2: "The Self-Help Industry Built Its Empire on a Lie. Science Just Burned It Down." ⏳ Needs publishing (F5 → Publish on draft 397127ab7780)

**CONTENT PIPELINE — NEXT UP:**
- Substack Issue #2: "The psychology of why smart people make the worst financial decisions"
- Medium Article #3: Contrarian AI + cognition angle (trending hard May 2026)

**BACKLOG (researched, ready to write):**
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

---

## STEP 4 — WRITING RULES (non-negotiable)

1. Research before writing. Find 2-3 real studies. Never write from memory alone.
2. Structure: Hook → mechanism → so-what. No exceptions.
3. Substack: Hook → THE BIG IDEA → THE INSIGHT → THE RULE → "— Manan"
4. Medium: Same topic, different angle. Ends with: "Subscribe to Byte Sized on Substack — bytesizedbymanan.substack.com"
5. Short paragraphs. Max 2-3 sentences.
6. Every claim needs a mechanism.
7. Write like top Medium writers (Tim Denning pace, Mark Manson directness) but grounded in science.

---

## STEP 5 — PUBLISHING WORKFLOW

Every Wednesday:
1. Research trending Medium topics + latest science
2. Write Substack issue → save to `substack/issue-XX-slug.md`
3. Write Medium article (different angle) → save to `medium/article-XX-slug.md`
4. Generate 640×360 GIF → `assets/gifs/article-XX.gif` (use `scripts/gen_article_gif_169.py` as template)
5. Publish Substack
6. Publish Medium via Claude in Chrome MCP
7. Git commit: `git add . && git commit -m "issue-XX: [topic slug]" && git push`

---

## STEP 6 — MEDIUM PUBLISHING (critical notes)

- Medium uses ProseMirror/React. DOM manipulation breaks save state.
- **Safe paste method:** `ClipboardEvent` dispatch on body paragraph — reliable.
- **Section dividers:** `* * *` via insertParagraph + insertText. Never selectAll.
- **Save error fix:** F5 reload → content restores from autosave → Publish.
- **Unsplash:** User does manually (cursor on empty line → + button → Unsplash icon).
- **Publish button:** Only appears when save state is clean.

---

## STEP 7 — GIF STYLE GUIDE

```python
W, H = 640, 360   # 16:9
FPS = 18
BG     = (14, 14, 18)
AMBER  = (215, 155, 50)
AMBER2 = (255, 195, 80)
CREAM  = (240, 234, 214)
```

Animation template (see `scripts/gen_article_gif_169.py`):
1. Idle — dim network, subtle pulse
2. Activation wave — nodes fire left → right
3. Key word FLASH — large serif, amber glow
4. Subtext fade in — monospace, cream
5. Hold → loop

GIFBuilder path: `/sessions/*/mnt/.claude/skills/slack-gif-creator/core/gif_builder.py`

---

## STEP 8 — AFTER READING EVERYTHING

Tell Manan:
1. What content exists (issues + articles published/pending)
2. What's next in the pipeline
3. Ask: "What do you want to work on — Substack Issue #2, Medium Article #3, or something from the backlog?"

Then execute immediately. No fluff.

---

## GIT WORKFLOW (after every piece of content)

```bash
cd "C:\Users\manan\OneDrive\Desktop\byte-sized-content"
git add .
git commit -m "issue-XX: [topic-slug]"
git push
```

Repo: https://github.com/TheHaywire/byte-sized-content
