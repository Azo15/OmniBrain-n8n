"""Export a read-only guide from the original n8n workflow topology."""
import html
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
ROUTES = [
    ("Ses", {"Switch Type": 0, "Switch File Type": 0}),
    ("Fotoğraf", {"Switch Type": 1, "Switch File Type": 1}),
    ("Belge", {"Switch Type": 2, "Switch File Type": 2}),
    ("Metin", {"Switch Type": 3}),
    ("Desteklenmeyen girdi", {"Switch Type": 4}),
]


def trace(edges, choices):
    order = ["Telegram Trigger"]
    while ports := edges.get(order[-1], {}).get("main", []):
        selected = ports[choices.get(order[-1], 0)]
        if len(selected) != 1 or selected[0]["node"] in order:
            raise ValueError(f"Unexpected connection at {order[-1]}")
        order.append(selected[0]["node"])
    return order


def export(destination):
    workflow = json.loads((ROOT / "omnibrain_workflow.json").read_text(encoding="utf-8-sig"))
    edges = workflow["connections"]
    sections = []
    for name, choices in ROUTES:
        steps = trace(edges, choices)
        items = "".join(f"<li>{html.escape(step)}</li>" for step in steps)
        alternative = ""
        if "Should Save to DB?" in steps:
            alternative_steps = trace(edges, {**choices, "Should Save to DB?": 1})
            start = alternative_steps.index("Should Save to DB?")
            alternative = "<p>Kayıt kararı olumsuzsa: " + html.escape(" → ".join(alternative_steps[start:])) + "</p>"
        sections.append(f"<details{' open' if not sections else ''}><summary>{html.escape(name)} · {len(steps)} düğüm</summary><ol>{items}</ol>{alternative}</details>")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "index.html").write_text(f'''<!doctype html>
<html lang="tr">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>OmniBrain · n8n Akış İncelemesi</title>
<style>
body{{max-width:920px;margin:auto;padding:clamp(16px,5vw,48px);background:#0b1522;color:#edf5ff;font:16px/1.6 system-ui}}
a{{color:#77efdc}}details{{background:#14243a;border:1px solid #36516c;border-radius:12px;margin:10px 0;padding:12px 16px}}
summary{{cursor:pointer;font-weight:700;color:#77efdc}}ol{{padding-inline-start:2rem}}li{{padding:.25rem;overflow-wrap:anywhere}}
</style>
<main><h1>OmniBrain · n8n akışı</h1>
<p>Salt okunur inceleme. Adımlar özgün n8n dosyasının bağlantılarından çıkarıldı. Bir girdi türü seçip akışın izlediği yolu ve Notion kayıt ayrımını inceleyebilirsin. Bu sayfa botu, modeli veya kayıt işlemlerini çalıştırmaz.</p>
{''.join(sections)}
<p><a href="https://github.com/Azo15/OmniBrain-n8n#readme">Kaynak kodu ve kendi n8n ortamında kurulum ↗</a></p></main></html>
''', encoding="utf-8")


if __name__ == "__main__":
    export(Path(sys.argv[1]))
