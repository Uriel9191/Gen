with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–9: skany 1–225 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–10: skany 1–250 z 835):</strong><br>",
    ),
    (
        "rejestry składek miejskich i pogłównego z lat 1724–1726 z adnotacjami o zgonach i pożarach (#202–#225).",
        "rejestry składek miejskich i pogłównego z lat 1724–1728 z adnotacjami o zgonach, pożarach, migracjach "
        "oraz reklamacjach „przeładowany” (#202–#250).",
    ),
    (
        "<li><span>📄</span> <strong>225</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>250</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>1012</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>1070</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in html, f"Nie znaleziono kotwicy w index.html: {old}"
    html = html.replace(old, new, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Zaktualizowano index.html dla J26 (Partia 10: 250/835 skanów, 1070 profili).")
