from pathlib import Path

index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–26: skany 1–650 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–27: skany 1–675 z 835):</strong><br>",
    ),
    (
        "oraz 10-letni audyt rachunków cechu szewskiego w 1734 r. (#649–#650).",
        "oraz 10-letni audyt rachunków cechu szewskiego w 1734 r. (#649–#650).<br>• <strong>1734–1736 (#651–#675, fol. 318v–330v):</strong> bójki i elekcja w cechu szewskim z apelacją do Trybunału Zamojskiego (#655–#657, #669–#670), proces o obrazę burmistrza Andrzeja Zdybiowicza (#652–#654), przeskok 1734 → 1736 (#657), inwentarz chałupy Chrzanowskich (#660), taksy cen zboża na targach 1736 r. (#661, #665, #667), sygnatura hebrajska syndyka Majera Sendyka (#664), wzmianka o wojskach moskiewskich (#666–#667) oraz wyderkaf Bractwa Różańcowego i obrót posesjami żydowskimi (#671–#674).",
    ),
    (
        "<li><span>📄</span> <strong>650</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>675</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>2063</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>2147</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy w index.html: {old}"
    text = text.replace(old, new, 1)

index_path.write_text(text, encoding="utf-8")
print("Zaktualizowano index.html dla J26 Partia 27 (675 skanów, 2147 profili).")
