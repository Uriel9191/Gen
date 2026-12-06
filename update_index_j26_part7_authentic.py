with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–6: skany 1–150 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–7: skany 1–175 z 835):</strong><br>",
    ),
    (
        "oraz intromisje ogródków na Podwalu przy Baszcie i winiarni Ickowej (#145, #150).",
        "intromisje ogródków na Podwalu przy Baszcie i winiarni Ickowej (#145, #150), "
        "sprawy winiarni Marianki Szymonowiczowej i podział ogrodu Bogutów (#152–#154), "
        "budowa parkanu do Baszty Bażynowej i renowacja bębna miejskiego (#163), "
        "napaści ks. Piotra Chrapowskiego i szlachcica Wesołowskiego (#166, #170–#172) "
        "oraz bezcenne Targi Śródopostne zbóż 1722–1723 (#174).",
    ),
    (
        "<li><span>📄</span> <strong>150</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>175</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>647</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>756</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in html, f"Nie znaleziono kotwicy w index.html: {old}"
    html = html.replace(old, new, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Zaktualizowano index.html dla J26 (Partia 7: 175/835 skanów, 756 profili).")
