"""家庭訪問の資料とツール（houmon-setsumei.html / houmon.html）の引用を、原本と照合する。

1. data/houmon.json の実施要領の引用が、原本PDF（data/jisshi_yoryo_r8_source.pdf）にそのままあるか
   （PDFは2段組みなので、ページを左右に切って読む）
2. 法律の引用が、e-Gov の生活保護法の写し（data/yatte_law.json）の該当の条・項にそのままあるか
3. ページに書いた引用（blockquote）が、どちらかの原本にあるか

使い方: python3 scripts/verify_houmon.py
"""
import json, re, subprocess, html, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "data" / "jisshi_yoryo_r8_source.pdf"
norm = lambda s: re.sub(r"\s+", "", s)

info = subprocess.run(["pdfinfo", str(PDF)], capture_output=True, text=True).stdout
w, h = map(float, re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", info).groups())
pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
parts = []
for p in range(1, pages + 1):
    for x in (0, w / 2):
        parts.append(subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), "-x", str(int(x)), "-y", "0",
                                     "-W", str(int(w / 2)), "-H", str(int(h)), str(PDF), "-"],
                                    capture_output=True, text=True).stdout)
pdf_text = norm("".join(parts))

law = json.loads((ROOT / "data" / "yatte_law.json").read_text(encoding="utf-8"))["articles"]
law_text = norm("".join("".join(a["paragraphs"]) for a in law.values()))

d = json.loads((ROOT / "data" / "houmon.json").read_text(encoding="utf-8"))
ok = ng = 0
def check(cond, label):
    global ok, ng
    if cond: ok += 1
    else: ng += 1; print("不一致:", label)
def in_src(t):
    return all(norm(p) in pdf_text or norm(p) in law_text for p in t.split("（中略）") if p.strip())

# 1・2. data の引用
for k, q in d["quotes"].items():
    if q["doc"] == "yoryo":
        check(norm(q["text"]) in pdf_text, "実施要領 " + k)
    else:
        para = law[q["article"]]["paragraphs"][q["para"]]
        check(norm(q["text"]) in norm(para), f"法律 {k}（{q['src']}）")

# 3. ページの引用
for page in ["houmon-setsumei.html", "houmon.html"]:
    f = ROOT / page
    if not f.exists():
        print("まだ無いページ:", page); continue
    t = f.read_text(encoding="utf-8")
    for m in re.findall(r"<blockquote[^>]*>(.*?)</blockquote>", t, re.S):
        q = html.unescape(re.sub(r"<[^>]+>", "", m))
        if "${" in q:  # ツールの中で data から差し込む部分（中身は1・2で照合済み）
            continue
        check(in_src(q), page + " の引用: " + q[:30])

print(f"一致 {ok} 件 / 不一致 {ng} 件")
sys.exit(1 if ng else 0)
