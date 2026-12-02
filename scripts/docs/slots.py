"""마커(DUR0, DUR1 ...)가 찍힌 PDF에서 기간 자리 좌표를 읽어 JSON 으로 낸다.
실행: python3 scripts/docs/slots.py <marker_pdf> <out_json_key> [json_path]
좌표는 pt, 쪽 위쪽 기준, 쪽 번호는 0부터.
"""
import json, os, re, subprocess, sys

pdf, key = sys.argv[1], sys.argv[2]
meta = json.load(open(os.path.join(os.path.dirname(pdf), "meta_" + key + ".json")))
path = sys.argv[3] if len(sys.argv) > 3 else "src/lib/docSlots.json"
xml = subprocess.run(["pdftotext", "-bbox", pdf, "-"], capture_output=True, text=True, check=True).stdout
slots = []
for pi, page in enumerate(xml.split("<page ")[1:]):
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(DUR\d+)</word>', page):
        x0, y0, x1, y1, w = float(m[1]), float(m[2]), float(m[3]), float(m[4]), m[5]
        slots.append(dict(id=w, page=pi, **meta[w], x=round(x0, 2), base=round(y1 - 0.2 * (y1 - y0), 2)))
slots.sort(key=lambda s: s["id"])
try:
    data = json.load(open(path))
except Exception:
    data = {}
data[key] = slots
json.dump(data, open(path, "w"), indent=1, ensure_ascii=False)
print(key, slots)
