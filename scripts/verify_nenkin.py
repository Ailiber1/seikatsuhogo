"""年金と生活保護のくらべ（nenkin-setsumei.html / nenkin.html）を確かめる。

1. 引用（data/nenkin.json の quotes）が、原本の写しに、そのまま入っているか
2. 資料とツールに、その引用がそのまま入っているか
3. ツールの計算が、止まるラインしらべ（teishi.template.html）の計算と1文字も違わないか
4. その計算で、国の資料4のモデル世帯（高齢単身65歳・75歳）の生活扶助と1円単位で一致するか
5. 資料の金額（例の3地域・年齢別の幅）が、同じ計算で出し直した額と合うか

使い方: python3 scripts/verify_nenkin.py
"""
import html, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
load = lambda n: json.loads((ROOT / "data" / n).read_text(encoding="utf-8"))
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
flat = lambda s: re.sub(r"\s+", "", s)
ng = []

def src_text(f):
    p = ROOT / "data" / f
    if f.endswith(".pdf"):
        t = subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True, check=True).stdout
    else:
        t = html.unescape(re.sub(r"<[^>]+>", " ", p.read_text(encoding="utf-8", errors="ignore")))
    return flat(t)

nen = load("nenkin.json")
doc = (ROOT / "nenkin-setsumei.html").read_text(encoding="utf-8")
tool = (ROOT / "nenkin.html").read_text(encoding="utf-8")
doc_t, tool_t = flat(html.unescape(doc)), flat(html.unescape(tool))

# 1・2 引用
for k, q in nen["quotes"].items():
    if flat(q["text"]) not in src_text(q["file"]):
        ng.append(f"引用 {k} が原本 {q['file']} に見つからない")
    if flat(q["text"]) not in doc_t:
        ng.append(f"引用 {k} が資料に入っていない")
for k in ("nintei", "iryo"):
    if flat(nen["quotes"][k]["text"]) not in tool_t:
        ng.append(f"引用 {k} がツールに入っていない")
print("引用:", len(nen["quotes"]), "件を原本の写しと照合")

# 3 計算が同じか
pick = lambda s: re.search(r"// CALC-START\n(.*?)// CALC-END", s, re.S).group(1)
calc = pick((ROOT / "scripts" / "teishi.template.html").read_text(encoding="utf-8"))
if pick(tool) != calc: ng.append("ツールの計算が止まるラインしらべと違う")
print("計算: 止まるラインしらべと同じ" if pick(tool) == calc else "計算: 違う")

# 4・5 モデル世帯と資料の金額
kijun = load("kijun_r8.json")
keika = load("keika.json")["data"]
jutaku = {k: v for k, v in load("jutaku_limit.json").items() if k in ("pref", "city", "later_core_cities")}
kyuchi = load("kyuchi_by_city.json")["data"]
K = {k: v for k, v in kijun.items() if k in ("dai1", "dai2", "teigen", "tokurei")}
models = [m for m in kijun["model_households"] if m["name"].startswith("高齢単身")]
EX = [[nm, p, c, dict(kyuchi[p])[c]] for nm, p, c in nen["examples"]]
js = calc + f"""
const KE={dump(keika)}, K={dump(K)}, J={dump(jutaku)}, M={dump(models)}, EX={dump(EX)};
const out = {{models: M.map(m => ({{name: m.name, got: Object.keys(m.expect).map(lv => calcKijun(m.ages, +lv, true, K, KE).total), want: Object.keys(m.expect).map(lv => m.expect[lv][1])}})),
  ex: EX.map(([nm,p,c,lv]) => {{ const life = calcKijun(["65～69"], lv, true, K, KE).total, lim = jutakuLimit(J,p,c,lv,1); return [nm, life, lim, life+lim, life+lim-50000]; }}),
  r65: [0,1,2,3,4,5].map(lv => calcKijun(["65～69"], lv, true, K, KE).total), r75: [0,1,2,3,4,5].map(lv => calcKijun(["75～"], lv, true, K, KE).total)}};
console.log(JSON.stringify(out));
"""
r = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)
for m in r["models"]:
    ok = m["got"] == m["want"]
    print("モデル世帯", m["name"], "一致" if ok else f"不一致 {m['got']} != {m['want']}")
    if not ok: ng.append("モデル世帯 " + m["name"])
yen = lambda n: f"{n:,}"
need = [yen(nen["mangaku"]), yen(min(r["r65"])), yen(max(r["r65"])), yen(min(r["r75"])), yen(max(r["r75"]))]
for nm, life, lim, M, g5 in r["ex"]:
    need += [yen(life), yen(lim), yen(M)]
    print("例", nm, "生活費", life, "家賃の上限", lim, "合計", M)
need.append(yen(r["ex"][1][4]))
for s in need:
    if s + "円" not in doc and s + "</b>" not in doc and s + "〜" not in doc:
        ng.append(f"資料に {s} が見つからない")
if "{{" in doc or "{{" in tool or "/*" + "KYUCHI*/" in tool: ng.append("差し込み忘れ")
if "data-goatcounter" not in doc or "data-goatcounter" not in tool: ng.append("計測が入っていない")
if "gcUse('年金と生活保護くらべ')" not in tool: ng.append("ツールの利用計測がない")

print("\n結果:", "すべて一致" if not ng else "NG " + str(len(ng)))
for x in ng: print(" -", x)
sys.exit(1 if ng else 0)
