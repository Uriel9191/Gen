from pathlib import Path

index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–25: skany 1–625 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–26: skany 1–650 z 835):</strong><br>",
    ),
    (
        "oraz kradzież wołu Wojewody Kijowskiego (#623).",
        "oraz kradzież wołu Wojewody Kijowskiego (#623).<br>• <strong>1732–1734 (#626–#650, fol. 306r–318r):</strong> wzmianka o pożarze miasta (#627), proces kryminalno-obyczajowy z Suchyni (#629), przeskok chronologiczny 1732 → 1733 (#634), procesy o świnię i bójki sąsiedzkie (#634–#643), echo wojny o sukcesję polską 1733 r. i elekcji Fryderyka Augusta / Leszczyńskiego u Rochli (#646) oraz 10-letni audyt rachunków cechu szewskiego w 1734 r. (#649–#650).",
    ),
    (
        "<li><span>📄</span> <strong>625</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>650</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>2027</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>2063</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy w index.html: {old}"
    text = text.replace(old, new, 1)

index_path.write_text(text, encoding="utf-8")
print("Zaktualizowano index.html dla J26 Partia 26 (650 skanów, 2063 profili).")
