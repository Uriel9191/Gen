from pathlib import Path

index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–21: skany 1–525 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–22: skany 1–550 z 835):</strong><br>",
    ),
    (
        "i sprawa żyda winiarza Ozyjasza Moszkowicza (#525).",
        "i sprawa żyda winiarza Ozyjasza Moszkowicza (#525).<br>• <strong>1727–1728 (#526–#550, fol. 258r–270r):</strong> waga naczyń browarnych na Ratuszu (#526), konflikty w cechu szewskim (#528–#530, #541–#544), przekazanie prezydencji Adamowi Wilczyńskiemu 24 I 1728 r. (#536), śródpostna taksa zbóż 1728 r. (#546) oraz sprawa o konia Mariana Rzeczyckiego (#549–#550).",
    ),
    (
        "<li><span>📄</span> <strong>525</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>550</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>1777</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>1852</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy w index.html: {old}"
    text = text.replace(old, new, 1)

index_path.write_text(text, encoding="utf-8")
print("Zaktualizowano index.html dla J26 Partia 22 (550 skanów, 1852 profili).")
