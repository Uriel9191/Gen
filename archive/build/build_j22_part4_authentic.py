import json

with open('main_data_j22_part3.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989946"

part4_records = [
    {
        "nr_skanu": 76,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 53r (k. 101)",
        "data_rok": "1807",
        "data_szczegolowa": "1807-11-16",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Błażej Chruścielewski",
            "Sebastian Szubartowski",
            "Jan Frankiewicz",
            "Franciszek Szwedzki",
            "Jakób Gąska",
            "Herszko Płemideł [Płomideł?]",
            "Wojciech Kępa",
            "Pilaszkiewicz [Pielaszkiewicz?]",
            "Wojciech Nowak"
        ],
        "kwoty_podatki": "Domostwo 4050 złp (odebrane 2443 złp 13 gr, reszta 1607 złp); Winiarnia 405 złp; Niwka Wolakowska 540 złp; Niwka Madejska 370 złp; Niwka Słomkowska 500 złp; Niwka Pankowska 243 złp; Niwka Marszałkowska 733 złp; Stodoła 150 złp; Kocioł gorzałczany 152 złp 25,5 gr; Ogród Suliczyński 265 złp",
        "opis_pozycji": "Obrachunek z Błażeia Chruścielewskiego z pobieranych pieniędzy za grunta i rzeczy po zmarłych Sebestianie Szubartowskim i Janie Frankiewiczu, sporządzony 16 listopada 1807 r. w przytomności W. Pana Franciszka Szwedzkiego opiekuna małoletnich sukcesorów (część I: Pobór nieruchomości).",
        "transkrypcja": (
            "101. fol. 53r.\n"
            "Obrachunek z Błażeia Chruścielewskiego z pobieranych pieniędzy za Grunta y rzeczy po zmarłych Sebestianie Szubartowskim y Janie Frankiewiczu pozostałych Sukcessorom tychże należących w Juryzdykcyi Dworsko Sądowey Kraśnickiey przez Urząd Mieyski po części w roku 1793cim a ostatecznie dnia 16go 9bra 1807go roku w przytomności W. Pana Franciszka Szwedzkiego Opiekuna Małoletnich Sukcessorów sporządzony.\n\n"
            "Pobór.\n"
            "1. Za Domostwo przedane od Jakóba Gąski — 4050 złp.\n"
            "Z tych odebrał Błażej Chruścielewski — 2443 złp 13 gr (przy Jakóbie Gąsce zostało — 1607 złp).\n"
            "2. Za Winiarnią — kupił Herszko Płemideł [Płomideł?] — 405 złp.\n"
            "3. Za Niwkę Wolakowską — Błażej Chruścielewski — 540 złp.\n"
            "4. Za Niwkę Madejską — Wojciech Kępa — 370 złp.\n"
            "5. Za Niwkę Słomkowską — Pilaszkiewicz [Pielaszkiewicz?] — 500 złp.\n"
            "6. Za Niwkę Pankowską — Pilaszkiewicz [Pielaszkiewicz?] — 243 złp.\n"
            "7. Za Niwkę Marszałkowską — Wojciech Nowak — 733 złp.\n"
            "8. Za Stodołę — Jakób Gąska — 150 złp.\n"
            "9. Za Kocioł gorzałczany — Herszko Płemideł [Płomideł?] — 152 złp 25,5 gr.\n"
            "10. Za Ogród Suliczyński — Jakób Gąska — 265 złp."
        ),
        "uwagi": "W lewym górnym rogu współczesna numeracja '101', pośrodku '53'.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 77,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 53v (k. 102)",
        "data_rok": "1807",
        "data_szczegolowa": "1807-11-16",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Błażej Chruścielewski",
            "Sebastian Szubartowski",
            "Jan Frankiewicz",
            "Janowa Szubartowska",
            "Tomasz Bańka",
            "Wojciech Kępa",
            "Wojciech Nowak",
            "Wojciech Latosiewicz",
            "Symchowa Żydówka",
            "Józef Paszkiewicz",
            "Herszko Pawłowicz",
            "Rywka Szmuklerka",
            "Berko Judkowicz",
            "Abram Herszkowicz",
            "Czapnik [Mendel Abramowicz Czapnik?]",
            "Berko Krawiec",
            "Dawid Beniusiewicz",
            "Herszko Krawiec",
            "Abram Kosymowicz",
            "Moszek Naftulewicz"
        ],
        "kwoty_podatki": "Rzeczy Szubartowskie 336 złp 25 gr; Rzeczy Frankiewiczowskie 341 złp 9 gr; Cały Pobór 8087 złp; Czysta Percepta 6480 złp 13 gr; Latus I wydatków 2043 złp 22,5 gr",
        "opis_pozycji": "Ciąg dalszy obrachunku Błażeja Chruścielewskiego z 16 XI 1807 r.: zamknięcie poboru za rzeczy ruchome Szubartowskie i Frankiewiczowskie oraz początek ekspensy (poz. 1–21).",
        "transkrypcja": (
            "102. fol. 53v.\n"
            "Za Rzeczy po Sebestianie Szubartowskim: z pierwszego rejestru — 170 złp 5 gr; z drugiego — 166 złp 20 gr; razem — 336 złp 25 gr.\n"
            "Za Rzeczy po Janie Frankiewiczu: z pierwszego rejestru — 225 złp 1 gr; z drugiego — 116 złp 8 gr; razem — 341 złp 9 gr.\n"
            "Summa całego Poboru — 8087 złp. Po odtrąceniu 1607 złp przy Gąsce pozostałych czysta Percepta — 6480 złp 13 gr.\n\n"
            "Expens.\n"
            "1–2. Janowey Szubartowskiey — 185 złp.\n"
            "3. Tomaszowi Bańce — 171 złp.\n"
            "4. Wojciechowi Kępie — 205 złp 22,5 gr.\n"
            "5. Wojciechowi Nowakowi — 769 złp.\n"
            "6. Błażejowi Chruścielewskiemu — 664 złp.\n"
            "7. Parobkowi za służbę — 25 złp.\n"
            "8. Podparobkowi — 24 złp.\n"
            "Latus: 2043 złp 22,5 gr.\n"
            "9. Wojciechowi Latosiewiczowi — 20 złp.\n"
            "10. Symchowej Żydówce za zastawę koralików y ksiąg — 8 złp.\n"
            "11. Józefowi Paszkiewiczowi — 12 złp.\n"
            "12. Herszkowi Pawłowiczowi — 48 złp.\n"
            "13. Rywce Szmuklerce — 12 złp.\n"
            "14. Berkowi Judkowiczowi — 10 złp.\n"
            "15. Abramowi Herszkowiczowi — 263 złp 15 gr.\n"
            "16. Czapnikowi [Mendel Abramowicz Czapnik?] — adnotacja: odrzucona / z sądzyny.\n"
            "17. Berkowi Krawcowi za gorset y czapkę w zastawie — 3 złp 16 gr.\n"
            "18. Dawidowi Beniusiewiczowi — 50 złp.\n"
            "19. Herszkowi Krawcowi — 50 złp.\n"
            "20. Abramowi Kosymowiczowi — 40 złp.\n"
            "21. Moszkowi Naftulewiczowi — 6 złp."
        ),
        "uwagi": "Kontynuacja z fol. 53r; liczne pozycje wierzycieli żydowskich i chrześcijańskich.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 78,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 54r (k. 103)",
        "data_rok": "1807",
        "data_szczegolowa": "1807-11-16",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Rywka Dziewka",
            "Konwent Kraśnicki",
            "Piotr Szydłowski",
            "Leśniowski",
            "Berek Leyzerowicz [Leyzorowicz]",
            "Jakób Gąska",
            "Szmul Żydowicz [Łyskowicz?]",
            "Leybusiowa Wdowa",
            "Icek Lewkowicz",
            "Leyba Arendarz Gorzeladowski",
            "Henryk Leyzorowicz",
            "Ela Rzeźnik",
            "Icek Rabinowicz",
            "Zaręba z Potoka",
            "Henryk Ziemski",
            "Tomasz Grądka z Suchyni",
            "Józef Ryzikowski",
            "W. Słupski",
            "Maryanna [za żniwo]",
            "Izrael Łyskowicz",
            "Berko Judkowicz",
            "Tomasz Kędziora"
        ],
        "kwoty_podatki": "Latus wydatków 3210 złp 9 gr (poz. 22–46)",
        "opis_pozycji": "Dalszy ciąg ekspensy w obrachunku Błażeja Chruścielewskiego z 16 XI 1807 r. (poz. 22–46).",
        "transkrypcja": (
            "103. fol. 54r.\n"
            "22. Rywce Dziewce — 34 złp.\n"
            "23. Konwentowi Kraśnickiemu — 210 złp.\n"
            "24. Legat do Kościoła u Leśniowskiego y u Piotra Szydłowskiego.\n"
            "25. Berkowi Leyzorowiczowi — 5 złp.\n"
            "26. Jakóbowi Gąsce — 25 złp 22,5 gr.\n"
            "27. Szmulowi Żydowiczowi [Łyskowiczowi?] — 45 złp.\n"
            "28. Leybusiowej Wdowie — 4 złp 8 gr.\n"
            "29. Pretensya Icka, Herszka y Judki — odrzucona.\n"
            "30–31. Ickowi Lewkowiczowi — 20 złp y 8 złp.\n"
            "32. Leybie Arendarzowi Gorzeladowskiemu oddał kapotę — 15 złp.\n"
            "33. Henrykowi Leyzorowiczowi — 4 złp.\n"
            "34. Eli Rzeźnikowi — 2 złp 15 gr.\n"
            "35. Ickowi Rabinowiczowi — 9 złp.\n"
            "36. Zarębie z Potoka — 90 złp.\n"
            "37. Henrykowi Ziemskiemu — 1 złp 15 gr.\n"
            "38. Tomaszowi Grądce z Suchyni — 72 złp.\n"
            "39. Cała pretensya odrzucona.\n"
            "40. Józefowi Ryzikowskiemu — 10 złp.\n"
            "41. W. Słupskiemu — 32 złp.\n"
            "42. Maryannie za żniwo — 5 złp.\n"
            "43. Izraelowi Łyskowiczowi — 2 złp.\n"
            "44. Berkowi Judkowiczowi — 15 złp.\n"
            "45. Piotrowi Szydłowskiemu — 25 złp.\n"
            "46. Tomaszowi Kędziorze — 8 złp 15 gr.\n"
            "Latus: 3210 złp 9 gr."
        ),
        "uwagi": "Kontynuacja z fol. 53v.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 79,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 54v (k. 104)",
        "data_rok": "1807",
        "data_szczegolowa": "1807-11-16",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Mikołaj Ziemba [Zięba]",
            "Janowa Szubartowska",
            "Michał Bańka",
            "Józef Bańka",
            "Antoni Koza",
            "Łukasz Koza",
            "Jakób Biegaj",
            "Jakób Ćwika",
            "Jan Frankiewicz",
            "Barbara Frankiewiczowa",
            "Wojciech Nowak",
            "Wojciechowa Nowakowa",
            "Maryanna Szubartowska",
            "Wojciech Kępa",
            "Błażej Chruścielewski",
            "Franciszek Szwedzki"
        ],
        "kwoty_podatki": "Summa Expensy 6086 złp 3,5 gr; Saldo przy Błażeju Chruścielewskim 394 złp 9,5 gr",
        "opis_pozycji": "Zakończenie ekspensy i bilans końcowy obrachunku Błażeja Chruścielewskiego z 16 XI 1807 r. (poz. 47–50 i dopiski sukcesorów).",
        "transkrypcja": (
            "104. fol. 54v.\n"
            "47. U Mikołaja Ziemby [Zięby] obrazy do licytowania.\n"
            "48. Oszyja do sukcessorów odłożony.\n"
            "49–50. Janowey Szubartowskiey 120 złp, a Michałowi y Józefowi Bańkom 180 złp (razem 300 złp).\n"
            "Antoniemu Kozie — 90 złp.\n"
            "Łukaszowi Kozie — 220 złp.\n"
            "Jakóbowi Biegajowi (z ćwiercią dla Jakóba Ćwiki) — 131 złp 8 gr.\n"
            "Dla Sukcessorów Jana Frankiewicza na ręce opiekuna — 1792 złp 9,5 gr.\n"
            "Na potrzeby niegdyś Barbary Frankiewiczowey — 101 złp 22 gr.\n"
            "Wojciechowi Nowakowi — 26 złp.\n"
            "Wojciechowey Nowakowey — 36 złp.\n"
            "Maryannie Szubartowskiey za futro — 108 złp.\n"
            "Wojciechowi Kępie — 70 złp 15 gr.\n\n"
            "Summa Expensy — 6086 złp 3,5 gr.\n"
            "Po potrąceniu z Percepty (6480 złp 13 gr) pozostaje przy Błażeju Chruścielewskim — 394 złp 9,5 gr.\n"
            "Działo się dnia 16 9bra 1807 r. w przytomności W. Pana Franciszka Szwedzkiego."
        ),
        "uwagi": "Zamknięcie rachunku z 16 XI 1807 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 80,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 55r (k. 105)",
        "data_rok": "1802",
        "data_szczegolowa": "1802-04-08",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Błażej Chruścielewski",
            "Sebastian Szubartowski",
            "Jan Frankiewicz",
            "Jakób Gąska",
            "Herszko Płemideł [Płomideł?]",
            "Wojciech Kępa",
            "Pilaszkiewicz [Pielaszkiewicz?]",
            "Wojciech Nowak",
            "Janowa Szubartowska",
            "Tomasz Bańka",
            "Wojciech Latosiewicz",
            "Symchowa Żydówka",
            "Józef Paszkiewicz",
            "Herszko Pawłowicz",
            "Rywka Szmuklerka",
            "Berko Judkowicz",
            "Abram Herszkowicz"
        ],
        "kwoty_podatki": "Summa Poboru 6480 złp 13 gr; Skład Wydatku 2417 złp 7,5 gr",
        "opis_pozycji": "Wcześniejsza redakcja obrachunku Błażeja Chruścielewskiego z 8 kwietnia 1802 r.: Pobór (6480 złp 13 gr) i początek Wydatku (poz. 1–15).",
        "transkrypcja": (
            "105. fol. 55r.\n"
            "Obrachunek Sławetnego Błażeia Chruścielewskiego z zebranych Pieniędzy za Grunta y Rzeczy po Sebestyanie Szubartowskim y Janie Frankiewiczu.\n"
            "Pobór: z Domostwa od Jakóba Gąski 2443 złp 13 gr; za Rzeczy Szubartowskie 336 złp 25,5 gr; za Rzeczy Frankiewiczowskie 341 złp 9 gr; za Winiarnią 405 złp; za Niwki: Wolakowską 540, Madejską 370, Słomkowską 500, Pankowską 243, Marszałkowską 733; Ogród Suliczyński 265; Stodoła 150; Kocioł gorzałczany 152 złp 25,5 gr.\n"
            "Summa Poboru — 6480 złp 13 gr.\n"
            "Wydatek (poz. 1–15): Janowey Szubartowskiey 185, Tomaszowi Bańce 171, Wojciechowi Kępie 205 złp 22,5 gr, Wojciechowi Nowakowi 769, Błażejowi Chruścielewskiemu 664, Parobkowi 25, Podparobkowi 24, Wojciechowi Latosiewiczowi 20, Symchowey Żydówce 8, Józefowi Paszkiewiczowi 12, Herszkowi Pawłowiczowi 48, Rywce Szmuklerce 12, Berkowi Judkowiczowi 10, Abramowi Herszkowiczowi 263 złp 15 gr.\n"
            "Skład Wydatku — 2417 złp 7,5 gr."
        ),
        "uwagi": "Redakcja z 8 IV 1802 r., równoległa do czystopisu na fol. 66r–67r (#97–#99).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 81,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 55v (k. 106)",
        "data_rok": "1802",
        "data_szczegolowa": "1802-04-08",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Czapnik [Mendel Abramowicz Czapnik?]",
            "Berko Krawiec",
            "Dawid Beniusiewicz",
            "Herszko Krawiec",
            "Abram Kosymowicz",
            "Moszek Naftulewicz",
            "Rywka Dziewka",
            "Konwent Kraśnicki",
            "Leśniowski",
            "Piotr Szydłowski",
            "Berek Leyzerowicz [Leyzorowicz]",
            "Jakób Gąska",
            "Szmul Łyskowicz [Żydowicz?]",
            "Leybusiowa Wdowa",
            "Icek Lewkowicz",
            "Leyba Arendarz Gorzeladowski",
            "Henryk Leyzorowicz",
            "Ela Rzeźnik",
            "Icek Rabinowicz",
            "Zaręba z Potoka",
            "Henryk Ziemski",
            "Tomasz Grądka z Suchyni",
            "Józef Ryzikowski",
            "W. Słupski",
            "Maryanna [za żniwo]",
            "Izrael Łyskowicz",
            "Berko Judkowicz",
            "Tomasz Kędziora"
        ],
        "kwoty_podatki": "Przekład 2417 złp 7,5 gr; Dalszy wydatek poz. 16–46",
        "opis_pozycji": "Dalszy ciąg wydatków w obrachunku z 8 kwietnia 1802 r. (poz. 16–46).",
        "transkrypcja": (
            "106. fol. 55v. Dalszy Wydatek.\n"
            "Przekład — 2417 złp 7,5 gr.\n"
            "16. Czapnik od sądzyny. 17. Berko Krawiec w zastawie gorset y czapka 3 złp 16 gr. 18. Dawidowi Beniusiewiczowi 50. 19. Herszkowi Krawcowi 50. 20. Abramowi Kosymowiczowi 40. 21. Moszkowi Naftulewiczowi 6. 22. Rywka Dziewka 34. 23. Konwent Kraśnicki 210. 24. Legowane do Różańca u Leśniowskiego y Piotra Szydłowskiego. 25. Berkowi Leyzorowiczowi 5. 26. Jakóbowi Gąsce 25 złp 22,5 gr. 27. Szmulowi Łyskowiczowi [Żydowiczowi?] 45. 28. Leybusiowey Wdowie 4 złp 8 gr. 29. Pretensya Icka, Herszka y Judki odrzucona. 30–31. Ickowi Lewkowiczowi 20 y 8. 32. Leyba Arendarz Gorzeladowski oddał kapotę 15. 33. Henrykowi Leyzorowiczowi 4. 34. Eli Rzeźnikowi 2 złp 15 gr. 35. Ickowi Rabinowiczowi 9. 36. Zarębie z Potoka 90. 37. Henrykowi Ziemskiemu 1 złp 15 gr. 38. Tomaszowi Grądce z Suchyni 72. 39. Cała odrzucona. 40. Józefowi Ryzikowskiemu 10. 41. W. Słupskiemu 32. 42. Maryannie za żniwo 5. 43. Izraelowi Łyskowiczowi 2. 44. Berkowi Judkowiczowi 15. 45. Piotrowi Szydłowskiemu 25. 46. Tomaszowi Kędziorze 8 złp 15 gr."
        ),
        "uwagi": "Kontynuacja z fol. 55r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 82,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 56r (k. 107)",
        "data_rok": "1802",
        "data_szczegolowa": "1802-04-08",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Mikołaj Ziemba [Zięba]",
            "Janowa Szubartowska",
            "Michał Bańka",
            "Józef Bańka",
            "Franciszek Franowski",
            "Antoni Koza",
            "Barbara Frankiewiczowa",
            "Błażej Chruścielewski"
        ],
        "kwoty_podatki": "Summa Wydatku 5594 złp 1 gr; Reszta 886 złp 11,5 gr; Prowizja 399 złp 11 gr; Razem 1285 złp 22,5 gr",
        "opis_pozycji": "Zakończenie wydatków (poz. 47–50 i kwoty dla Franowskiego, Kozy i Frankiewiczowej) oraz rekapitulacja z 8 kwietnia 1802 r. z wyliczeniem prowizji.",
        "transkrypcja": (
            "107. fol. 56r.\n"
            "47. U Mikołaja Zięby obrazy do licytowania. 48. Oszyja do sukcessorów odłożony. 49–50. Janowey Szubartowskiey 120, Michałowi y Józefowi Bańkom 180. Dla Sukcessorów na ręce Jmci Pana Franowskiego 1792 złp. Kozie wypłacił 190 złp. Na potrzeby niegdyś Barbary Frankiewiczowey 101 złp 22 gr.\n"
            "Summa Wydatku — 5594 złp 1 gr.\n"
            "Rekapitulacya: Poboru 6480 złp 13 gr; Wydatku 5594 złp 1 gr; Reszty Pieniężney zostaje 886 złp 11,5 gr; Od Reszty Prowizyi za lat 4 i miesięcy 9 po 5 od sta — 399 złp 11 gr.\n"
            "Winien Błażej Chruścielewski z Prowizyą oddać — 1285 złp 22,5 gr.\n"
            "Obrączka złota y zausznice mosiężne [łańcuszek mosiężny?] Buskom [?] należy. Die 8va Aprilis 1802do."
        ),
        "uwagi": "Data dzienna 8 kwietnia 1802 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 83,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 56v (k. 108)",
        "data_rok": "1802",
        "data_szczegolowa": "1802-04-08",
        "kategoria": "Wykaz czynszów",
        "osoby_i_podmioty": [
            "Wojciech Nowak",
            "Janowa Szubartowska",
            "Wojciech Kępa",
            "Błażej Chruścielewski"
        ],
        "kwoty_podatki": "Czynsz z pól szubartowskich: 27 złp 15 gr + 16 złp 15 gr + 10 złp + 14 złp = 68 złp",
        "opis_pozycji": "Zestawienie czynszu z pól szubartowskich ciążącego na czterech posiadaczach (68 złp).",
        "transkrypcja": (
            "108. fol. 56v.\n"
            "Czynszu z Pól Szubartoskich:\n"
            "U Wojciecha Nowaka — złp 27 gr 15.\n"
            "U Janowey Szubartowskiey — złp 16 gr 15.\n"
            "U Wojciecha Kępy — złp 10.\n"
            "U Błażeja Chruścielewskiego — złp 14.\n"
            "Summa — złp 68."
        ),
        "uwagi": "Odwrocie rekapitulacji z 8 IV 1802 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 84,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 57r (k. 57)",
        "data_rok": "1802",
        "data_szczegolowa": "1802-06-28",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Franciszek Franowski",
            "Sebastian Szubartowski",
            "Błażej Chruścielewski",
            "Fajda Berkowicz",
            "Rywka Berkowicz",
            "Chwala Beniusiewicz",
            "Buba [Żyd]",
            "Chaskiel [Żyd]",
            "Berko Baran",
            "Berko Krawiec",
            "Maryanna Szubartowska",
            "Wojciechowa Nowakowa",
            "Franciszek Dymek",
            "Lipa Hercykowicz",
            "Berko Judkowicz",
            "Herszko Pawłowicz",
            "Tomasz Kędziora",
            "Wojciech Nowak",
            "Łukasz Koza",
            "Jakób Biegaj",
            "Jakób Ćwika",
            "Antoni Koza",
            "Stanisław Kędziora",
            "Barbara Frankiewiczowa",
            "Czaykowski [Krajkowski?]"
        ],
        "kwoty_podatki": "Percepta 6480 złp 12 gr; Wydatek pierwotny 5594 złp 1 gr; z dodatkowymi ekspensami 7758 złp 23 gr; z dokładkami ról 9100 złp 23 gr",
        "opis_pozycji": "Obrachunek sporządzony na żądanie opiekuna Franciszka Franowskiego z 28 czerwca 1802 r., rozszerzający listę ekspensów (poz. 1–22) i doliczający wartość ról.",
        "transkrypcja": (
            "57. fol. 57r.\n"
            "Na Obrachunek Jmci Pana Franowskiego Opiekuna Sukcessorów niegdy Sebestyana Małej [?] Szubartowskiego, z Błażeia Chruścielewskiego.\n"
            "Dnia 28 Junii 1802go.\n"
            "Przytacza perceptę 6480 złp 12 gr y wydatek 5594 złp 1 gr.\n"
            "Dodatkowe expensy (1–22): Fajdzie Berkowiczowi 25, Rywce Berkowicz 12, Chwali Beniusiewiczowi 40, Bubie 32, Chaskielowi 8, Berkowi Baranowi 15 gr, Berkowi Krawcowi 3, Maryannie Szubartowskiey 155, Wojciechowey Nowakowey 36, Franciszkowi Dymkowi 25, Lipie Hercykowiczowi y Berkowi Judkowiczowi 105, Herszkowi Pawłowiczowi 26, Tomaszowi Kędziorze 24, Wojciechowi Nowakowi 26, Łukaszowi Kozie 110, Jakóbowi Biegajowi z żoną 288 złp 20 gr, Jakóbowi Ćwice 60, Antoniemu Kozie 210 złp 8 gr, Sebestyanowi Szubartowskiemu 320 złp 8 gr, Stanisławowi Kędziorze 240, pogrzeb Barbary Frankiewiczowey według rejestru Czaykowskiego z 17 marca 1798 r. — 170 złp 6 gr, Maryannie Szubartowskiey za futro 108 złp.\n"
            "Suma z ekspensami — 7758 złp 23 gr.\n"
            "Dokładki ról: Marszałkowska 733, Pankowska 243, Madejska 370 — razem 9100 złp 23 gr."
        ),
        "uwagi": "Data 28 VI 1802 r.; ważna wzmianka o pogrzebie Barbary Frankiewiczowej z 17 III 1798 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 85,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 57v (k. 110)",
        "data_rok": "1802",
        "data_szczegolowa": "1802-06-28",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Błażej Chruścielewski",
            "Jakób Gąska",
            "Franciszek Franowski"
        ],
        "kwoty_podatki": "Nadwyżka 2720 złp 11 gr oprócz 2050 złp u Jakóba Gąski",
        "opis_pozycji": "Adnotacja Błażeja Chruścielewskiego na odwrociu obrachunku z 28 VI 1802 r., wykazująca nadwyżkę wydatków ponad perceptę.",
        "transkrypcja": (
            "110. fol. 57v.\n"
            "Adnotacya Błażeia Chruścielewskiego:\n"
            "Okazuje się nadwyżki w wydatkach ponad perceptę złp 2720 gr 11, oprócz złp 2050 przy Jakóbie Gąsce zostających."
        ),
        "uwagi": "Krótka adnotacja na odwrociu fol. 57r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 86,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 59r",
        "data_rok": "1802",
        "data_szczegolowa": "1802-03-31",
        "kategoria": "Suplika / Skarga sądowa",
        "osoby_i_podmioty": [
            "Tomasz Szubartowski",
            "Sebastian Szubartowski",
            "Jan Frankiewicz",
            "Jakób Gąska",
            "Błażej Chruścielewski"
        ],
        "kwoty_podatki": "Prowizja 5% od kapitału za ponad 9 lat",
        "opis_pozycji": "Suplika Tomasza Szubartowskiego imieniem wszystkich sukcesorów Szubartowskich i Frankiewiczowskich z 31 marca 1802 r. przeciwko Jakóbowi Gąsce i Błażejowi Chruścielewskiemu o zaległy kapitał i prowizję (strona 1).",
        "transkrypcja": (
            "fol. 59r.\n"
            "Jaśnie Wielmożny Mości Dobrodzieju.\n"
            "Suplika Tomasza Szubartowskiego imieniem wszystkich Sukcessorów Szubartowskich y Frankiewiczowskich przeciwko Jakóbowi Gąsce y Błażejowi Chruścielewskiemu o zatrzymany kapitał spadkowy y należącą od niego prowizyą po 5 od sta za lat przeszło dziewięć, którzy to obydwa summy z wyprzedanych gruntów y domostwa zatrzymali y na swój użytek obrócili..."
        ),
        "uwagi": "Ciąg dalszy supliki i podpis na skanie #87.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 87,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 60v",
        "data_rok": "1802",
        "data_szczegolowa": "1802-03-31",
        "kategoria": "Suplika / Skarga sądowa",
        "osoby_i_podmioty": [
            "Tomasz Szubartowski",
            "Jakób Gąska",
            "Błażej Chruścielewski"
        ],
        "kwoty_podatki": "Zaległa prowizja za ponad 9 lat",
        "opis_pozycji": "Zakończenie supliki Tomasza Szubartowskiego z 31 marca 1802 r. z prośbą o egzekucję należności od Jakóba Gąski i Błażeja Chruścielewskiego.",
        "transkrypcja": (
            "fol. 60v.\n"
            "...Przeto upraszamy pokornie Pańskiey Sprawiedliwości, aby pomieniony Jakób Gąska y Błażej Chruścielewski do oddania zatrzymanego kapitału wraz z prowizyą za lat dziewięć przymuszeni byli.\n"
            "Dnia 31 Marca 1802 roku. Tomasz Szubartowski imieniem Sukcessorów."
        ),
        "uwagi": "Koniec supliki ze skanu #86.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 88,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 60r (k. 117)",
        "data_rok": "1802",
        "data_szczegolowa": "1793–1801",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Jakób Gąska",
            "Drążan [Dla córek Drążana]",
            "Tomasz Szubartowski",
            "Antoni Koza",
            "Walenty Szubartowski",
            "Wiatrek",
            "Łukasz Koza"
        ],
        "kwoty_podatki": "Przychód 4134 złp 15 gr (domostwo 4050, czynsz 28 złp 15 gr, pszczoły 48, ule 12); Rozchód 3674 złp 25 gr; Reszta przy Gąsce 456 złp 20 gr; Prowizja 1545 złp 20 gr (215 złp 20 gr); Do odebrania 2002 złp 10 gr",
        "opis_pozycji": "Szczegółowy obrachunek z Jakóba Gąski za lata 1793–1801 (przychód z domostwa, pola i pasieki, rozchód na sukcesorów oraz należna reszta z prowizją).",
        "transkrypcja": (
            "117. fol. 60r.\n"
            "Obrachunek [z Jakóba Gąski].\n"
            "Przychód: za Domostwo — 4050 złp; czynsz z pola — 28 złp 15 gr; za pszczoły — 48 złp; za ule — 12 złp. Summa Przychodu — 4134 złp 15 gr.\n"
            "Rozchód z lat 1793–1801: dla córek Drążana, dla Tomasza Szubartowskiego, Antoniego Kozy, Walentego Szubartowskiego, Wiatrka, Łukasza Kozy, na kościół y eksekucyą — razem 3674 złp 25 gr.\n"
            "Reszta przy Jakóbie Gąsce — 456 złp 20 gr; Summa Prowizyi — 215 złp 20 gr [doliczając zaległą prowizję 1545 złp 20 gr].\n"
            "Razem od Jakóba Gąski do odebrania — 2002 złp 10 gr."
        ),
        "uwagi": "Rozliczenie obejmuje okres 1793–1801.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 89,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 61r (k. 118)",
        "data_rok": "1802",
        "data_szczegolowa": "1802",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Franciszek Franowski",
            "Jakób Gąska",
            "Antoni Łazarz",
            "Jakób Młynarz",
            "Józef Szubartowski",
            "Sebastian Szubartowski",
            "Kazimierz Szubartowski",
            "Jakób Bańka [Bańczyn]",
            "Stach Łazenek",
            "B. Jaworza [?]",
            "Sebastian Majewski",
            "Drążan",
            "Franciszka Drążanówna",
            "Antoni Koza"
        ],
        "kwoty_podatki": "Przychód 1924 złp 6 gr (z urzędu 1792 złp + od Gąski 132 złp 6 gr); Rozchód 1924 złp 6 gr",
        "opis_pozycji": "Obrachunek własny opiekuna Franciszka Franowskiego z pobranej sumy 1924 złp 6 gr i jej wypłat na rzecz sukcesorów oraz wierzycieli.",
        "transkrypcja": (
            "118. fol. 61r.\n"
            "Obrachunek JP. Franowskiego.\n"
            "Wziął z urzędu — 1792 złp; od Jakóba Gąski — 132 złp 6 gr. Summa — 1924 złp 6 gr.\n"
            "Wypłacił:\n"
            "Antoniemu Łazarzowi — 200 złp.\n"
            "Jakubowi Młynarzowi — 200 złp.\n"
            "Józefowi Szubartowskiemu — 240 złp 6 gr.\n"
            "Sebestyanowi Szubartowskiemu — 320 złp 8 gr.\n"
            "Kazimierzowi Szubartowskiemu — 320 złp 8 gr.\n"
            "Jakubowi Bańczynemu [Bańce] — 240 złp 7 gr.\n"
            "Stachowi Łazenkowi dla B. Jaworzy [?] — 240 złp 7 gr.\n"
            "Sebestyanowi Majewskiemu dla dzieci — 20 złp 9 gr.\n"
            "Drążanowi dla córki Franciszki — 51 złp.\n"
            "Antoniemu Kozie — 90 złp oraz drobne wydatki.\n"
            "Summa wypłat — 1924 złp 6 gr. Podpis: Fr. Franowski."
        ),
        "uwagi": "Własnoręczny podpis 'Fr. Franowski'.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 90,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 61v (k. 162)",
        "data_rok": "1802",
        "data_szczegolowa": "1802",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Błażej Chruścielewski",
            "Franciszek Franowski",
            "Jakób Gąska",
            "Antoni Koza",
            "Jan Frankiewicz"
        ],
        "kwoty_podatki": "Przychód 10035 złp 29,5 gr; Expens 9100 złp 2 gr; Remanent 935 złp 27,5 gr (855 złp 27,5 gr + prowizja 395 złp 20 gr = 1251 złp 17,5 gr retentu)",
        "opis_pozycji": "Zbiorczy obrachunek z Błażejem Chruścielewskim zestawiający całość przychodu (10035 złp 29,5 gr), wydatków (9100 złp 2 gr) i retentu z prowizją za 9 lat i 3 miesiące.",
        "transkrypcja": (
            "162. fol. 61v.\n"
            "Obrachunek z P. Błażejem [Chruścielewskim].\n"
            "Przychód całkowity — 10035 złp 29,5 gr.\n"
            "Expens — 9100 złp 2 gr (w tym na ręce P. Franowskiego 1924 złp 6 gr, przy J. Gąsce 1606 złp 17 gr, Antoniemu Kozie 190 złp, Kredytorom Frankiewiczowskim 5310 złp 9 gr).\n"
            "Remanent — 935 złp 27,5 gr [lub 855 złp 27,5 gr] + prowizya za lat 9 y miesięcy 3 — 395 złp 20 gr = 1251 złp 17,5 gr retentu u P. Błażeja, nadto obrączka złota y łańcuszek żelazny."
        ),
        "uwagi": "Na karcie dopisany numer 162.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 91,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 62v (k. 120)",
        "data_rok": "1802",
        "data_szczegolowa": "1802",
        "kategoria": "Obrachunek opiekuńczy i spadkowy",
        "osoby_i_podmioty": [
            "Drążan",
            "Jakób Gąska",
            "Franciszek Franowski",
            "Sebastian Majewski",
            "Tomasz Szubartowski"
        ],
        "kwoty_podatki": "Córkom Drążana 560 złp 25 gr; Majewskiemu dla dzieci 320 złp (reszty 209 złp + prowizja 133 złp 20 gr = 342 złp 20 gr); Tomaszowi Szubartowskiemu prowizja 76 złp 21 gr",
        "opis_pozycji": "Obrachunek komisarski wyliczający szczegółowe należności dla trzech córek Drążana, dzieci Sebastiana Majewskiego oraz prowizję dla Tomasza Szubartowskiego.",
        "transkrypcja": (
            "120. fol. 62v.\n"
            "Obrachunek z Kommissarzów [?].\n"
            "Dla Drążanowych trzech córek należy się 560 złp 25 gr (od Jakóba Gąski y Franciszka Franowskiego).\n"
            "Obrachunek z Majewskim: na dzieci syna y córkę spadku 320 złp, na sprawę 31 złp 9 gr, reszty zostaje 209 złp, prowizyi 133 złp 20 gr — razem 342 złp 20 gr.\n"
            "Tomaszowi Szubartowskiemu należy prowizyi 76 złp 21 gr."
        ),
        "uwagi": "Rozliczenie indywidualnych działów spadkowych.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 92,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 63r (k. 121)",
        "data_rok": "1802",
        "data_szczegolowa": "1802",
        "kategoria": "Wykaz długów i wierzytelności",
        "osoby_i_podmioty": [
            "Sebastian Szubartowski",
            "Jan Frankiewicz",
            "Janowa Szubartowska",
            "Tomasz Bańka",
            "Wojciech Kępa",
            "Wojciech Nowak",
            "Błażej Chruścielewski",
            "Wojciech Latosiewicz",
            "Symchowa Żydówka",
            "Józef Paszkiewicz",
            "Herszko Pawłowicz",
            "Rywka Szmuklerka",
            "Berko Judkowicz",
            "Abram Herszkowicz",
            "Berko Krawiec",
            "Dawid Beniusiewicz",
            "Herszko Krawiec",
            "Abram Kosymowicz",
            "Moszek Naftulewicz",
            "Rywka Dziewka",
            "Konwent Kraśnicki",
            "Piotr Szydłowski",
            "Berek Leyzerowicz [Leyzorowicz]",
            "Jakób Gąska",
            "Szmul Żydowicz [Łyskowicz?]",
            "Leybusiowa Wdowa",
            "Icek Lewkowicz",
            "Leyba Arendarz Gorzeladowski",
            "Henryk Leyzorowicz",
            "Ela Rzeźnik",
            "Icek Rabinowicz",
            "Zaręba z Potoka",
            "Henryk Ziemski",
            "Tomasz Grądka z Suchyni",
            "Józef Ryzikowski"
        ],
        "kwoty_podatki": "Pozycje 1–40 ze wskazaniem źródeł pokrycia z poszczególnych gruntów i gotówki",
        "opis_pozycji": "Zestawienie długów i należności z mas po Sebastianie Szubartowskim i Janie Frankiewiczu (poz. 1–40) z adnotacjami o źródle wypłaty.",
        "transkrypcja": (
            "121. fol. 63r.\n"
            "Zestawienie długów z mas Szubartowskiego y Frankiewicza (poz. 1–40) z oznaczeniem, z którego gruntu lub gotówki wypłacono:\n"
            "1–8. Janowa Szubartowska 185, Tomasz Bańka 171, Wojciech Kępa 205 złp 22,5 gr, Wojciech Nowak 769, Błażej Chruścielewski 664, Parobek 25, Podparobek 24.\n"
            "9–40. Wojciech Latosiewicz 20, Symchowa Żydówka 8, Józef Paszkiewicz 12, Herszko Pawłowicz 48, Rywka Szmuklerka 12, Berko Judkowicz 10, Abram Herszkowicz 263 złp 15 gr, Berko Krawiec 3 złp 16 gr, Dawid Beniusiewicz 50, Herszko Krawiec 50, Abram Kosymowicz 40, Moszek Naftulewicz 6, Rywka Dziewka 34, Konwent Kraśnicki 210, Piotr Szydłowski, Berek Leyzorowicz 5, Jakób Gąska 25 złp 22,5 gr, Szmul Żydowicz 45, Leybusiowa Wdowa 4 złp 8 gr, Icek Lewkowicz 28, Leyba Arendarz 15, Henryk Leyzorowicz 4, Ela Rzeźnik 2 złp 15 gr, Icek Rabinowicz 9, Zaręba z Potoka 90, Henryk Ziemski 1 złp 15 gr, Tomasz Grądka z Suchyni 72, Józef Ryzikowski 10."
        ),
        "uwagi": "Kontynuacja na fol. 63v (#93).",
        "link_swa": SWA
    },
    {
        "nr_skanu": 93,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 63v (k. 122)",
        "data_rok": "1802",
        "data_szczegolowa": "1802",
        "kategoria": "Wykaz długów i wierzytelności",
        "osoby_i_podmioty": [
            "W. Słupski",
            "Maryanna Siekanówna [Piekarówna?]",
            "Izrael Żyd [Łyskowicz]",
            "Berko Judkowicz",
            "Piotr Szydłowski",
            "Kozik",
            "Tomasz Kędziora"
        ],
        "kwoty_podatki": "Słupski 32 złp; Maryanna 5 złp; Izrael 2 złp; Berko Judkowicz 15 złp; Piotr Szydłowski 3 złp 22 gr; Tomasz Kędziora 8 złp 15 gr + 2 złp 25 gr",
        "opis_pozycji": "Dokończenie wykazu długów z masy Szubartowskiego i Frankiewicza (poz. 41–46) ze wskazaniem źródeł pokrycia.",
        "transkrypcja": (
            "122. fol. 63v.\n"
            "[... dopisek u góry obcięty] fl. 32. z gotowych.\n"
            "41. Jmci Panu Słupskiemu fl. 32. z gotowych.\n"
            "42. Maryannie Siekanównie [Piekarównie?] dziewce fl. 5. z potka.\n"
            "43. Izraelowi Żydowi fl. 2. z gotowych.\n"
            "44. Berkowi Judkowiczowi fl. 15. z beczki.\n"
            "45. Piotrowi Szydłowskiemu przez konia z gotowych od Kozika fl. 3 gr 22.\n"
            "46. Tomaszowi Kędziorze fl. 8 gr 15. z gotowych piła wody [?] z kopy 20. z butów [?] fl. 2 gr 25."
        ),
        "uwagi": "Większa część karty poniżej poz. 46 niezapisana.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 94,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 64r",
        "data_rok": "1795",
        "data_szczegolowa": "ok. 1795",
        "kategoria": "Suplika / Petycja miejska",
        "osoby_i_podmioty": [
            "Błażej Chruścielewski",
            "Józef Paszkiewicz",
            "Pospólstwo Miasta Kraśnika"
        ],
        "kwoty_podatki": "Prowianty opłacone ponad 2000 kilkaset złp; nowy palet z dnia 18 bm. na 54 korce owsa i 200 pudów siana",
        "opis_pozycji": "Suplika Błażeja Chruścielewskiego wójta i Józefa Paszkiewicza prezydenta w imieniu całego pospólstwa Kraśnika do dziedzica o zastąpienie przez skarb pański ciężkiego paletu na owies i siano wobec wyniszczenia miasta.",
        "transkrypcja": (
            "fol. 64r.\n"
            "Wielmożny Mości Dobrodzieiu.\n"
            "Bardzo ściśnieni i Uciemiężeni nie tylko przez Ubożstwa Przechodzące Pobliczne, ale też na Ostatku teraz Pobliżckie zostaliśmy, i tak dalece że już niektórzy z Pospólstwa naszego Ustępujemy Domów, Placów, z Miasta powychodzili, niedziw na tym ale co Większa, że na Prowianta Opłacone Więcej jak na Dwa Tysiące Kilkaset Złotych Oburzenie, aże teraz świeżo to iest Dnia 18 Miesiąca y Roku teraźniejszego Wyszedł Palet na Owsa korców 54, Siana Pudów 200. W takowey Konsystencyi Zmysłu tego niema z kąd ciągniemy i wyprowadzić. Zaczem [Zaczynamy?] w tey Ostatniey Klęsce Wielkiey Łaski Wielmożnego Pana Dobrodzieia Dopraszamy się, aby przez Powagę Intencyą, Ten Prowiant Skarbowi Pańskim Zastąpiony y oddany bydź mógł. Ponieważ My y Całe Pospólstwo Wydałać nic żadnym sposobem nie potrafiemy, na ostatek chyba Nam przyjdzie Domów Gruntów y Placów albo co z Pospólstwa ma ustąpić. My za Okazane Miłosierdzie z Całym Pospólstwem do Zgonu Życia Naszego, o za Długoletne Panowanie nad Nami Wielmożnego Pana Dobrodzieia Błagać Maiestat Boski Zapisuiemy się.\n\n"
            "Jako niegodni Słudzy oraz i Poddaniowie:\n"
            "Błażey Chruścielewski Wóyt MK\n"
            "Józef Paszkiewicz Prezydent\n"
            "swoiemi y Całego Pospólstwa Imionami Zapisuiemy się."
        ),
        "uwagi": "Ważny dokument społeczno-gospodarczy ilustrujący ciężary furażowe mieszczan kraśnickich.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 95,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 64v (k. 124)",
        "data_rok": "1802",
        "data_szczegolowa": "ok. 1796–1802",
        "kategoria": "Rejestr dwujęzyczny (polsko-hebrajski)",
        "osoby_i_podmioty": [
            "Herszek [Herszko Pawłowicz]",
            "Judka Bas",
            "Ber Judka [Berko Judkowicz]",
            "Benias [Dawid Beniusiewicz]",
            "Herszko Krawiec",
            "Abala [Abram Kosymowicz]",
            "Naftuła [Moszek Naftulewicz]",
            "Buba [Żyd]",
            "Rywka [Szmuklerka / Dziewka]",
            "Ber Krawiec",
            "Leybusia [Leybusiowa Wdowa]",
            "Izrael Czapnik [Łyskowicz]",
            "Zijo [Zysk?] Herszkowicz",
            "Hersyk [Henryk] Leyzorowicz",
            "Icek Rabinowicz",
            "Henryk Ziemski",
            "Izrael Żydak",
            "Błażej Chruścielewski"
        ],
        "kwoty_podatki": "Suma kolumny wierzycieli żydowskich 349 złp; obliczenia: 405 + 140 złp 7,5 gr = 545 złp 7,5 gr, minus 392 złp 26 gr = 152 złp 11,5 gr; pozycja górna 263 złp 15 gr",
        "opis_pozycji": "Dwujęzyczny (polsko-hebrajski/jidysz) rejestr rozliczeń z żydowskimi wierzycielami masy Szubartowskiego, z adnotacjami rachunkowymi i wzmianką o kwicie Błażeja Chruścielewskiego.",
        "transkrypcja": (
            "124. fol. 64v.\n"
            "U góry: 263 : 15 [zapis hebr.]; br 20 [?] ...; br 45; obywatelowi z Suchynie [Suchyni] Jank...; Izrael Żydak.\n"
            "Kolumna polsko-hebrajska (kwoty w złp i gr):\n"
            "Herszek Za... — 48; Judka Bas... — 12; Ber Judka... — 10; Benias... — 40; Her[szko] Krawiec — 50; Abala — 40; Naftuła... — 6; Buba — 32; Rywki — 5; ... — 41; Ber Krawiec — 3; Leybusia — 4; ... — 15; Izrael Czapnik — 2; Zijo [Zysk?] Herszkowicz — 8; Hersyk Leyzorowicz — 4; ... — 2; Icek Rabinow[icz] — 9; Ziemski — 1 : 15; Ber Judkowicz — : 15; ... — 3. Suma: 349.\n"
            "Obliczenia u dołu: 405 + 140 : 7 1/2 = 545 : 7 1/2; minus 392 : 26 = 152 : 11 1/2 (290 + 48:26 + 54 = 392:26).\n"
            "Na prawym skrawku: Błażey Chru[ścielewski] ... do odebrania kwitu danego; na dole: 120 Rywce, ... Berko, 152 Abram..."
        ),
        "uwagi": "Rzadki w księdze rejestr dwujęzyczny polsko-hebrajski.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 96,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 65r (k. 125)",
        "data_rok": "1796",
        "data_szczegolowa": "1796",
        "kategoria": "Kwitacja / Adnotacja rachunkowa",
        "osoby_i_podmioty": [
            "Sebastian Szubartowski",
            "Błażej Chruścielewski",
            "Abram Herszkowicz",
            "Franciszek Franowski"
        ],
        "kwoty_podatki": "263 złp 15 gr wypłacone Abramowi Herszkowiczowi za kwit skarbowy",
        "opis_pozycji": "Poświadczenie Franciszka Franowskiego dotyczące wypłaty 263 złp 15 gr przez wójta Błażeja Chruścielewskiego Abramowi Herszkowiczowi z fortuny zmarłego Sebastiana Szubartowskiego w 1796 r.",
        "transkrypcja": (
            "125. fol. 65r.\n"
            "Z Fortuny zmarłego Sebestyana Szubartowskiego Błażey Chruściel na owe Czasy Wóyt Kraśnicki Roku in fallo [?] 1796 wypłacił Abramowi Herszkowiczowi Złotych Pol. 263 Groszy 15 które tu odebrałem za kwit skarbowy według mego kwitu danego Abramowiczowi resztę zostało w kancellaryi [kanałacyi?].\n"
            "Fr. Franowski."
        ),
        "uwagi": "Własnoręczny podpis Franciszka Franowskiego.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 97,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 66r",
        "data_rok": "1802",
        "data_szczegolowa": "1802-04-08",
        "kategoria": "Obrachunek opiekuńczy i spadkowy (czystopis)",
        "osoby_i_podmioty": [
            "Błażej Chruścielewski",
            "Sebastian Szubartowski",
            "Jan Frankiewicz",
            "Jakób Gąska",
            "Maciej Gąska",
            "Żyd Nachma",
            "Janowa Szubartowska",
            "Tomasz Bańka",
            "Wojciech Kępa",
            "Wojciech Nowak",
            "Wojciech Latosiewicz",
            "Symchowa Żydówka",
            "Józef Paszkiewicz",
            "Herszko Pawłowicz",
            "Rywka Szmuklerka",
            "Berko Judkowicz",
            "Abram Herszkowicz"
        ],
        "kwoty_podatki": "Summa Poboru 6480 złp 13 gr; Skład Wydatku 2417 złp 7,5 gr",
        "opis_pozycji": "Czystopis obrachunku Błażeja Chruścielewskiego z 8 kwietnia 1802 r. (część I: pełny Pobór 6480 złp 13 gr, w tym rzeczy Szubartowskie zaprzysiężone przez Macieja Gąskę oraz winiarnia od Żyda Nachmy, i Wydatek poz. 1–15).",
        "transkrypcja": (
            "fol. 66r.\n"
            "Obrachunek Sławetnego Błażeia Chruścielewskiego z zebranych Pieniędzy za Grunta y Rzeczy, po Sebestyanie Szubartowskim, y Janie Frankiewiczu.\n\n"
            "Pobór:\n"
            "Z Domostwa przedanego oddał Jakób Gąska w Urzędzie — 2443 złp 13 gr.\n"
            "Za Rzeczy zlicytowane Szubartowskie przez Macieja Gąskę zaprzysiężone — 336 złp 25,5 gr.\n"
            "Za Rzeczy Frankiewiczowskie podług Taxyayi sprzedane — 341 złp 9 gr.\n"
            "Za Winiarnią od Żyda Nachmy — 405 złp.\n"
            "Za Niwki: Wolakoska — 540, Madejska — 370, Słomkoska — 500, Pankowska — 243, Marszałkowska — 733.\n"
            "Za Ogród Suliczyński — 265 złp.\n"
            "Za Stodołę — 150 złp.\n"
            "Za Kocioł Gorzałczany — 152 złp 25,5 gr.\n"
            "Summa Poboru — 6480 złp 13 gr.\n\n"
            "Wydatek:\n"
            "1–2. Janowy Szubartoski (150 + 35) — 185 złp.\n"
            "3. Tomaszowi Bańce — 171 złp.\n"
            "4. Wojciechowi Kępie — 205 złp 22,5 gr.\n"
            "5. Wojciechowi Nowakowi — 769 złp.\n"
            "6. Błażejowi Chruścielewskiemu — 664 złp.\n"
            "7. Parobkowi Pastuch — 25 złp.\n"
            "8. Podparobcemu — 24 złp.\n"
            "9. Wojciechowi Latosiewiczowi — 20 złp.\n"
            "10. Symchowey Żydówce Dwoie Koraliki y Księgi w Zastawie — 8 złp.\n"
            "11. Józefowi Paszkiewiczowi — 12 złp.\n"
            "12. Herszkowi Pawłowiczowi — 48 złp.\n"
            "13. Rywce Szmuklerce — 12 złp.\n"
            "14. Berkowi Judkowiczowi — 10 złp.\n"
            "15. Abramowi Herszkowiczowi — 263 złp 15 gr.\n"
            "Skład Wydatku — 2417 złp 7,5 gr."
        ),
        "uwagi": "Czystopis podaje wyraźnie imię Macieja Gąski przy zaprzysiężeniu rzeczy oraz Żyda Nachmę przy winiarni.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 98,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 66v (k. 128)",
        "data_rok": "1802",
        "data_szczegolowa": "1802-04-08",
        "kategoria": "Obrachunek opiekuńczy i spadkowy (czystopis)",
        "osoby_i_podmioty": [
            "Czapnik [Mendel Abramowicz Czapnik?]",
            "Berko Krawiec",
            "Dawid Beniusiewicz",
            "Herszko Krawiec",
            "Abram Kosymowicz",
            "Moszek Naftulewicz",
            "Rywka Dziewka",
            "Konwent Kraśnicki",
            "Leśniowski",
            "Piotr Szydłowski",
            "Berek Leyzerowicz [Leyzorowicz]",
            "Jakób Gąska",
            "Szmul Łyskowicz [Żydowicz?]",
            "Leybusiowa Wdowa",
            "Icek Lewkowicz",
            "Leyba Arendarz Gorzeladowski",
            "Henryk Leyzorowicz",
            "Ela Rzeźnik",
            "Icek Rabinowicz",
            "Zaręba z Potoka",
            "Henryk Ziemski",
            "Tomasz Grądka z Suchyni",
            "Józef Ryzikowski",
            "W. Słupski",
            "Maryanna [za żniwo]",
            "Izrael Łyskowicz",
            "Berko Judkowicz",
            "Tomasz Kędziora",
            "Mikołaj Ziemba [Zięba]",
            "Janowa Szubartowska",
            "Michał Bańka",
            "Józef Bańka",
            "Franciszek Franowski",
            "Antoni Koza",
            "Barbara Frankiewiczowa"
        ],
        "kwoty_podatki": "Przekład 2417 złp 7,5 gr; Summa Wydatku 5594 złp 1 gr",
        "opis_pozycji": "Dalszy ciąg czystopisu wydatków (poz. 16–50 i dopiski końcowe) do obrachunku z 8 kwietnia 1802 r.",
        "transkrypcja": (
            "128. fol. 66v. Dalszy Wydatek.\n"
            "Przekład — 2417 złp 7,5 gr.\n"
            "16. Czapnik Od Sądzyny.\n"
            "17. Berko Krawiec w Zastawie Gorset y Czapka — 3 złp 16 gr.\n"
            "18. Dawidowi Beniusiewiczowi — 50 złp.\n"
            "19. Herszkowi Krawcowi — 50 złp.\n"
            "20. Abramowi Kosymowiczowi — 40 złp.\n"
            "21. Moszkowi Naftulewiczowi — 6 złp.\n"
            "22. Rywka Dziewka — 34 złp.\n"
            "23. Konwent Kraśnicki — 210 złp.\n"
            "24. Legowane do Różańca u Leśniowskiego y u Piotra Szydłowskiego.\n"
            "25. Berkowi Leyzorowiczowi — 5 złp.\n"
            "26. Jakóbowi Gąsce — 25 złp 22,5 gr.\n"
            "27. Szmulowi Łyskowiczowi — 45 złp.\n"
            "28. Leybusiowey Wdowie — 4 złp 8 gr.\n"
            "29. Pretensya Icka, Herszka y Judki Odrzucona.\n"
            "30–31. Ickowi Lewkowiczowi — 20 złp + 8 złp.\n"
            "32. Leyba Arendarz Gorzeladowski oddał Kapotę — 15 złp.\n"
            "33. Henrykowi Leyzorowiczowi — 4 złp.\n"
            "34. Eli Rzeźnikowi — 2 złp 15 gr.\n"
            "35. Ickowi Rabinowiczowi — 9 złp.\n"
            "36. Zarębie z Potoka — 90 złp.\n"
            "37. Henrykowi Ziemskiemu — 1 złp 15 gr.\n"
            "38. Tomaszowi Grądce z Suchyni — 72 złp.\n"
            "39. Cała Odrzucona.\n"
            "40. Józefowi Ryzikowskiemu — 10 złp.\n"
            "41. Wmu Słupskiemu — 32 złp.\n"
            "42. Maryannie za Żniwo — 5 złp.\n"
            "43. Izraelowi Łyskowiczowi — 2 złp.\n"
            "44. Berkowi Judkowiczowi — 15 złp.\n"
            "45. Piotrowi Szydłowskiemu — 25 złp.\n"
            "46. Tomaszowi Kędziorze — 8 złp 15 gr.\n"
            "47. U Mikołaja Zięby Obrazy do Licytowania.\n"
            "48. Oszyja do Sukcessorów odłożony.\n"
            "49–50. Janowy Szubartowskiey 120 złp, a Michałowi y Józefowi Bańkom 180 złp (razem 300 złp).\n"
            "Dla Sukcessorów na Ręce Jmci Pana Franowskiego — 1792 złp.\n"
            "Kozie [Koniowi?] Wypłacił — 190 złp.\n"
            "Na Potrzeby niegdyś Barbary Frankiewiczowey — 101 złp 22 gr.\n"
            "Summa Wydatku — 5594 złp 1 gr."
        ),
        "uwagi": "Kontynuacja czystopisu z fol. 66r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 99,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 67r",
        "data_rok": "1802",
        "data_szczegolowa": "1802-04-08",
        "kategoria": "Obrachunek opiekuńczy i spadkowy (czystopis)",
        "osoby_i_podmioty": [
            "Błażej Chruścielewski",
            "Wojciech Nowak",
            "Janowa Szubartowska",
            "Wojciech Kępa"
        ],
        "kwoty_podatki": "Pobór 6480 złp 13,5 gr; Wydatek 5594 złp 1 gr; Reszta 886 złp 11,5 gr; Prowizja 399 złp 11 gr; Razem 1285 złp 22,5 gr; Czynsz z pól 68 złp",
        "opis_pozycji": "Rekapitulacja czystopisu obrachunku Błażeja Chruścielewskiego z 8 kwietnia 1802 r. oraz wykaz czynszu z pól szubartowskich.",
        "transkrypcja": (
            "fol. 67r. Rekapitulacya.\n"
            "Poboru Wyszczególnionego — 6480 złp 13,5 gr.\n"
            "Wydatku na Kredytorów y Sukcessorów — 5594 złp 1 gr.\n"
            "Reszty Pieniężney Zostanie — 886 złp 11,5 gr.\n"
            "Od Reszty Prowizyi za Lat 9 [4?] Miesięcy 9 po 5 od Sta — 399 złp 11 gr.\n"
            "Winien Błażej Chruścielewski z Prowizyą Oddać — 1285 złp 22,5 gr.\n"
            "Obrączka Złota y Łańcuszek Mosiężny Buskom [?] należy.\n"
            "Die 8va Aprilis 1802do.\n\n"
            "Czynszu z Pól Szubartoskich:\n"
            "U Wojciecha Nowaka — złp 27 gr 15.\n"
            "U Janowey Szubartowskiey — złp 16 gr 15.\n"
            "U Wojciecha Kępy — złp 10.\n"
            "U Błażeia Chruścielewskiego — złp 14.\n"
            "Summa — złp 68."
        ),
        "uwagi": "Czystopis zamknięcia z 8 IV 1802 r.",
        "link_swa": SWA
    },
    {
        "nr_skanu": 100,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 68r (k. 131)",
        "data_rok": "1792",
        "data_szczegolowa": "1792",
        "kategoria": "Akta sądowe / Proces spadkowy",
        "osoby_i_podmioty": [
            "Maryanna z Bańków Szubartowska [Janowa Szubartowska]",
            "Jan Szubartowski",
            "Sebastian Szubartowski",
            "Franciszek Baraniewicz [Barankiewicz?]",
            "Jan Frankiewicz",
            "Barbara Frankiewiczowa",
            "Barbara z Musiów [?] Szubartowska",
            "Wojewoda Podolski"
        ],
        "kwoty_podatki": "Manifest z 22 VII 1791 na 8000 złp",
        "opis_pozycji": "Akt sądowy w Urzędzie Miejskim Kraśnickim z 1792 r. z powództwa Maryanny z Bańków Szubartowskiej (wdowy po Janie, matki Sebastiana) przeciwko Janowi i Barbarze Frankiewiczom o utratę dóbr i zaniedbanie gospodarstwa.",
        "transkrypcja": (
            "131. fol. 68r.\n"
            "Działo się w Urzędzie Mieyskim [Kraśnickim] Dnia Trzynastego [?] Roku Pańskiego Tysiąc Siedmsetnego Dziewięćdziesiątego Drugiego.\n"
            "Między Sławetną Maryanną z Bańków, a niegdyś Sławetnego Jana Szubartowskiego Małżonką Wdową, Sebestyana Szubartowskiego Matką, przy asystencyi do tego Aktu Sławetnego Franciszka Baraniewicza [Barankiewicza?] Opiekuna Mieszczan Kraśnickich Powódką Osobiscie, a Sławetnymi Janem y Barbarą Frankiewiczami Małżonkami Mieszczanami Kraśnickimi Pozwanymi Osobiscie.\n"
            "Sławetna Janowa Szubartowska Powódka przewidziawszy wielką Ruinę y Utratę Dobra tak znacznego pozostałego po zmarłych śp. Janie Mężu, y Sebestyanie Synu Szubartowskich, przez Sławetnych Jana y Barbarę Frankiewiczów Małżonków, onegoż zapobiegać tey Utracie y całkowitey pozostałey fortuny tak w Gruntach, Domostwie, Winiarnicy, jako y w niektórych ruchomych Rzeczach pragnąc, nayprzód np. Dnia 22 Miesiąca Lipca 1791 Roku solennym Manifestem przeciwko Sławetnym Janowi y Barbarze Frankiewiczom Małżonkom uczyniła na Dzień 20 Miesiąca Listopada w Roku 1791... po drugi, na ostatek po trzecie do Kondemnaty zapozwała; Sławetni a osobliwie Jan Frankiewicz na żadne przenoszenie do Sądu Swego niestawał, wszelkie zniweczenia y nieprzyzwoite poczynił... poniewaz nietylko na przeszłey Zimy jako y przeszłey Wiosny na tak znacznych Gruntach Siał, ale też y podczas teraźniejszych Żniw do Zbioru z Pola mało prawie nic nieinteresował się, na ostatek na teraźniejszą Zimę nietylko zasiewku nieczyni, ale y żadnego ziarna niewysiawszy, ostatniego konia obumierzywszy, w Wigilią Świętego Andrzeja na Jarmark Bychawski pojechał, którego do Dnia Dzisiejszego niemasz... A nayprzód w Roku 1787 Sławetny Sebestyan Szubartowski na ów Czas Młodzian gdy Barbarę z Musiów [?] Pannę pojął sobie za Małżonkę, przemieszkiwało Małżeństwo przy Sławetney Maryannie Szubartowskiey w Budynkach bez żadnego taksunku... [dalej wzmianka o 9 Junii 1790 r. i ordynacyi J.W. Wojewody Podolskiego pozwalającej katolikom szynkowania trunków]."
        ),
        "uwagi": "Kluczowy akt genealogiczny: Maryanna z Bańków to żona Jana Szubartowskiego i matka Sebastiana Szubartowskiego (który w 1787 r. poślubił Barbarę z Musiów [?]).",
        "link_swa": SWA
    }
]

data.extend(part4_records)
with open('main_data_j22_part4.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j22_part4.json: {len(data)} rekordów (skany 1–{data[-1]['nr_skanu']}).")
