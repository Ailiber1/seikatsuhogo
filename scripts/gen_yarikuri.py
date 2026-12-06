"""生活保護で貯めたお金の解説（yarikuri-setsumei.html）とツール（yarikuri.html）を、data/yarikuri.json から生成する。

使い方:
  python3 scripts/gen_yarikuri.py
  python3 scripts/verify_yarikuri.py   # 引用を原本（実施要領PDF・e-Govの生活保護法）と照合する
引用は data/yarikuri.json から差し込む（原文のまま）。
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from count_snippet import add_snippet  # 利用回数の計測（GoatCounter）

ROOT = Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "data" / "yarikuri.json").read_text(encoding="utf-8"))
dump = lambda obj: json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
q = {"Q_" + k.upper(): v["text"] for k, v in D["quotes"].items()}

doc = (ROOT / "scripts" / "yarikuri-setsumei.template.html").read_text(encoding="utf-8")
for k, v in q.items():
    doc = doc.replace("{{%s}}" % k, v)
assert "{{" not in doc, "差し込み忘れ"
(ROOT / "yarikuri-setsumei.html").write_text(add_snippet(doc), encoding="utf-8")

tool = (ROOT / "scripts" / "yarikuri.template.html").read_text(encoding="utf-8")
assert "/*DATA*/" in tool
tool = tool.replace("/*DATA*/", dump({"source": D["source"], "quotes": D["quotes"]}))
(ROOT / "yarikuri.html").write_text(add_snippet(tool), encoding="utf-8")
print("yarikuri-setsumei.html と yarikuri.html を生成しました")
