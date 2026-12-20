#!/usr/bin/env python3
"""
Doral-Addictive-Storytelling: script_audit.py
零依赖 Python 3 短视频口播体检脚本：
- 统计纯汉字数、含标点字数、预估口播时长（按 270 汉字/分钟）
- 揪出所有超过 30 字、一口气念不顺的长句
- 扫描教科书排比清单（第一步/第二步/第三步）、然后流水账、开头广告词、抽象虚词与 AI 套话
- 支持 --compare 改前/改后量化复测与 --self-test 自检
"""

# Copyright (c) 2026 Doral · MIT · github.com/Doral2026/Doral-Addictive-Storytelling
__author__ = "Doral"

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List


AD_OPENER_PAT = re.compile(r"(?:哈喽大家好|大家好我是|今天(?:跟|给)大家分享一个干货|今天来聊聊|欢迎来到)")
TEXTBOOK_LIST_PAT = re.compile(r"(?:第[一二三四五六七八九十1-9][步关点条]|首先[，,]|其次[，,]|最后[，,])")
THEN_CHAIN_PAT = re.compile(r"然后[^。！？\n]{1,35}然后")
AI_CLICHE_PAT = re.compile(
    r"(?:值得注意的是|总而言之|综上所述|不可否认|毋庸置疑|归根结底|底层逻辑|认知升级|赋能|闭环|抓手|拉满|稳稳接住|未来可期|开启更高效)"
)
ABSTRACT_VAGUE_PAT = re.compile(r"(?:极大提升效率|非常方便|全面优化|深度助力|一站式解决|高效赋能|提升核心竞争力)")
CONTRAST_PAT = re.compile(r"(?:不是|并非|不只是|不仅是)[^。！？\n]{1,35}(?:而是|而在于|更是)")
HEADING_PAT = re.compile(r"^\s*#{1,6}\s+")


def strip_markdown(text: str) -> str:
    cleaned = re.sub(r"```[\s\S]*?```", " ", text)
    lines = [ln for ln in cleaned.splitlines() if not HEADING_PAT.match(ln) and not ln.strip().startswith(">")]
    return "\n".join(lines)


def split_sentences(body: str) -> List[str]:
    raw = re.split(r"[。！？!?]+|\n+", body)
    return [s.strip() for s in raw if len(s.strip()) >= 2]


def analyze_script(text: str) -> Dict[str, Any]:
    body = strip_markdown(text)
    no_ws = re.sub(r"\s+", "", body)
    han_chars = len(re.findall(r"[\u4e00-\u9fff]", body))
    sentences = split_sentences(body)

    over_30 = [s for s in sentences if len(re.sub(r"\s+", "", s)) > 30]
    ad_openers = AD_OPENER_PAT.findall(body[:100])
    textbook_lists = TEXTBOOK_LIST_PAT.findall(body)
    then_chains = THEN_CHAIN_PAT.findall(body)
    ai_cliches = AI_CLICHE_PAT.findall(body)
    vague_words = ABSTRACT_VAGUE_PAT.findall(body)
    contrasts = CONTRAST_PAT.findall(body)

    est_seconds = round(han_chars / 4.5)  # ~270 汉字/分钟自然口播语速

    issues: List[Dict[str, Any]] = []

    def add_issue(stage: str, level: str, code: str, msg: str, samples: List[str]) -> None:
        issues.append({
            "stage": stage,
            "level": level,
            "code": code,
            "message": msg,
            "count": len(samples),
            "samples": samples[:5],
        })

    if ad_openers:
        add_issue("Stop/Stay", "高危", "weak_opener", "开头出现问候语或「分享干货」废话，极易引发 2 秒划走。", ad_openers)

    if len(textbook_lists) >= 3:
        add_issue("Feel/Finish", "高危", "textbook_listicle", "连续使用「第一步/第二步/第一关」念课文结构，口播 AI 味重，建议改成聊天过渡。", textbook_lists)

    if over_30:
        add_issue("Finish", "中危", "over_30_char_sentence", f"发现 {len(over_30)} 句超过 30 字的长句，纯口播容易卡壳喘不上气，建议拆成短句。", [s[:36] + "..." for s in over_30])

    if then_chains:
        add_issue("Finish", "中危", "then_chain", "发现「然后……然后……」式流水账，建议强行换成「但是」（转折）或「因此」（推进）。", then_chains)

    if vague_words:
        add_issue("Feel", "中危", "abstract_vague", "闭眼画面测试不通过：存在脑子里出不来画面的抽象虚词，建议换成具体动作场景。", vague_words)

    if ai_cliches:
        add_issue("Feel/Send", "高危", "ai_cliches", "命中高频 AI 套话，建议直接删除或换成大白话。", ai_cliches)

    if len(contrasts) >= 3:
        add_issue("Feel", "提醒", "dense_contrast", "「不是A而是B」句式偏密，保留最有冲击力的一处即可。", contrasts)

    return {
        "stats": {
            "total_chars_no_ws": len(no_ws),
            "han_chars": han_chars,
            "sentence_count": len(sentences),
            "over_30_char_count": len(over_30),
            "est_spoken_seconds": est_seconds,
        },
        "signals": {
            "weak_opener": len(ad_openers),
            "textbook_lists": len(textbook_lists),
            "over_30_char_sentences": len(over_30),
            "then_chains": len(then_chains),
            "abstract_vague": len(vague_words),
            "ai_cliches": len(ai_cliches),
            "dense_contrast": len(contrasts),
        },
        "issues": issues,
    }


def format_report(rep: Dict[str, Any], label: str) -> str:
    s = rep["stats"]
    mins, secs = divmod(s["est_spoken_seconds"], 60)
    dur_str = f"{mins}分{secs:02d}秒" if mins else f"{secs}秒"
    lines = [
        f"=== Doral-Addictive-Storytelling 口播体检：{label} ===",
        f"字数：{s['total_chars_no_ws']} 字（纯汉字 {s['han_chars']}）｜共 {s['sentence_count']} 句｜预估口播：{dur_str}",
        f"超过 30 字长句：{s['over_30_char_count']} 句｜总告警：{len(rep['issues'])} 项",
    ]
    if rep["issues"]:
        lines.append("\n病灶清单：")
        for it in rep["issues"]:
            lines.append(f"- [{it['level']}][{it['stage']}] {it['code']} (x{it['count']}): {it['message']}")
            if it["samples"]:
                lines.append("  命中：" + " | ".join(it["samples"]))
    else:
        lines.append("\n体检通过：无长句卡壳、无排比清单、无 AI 套话。")
    return "\n".join(lines)


def format_compare(before: Dict[str, Any], after: Dict[str, Any]) -> str:
    lines = ["=== Doral-Addictive-Storytelling 改前 vs 改后复测 ==="]
    lines.append(
        f"- 纯汉字数：{before['stats']['han_chars']} -> {after['stats']['han_chars']}"
    )
    for k in before["signals"]:
        b, a = before["signals"][k], after["signals"][k]
        if b > 0 or a > 0:
            delta = a - b
            sign = "+" if delta > 0 else ""
            lines.append(f"- {k}: {b} -> {a} ({sign}{delta})")
    lines.append(f"- 总告警数：{len(before['issues'])} -> {len(after['issues'])}")
    return "\n".join(lines)


def run_self_test() -> int:
    bad = (
        "今天跟大家分享一个干货。值得注意的是，这个工具能极大提升效率，帮你跑通闭环。\n"
        "第一步，停下。第二步，留住。第三步，共情。你先把文案写完然后再剪辑然后再发布出去，这样才能在激烈的短视频竞争中脱颖而出拿到更多流量。\n"
        "总而言之，未来可期。"
    )
    good = (
        "同一家餐厅拍了条精致宣传片，结果只有200播放。后来没换设备，只改了讲法，直接跑到180万播放。\n"
        "到底改了哪儿？原来开头就拍招牌，像广告。后来改成提问抛悬念，观众愿意看下去。"
    )
    r_bad = analyze_script(bad)
    r_good = analyze_script(good)
    assert len(r_bad["issues"]) >= 5, f"Expected >=5 issues, got {r_bad['issues']}"
    assert len(r_good["issues"]) == 0, f"Expected 0 issues, got {r_good['issues']}"
    print("Self-test passed.")
    print(format_compare(r_bad, r_good))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Doral-Addictive-Storytelling 口播体检脚本")
    parser.add_argument("file", nargs="?", help="待体检的口播稿路径（.md / .txt）")
    parser.add_argument("--json", action="store_true", help="输出 JSON 格式")
    parser.add_argument("--compare", nargs=2, metavar=("BEFORE", "AFTER"), help="对比改前与改后两份文件")
    parser.add_argument("--self-test", action="store_true", help="运行内置自测")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    if args.compare:
        b = analyze_script(Path(args.compare[0]).read_text(encoding="utf-8"))
        a = analyze_script(Path(args.compare[1]).read_text(encoding="utf-8"))
        print(json.dumps({"before": b, "after": a}, ensure_ascii=False, indent=2) if args.json else format_compare(b, a))
        return 0

    text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    rep = analyze_script(text)
    print(json.dumps(rep, ensure_ascii=False, indent=2) if args.json else format_report(rep, args.file or "stdin"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
