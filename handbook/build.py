#!/usr/bin/env python3
"""Builds handbook/index.html from handbook/src/app.html and handbook/data/*.json."""
import datetime
import json
import os
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
FILES = ["ziwei.json", "shichu.json", "india.json", "western.json"]

SOURCES = {
    "紫微斗数": [
        "紫微斗数 教本.docx",
        "紫微斗数・解体新書.docx",
        "紫微斗数 星一覧.pdf",
        "紫微斗数無料講座 基礎／第1〜4回",
        "ココナラ紫微斗数初心者テキスト ver1.3",
        "財運教科書_紫微斗数×四柱推命.docx",
    ],
    "四柱推命": [
        "八字四柱推命 教本.docx",
        "四柱推命_初心者向け完全ガイドv2-1.docx",
        "四柱推命_財運鑑定テキスト.docx",
        "四柱推命 財運テキスト",
    ],
    "インド占星術": [
        "インド占星術_体系教本.docx",
        "インド占星術 用語対訳表.docx",
        "ナクシャトラ全章.docx",
    ],
    "西洋占星術": [
        "心理占星術 独学教科書.docx",
        "西洋占星術用語解説.pdf",
        "ボディアストロロジー要約_医療占星術編.docx",
        "マンデーン占星術.docx",
    ],
}


def main():
    entries = []
    seen = set()
    for fn in FILES:
        p = os.path.join(BASE, "data", fn)
        data = json.load(open(p, encoding="utf-8"))
        for e in data:
            assert e["id"] not in seen, f"Duplicate id: {e['id']}"
            seen.add(e["id"])
            for req in ("id", "system", "major", "mid", "name", "summary", "fields"):
                assert req in e, f"Missing {req} in {e.get('id')}"
            entries.append(e)

    seed = {
        "built": datetime.date.today().isoformat(),
        "sources": SOURCES,
        "entries": entries,
    }
    seed_json = json.dumps(seed, ensure_ascii=False).replace("</", "<\\/")

    tpl = open(os.path.join(BASE, "src", "app.html"), encoding="utf-8").read()
    assert "/*__DATA__*/" in tpl, "Placeholder /*__DATA__*/ not found"
    out_html = tpl.replace("/*__DATA__*/", seed_json, 1)

    out_path = os.path.join(BASE, "index.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(out_html)

    print(f"Built {out_path} ({len(out_html):,} bytes), {len(entries)} entries")
    for sys_name, cnt in Counter(e["system"] for e in entries).items():
        print(f"  {sys_name}: {cnt}")


if __name__ == "__main__":
    main()
