import csv
import json
import re

with open("gen_data_j26_part10.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part11.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

by_key = {(p["imie"], p["nazwisko"]): p for p in gen_data}
by_name_loose = {}
for p in gen_data:
    by_name_loose.setdefault((p["imie"].lower(), p["nazwisko"].lower()), p)


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
    target = by_key.get(key) or by_name_loose.get((imie.lower(), nazwisko.lower()))
    if target is not None:
        p = target
        existing_vars = [v.strip() for v in p.get("wariant_nazwiska", "").split(",") if v.strip()]
        new_vars = [v.strip() for v in wariant.split(",") if v.strip()]
        p["wariant_nazwiska"] = ", ".join(list(dict.fromkeys(existing_vars + new_vars)))
        if funkcja and funkcja not in p["funkcja"]:
            p["funkcja"] = f"{p['funkcja']}; {funkcja}" if p["funkcja"] else funkcja

        existing_skans = set(p["skany_list"])
        for w_item in wystapienia_nowe:
            if not any(ew["skan"] == w_item["skan"] and ew["rola"] == w_item["rola"] for ew in p["wystapienia"]):
                p["wystapienia"].append(w_item)
            existing_skans.add(w_item["skan"])

        p["skany_list"] = sorted(existing_skans)
        p["skany_roboczo"] = ", ".join(f"#{s}" for s in p["skany_list"])
        years = sorted({int(w_item["rok"]) for w_item in p["wystapienia"] if str(w_item["rok"]).isdigit()})
        if years:
            p["min_rok"] = years[0]
            p["zakres_lat"] = str(years[0]) if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
        p["liczba_wystapien"] = len(p["wystapienia"])
        roles_str = ", ".join(dict.fromkeys(w_item["rola"] for w_item in p["wystapienia"]))
        p["notatka_biograficzna"] = (
            f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. "
            f"Występuje w księdze w latach {p['zakres_lat']} ({roles_str}) na skanach {p['skany_roboczo']}."
        )
    else:
        skany_list = sorted({w_item["skan"] for w_item in wystapienia_nowe})
        skany_roboczo = ", ".join(f"#{s}" for s in skany_list)
        years = sorted({int(w_item["rok"]) for w_item in wystapienia_nowe if str(w_item["rok"]).isdigit()})
        min_rok = years[0] if years else 1724
        zakres_lat = str(years[0]) if len(years) <= 1 else f"{years[0]}–{years[-1]}"
        roles_str = ", ".join(dict.fromkeys(w_item["rola"] for w_item in wystapienia_nowe))
        rec = {
            "lp": len(gen_data) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "wariant_nazwiska": wariant,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "skany_roboczo": skany_roboczo,
            "skany_list": skany_list,
            "zakres_lat": zakres_lat,
            "min_rok": min_rok,
            "liczba_wystapien": len(wystapienia_nowe),
            "notatka_biograficzna": (
                f"{imie} {nazwisko} ({miejsce}) — {funkcja}. "
                f"Występuje w księdze w latach {zakres_lat} ({roles_str}) na skanach {skany_roboczo}."
            ),
            "wystapienia": wystapienia_nowe,
        }
        gen_data.append(rec)
        by_key[key] = rec
        by_name_loose[(imie.lower(), nazwisko.lower())] = rec


def w(skan, rok, zapis, rola, kontekst):
    return {"skan": skan, "rok": rok, "zapis_zrodlowy": zapis, "rola": rola, "kontekst": kontekst}


place_by_skan = {
    251: "Góry i Podlesie (Kraśnik)",
    252: "Miasto / Podwale (Kraśnik)",
    253: "Podzamcze / Piasek / Zarzecze (Kraśnik)",
    254: "Zarzecze / Góry i Podlesie / Miasto (Kraśnik)",
    255: "Miasto / Podwale / Piasek (Kraśnik)",
    256: "Piasek / Zarzecze / Góry i Podlesie (Kraśnik)",
    257: "Góry i Podlesie (Kraśnik)",
    258: "Miasto / Podwale (Kraśnik)",
    259: "Podwale / Winiarze (Kraśnik)",
    260: "Piasek (Kraśnik)",
    261: "Zarzecze (Kraśnik)",
    262: "Góry i Podlesie (Kraśnik)",
    263: "Miasto / Podwale (Kraśnik)",
    264: "Podwale / Winiarze (Kraśnik)",
    265: "Piasek (Kraśnik)",
    266: "Zarzecze (Kraśnik)",
    267: "Góry i Podlesie (Kraśnik)",
    268: "Miasto / Podwale (Kraśnik)",
    269: "Podwale / Góry i Podlesie / Piasek (Kraśnik)",
    270: "Piasek / Zarzecze (Kraśnik)",
    271: "Miasto / Podwale (Kraśnik)",
    272: "Podzamcze / Piasek / Zarzecze (Kraśnik)",
    273: "Zarzecze / Góry i Podlesie (Kraśnik)",
    274: "Kraśnik",
    275: "Kraśnik",
}

for rec in main_data:
    skan = rec["nr_skanu"]
    if skan < 251:
        continue
    rok = int(rec["data_rok"])
    miejsce_domyslne = place_by_skan.get(skan, "Kraśnik")
    entries = [e.strip() for e in rec["osoby_i_podmioty"].split(";") if e.strip()]
    for entry in entries:
        m = re.match(r"^(.*?)\s*\[([^\]]+)\]$", entry)
        if not m:
            continue
        display_name = m.group(1).strip()
        bracket = m.group(2).strip()
        parts_var = [v.strip() for v in bracket.split("/") if v.strip()]
        primary_surname_token = parts_var[0]
        extra_vars = ", ".join(parts_var[1:])

        words = display_name.split()
        if len(words) >= 2:
            imie = " ".join(words[:-1])
            nazwisko = words[-1]
        else:
            imie = "(N)"
            nazwisko = words[0]

        if nazwisko == "Kępa" and imie in {"Marcin", "Jan", "Matyjasz"}:
            nazwisko = "Kempa"
            extra_vars = ", ".join(v for v in dict.fromkeys([*parts_var, "Kępa"]) if v != "Kempa")
        elif nazwisko == "Okoń":
            extra_vars = ", ".join(v for v in dict.fromkeys([*parts_var, "Okuń"]) if v != "Okoń")

        if " " in primary_surname_token and primary_surname_token not in extra_vars:
            extra_vars = f"{extra_vars}, {primary_surname_token}".strip(", ")

        rola = "Podatnik" if skan <= 273 else "Uczestnik sprawy sądowej"
        funkcja = f"Podatnik w rejestrach skarbowych miasta Kraśnika ({rok})" if skan <= 273 else f"Uczestnik sprawy sądowej ({rok})"
        kontekst = f"Rejestr podatkowy/pogłówne ({rec['pagina']})" if skan <= 273 else f"Protokół sądowy ({rec['pagina']})"

        merge_or_add(
            imie,
            nazwisko,
            extra_vars,
            miejsce_domyslne,
            funkcja,
            [w(skan, rok, display_name, rola, kontekst)],
        )

# Sortowanie wg min_rok, nazwisko, imie i aktualizacja lp
gen_data.sort(key=lambda x: (x["min_rok"], x["nazwisko"], x["imie"]))
for idx, item in enumerate(gen_data, start=1):
    item["lp"] = idx

# Walidacja 100% pokrycia tokenów nawiasowych dla skanów #251-#275
known_vocab = set()
for p in gen_data:
    if p.get("nazwisko"):
        known_vocab.add(p["nazwisko"].strip())
    if p.get("imie"):
        known_vocab.add(p["imie"].strip())
    for v in p.get("wariant_nazwiska", "").split(","):
        if v.strip():
            known_vocab.add(v.strip())

missing = set()
total_tokens = 0
for rec in main_data:
    if rec["nr_skanu"] < 251:
        continue
    for bracket in re.findall(r"\[([^\]]+)\]", rec.get("osoby_i_podmioty", "")):
        for part in [x.strip() for x in bracket.split("/") if x.strip()]:
            total_tokens += 1
            last_word = part.split()[-1] if part.split() else part
            if part not in known_vocab and last_word not in known_vocab:
                missing.add(part)

if missing:
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part11.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part11.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

fieldnames = [
    "Lp",
    "Nazwisko",
    "Imię",
    "Miejsce",
    "Funkcja społeczna / zawód",
    "Skany źródłowe",
    "Zakres lat",
    "Liczba wzmianek",
    "Warianty nazwiska",
]
with open("krasnik_j26_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";", quoting=csv.QUOTE_ALL)
    writer.writerow(fieldnames)
    for p in gen_data:
        writer.writerow([
            p.get("lp", ""),
            p.get("nazwisko", ""),
            p.get("imie", ""),
            p.get("miejsce", ""),
            p.get("funkcja", ""),
            p.get("skany_roboczo", ""),
            p.get("zakres_lat", ""),
            p.get("liczba_wystapien", ""),
            p.get("wariant_nazwiska", ""),
        ])

print(f"Wygenerowano gen_data_j26_part11.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów: {total_tokens}/{total_tokens} (100%).")
