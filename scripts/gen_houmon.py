"""ケースワーカーの家庭訪問の解説（houmon-setsumei.html）とツール（houmon.html）を、data/houmon.json から生成する。

使い方:
  python3 scripts/gen_houmon.py
  python3 scripts/verify_houmon.py   # 引用を原本（実施要領PDF・e-Govの生活保護法）と照合する
引用は data/houmon.json から差し込む（原文のまま）。
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from count_snippet import add_snippet  # 利用回数の計測（GoatCounter）

ROOT = Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "data" / "houmon.json").read_text(encoding="utf-8"))
dump = lambda obj: json.dumps(obj, ensure_ascii=False, separators=(",", ":"))

import re
# 箇条書きの引用（臨時訪問のア〜エ）は、表示のときだけ項目ごとに改行する（原文の文字はそのまま）
split_items = lambda t: re.sub(r"(?<=[。場合）])(?=[アイウエ][^、])", "\n", t)
for v in D["quotes"].values():
    if "ア申請" in v["text"]:
        v["disp"] = split_items(v["text"])
q = {"Q_" + k.upper(): v.get("disp", v["text"]).replace("\n", "<br>") for k, v in D["quotes"].items()}
q["VIDEO_ID"] = D["taiken"]["video"]["id"]
q["VIDEO_TITLE"] = D["taiken"]["video"]["title"]

doc = (ROOT / "scripts" / "houmon-setsumei.template.html").read_text(encoding="utf-8")
for k, v in q.items():
    doc = doc.replace("{{%s}}" % k, v)
assert "{{" not in doc, "差し込み忘れ"
(ROOT / "houmon-setsumei.html").write_text(add_snippet(doc), encoding="utf-8")

tool = (ROOT / "scripts" / "houmon.template.html").read_text(encoding="utf-8")
assert "/*DATA*/" in tool
tool = tool.replace("/*DATA*/", dump({"source": D["source"], "quotes": D["quotes"]}))
(ROOT / "houmon.html").write_text(add_snippet(tool), encoding="utf-8")
print("houmon-setsumei.html と houmon.html を生成しました")
