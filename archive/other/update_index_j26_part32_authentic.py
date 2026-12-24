import json
from pathlib import Path

gen_data = json.loads(Path("/home/ubuntu/workspace/Gen/gen_data_j26_part32.json").read_text(encoding="utf-8"))
index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–31: skany 1–775 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–32: skany 1–800 z 835):</strong><br>",
    ),
    (
        "oraz proces o zadanie czarostwa przeciw kotlarzowi Janowi Fissierowi (#775).",
        "oraz proces o zadanie czarostwa przeciw kotlarzowi Janowi Fissierowi (#775).<br>• <strong>1728–1730; II–III 1737 (#776–#800, fol. 380v–393r):</strong> zakończenie procesu o czary przeciw J. Fissierowi i J. Skrzypkowi (#776), rozliczenie spółki opolskiej B. Strzałkowskiego i S. Myśliwca na 857 zł 3 gr (#782–#783), wszyta składka z lat 1728–1730 (#785–#800): nadanie ogródka Osietkowski (#785), sukcesja po S. Kwiatku i Z. Jardzikównie (#786–#787, #794), nagłówek <em>Novus Annus 1730</em> (#795), pożar u Herszka Lejbusiowicza i spalenie zwojów Tory (#796–#798) oraz sprawa o złoty sznurek gdański (#800).",
    ),
    (
        "<li><span>📄</span> <strong>775</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>800</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>2345</strong> unikalnych profili</li>",
        f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy w index.html: {old}"
    text = text.replace(old, new, 1)

index_path.write_text(text, encoding="utf-8")
print(f"Zaktualizowano index.html dla J26 Partia 32 (800 skanów, {len(gen_data)} profili).")
