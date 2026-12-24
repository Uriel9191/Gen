#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aktualizuje statystyki i opis Jednostki 26 w index.html do Partii 13 (skany 1-325 z 835)."""

import json
import os

BASE_DIR = "/home/ubuntu/workspace/Gen"
INDEX_PATH = os.path.join(BASE_DIR, "index.html")
GEN_PATH = os.path.join(BASE_DIR, "gen_data_j26_part13.json")
MAIN_PATH = os.path.join(BASE_DIR, "main_data_j26_part13.json")


def main():
    with open(MAIN_PATH, "r", encoding="utf-8") as f:
        main_data = json.load(f)
    with open(GEN_PATH, "r", encoding="utf-8") as f:
        gen_data = json.load(f)

    scans_count = len(main_data)
    profiles_count = len(gen_data)

    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–12: skany 1–300 z 835):</strong><br>"
    new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–13: skany 1–325 z 835):</strong><br>"
    assert old_hdr in html, "Nie znaleziono nagłówka Partii 1-12 w index.html"
    html = html.replace(old_hdr, new_hdr, 1)

    old_end = "legacie mszalnym Marcina Sępy i sprzedaży roli Młynarczykowskiej (#292–#294) oraz skazaniu Pawła Jedencarza i bójce Decykowej z Pyzikową (#296–#300)."
    new_end = (
        "legacie mszalnym Marcina Sępy i sprzedaży roli Młynarczykowskiej (#292–#294), "
        "skazaniu Pawła Jedencarza i bójce Decykowej z Pyzikową (#296–#300), "
        "a także sporze wójta Kaspra Frankiewicza o klacz i sprzedaży domu w rynku za 700 zł (#301–#304), "
        "akcie pojednania Jadwigi Śmigurowej z czterema autografami burmistrzów i księdza (#318), "
        "taksacji chałupy Nowaczyków i nadaniu placu przy baszcie „Baba” (#315–#317) oraz bójce u Pinkwasa i wyroku na Maryannę Bednarkę (#321–#325)."
    )
    assert old_end in html, "Nie znaleziono końcówki opisu J26 w index.html"
    html = html.replace(old_end, new_end, 1)

    old_scans = "<li><span>📄</span> <strong>300</strong> / 835 skanów archiwalnych</li>"
    new_scans = f"<li><span>📄</span> <strong>{scans_count}</strong> / 835 skanów archiwalnych</li>"
    assert old_scans in html, "Nie znaleziono licznika skanów J26 w index.html"
    html = html.replace(old_scans, new_scans, 1)

    old_profiles = "<li><span>👥</span> <strong>1236</strong> unikalnych profili</li>"
    new_profiles = f"<li><span>👥</span> <strong>{profiles_count}</strong> unikalnych profili</li>"
    assert old_profiles in html, "Nie znaleziono licznika profili J26 w index.html"
    html = html.replace(old_profiles, new_profiles, 1)

    with open(INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Zaktualizowano {INDEX_PATH}: {scans_count} skanów, {profiles_count} profili.")


if __name__ == "__main__":
    main()
