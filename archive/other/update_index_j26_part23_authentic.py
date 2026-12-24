from pathlib import Path

index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–22: skany 1–550 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–23: skany 1–575 z 835):</strong><br>",
    ),
    (
        "oraz sprawa o konia Mariana Rzeczyckiego (#549–#550).",
        "oraz sprawa o konia Mariana Rzeczyckiego (#549–#550).<br>• <strong>1728, 1731 (#551–#575, fol. 270v–282r):</strong> testament Stanisława Wiatrka (#554), wizja gruntowa na Błoniu (#557), skarga Faita Joskowicza i list libertacyjny z Lublina (#560), elekcja Adama Wilczyńskiego 23 VIII 1728 r. (#561), dublet mikrofilmowy fol. 279r (#568–#569) oraz przeskok chronologiczny księgi z 1728 r. do grudnia 1731 r. (#573–#575).",
    ),
    (
        "<li><span>📄</span> <strong>550</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>575</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>1852</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>1931</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy w index.html: {old}"
    text = text.replace(old, new, 1)

index_path.write_text(text, encoding="utf-8")
print("Zaktualizowano index.html dla J26 Partia 23 (575 skanów, 1931 profili).")
