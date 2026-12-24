#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aktualizuje statystyki i opis Jednostki 26 w index.html do Partii 19 (skany 1-475 z 835)."""

import json
import os

BASE_DIR = "/home/ubuntu/workspace/Gen"
INDEX_PATH = os.path.join(BASE_DIR, "index.html")
GEN_PATH = os.path.join(BASE_DIR, "gen_data_j26_part19.json")
MAIN_PATH = os.path.join(BASE_DIR, "main_data_j26_part19.json")


def main():
    with open(MAIN_PATH, "r", encoding="utf-8") as f:
        main_data = json.load(f)
    with open(GEN_PATH, "r", encoding="utf-8") as f:
        gen_data = json.load(f)

    scans_count = len(main_data)
    profiles_count = len(gen_data)

    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–18: skany 1–450 z 835):</strong><br>"
    new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–19: skany 1–475 z 835):</strong><br>"
    assert old_hdr in html, "Nie znaleziono nagłówka Partii 1-18 w index.html"
    html = html.replace(old_hdr, new_hdr, 1)

    old_end = "oraz inwentarzu rzeczy odebranych złodziejowi (294 zł, chorągwie kościelne) i skardze o czary (#445–#450)."
    new_end = (
        "inwentarzu rzeczy odebranych złodziejowi (294 zł, chorągwie kościelne) i skardze o czary (#445–#450), "
        "a także regestryku kosztów wyrobu piwa i gorzałki (#452), sprawie Pilaszkiewicza z Rudkowskim ze spisem dobytku (#455–#463), "
        "wyroku w sprawie rotmistrza (#465–#466) oraz karze kuny z workiem i taksacji majątku Stanisława Balasy (#469–#475)."
    )
    assert old_end in html, "Nie znaleziono końcówki opisu J26 w index.html"
    html = html.replace(old_end, new_end, 1)

    old_scans = "<li><span>📄</span> <strong>450</strong> / 835 skanów archiwalnych</li>"
    new_scans = f"<li><span>📄</span> <strong>{scans_count}</strong> / 835 skanów archiwalnych</li>"
    assert old_scans in html, "Nie znaleziono licznika skanów J26 w index.html"
    html = html.replace(old_scans, new_scans, 1)

    old_profiles = "<li><span>👥</span> <strong>1604</strong> unikalnych profili</li>"
    new_profiles = f"<li><span>👥</span> <strong>{profiles_count}</strong> unikalnych profili</li>"
    assert old_profiles in html, "Nie znaleziono licznika profili J26 w index.html"
    html = html.replace(old_profiles, new_profiles, 1)

    with open(INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Zaktualizowano index.html dla J26: {scans_count} skanów, {profiles_count} profili.")


if __name__ == "__main__":
    main()
