with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–7: skany 1–175 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–8: skany 1–200 z 835):</strong><br>",
    ),
    (
        "oraz bezcenne Targi Śródopostne zbóż 1722–1723 (#174).",
        "bezcenne Targi Śródopostne zbóż 1722–1723 (#174), inwestycje w młyn i podmurowanie bram (#177), "
        "czynsz wieczysty konwentu kanoników (#195) oraz komplanacja kowala Gabriela Hänsela z kapralem dragonów JKM (#196–#199).",
    ),
    (
        "<li><span>📄</span> <strong>175</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>200</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>756</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>859</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in html, f"Nie znaleziono kotwicy w index.html: {old}"
    html = html.replace(old, new, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Zaktualizowano index.html dla J26 (Partia 8: 200/835 skanów, 859 profili).")
