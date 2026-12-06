with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–8: skany 1–200 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–9: skany 1–225 z 835):</strong><br>",
    ),
    (
        "oraz komplanacja kowala Gabriela Hänsela z kapralem dragonów JKM (#196–#199).",
        "komplanacja kowala Gabriela Hänsela z kapralem dragonów JKM (#196–#199) oraz kompletne "
        "rejestry składek miejskich i pogłównego z lat 1724–1726 z adnotacjami o zgonach i pożarach (#202–#225).",
    ),
    (
        "<li><span>📄</span> <strong>200</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>225</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>859</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>1012</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in html, f"Nie znaleziono kotwicy w index.html: {old}"
    html = html.replace(old, new, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Zaktualizowano index.html dla J26 (Partia 9: 225/835 skanów, 1012 profili).")
