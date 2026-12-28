[中文](./README.md) | English

# Doral-Addictive-Storytelling

A fully open-source short-video spoken-script audit & rewrite **Skill**, built on the five-step "Addictive Storytelling" psychology framework publicly shared by **Tuan Le**, a North-American short-video operator with 4 billion+ views.

Zero dependencies, ready out of the box. Core idea: whether a video blows up has little to do with expensive gear — it depends on whether you walk the audience through five psychological gates: **Stop → Stay → Feel → Finish → Send**. This Skill pinpoints exactly where viewers swipe away and fixes it in place.

## 🧩 Compatible Clients

**Trae CN · Qoder · WorkBuddy · Claude Code · Codex · Cursor**

> Works in any AI client that supports loading a Skill / agent rules directory.

## What It Does

1. **Code-level hard audit (`scripts/script_audit.py`)**: a zero-dependency Python script that counts Chinese characters, estimates spoken duration, and flags **30+ character tongue-twisting sentences**, textbook-style enumerations ("Step 1 / Step 2"), "and then… and then…" chains, ad-like openers, and high-frequency AI clichés. Supports `--compare` before/after re-auditing.
2. **Five-gate diagnosis of drop-off points**: scores each gate — **Stop (hook) → Stay (retention) → Feel (empathy) → Finish (watch-through) → Send (shares)** — as `Pass / Weak / Fail`, and can reverse-lock the earliest broken gate from backend metrics (2s bounce, 5s view rate, save-to-like ratio).
3. **In-place marked rewriting, preserving your voice**: patches are applied right where the problems are, using `~~original~~` → `🆕 new` markers, with a built-in "anti-enumeration spoken-style lock" — never turning your script into a recited textbook.
4. **12 proven formats + 3-layer hook library**: when you're out of ideas or want to replicate a hit, pick a battle-tested format shell (Format Steal) from `references/formats-and-hooks.md`, paired with the first-3-second "script + visual first frame + on-screen caption" hook stack.

## Directory Structure

```text
Doral-Addictive-Storytelling/
├── SKILL.md                          # Main workflow: mode routing, anti-enumeration lock, guardrails
├── scripts/
│   └── script_audit.py               # Zero-dependency spoken-script audit + --compare re-audit
├── references/
│   ├── checklist.md                  # Five-gate Pass/Weak/Fail rubric + metrics-to-gate mapping
│   ├── formats-and-hooks.md          # 12 proven formats + first-3-second 3-layer hook library
│   └── before-after-examples.md      # Weak draft → in-place marked rewrite → final script samples
├── README.md / README.en.md          # Bilingual docs
├── LICENSE                           # MIT License
└── .gitignore
```

## Quick Start (3 Steps)

1. **Get the Skill**: clone or download this repo, then copy the whole `Doral-Addictive-Storytelling/` folder into your agent skills directory (e.g. `~/.claude/skills/` or `~/.codex/skills/`).

   ```bash
   git clone https://github.com/Doral2026/Doral-Addictive-Storytelling.git
   ```

2. **Use it directly in conversation**:
   - Fast audit: `Use Doral-Addictive-Storytelling to quickly audit this script: [paste script]`
   - Deep audit + in-place rewrite: `Use Doral-Addictive-Storytelling to audit all five gates and rewrite in place; this video gets few likes but many saves: [paste script]`
   - Pre-writing plan: `Use Doral-Addictive-Storytelling to plan a spoken script about [your topic] with the addictive storytelling method`
3. **Run the audit script standalone**:
   ```bash
   python3 scripts/script_audit.py your_script.md
   python3 scripts/script_audit.py --compare before.md after.md
   ```

## License

[MIT License](./LICENSE) — fully open source, free to use, modify and share.

## 🧰 More handy tools (by Doral)

| Repo | What it does |
|---|---|
| [Doral-pdf-to-pptx](https://github.com/Doral2026/Doral-pdf-to-pptx) | Turn NotebookLM-style AI slide PDFs into fully editable PPTX |
| [Doral-slides](https://github.com/Doral2026/Doral-slides) | One prompt → fully editable .pptx deck (python-pptx) |
| [Doral-plain-voice](https://github.com/Doral2026/Doral-plain-voice) | Strip AI tone, rewrite like a human (Chinese & English) |
| [Doral-art-poster](https://github.com/Doral2026/Doral-art-poster) | 22 tested art-poster prompt styles, auto-routed |
| [cailun-skill](https://github.com/Doral2026/cailun-skill) | Distill course videos into searchable notes & docs |
| [paoding-skill](https://github.com/Doral2026/paoding-skill) | Distill messy folders & docs into SOP skills |
| [Doral-Addictive-Storytelling](https://github.com/Doral2026/Doral-Addictive-Storytelling) | Audit & rewrite short-video scripts |
| [Doral-ai-daily-gzh](https://github.com/Doral2026/Doral-ai-daily-gzh) | AI news → WeChat article, automated pipeline |
| [Doral-colab-model-suite](https://github.com/Doral2026/Doral-colab-model-suite) | WAV2LIP & IndexTTS suites on Google Colab |

> 全套索引见 [doral.asia](https://doral.asia) · 官网首页 [github.com/Doral2026](https://github.com/Doral2026)

## About the Author

**Doral (`多乐Doral`)** — builds practical AI agent workbenches, RAG knowledge bases, business ledgers and reusable Agent Skills for office teams and business owners.

- GitHub: [https://github.com/Doral2026](https://github.com/Doral2026)
- WeChat: `DORAL2026`

---

<!-- Crafted by Doral (多乐) · github.com/Doral2026 · 搬运请保留本署名与 LICENSE / Keep this attribution and the LICENSE when mirroring. -->

<p align="right"><sub>Crafted with ♥ by <a href="https://github.com/Doral2026">Doral</a></sub></p>
