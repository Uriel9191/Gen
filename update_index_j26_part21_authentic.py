from pathlib import Path

index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–20: skany 1–500 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–21: skany 1–525 z 835):</strong><br>",
    ),
    (
        "taksie śródpostnego targu zbóż (#494) oraz sprawie wójta Kaspra Frankiewicza i kursie do Kazimierza (#495–#500).",
        "taksie śródpostnego targu zbóż (#494) oraz sprawie wójta Kaspra Frankiewicza i kursie do Kazimierza (#495–#500).<br>• <strong>1727 r. (#501–#525, fol. 246r–257v):</strong> przyjęcia prawa miejskiego za prezydencji Szymona Stankiewicza (#504), dublet mikrofilmowy fol. 251r (#511–#512), spór o ćwierć Pilachowską (#511–#516), przekazanie rezydencji burmistrzowskiej Wawrzyńcowi Pilaszkowiczowi (#519), napaść wojskowych przy podwodzie do Stróży (#522–#524) i sprawa żyda winiarza Ozyjasza Moszkowicza (#525).",
    ),
    (
        "<li><span>📄</span> <strong>500</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>525</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>1714</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>1777</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy w index.html: {old}"
    text = text.replace(old, new, 1)

index_path.write_text(text, encoding="utf-8")
print("Zaktualizowano index.html dla J26 Partia 21 (525 skanów, 1777 profili).")
