[English](./README.en.md) | 中文

# Doral-Addictive-Storytelling（成瘾叙事法）

**Audit & rewrite short-video scripts with five-step addictive storytelling (Stop → Stay → Feel → Finish → Send).**

基于北美短视频操盘手 **Tuan Le**（40 亿+ 播放）公开分享的《成瘾叙事法》（Addictive Storytelling）五步心理学模型打造的**拿来就能用短视频口播体检与改稿 Skill**。

零依赖、开箱即用。核心理念：决定一条视频能不能爆的不是设备有多贵，而是你有没有带观众依次走完 **Stop（停下）→ Stay（留住）→ Feel（共情）→ Finish（看完）→ Send（转发）** 五个心理关卡——本 Skill 就是帮你精准定位并修复观众划走的那个节点。

## 🧩 适用客户端

**Trae CN · Qoder · WorkBuddy · Claude Code · Codex · Cursor**

> 任何支持加载 Skill / Agent 规则目录的 AI 客户端均可使用。

## 这个 Skill 能帮你做什么

1. **代码级硬体检（`scripts/script_audit.py`）**：零依赖 Python 脚本，直接算出纯汉字数、预估口播时长，精准揪出**超过 30 字念不顺的长句**、连环「第一步/第二步」教科书排比、「然后……」流水账、开头广告词与高频 AI 套话，并支持 `--compare` 改前改后复测。
2. **五关定位观众划走节点**：按 **Stop（停下）→ Stay（留住）→ Feel（共情）→ Finish（看完）→ Send（转发）** 逐关打分（`过 / 弱 / 断`），并支持贴入后台数据（2 秒跳出、5 秒完播、藏赞比）反向锁定最早断掉的那一关。
3. **原地标记改稿，不洗掉你的语气**：直接在原文位置用 `~~原句~~` → `🆕 新句` 打补丁，内置「反排比口播锁」，拒绝把口播改成念课文。
4. **12 种熟格式 + 三层钩子库**：没灵感或想复刻爆款时，直接调用 `references/formats-and-hooks.md` 挑一个被百万播放验证过的熟壳（Format Steal），配前 3 秒「话术 + 视觉首帧 + 屏幕花字」三层钩子套入自己的内容。

## 目录结构

```text
Doral-Addictive-Storytelling/
├── SKILL.md                          # 主流程：三种模式路由、反排比口播锁、严守边界
├── scripts/
│   └── script_audit.py               # 零依赖 Python 口播体检与 --compare 复测脚本
├── references/
│   ├── checklist.md                  # 五关「过/弱/断」判定标尺 + 后台数据反推表
│   ├── formats-and-hooks.md          # 12 种熟格式模板 + 前 3 秒三层钩子库
│   └── before-after-examples.md      # 差稿 → 原地标记改稿 → 终稿实战样板
├── README.md / README.en.md          # 双语说明
├── LICENSE                           # MIT 开源协议
└── .gitignore
```

## 3 步快速上手

1. **获取 Skill**：克隆或下载本仓库，将整个 `Doral-Addictive-Storytelling/` 文件夹复制到你的 Agent 技能目录（例如 `~/.claude/skills/` 或 `~/.codex/skills/`）。

   ```bash
   git clone https://github.com/Doral2026/Doral-Addictive-Storytelling.git
   ```

2. **直接对话使用**：
   - 极速体检：`用 Doral-Addictive-Storytelling 极速体检一下这段口播稿：[粘贴文稿]`
   - 深度体检 + 原地改稿：`用 Doral-Addictive-Storytelling 帮我按五关体检并原地改一下，这条赞很少但收藏挺高：[粘贴文稿]`
   - 写前策划：`用 Doral-Addictive-Storytelling 帮我按成瘾叙事法策划一条关于【你的选题】的口播脚本`
3. **命令行单独跑体检脚本**：
   ```bash
   python3 scripts/script_audit.py 你的口播稿.md
   python3 scripts/script_audit.py --compare 改前.md 改后.md
   ```

## License

[MIT License](./LICENSE) — 拿来就能用，可自由使用、修改与分享。

## 🧰 更多顺手工具（Doral 出品）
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

## 关于作者

**多乐Doral** — 专注为办公人群与企业老板打造顺手的 AI 智能体工作台、RAG 知识库、业务台账与实用 Agent Skills。

- GitHub：[https://github.com/Doral2026](https://github.com/Doral2026)
- 微信：`DORAL2026`

---

<!-- Crafted by Doral (多乐) · github.com/Doral2026 · 搬运请保留本署名与 LICENSE / Keep this attribution and the LICENSE when mirroring. -->

<p align="right"><sub>Crafted with ♥ by <a href="https://github.com/Doral2026">Doral</a></sub></p>