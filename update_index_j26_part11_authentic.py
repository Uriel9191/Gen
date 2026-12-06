with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–10: skany 1–250 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–11: skany 1–275 z 835):</strong><br>",
    ),
    (
        "oraz reklamacjach „przeładowany” (#202–#250).",
        "reklamacjach „przeładowany” (#202–#250), pogłównych z 1728 i 1724 r. (#252–#273) "
        "oraz sprawach sądowych o napaść u Maryanki i rozbój w dzień Popielcowy 1724 r. (#274–#275).",
    ),
    (
        "<li><span>📄</span> <strong>250</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>275</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>1070</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>1136</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in html, f"Nie znaleziono kotwicy w index.html: {old}"
    html = html.replace(old, new, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Zaktualizowano index.html dla J26 (Partia 11: 275/835 skanów, 1136 profili).")
