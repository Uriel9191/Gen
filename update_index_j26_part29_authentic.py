from pathlib import Path

index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–28: skany 1–700 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–29: skany 1–725 z 835):</strong><br>",
    ),
    (
        "oraz sprawa modliborska z odwołaniem słów pod ławą (#698–#699).",
        "oraz sprawa modliborska z odwołaniem słów pod ławą (#698–#699).<br>• <strong>1733–1734 (#701–#725, fol. 343v–355r):</strong> letnie wizje i ugody z 1733 r. (#701–#706), uniwersał Ordynata Michała Zdzisława Zamoyskiego o monopolu hamerni w Sopocie (#707), testamenty spadkowe po Tomaszu Zdybie i Bartoszu Mendali (#708–#713), konsens ekonoma generalnego Samuela Wierzbowskiego (#714), konflikty w cechu tkackim i szewskim (#717–#720), zamiana ćwierci Tyrawskiej na chałupę Pankowską (#720–#721), dublet mikrofilmowy fol. 354v (#723/#724) oraz wyrok kontumacyjny na młynarza Stanisława Wilka (#725).",
    ),
    (
        "<li><span>📄</span> <strong>700</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>725</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>2196</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>2234</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy w index.html: {old}"
    text = text.replace(old, new, 1)

index_path.write_text(text, encoding="utf-8")
print("Zaktualizowano index.html dla J26 Partia 29 (725 skanów, 2234 profili).")
