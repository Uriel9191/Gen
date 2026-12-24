import json
from pathlib import Path

gen_data = json.loads(Path("/home/ubuntu/workspace/Gen/gen_data_j27_part2.json").read_text(encoding="utf-8"))
index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partia 1: skany 1–25 z 157):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–2: skany 1–50 z 157):</strong><br>",
    ),
    (
        "oraz egzekucja dekretu Trybunału Zamojskiego (#25).",
        "oraz egzekucja dekretu Trybunału Zamojskiego (#25).<br>• <strong>II–III 1701 (#26–#50, fol. 12r–24r):</strong> kredyty Żydów lubelskich Icka i Szmula (#26, #30), protestacja z 28 II 1701 r. o najście w domu krawca Szmula (#28), wykup gruntów pod <strong>nową fundację Konwentu Obserwantek św. Klary</strong> przez podskarbinę Annę Zamoyską dla ksieni Ludwiki Salomei Zamoyskiej za <code>240 zł</code>, <code>220 zł</code> i <code>160 zł</code> (#35–#37, #48–#50), sprzedaż chałup na Podlesiu za <code>110 zł</code> (#42) i w mieście Luterkom za <code>130 zł</code> (#47), rota przysięgi Agnieszki Barankowiczówny (#46) oraz komplanacja o grunta Widorowska na Górach (#50).",
    ),
    (
        "<li><span>📄</span> <strong>25</strong> / 157 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>50</strong> / 157 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>90</strong> unikalnych profili</li>",
        f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy w index.html: {old}"
    text = text.replace(old, new, 1)

index_path.write_text(text, encoding="utf-8")
print(f"Zaktualizowano index.html dla J27 Partia 2 (50/157 skanów, {len(gen_data)} profili).")
