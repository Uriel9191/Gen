from pathlib import Path

index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–23: skany 1–575 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–24: skany 1–600 z 835):</strong><br>",
    ),
    (
        "oraz przeskok chronologiczny księgi z 1728 r. do grudnia 1731 r. (#573–#575).",
        "oraz przeskok chronologiczny księgi z 1728 r. do grudnia 1731 r. (#573–#575).<br>• <strong>1731–1732 (#576–#600, fol. 282v–294r):</strong> spory o ławki synagogalne (#576, #599), pokuta kościelna Tomasza Tyrawskiego (#578), zatarg rabina Wigdora z syndykiem Majerem (#585), ugoda zaręczynowa Słomkowskiego (#586), dublet mikrofilmowy fol. 289r (#589–#590), 100 plag dla Janowej Chudzikowej za konfuzję sądu (#591) i proces pisarza Andrzeja Sadowskiego z Gołantem (#598–#599).",
    ),
    (
        "<li><span>📄</span> <strong>575</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>600</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>1931</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>1975</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy w index.html: {old}"
    text = text.replace(old, new, 1)

index_path.write_text(text, encoding="utf-8")
print("Zaktualizowano index.html dla J26 Partia 24 (600 skanów, 1975 profili).")
