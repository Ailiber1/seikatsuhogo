"""年金と生活保護のくらべの解説（nenkin-setsumei.html）とツール（nenkin.html）を、data/ から生成する。

使い方:
  python3 scripts/gen_nenkin.py
  python3 scripts/verify_nenkin.py   # 引用が原本の写しにあるか・金額が保護費しらべと同じ計算かを確かめる

生活扶助・家賃の上限の計算は、teishi.template.html（止まるラインしらべ）の CALC-START〜CALC-END と同じものを使う（正本は1か所）。
見た目の共通部分（最初の <style>）も teishi.template.html から取る。
"""
import json, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from count_snippet import add_snippet  # 利用回数の計測（GoatCounter）

ROOT = Path(__file__).resolve().parent.parent
load = lambda name: json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))
dump = lambda obj: json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
yen = lambda n: f"{n:,}"

nen = load("nenkin.json")
kyuchi = load("kyuchi_by_city.json")["data"]
keika = load("keika.json")["data"]
jutaku = {k: v for k, v in load("jutaku_limit.json").items() if k in ("pref", "city", "later_core_cities")}
kijun = {k: v for k, v in load("kijun_r8.json").items() if k in ("dai1", "dai2", "teigen", "tokurei")}

teishi = (ROOT / "scripts" / "teishi.template.html").read_text(encoding="utf-8")
calc = re.search(r"// CALC-START\n(.*?)// CALC-END", teishi, re.S).group(0)
basecss = teishi[teishi.index("<style>"):teishi.index("<style>\n/* このツール専用の追加 */")]
LV = ["1級地-1", "1級地-2", "2級地-1", "2級地-2", "3級地-1", "3級地-2"]

lv_of = lambda p, c: dict(kyuchi[p])[c]
EX = [[nm, p, c, lv_of(p, c)] for nm, p, c in nen["examples"]]
js = calc + f"""
const KE = {dump(keika)}, K = {dump(kijun)}, J = {dump(jutaku)};
const ex = {dump(EX)}, age = {dump(nen["example_age"])};
const rows = ex.map(([nm, p, c, lv]) => {{ const life = calcKijun([age], lv, true, K, KE).total, lim = jutakuLimit(J, p, c, lv, 1); return {{nm, lv, life, lim, M: life + lim}}; }});
const rng = a => {{ const v = [0,1,2,3,4,5].map(lv => calcKijun([a], lv, true, K, KE).total); return [Math.min(...v), Math.max(...v)]; }};
console.log(JSON.stringify({{rows, r65: rng("65～69"), r75: rng("75～")}}));
"""
res = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)
rows = res["rows"]
for r in rows:
    r["lvName"] = LV[r["lv"]]

Q = nen["quotes"]
rep = {
    "MANGAKU": yen(nen["mangaku"]), "MANGAKU_N": str(nen["mangaku"]), "CHECKED": "2026年11月29日",
    "L65_MIN": yen(res["r65"][0]), "L65_MAX": yen(res["r65"][1]), "L75_MIN": yen(res["r75"][0]), "L75_MAX": yen(res["r75"][1]),
    "Q_YONJU_AFTER": Q["yonju"]["after"],
}
for k, q in Q.items():
    K = k.upper()
    rep["Q_" + K], rep["U_" + K], rep["S_" + K] = q["text"], q["url"].replace("&", "&amp;"), q["src"]
for i, r in enumerate(rows):
    for f, v in (("NM", r["nm"]), ("LV", r["lvName"]),("LIFE", yen(r["life"])), ("LIM", yen(r["lim"])), ("M", yen(r["M"])), ("GAP5", yen(r["M"] - 50000))):
        rep[f"E{i}_{f}"] = v

def fill(t):
    for k, v in rep.items():
        t = t.replace("{{%s}}" % k, v)
    left = re.findall(r"\{\{[A-Z_0-9]+\}\}", t)
    if left:
        sys.exit("差し込み忘れ: " + ",".join(sorted(set(left))))
    return t

doc = (ROOT / "scripts" / "nenkin-setsumei.template.html").read_text(encoding="utf-8")
doc = fill(doc).replace("/*EXROWS*/", dump([{k: r[k] for k in ("nm", "lvName", "life", "lim", "M")} for r in rows])).replace("/*MANGAKU*/", str(nen["mangaku"]))
(ROOT / "nenkin-setsumei.html").write_text(add_snippet(doc), encoding="utf-8")

tool = (ROOT / "scripts" / "nenkin.template.html").read_text(encoding="utf-8").replace("<!--BASECSS-->", basecss.rstrip())
tool = fill(tool)
for k, v in (("KYUCHI", kyuchi), ("KEIKA", keika), ("KIJUN", kijun), ("JUTAKU", jutaku)):
    tool = tool.replace(f"/*{k}*/", dump(v))
tool = tool.replace("/*MANGAKU*/", str(nen["mangaku"])).replace("/*CALC*/", calc)
(ROOT / "nenkin.html").write_text(add_snippet(tool), encoding="utf-8")
print("nenkin-setsumei.html と nenkin.html を生成しました")
for r in rows: print(r)
print("65〜69歳", res["r65"], "75歳以上", res["r75"])
