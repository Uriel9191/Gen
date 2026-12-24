from pathlib import Path

index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–24: skany 1–600 z 835):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–25: skany 1–625 z 835):</strong><br>",
    ),
    (
        "i proces pisarza Andrzeja Sadowskiego z Gołantem (#598–#599).",
        "i proces pisarza Andrzeja Sadowskiego z Gołantem (#598–#599).<br>• <strong>1732 r. (#601–#625, fol. 294v–305v):</strong> dublety mikrofilmowe fol. 294v (#601–#602) i fol. 297v (#608–#609), podpis hebrajski Mendla Abramowicza (#603), taksa śródpostna zbóż miarą lubelską (#606), intromisja cechu kuśnierskiego na niwkę Pajczowską (#614–#615), sprawa jarmarczna rzemieślników z Radomyśla i Urzędowa (#618) oraz kradzież wołu Wojewody Kijowskiego (#623).",
    ),
    (
        "<li><span>📄</span> <strong>600</strong> / 835 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>625</strong> / 835 skanów archiwalnych</li>",
    ),
    (
        "<li><span>👥</span> <strong>1975</strong> unikalnych profili</li>",
        "<li><span>👥</span> <strong>2027</strong> unikalnych profili</li>",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy w index.html: {old}"
    text = text.replace(old, new, 1)

index_path.write_text(text, encoding="utf-8")
print("Zaktualizowano index.html dla J26 Partia 25 (625 skanów, 2027 profili).")
