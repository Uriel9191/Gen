from pathlib import Path

index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–29: skany 1–725 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–30: skany 1–750 z 835):</strong><br>",
    ),
    (
        "oraz wyrok kontumacyjny na młynarza Stanisława Wilka (#725).",
        "oraz wyrok kontumacyjny na młynarza Stanisława Wilka (#725).<br>• <strong>1734–1736 (#726–#750, fol. 355v–367v):</strong> uroczysty nagłówek roku 1735 i podwody z prowiantem do Opola (#727), trzy taksy cen zbóż w 1735 r. (#727, #729), proces o śmierć żony Andrzeja Boguty (#733–#736), spór o dożywocie Elżbiety Chmarowiczowej (#738–#739), bójka po ciemku w winiarni Lejbusia (#739–#743), spór kowali o kucie koni żołnierskich (#744), rozliczenie szelągowe z Manesem i przysięga na rodale (#745–#746), podpis hebrajski Abrozy Pinkwasowicza (#748) oraz powrót księgi do jesieni 1736 r. (#749–#750).",
    ),
    (
        "<li><span>📄</span> <strong>725</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>750</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>2234</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>2291</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy w index.html: {old}"
    text = text.replace(old, new, 1)

index_path.write_text(text, encoding="utf-8")
print("Zaktualizowano index.html dla J26 Partia 30 (750 skanów, 2291 profili).")
