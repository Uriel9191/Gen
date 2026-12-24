import json
from pathlib import Path

gen_data = json.loads(Path("/home/ubuntu/workspace/Gen/gen_data_j26_part33.json").read_text(encoding="utf-8"))
index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–32: skany 1–800 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Pełna jednostka: skany 1–835 z 835 — 100%):</strong><br>",
    ),
    (
        "oraz sprawa o złoty sznurek gdański (#800).",
        "oraz sprawa o złoty sznurek gdański (#800).<br>• <strong>1730; 1791; 1959 (#801–#835, fol. 393v–411v, metryka końcowa):</strong> testimonium wójta i burmistrzów dla porucznika Dawida Herwinga i wyjazd złotnika Abusia Abramowicza do Szczecina (#801–#804), sesja gubernatora Jana Sadowskiego (#805–#806), testament wójta Wawrzyńca Pilaszkiewicza (#809), łacińska protestacja ks. Lednickiego o kaplicę w Rzeczycy Księżej (#820–#821), napad na prezydenta Adama Wilczyńskiego (#822), wszyty ekstrakt metryki chrztu Ewy Chobrzyńskiej z kościoła Mariackiego w Krakowie z 1791 r. (#831, #834), list do Wojciecha Wolfa (#832–#833) oraz metryka końcowa mikrofilmu z 1959 r. (#835).",
    ),
    (
        "<li><span>📄</span> <strong>800</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>835</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>2408</strong> unikalnych profili</li>",
        f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy w index.html: {old}"
    text = text.replace(old, new, 1)

index_path.write_text(text, encoding="utf-8")
print(f"Zaktualizowano index.html dla J26 Partia 33 / 100% (835 skanów, {len(gen_data)} profili).")
