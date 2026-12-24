import json
from pathlib import Path

gen_data = json.loads(Path("/home/ubuntu/workspace/Gen/gen_data_j26_part31.json").read_text(encoding="utf-8"))
index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–30: skany 1–750 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–31: skany 1–775 z 835):</strong><br>",
    ),
    (
        "oraz powrót księgi do jesieni 1736 r. (#749–#750).",
        "oraz powrót księgi do jesieni 1736 r. (#749–#750).<br>• <strong>1732; X 1736 – II 1737 (#751–#775, fol. 368r–380r):</strong> wklejka z 1732 r. (#751–#752), śledztwo po śladach w domu P. Kudrela (#754–#755), sprzedaż domu przy ul. Lubelskiej Majerowi Eliaszowiczowi za 881 zł 15 gr (#757), sprawa o stolik zabrany podczas pożaru miasta (#758, #760–#761), wyrok o kradzioną krowę (#758–#760), obdukcja zamarzniętego parobka Michała na saniach (#765–#766), nagłówek <em>NOVUS ANNUS 1737mus</em> (#767), wzmianka o śmierci wójta (#768), szajka kradzieży świń i intromisja niwki Cwiklińskiej (#770–#773), wyderkaf z niwy Ptasińskiej (#773–#774) oraz proces o zadanie czarostwa przeciw kotlarzowi Janowi Fissierowi (#775).",
    ),
    (
        "<li><span>📄</span> <strong>750</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>775</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>2291</strong> unikalnych profili</li>",
        f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy w index.html: {old}"
    text = text.replace(old, new, 1)

index_path.write_text(text, encoding="utf-8")
print(f"Zaktualizowano index.html dla J26 Partia 31 (775 skanów, {len(gen_data)} profili).")
