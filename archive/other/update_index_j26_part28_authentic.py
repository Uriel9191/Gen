from pathlib import Path

index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–27: skany 1–675 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–28: skany 1–700 z 835):</strong><br>",
    ),
    (
        "oraz wyderkaf Bractwa Różańcowego i obrót posesjami żydowskimi (#671–#674).",
        "oraz wyderkaf Bractwa Różańcowego i obrót posesjami żydowskimi (#671–#674).<br>• <strong>1733 / 1736 (#676–#700, fol. 331r–343r):</strong> przemieszana składka 1733/1736, poręczenia przy Janie Borzęckim administratorze klucza kraśnickiego (#680), bójka młynarza podmiejskiego z winiarzem w Bramie Kraśnickiej (#682–#685), dekret dworski o zakazie połowu ryb w stawie (#690–#691), sprawa o 20 zł ukryte podczas przemarszu wojsk moskiewskich (#692), wyrok za życie «na wiarę» (#694–#695), pobicie Piotra Wolaka przez syna Majera Sendyka (#695–#697) oraz sprawa modliborska z odwołaniem słów pod ławą (#698–#699).",
    ),
    (
        "<li><span>📄</span> <strong>675</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>700</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>2147</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>2196</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy w index.html: {old}"
    text = text.replace(old, new, 1)

index_path.write_text(text, encoding="utf-8")
print("Zaktualizowano index.html dla J26 Partia 28 (700 skanów, 2196 profili).")
