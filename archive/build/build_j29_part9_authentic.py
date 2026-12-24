#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 9 Jednostki 29 (skany 201-225 z 318, fol. 98r-110r, lata 1641-1723 w sumariuszu, wyrok 1729, akty 1734).
Łączy rekordy Partii 1-8 (#1-#200) z Partią 9 (#201-#225) i zapisuje 225 rekordów do main_data_j29_part9.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990239"

with open("main_data_j29_part8.json", "r", encoding="utf-8") as f:
    prev_records = json.load(f)

assert len(prev_records) == 200, f"Oczekiwano 200 rekordow z Partii 1-8, jest {len(prev_records)}"

part9_records = [
    {
        "nr_skanu": "201",
        "pagina": "fol. 98r",
        "data_rok": "1641–1646",
        "osoby_i_podmioty": (
            "Jakub Paczek (z fol. 97v); "
            "Szymon Łatkowski; "
            "Andrzej Kuczowicz; "
            "Jan Fox; "
            "Jan Mroczek; "
            "Andrzej Jurkiewicz (nieboszczyk); "
            "Jan Kowski (z Sulowa); "
            "Gabriel Butta (nieboszczyk); "
            "Jakub Pistoris (ks.); "
            "Andrzej Herkulan Wybranowski (ks.); "
            "Marcin Susiec; "
            "Bartłomiej Kwiechowicz (ks.); "
            "Albert Giżyk"
        ),
        "kategoria": "Sumariusz zapisów (1641–1646): Łatkowski, Paczek, Fox, Giżyk",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1641–1646: zapisy Jakuba Paczka (4 fl. na Podlesiu oraz 50 fl. z testamentu Szymona Kwiechowicza), Szymona Łatkowskiego z Jadwigą (50 fl., 3 fl. 15 gr wyderkafu dla szpitala), Andrzeja Kuczowicza (100 fl., 7 fl. czynszu z testamentu Doroty Skroczkowej), rozliczenie po Andrzeju Jurkiewiczu (Jan Fox, Jan Mroczek, Andrzej Kuczowicz, 50 fl., 1642), Jana Kowskiego z Sulowa (50 fl.), Jana Foxa z Agnieszką (50 fl. w Rynku po Gabrielu Butcie), Marcina Suśca (50 grzywien z testamentu Barbary Młynarki) oraz Alberta Giżyka (100 fl. i 200 fl., 1646).",
        "kwoty_i_podatki": "50 fl. / 3 fl. 15 gr czynszu (Łatkowski, Paczek, Kowski, Fox); 100 fl. / 7 fl. czynszu (Kuczowicz); 100 fl. i 200 fl. (Giżyk)",
        "transkrypcja": (
            "in Suburbio Podlesie inter metas ex una Pauli Dryczek ex altera Marcini Węgrzek...\n"
            "Eodem Actu famatus Simon Łatkowski et Hedvigis coniuges Summam Quinquaginta florenorum\n"
            "alias na wyderkaf in Domo inter Domos Zofia Sostrzyńska et Catharina Kaczyna...\n"
            "Honestus Jacobus Paczek et Hedvigis Summam Quinquaginta florenorum per Simonem Kwiechowicz legatam...\n"
            "Andreas Kuczowicz Centum florenorum ex Testamento Dorotheae Skroczkowa...\n"
            "Anno 1642... Joannes Fox, Joannes Mroczek et Andreas Kuczowicz Tutores olim Andreae Jurkiewicz...\n"
            "Honestus Joannes Kowski de villa Sulów... Quinquaginta florenorum...\n"
            "Joannes Fox cum Agnete... Quinquaginta florenorum per Gabrielem Butta et Reginam Buttina...\n"
            "Reverendus Jacobus Pistoris et Andreas Herculanus Wybranowski honesto Martino Susiec... Quinquaginta florenorum...\n"
            "Anno 1646... Bartholomaeus Kwiechowicz famato Alberto Giżyk de Summa Centum et Ducentorum florenorum quietant."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "202",
        "pagina": "fol. 98v",
        "data_rok": "1647",
        "osoby_i_podmioty": (
            "Herkulan Wybranowski (ks.); "
            "Albert Janaszkiewicz; "
            "Albert Szafranek (Szafrankowicz); "
            "Jan Mroczek; "
            "Kasper Bronowski; "
            "Marianna Stachanka; "
            "Sebastian Wilkoławski (ks.); "
            "Bartłomiej Kwiechowicz (ks.); "
            "Albert Kępa; "
            "Regina Bocianka; "
            "Stanisław Betzycki (nieboszczyk); "
            "Jakub Kowal (Ferrifaber)"
        ),
        "kategoria": "Sumariusz zapisów z 1647 r.: Szafranek, Kępa, Bronowski",
        "opis_sprawy": "Dalszy ciąg sumariusza z roku 1647: kwitacja Alberta Janaszkiewicza z 200 fl. testamentu Doroty Skroczkowej, zapis Alberta Szafranka (200 fl., 14 fl. czynszu przy szpitalu, oraz 50 fl. po Janie Kozle i 200 fl. z legatu ks. Sebastiana Wilkoławskiego), Jana Mroczka z Jadwigą (50 fl.), Kaspra Bronowskiego z Marianną Stachanką (50 fl. po Stanisławie Betzyckim), Alberta Kępy z Reginą Bocianką (100 fl., 7 fl. czynszu za Bramą Krakowską i na Podlesiu) oraz początek zapisu Jakuba Kowala z Marianną.",
        "kwoty_i_podatki": "200 fl. / 14 fl. czynszu (Janaszkiewicz, Szafranek); 50 fl. (Mroczek, Bronowski); 100 fl. / 7 fl. czynszu (Kępa)",
        "transkrypcja": (
            "Anno 1647 Feria 6ta post Festum SS. Trinitatis Herculanus Wybranowski famato Alberto Janaszkiewicz\n"
            "de Summa Ducentorum florenorum per Dorotheam Skroczkowa legata quietat.\n"
            "Famatus Albertus Szafranek et Hedvigis coniuges florenos Ducentos... per florenos quatuordecim...\n"
            "Albertus Szafranek et Hedvigis Summam Quinquaginta florenorum per Joannem Kozioł legatam...\n"
            "Joannes Mroczek et Hedvigis... Quinquaginta florenorum per Augustinum Janowczyk...\n"
            "Gaspar Bronowski et Marianna Stachanka... Quinquaginta florenorum Testamento olim Stanislai Betzycki...\n"
            "Albertus Szafranek Summam Centum florenorum... ex legatione Reverendi Sebastiani Wilkoławski...\n"
            "Albertus Kępa et Regina Bocianka coniuges Summam Centum florenorum ex legatione Parochi Wilkoławiensis...\n"
            "Anno 1647... Joannes Baptista et Adamus Piątkowski... Albertum Szafrankowicz de Summa Quinquaginta florenorum quietant.\n"
            "Jacobus Ferrifaber et Marianna..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "203",
        "pagina": "fol. 99r",
        "data_rok": "1647–1657",
        "osoby_i_podmioty": (
            "Jakub Kowal (z fol. 98v); "
            "Marianna Pawłówna (żona Jakuba Kowala); "
            "Tomasz Kwaśniewic [? / Kwasniewic]; "
            "Albert Młotnicki; "
            "Wawrzyniec Ząbek; "
            "Tomasz Kwiechowicz (ks. zakrystian); "
            "Maciej Tarsha; "
            "Katarzyna Kulanka; "
            "Barbara Piotrowska"
        ),
        "kategoria": "Sumariusz zapisów (1647–1657): Młotnicki, Ząbek, Tarsha",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1647–1657: dokończenie zapisu Jakuba Kowala i Marianny Pawłówny (50 fl., 3 fl. 15 gr czynszu, 1647), donacja Tomasza Kwaśniewica na Zarzeczu (30 fl., 1654), legat Alberta Młotnickiego (400 fl. u Borkowskich, 1654), donacja domku przy ul. Wąskiej przez Wawrzyńca Ząbka (1656), sprzedaż domu Mroczkowskiego w Rynku przez ks. Tomasza Kwiechowicza zakrystiana Maciejowi Tarsze z Katarzyną Kulanką (150 fl. i 100 fl., 1657) oraz cesja 50 fl. dla Barbary Piotrowskiej.",
        "kwoty_i_podatki": "50 fl. (Kowal); 30 fl. (Kwaśniewic); 400 fl. (Młotnicki); 150 fl. i 100 fl. (Tarsha)",
        "transkrypcja": (
            "et Marianna Pawłówna coniuges Summam Quinquaginta florenorum...\n"
            "Anno 1654... honestus Thomas Kwaśniewic in Suburbio Zarzecze... florenos Triginta dedit.\n"
            "Testamento famati Alberti Młotnicki... apud Borkowskie florenorum quadringentis.\n"
            "Anno 1656... Laurentius Ząbek et Catharina consorte Domunculam... Conventui donat.\n"
            "Anno 1657... Reverendus Thomas Kwiechowicz Sacristianus et Prior SS. Rosarii\n"
            "Domum Mroczkowski dictam in Circulo Civitatis... Famato Mathiae Tarsha pro Summa Centum Quinquaginta florenorum...\n"
            "Mathias Tarsha cum Catharina Kulanka... Summam Centum florenorum...\n"
            "Quinquaginta a Honesta Barbara Piotrowska..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "204",
        "pagina": "fol. 99v",
        "data_rok": "1657",
        "osoby_i_podmioty": (
            "Marcin Budric; "
            "Regina Rylska (nieboszczka); "
            "Tomasz Kwiechowicz (ks.); "
            "Stefan Kwaśniewic (ks.); "
            "Wawrzyniec Rządkowski (nieboszczyk); "
            "N. Kusatkiewiczowa; "
            "Grzegorz Tucholowicz (ks.); "
            "Albert Szafrankowicz; "
            "Bartłomiej Grudzień; "
            "Dorota Skarżyna (żona Bartłomieja Grudnia)"
        ),
        "kategoria": "Sumariusz zapisów z 1657 r.: Budric, Grudzień, plac Nogajewski",
        "opis_sprawy": "Dalszy ciąg sumariusza z roku 1657: zapis Marcina Budrica z testamentu Reginy Rylskiej (50 fl., 3 fl. 15 gr czynszu na Zarzeczu), sprzedaż domu po Wawrzyńcu Rządkowskim przez ks. Tomasza Kwiechowicza i ks. Stefana Kwaśniewica Kusatkiewiczowej (50 fl.), sprzedaż placu Nogajewskiego przy ul. Lubelskiej przez konwent i bractwo (ks. Grzegorz Tucholowicz i Albert Szafrankowicz) Bartłomiejowi Grudniowi z żoną Dorotą Skarżyną (75 fl., 55 fl. i 25 fl. dla bractwa).",
        "kwoty_i_podatki": "50 fl. / 3 fl. 15 gr czynszu (Budric, Kusatkiewiczowa); 75 fl., 55 fl. i 25 fl. (Grudzień)",
        "transkrypcja": (
            "honestus Martinus Budric et sua coniuge...\n"
            "Summam Quinquaginta florenorum Testamento Reginae Rylska... per florenos tres et gr. 15.\n"
            "Reverendi Patres Thomas Kwiechowicz et Stephanus Kwaśniewic Domum suam per olim Laurentium Rządkowski...\n"
            "Honestae Kusatkiewiczowa pro Summa Quinquaginta florenorum vendunt.\n"
            "Reverendus Pater Gregorius Tucholowicz... cum Famato Alberto Szafrankowicz...\n"
            "Aream desertam Nogajewski dictam in Platea Lublinensi... Honesto Bartholomaeo Grudzień et Dorotheae\n"
            "pro Summa Septuaginta quinque florenorum... Quinquaginta quinque... Viginti quinque florenorum..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "205",
        "pagina": "fol. 100r",
        "data_rok": "1657–1659",
        "osoby_i_podmioty": (
            "Szymon Paczek; "
            "Zofia Paczkowa (nieboszczka); "
            "Marcin Ostrowski (ks.); "
            "Stefan Kwaśniewic (ks.); "
            "Paweł Konedorowicz; "
            "Elżbieta Rylska; "
            "Albert Szafrankowicz (wójt); "
            "Elżbieta Kotuka; "
            "Łukasz Szczygieł (nieboszczyk); "
            "Benedykt Nowacki; "
            "Maciej Łomięga [? / Komięga]; "
            "Tomasz Kwiechowicz (ks.); "
            "Jan Piasecki; "
            "Marianna Stachanka"
        ),
        "kategoria": "Sumariusz zapisów (1657–1659): Paczek, Szafrankowicz, Łomięga",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1657–1659: zapis Szymona Paczka z Agnieszką (30 fl. z legatu matki Zofii Paczkowej, 1657), kwitacja Pawła Konedorowicza (26 fl.) i Elżbiety Rylskiej (50 fl.), zapis wójta Alberta Szafrankowicza z Jadwigą (200 fl. od Elżbiety Kotuki na roli Stalmachowskiej, 1658), cesja ogrodu Pogorzelowskiego po Łukaszu Szczygle Benedyktowi Nowackiemu (50 fl., 1658), zapis Macieja Łomięgi z Krystyną dla szpitala (25 fl.) oraz kwitacja Jana Piaseckiego i Marianny Stachanki (50 fl. z legatu Stanisława Stachika, 1659).",
        "kwoty_i_podatki": "30 fl. (Paczek); 26 fl. (Konedorowicz); 200 fl. / 14 fl. czynszu (Szafrankowicz); 50 fl. (Nowacki, Piasecki); 25 fl. (Łomięga)",
        "transkrypcja": (
            "Anno 1657... Honestus Simon Paczek et Agnes coniuges Conventui Crasnicensi florenos Triginta ex legatione Zophiae Paczkowa...\n"
            "Reverendi Patres Martinus Ostrowski et Stephanus Kwaśniewic... Honestum Paulum Konedorowicz quietant.\n"
            "Honestam Helisabetham Rylska de Summa Quinquaginta florenorum...\n"
            "Anno 1658... Famatus Albertus Szafrankowicz Advocatus cum Hedvige consorte Summam Ducentorum florenorum...\n"
            "Reverendus Martinus Ostrowski... cum Simone Paczek... in horto et pomario Pogorzelowski... cedunt Benedicto Nowacki.\n"
            "Famatus Mathias Łomięga et Christina Uxor Pauperibus Hospitalis... Viginti quinque florenorum...\n"
            "Anno 1659... Reverendus Thomas Kwiechowicz... Honestos Joannem Piasecki et Mariannam Stachanka... quietat."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "206",
        "pagina": "fol. 100v",
        "data_rok": "1659–1660",
        "osoby_i_podmioty": (
            "Marcin Kurcz; "
            "Ewa Bujwałówna (żona Marcina Kurcza); "
            "Jan Piasecki; "
            "Tomasz Kwiechowicz (ks. prepozyt szpitala); "
            "Maciej Łomięga (ławnik); "
            "Stanisław Cichoń; "
            "Elżbieta Pełka (żona Stanisława Cichonia); "
            "Stanisław Nawrocki; "
            "Paweł Tudorek"
        ),
        "kategoria": "Sumariusz zapisów (1659–1660): Kurcz, Cichoń, Tudorek",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1659–1660: zapisy Marcina Kurcza z Ewą Bujwałówną (50 fl., 3 fl. 15 gr czynszu na Podlesiu), Jana Piaseckiego z Marianną Stachanką (50 fl. dla szpitala), sprzedaż domu Sankowego przy ul. Lubelskiej przez prepozyta szpitala ks. Tomasza Kwiechowicza i ławnika Macieja Łomięgę Stanisławowi Cichoniowi i Elżbiecie Pełce (34 fl., z kwitacją przez Stanisława Nawrockiego), intromisja w grunt Jardzyński (28 fl.), zapis Pawła Tudorka (20 grzywien, 2 fl. czynszu) oraz intromisja w plac w Rynku i ćwierć Grudniowską na Zarzeczu (150 fl. dla szpitala, 1660).",
        "kwoty_i_podatki": "50 fl. / 3 fl. 15 gr czynszu (Kurcz, Piasecki); 34 fl. (dom Sankowy); 28 fl. (Jardzyński); 20 grzywien (Tudorek); 150 fl. (szpital 1660)",
        "transkrypcja": (
            "Famatus Martinus Kurcz et Eva Bujwałówna consorte... Quinquaginta florenorum...\n"
            "Honestus Joannes Piasecki et Marianna Stachanka... Hospitali S. Spiritus florenos Quinquaginta...\n"
            "Reverendus Thomas Kwiechowicz Xenodochii S. Spiritus Praepositus una cum Mathia Łomięga Scabino\n"
            "Domum Sankowy in Platea Lublinensi... Stanislao Cichoń et Helisabethae Pełka pro florenis Triginta quatuor vendunt.\n"
            "Stanislaus Nawrocki... quietant.\n"
            "Intromissio Conventus in Fundum Jardzyński in Summa Viginti octo florenorum...\n"
            "Paulus Tudorek... Marcas Viginti in quarta parte agri...\n"
            "Anno 1660... Intromissio in Aream vacantem... et quartam Grudniowska... Summa Centum Quinquaginta florenorum..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "207",
        "pagina": "fol. 101r",
        "data_rok": "1660–1665",
        "osoby_i_podmioty": (
            "Tomasz Kwiechowicz (ks.); "
            "Marcin Litański; "
            "Regina Kistwałówna (żona Marcina Litańskiego); "
            "Andrzej Miecznik (Gladiator); "
            "Grzegorz Onufrykiewicz; "
            "Grzegorz Tucholowicz (ks. przeor); "
            "Ubald Szczepankowicz; "
            "Jan Jackowski; "
            "Michał Dubiło; "
            "Ludwik Jastrzębski (ks. prepozyt); "
            "Herkulan Kozubski (ks.)"
        ),
        "kategoria": "Sumariusz zapisów (1660–1665): Litański, Jackowski, Dubiło",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1660–1665: sprzedaż placu Betzyckiego przez ks. Tomasza Kwiechowicza Marcinowi Litańskiemu i Reginie Kistwałównie (50 fl., 3 fl. 15 gr czynszu), kwitacja Andrzeja Miecznika (50 fl., 1662), zapis Grzegorza Onufrykiewicza (50 fl. na ul. Kościelnej), kwitacja Szymona Paczka przez ks. Grzegorza Tucholowicza i Ubalda Szczepankowicza (100 fl., 1664), zapisy Jana Jackowskiego z Katarzyną (100 fl., 7 fl. czynszu, 1664), Michała Dubiły (100 fl., 7 fl. czynszu, 1665) oraz sprzedaż gruntu Kuczyńskiego Janowi Jackowskiemu przez ks. Ludwika Jastrzębskiego i ks. Herkulana Kozubskiego (150 fl., 10 fl. 15 gr czynszu).",
        "kwoty_i_podatki": "50 fl. / 3 fl. 15 gr czynszu (Litański, Onufrykiewicz); 100 fl. / 7 fl. czynszu (Jackowski, Dubiło); 150 fl. / 10 fl. 15 gr czynszu (grunt Kuczyński)",
        "transkrypcja": (
            "Reverendus Thomas Kwiechowicz... Martino Litański et Reginae Kistwałówna vendunt pro Summa Quinquaginta florenorum...\n"
            "Anno 1662... Thomas Kwiechowicz... Andream Gladiatorem de Summa Quinquaginta florenorum quietat.\n"
            "Gregorius Onufrykiewicz... Quinquaginta florenorum in Platea Kościelna...\n"
            "Anno Dni 1664... Gregorius Tucholowicz Prior et Ubaldus Szczepankowicz... Simonem Paczek quietant.\n"
            "Joannes Jackowski et Catharina coniuges Summam Centum florenorum... per florenos septem...\n"
            "Anno 1665... Michael Dubiło Conventui Crasnicensi Centum florenorum...\n"
            "Reverendus Ludovicus Jastrzębski Praepositus... Herculanus Kozubski et Gregorius Tucholowicz\n"
            "Joanni Jackowski Fundum Kuczyński pro Summa Centum Quinquaginta florenorum vendunt..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "208",
        "pagina": "fol. 101v",
        "data_rok": "1665–1671",
        "osoby_i_podmioty": (
            "Jan Jackowski (z fol. 101r); "
            "Albert Koziołek; "
            "Maciej Łomięga; "
            "Ubald Janaszkiewicz (wójt); "
            "Albert Kuczowicz; "
            "Maciej Zieliński; "
            "Piotr Dzierżek; "
            "Jan Naramowski (ks. prepozyt); "
            "Herkulan Kozubski (ks. przeor); "
            "Tomasz Paszkowicz; "
            "Grzegorz Fox"
        ),
        "kategoria": "Sumariusz zapisów (1665–1671): Zieliński, Paszkowicz, Fox",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1665–1671: zapis czynszowy Jana Jackowskiego (10 fl. 15 gr na gruncie Kuczyńskim), rezygnacja Alberta Koziołka (1665), darowizna Macieja Łomięgi z Krystyną (1666), kwitacja wójta Ubalda Janaszkiewicza (50 fl., 1667), zapis Alberta Kuczowicza z Katarzyną (50 fl. na Podlesiu), Macieja Zielińskiego z Zofią (200 fl., 14 fl. czynszu na niwie Płaksińskiej od Piotra Dzierżka), sprzedaż domu po Macieju Łomiędze przy ul. Lubelskiej przez ks. Jana Naramowskiego i ks. Herkulana Kozubskiego Tomaszowi Paszkowiczowi i Katarzynie (100 fl., 1669) oraz zapis Grzegorza Foxa (165 fl. 9 gr dla bractwa, 1671).",
        "kwoty_i_podatki": "10 fl. 15 gr czynszu (Jackowski); 50 fl. (Kuczowicz); 200 fl. / 14 fl. czynszu (Zieliński); 100 fl. (Paszkowicz); 165 fl. 9 gr (Fox)",
        "transkrypcja": (
            "per florenos decem et gr. 15 in Fundo Kuczyński...\n"
            "Honestus Albertus Koziołek... Conventui Crasnicensi cedit.\n"
            "Anno Dni 1666... Mathias Łomięga et Christina coniuges...\n"
            "Anno 1667... Ubaldus Janaszkiewicz Advocatus et Provisores Hospitalis S. Spiritus...\n"
            "Albertus Kuczowicz et Catharina coniuges... Quinquaginta florenorum in Fundo Worsotowski...\n"
            "Mathias Zieliński et Zophia coniuges Ducentorum florenorum... a Petro Dzierżek...\n"
            "Anno 1669... Jan Naramowski Praepositus et Herculanus Kozubski Prior...\n"
            "Thomae Paszkowicz et Catharinae... Centum florenorum...\n"
            "Anno 1671... Gregorius Fox florenos Centum Sexaginta quinque et grossos novem Confraternitati SS. Rosarii..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "209",
        "pagina": "fol. 102r",
        "data_rok": "1671–1687",
        "osoby_i_podmioty": (
            "Tomasz Augustyn Domaradzki (ks. przeor różańcowy); "
            "Ewa Starzyńska (wdowa po Janie Starzyńskim); "
            "Leyba Miskowicz (niewierny); "
            "Jan Naramowski (ks. prepozyt); "
            "Marek Haja (niewierny); "
            "Monika Onopkiewiczowa; "
            "Tomasz Paszkowicz; "
            "Szymon Rypowski (ks.); "
            "Aleksander Galiński (ks.); "
            "Maciej Zysko"
        ),
        "kategoria": "Sumariusz zapisów (1671–1687): Leyba Miskowicz, Marek Haja, Maciej Zysko",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1671–1687: kwitacja Ewy po Janie Starzyńskim i Żyda Leyby przez ks. Tomasza Augustyna Domaradzkiego, zapisy niewiernego Leyby Miskowicza dla ks. Jana Naramowskiego (100 fl., 7 fl. czynszu na browarze i ogrodzie za murami przy mogile żydowskiej) oraz dla Bractwa (50 fl., 3 fl. 15 gr czynszu), zapis Marka Hai (50 fl., 1678), sprzedaż ćwierci Borkowiczowskiej na Podlesiu Monice Onopkiewiczowej (140 fl., 1679), zapis Tomasza Paszkowicza z Anną (50 fl.) oraz kwitacja Macieja Zyska z 50 fl. po Albercie Kępie przez ks. Szymona Rypowskiego i ks. Aleksandra Galińskiego (1687).",
        "kwoty_i_podatki": "100 fl. / 7 fl. czynszu i 50 fl. / 3 fl. 15 gr czynszu (Leyba); 50 fl. (Haja, Paszkowicz, Zysko); 140 fl. (Onopkiewiczowa)",
        "transkrypcja": (
            "Reverendus Thomas Augustinus Domaradzki... famatam Evam famati Joannis Starzyński...\n"
            "nec non perfidum Leyba Judaeum Crasnicensem de censu quietat.\n"
            "Infidelis Leyba Miskowicz... Joanni Naramowski Praeposito... Centum florenorum in braxatorio et horto...\n"
            "et inter Mogiłki Żydowskie... Quinquaginta florenorum...\n"
            "Anno 1678... Infidelis Marcus Haja florenos Quinquaginta...\n"
            "Anno 1679... Augustinus Domaradzki... Monicae Onopkiewiczowa... Centum Quadraginta florenorum vendunt.\n"
            "Thomas Paszkowicz cum consorte Anna... Quinquaginta florenorum...\n"
            "Anno 1687... Simon Rypowski ex commissu Alexandri Galiński... Matthiam Zyska de Quinquaginta florenorum quietat."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "210",
        "pagina": "fol. 102v",
        "data_rok": "1687–1717",
        "osoby_i_podmioty": (
            "Stanisław Kaczorowski; "
            "Marianna Łomiężanka (żona Stanisława Kaczorowskiego); "
            "Malachiasz Tuchowski (ks.); "
            "Baltazar Szafrankowicz; "
            "Starsi Synagogi Kraśnickiej; "
            "Stanisław Solecki; "
            "Szymon Solecki; "
            "Pinkwas (niewierny); "
            "N. Arabinda (ks. prepozyt); "
            "Maciej Sadowski (ks.); "
            "Kemia Eliaszowicz (niewierny); "
            "Hadaszka Ickielówna (niewierna); "
            "Marcin Nieborski (ks., zabity); "
            "Jakub Kozak; "
            "Berek Moszkowic (niewierny)"
        ),
        "kategoria": "Sumariusz zapisów (1687–1717): Synagoga 400 fl., Kemia Eliaszowicz, Kozak",
        "opis_sprawy": "Dalszy ciąg sumariusza z lat 1687–1717: zapis Stanisława Kaczorowskiego z Marianną Łomiężanką (50 fl.), przeniesienie zapisu 200 fl. (14 fl. czynszu) przez ks. Malachiasza Tuchowskiego na dom Baltazara Szafrankowicza, zapis Starszych Synagogi Kraśnickiej na 400 fl. (28 fl. czynszu rocznego z legatu Stanisława Betzyckiego, 1695), sprzedaż gruntu w Rynku przez Stanisława i Szymona Soleckich Pinkwasowi za 280 fl. (1700), obligacja Kemii Eliaszowica i Hadaszki Ickielówny na 200 fl. (14 fl. czynszu za duszę zabitego ks. Marcina Nieborskiego, 1709) oraz zapis Jakuba Kozaka na 90 fl. od Berka Moszkowica dla Bractwa Różańcowego (1717).",
        "kwoty_i_podatki": "50 fl. (Kaczorowski); 200 fl. / 14 fl. czynszu (Szafrankowicz, Kemia); 400 fl. / 28 fl. czynszu (Synagoga 1695); 280 fl. (Soleccy 1700); 90 fl. (Kozak 1717)",
        "transkrypcja": (
            "Stanislaus Kaczorowski et Marianna Łomiężanka... Quinquaginta florenorum...\n"
            "Reverendus Malachias Tuchowski... in domo Balthasari Szafrankowicz... Ducentorum florenorum...\n"
            "Anno 1695... Infideles Judaei Seniores Synagogae Crasnicensis... a Summa Quadringentorum florenorum... Viginti octo florenos...\n"
            "Anno 1700... Stanislaus et Simon Soleccy... Infideli Pinkwas pro Summa Ducentorum Octuaginta florenorum vendunt...\n"
            "Anno 1709... Arabinda Praepositus... Mathias Sadowski... Infidelis Kemia Eliaszowicz et Hadaszka Ickielówna\n"
            "florenos Ducentos... in suffragium Animae Dni Martini Nieborski crudeliter occisi...\n"
            "Anno 1717... honestus Jacobus Kozak... de Summa Nonaginta florenorum per Berke Moszkowicz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "211",
        "pagina": "fol. 103r",
        "data_rok": "1702–1723",
        "osoby_i_podmioty": (
            "Mikołaj Młynarczyk; "
            "Stanisław Józef Niemowski (ks. prepozyt); "
            "Boruch Ickowicz (niewierny); "
            "Halka Ferensówna (żona Borucha Ickowica); "
            "Stanisław Rzepecki (wojski lubelski); "
            "Wigdor Markowicz (niewierny, starszy synagogi); "
            "Icek Moszkowicz (niewierny, starszy synagogi); "
            "Pinkwas Dawidowicz (niewierny, starszy synagogi); "
            "Hersz Litmanowicz (niewierny, starszy synagogi); "
            "Marek Eliaszowicz (niewierny, starszy synagogi); "
            "Aleksander Michał Galiński (ks. prepozyt); "
            "Andrzej Zaborski (ks. przeor)"
        ),
        "kategoria": "Sumariusz zapisów grodzkich Synagogi (1702–1723): 1000 fl. i 3000 fl.",
        "opis_sprawy": "Zakończenie sumariusza zapisów z lat 1702–1723: zapis Mikołaja Młynarczyka (50 fl., 3 fl. 15 gr czynszu, 1719), redukcja długu Borucha Ickowica przez prepozyta ks. Stanisława Józefa Niemowskiego do 50 fl. (1723) oraz wielkie zapisy grodzkie Starszych Synagogi Kraśnickiej (Wigdor Markowicz, Icek Moszkowicz, Pinkwas Dawidowicz, Hersz Litmanowicz, Marek Eliaszowicz): 1000 fl. dla Stanisława Rzepeckiego wojskiego lubelskiego (1702), 3000 fl. za duszę Józefa Morawieckiego od ks. Arabindy (1714) i 1000 fl. od ks. Andrzeja Zaborskiego (1710).",
        "kwoty_i_podatki": "50 fl. (Młynarczyk 1719, Boruch Ickowicz 1723); 1000 fl. (Rzepecki 1702, Zaborski 1710); 3000 fl. (Morawiecki 1714)",
        "transkrypcja": (
            "Anno Dni 1719... Nicolaus Młynarczyk... Quinquaginta florenorum... per florenos tres et gr. 15.\n"
            "Stanislaus Josephus Niemowski Praepositus Crasnicensis fecit inter infidelem Boruch Ickowicz...\n"
            "Anno 1723... Boruch Ickowicz et Halka Ferensówna... Quinquaginta florenorum...\n"
            "Anno 1702... Magnificus Stanislaus Rzepecki Tribunus Lublinensis de Summa Mille florenorum...\n"
            "Wigdor Markowicz et Icek Moszkowicz Judaei Seniores Synagogae Crasnicensis...\n"
            "Anno 1714... Wigdor Markowicz, Pinkwas Dawidowicz et Icek Moszkowicz, Marek Eliaszowicz, Hersz Litmanowicz\n"
            "Summa Trium millium florenorum de manibus Arabinda Praepositi... in suffragium Animae Josephi Morawiecki...\n"
            "Eodem Anno... Summa Mille florenorum in A° 1710 de manibus Andreae Zaborski Prioris..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "212",
        "pagina": "fol. 103v",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Andrzej Sikuta (pracowity, ze Stróży); "
            "Maciej Zwolak (pracowity, ze Stróży); "
            "Jakub Trela (pracowity, z Kraśnika); "
            "Jakub Maziarzczyk (pracowity, z Kraśnika); "
            "Agnieszka Zagrodniczka (wdowa); "
            "Jakub Wójtowicz (pracowity, z Kraśnika); "
            "Paweł Zięba (pracowity, kowal z Janowa); "
            "Albert Antoniak (pracowity, z Budzyna); "
            "Albert Pyzyk (pracowity, z przedmieścia kraśnickiego)"
        ),
        "kategoria": "Inkwizycja poddanych w sporze o zbiegostwo (1729)",
        "opis_sprawy": "Powrót do aktu kondescencyjnego z 1729 r.: zeznania pierwszych ośmiu poddanych przesłuchiwanych przez sądy grodzkie w sprawie zbiegostwa z dóbr Ordynacji Zamoyskiej do dóbr Konwentu (Rzeczyca Księża): (1) Andrzej Sikuta ze Stróży (18 lat w Rzeczycy), (2) Maciej Zwolak ze Stróży (36 lat), (3) Jakub Trela z Kraśnika (8 lat), (4) Jakub Maziarzczyk z Kraśnika, (5) Jakub Wójtowicz z Kraśnika (20 lat), (6) Paweł Zięba kowal z Janowa (20 lat, płaci po 15 zł na boku), (7) Albert Antoniak z Budzyna, (8) Albert Pyzyk z przedmieścia kraśnickiego (dokończenie na fol. 104r).",
        "kwoty_i_podatki": "15 zł rocznie (opłata kowala Pawła Zięby)",
        "transkrypcja": (
            "Primus Laboriosus Andreas Sikuta de villa Stroża... Mam żonę z Rzeczyce Ziemiańskiej już lat 18...\n"
            "Secundus Laboriosus Mathias Zwolak de villa Stroża... ożenił się z wdową, już tam mieszka lat 36.\n"
            "Tertius Laboriosus Jacobus Trela recognovit: Że ia mowiem sam z legą moią matką z Kraśnika poszedłem do Księżej Rzeczyce, ale niem przybył do Rzeczyce to mi nie było nad lat 8.\n"
            "Quartus Laboriosus Jacobus Maziarzczyk de oppido Kraśnik... ożenił z wdową Agnieszką Zagrodniczką.\n"
            "Quintus Laboriosus Jacobus Woytowicz de oppido Kraśnik... ożeniłem się z dziewką lat ze dwadzieścia.\n"
            "Sextus Laboriosus Paulus Zięba Ferrifaber de oppido Janów... daje po złotych 15, dzieci mam czworo do lat 20.\n"
            "Septimus Laboriosus Albertus Antoniak de villa Budzyn...\n"
            "Octavus Laboriosus Albertus Pyzyk de Suburbio Crasnicensi recognovit..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "213",
        "pagina": "fol. 104r",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Albert Pyzyk (z fol. 103v); "
            "Mikołaj Koza (pracowity, z Wilkołaza); "
            "Marcin Marcewicz (pracowity, ze Lwowa); "
            "Andrzej Michał Cichowski (podstoli podolski, sędzia grodzki krasnostawski); "
            "Michał Trzciński (stolnik parnawski, sędzia grodzki lubelski); "
            "Andrzej Korzman (pisarz grodzki krasnostawski); "
            "Ayzyk Moszkowic (niewierny, właściciel domu); "
            "Grzegorz Michał Wronowski (stolnik wyszogrodzki, komisarz); "
            "Samuel Wierzbowski (ekonom ordynacji); "
            "Andrzej Sadowski (pisarz kraśnicki)"
        ),
        "kategoria": "Dokończenie inkwizycji poddanych i odroczenie sądu (1729)",
        "opis_sprawy": "Dokończenie zeznań poddanych z fol. 103v: (9) Mikołaj Koza z Wilkołaza (16 lat w Rzeczycy), (10) Marcin Marcewicz ze Lwowa (ożenił się z wdową pod Rzeczycą przy szpitalu); odroczenie sprawy czynszów do poniedziałku po Wszystkich Świętych 1729 r. z podpisami sędziów grodzkich (Andrzej Michał Cichowski, Michał Trzciński, Andrzej Korzman) oraz wznowienie sądu w domu niewiernego Ayzyka Moszkowica w obecności komisarza Grzegorza Michała Wronowskiego, ekonoma Samuela Wierzbowskiego i Andrzeja Sadowskiego.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "że się ożenił w Rzeczycy... Nonus Laboriosus Nicolaus Koza de Wilkołaz... siedzi lat 16.\n"
            "Decimus Laboriosus Martinus Marcewicz de Civitate Leopoliensi recognovit że się ożenił z wdową pod księżą Rzeczycą przy szpitalu.\n"
            "Limitat ad Feriam 2dam post Festum O.S....\n"
            "Andreas Michael a Cichów Cichowski Tribunus Podoliae Judex Castrensis Crasnostaviensis.\n"
            "Michael Trzciński Dapifer Palatinatus et Judex Castrensis Lublinensis.\n"
            "Andreas Korzman Notarius Castrensis Crasnostaviensis.\n"
            "Feria 2da post Festum O.S. proxima Anno Dni 1729 in Oppido Kraśnik in Domo Infidelis Ayzyka Moszkowic\n"
            "in Praesentia... Gregorii Michaelis Wronowski Dapiferi Wyszogrodensis, Samuelis Wierzbowski Oeconomi Ordinationis,\n"
            "Andreae Sadowski..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "214",
        "pagina": "fol. 104v",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Jakub Napierak (woźny generalny); "
            "Szymon Zawacki (ks. prepozyt kraśnicki); "
            "Adam Wilczyński (sławetny, prokonsul); "
            "Albert Frankiewicz (sławetny, wójt); "
            "N. Jeziorowski [? / Jeziorański] (administrator klucza kraśnickiego); "
            "Bartłomiej Moskalik (pracowity); "
            "Jan Moskalik (ojciec Bartłomieja); "
            "N. Glinkowa (wdowa na Górach); "
            "Mikołaj Maik (pracowity, ze wsi Rzeczyca)"
        ),
        "kategoria": "Wznowienie sądu kondescencyjnego i zeznania Moskalika oraz Maika (1729)",
        "opis_sprawy": "Wznowienie sądu kondescencyjnego z 1729 r. w obecności woźnego generalnego Jakuba Napieraka, prepozyta ks. Szymona Zawackiego, prokonsula Adama Wilczyńskiego, wójta Alberta Frankiewicza i administratora klucza kraśnickiego Jeziorowskiego [?]; następnie przesłuchania kolejnych poddanych: Bartłomieja Moskalika (ojciec Jan Moskalik z Gór Kraśnickich poszedł do Wilkołaza przed 14 laty) oraz Mikołaja Maika z Rzeczycy konwentowej (dokończenie na fol. 105r).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Jakobi Napierak Authenticato et Jurato Apparitore...\n"
            "Admodum Reverendum Simonem Zawacki Praepositum Conventus Crasnicensis...\n"
            "Oppidanis Crasnicensibus per famatos Adamum Wilczyński Proconsulem et Albertum Frankiewicz Advocatum...\n"
            "Generoso Jeziorowski [?] Administratore tractus Crasnicensis...\n"
            "Laboriosus Bartholomaeus Moskalik in haec verba recognovit: Jam miał Ojca Jana Moskalika który tu przyszedł na Przedmieście Kraśnickie Góry nazwane,\n"
            "y przystał tu do wdowy Glinkowej... a potem poszedł do Wilkołaza y ożenił się y tam siedzi lat 14.\n"
            "2dus Nicolaus Maik de villa Rzeczyca Conventuali Nativus in haec verba: Jam iest rodem z Rzeczyce Księżej..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "215",
        "pagina": "fol. 105r",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Mikołaj Maik (z fol. 104v); "
            "Jan Pyzyk (pracowity, z Kraśnika); "
            "Wawrzyniec Pyzyk (pracowity, brat Jana); "
            "Andrzej Sikuta (ze Stróży); "
            "Jakub Wójtowicz (z Kraśnika); "
            "Paweł Zięba (z Janowa); "
            "Albert Antoniak (z Budzyna); "
            "Bartłomiej Moskalik (z Gór); "
            "Mikołaj Koza (z Wilkołaza); "
            "Maciej Zwolak (ze Stróży); "
            "Jakub Trela (z Kraśnika); "
            "Jakub Maziarzczyk (z Kraśnika); "
            "Marcin Marcewicz (ze Lwowa)"
        ),
        "kategoria": "Wyrok w sprawie zbiegłych poddanych (1729)",
        "opis_sprawy": "Dokończenie zeznań Mikołaja Maika oraz braci Jana i Wawrzyńca Pyzyków (mieszkających komornym w winiarni księżej w Rzeczycy); następnie wyrok sądów grodzkich przysądzający Ordynacji Zamoyskiej 8 poddanych (Andrzeja Sikutę, Jakuba Wójtowicza, Pawła Ziębę, Alberta Antoniaka, Bartłomieja Moskalika, Mikołaja Kozę, Jana i Wawrzyńca Pyzyków), a Konwentowi Kraśnickiemu 5 poddanych (Macieja Zwolaka, Jakuba Trelę, Jakuba Maziarzczyka, Marcina Marcewicza i Mikołaja Maika) z nakazem zwrotu z rodzinami i dobytkiem w ciągu 4 tygodni.",
        "kwoty_i_podatki": "Brak (termin egzekucji 4 tygodnie)",
        "transkrypcja": (
            "poszedł do młyna pod Kozakiem... Jan y Wawrzyniec Pyzykowie...\n"
            "siedzę w komornym w winiarni księżej...\n"
            "Judicium... Illustri Venatori Regni laboriosos Andream Sikuta de villa Stroża, Jacobum Woytowicz de oppido Kraśnik,\n"
            "Paulum Zięba Ferrifabrum de oppido Janów, Albertum Antoniak de villa Budzyn, Bartholomaeum Moskalik de Suburbio Crasnicensi,\n"
            "Nicolaum Koza de Wilkołaz, Joannem et Laurentium Pyzyki... adjudicat.\n"
            "Conventui Crasnicensi... Mathiam Zwolak, Jacobum Trela, Jacobum Maziarzczyk, Martinum Marcewicz de Leopoli,\n"
            "atque Nicolaum Maik de villa Rzeczyca... sunt proprii conventuales.\n"
            "cum uxoribus, liberis, pecoribus totaque supellectili domestica in quatuor septimanis..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "216",
        "pagina": "fol. 105v",
        "data_rok": "1729 (1468, 1486)",
        "osoby_i_podmioty": (
            "Jan z Tęczyna [? / z Morzyna] (fundator 1468); "
            "Michał Zdzisław Zamoyski (Ordynat); "
            "Konwent Kraśnicki Kanoników Regularnych; "
            "Jakub Łagana (z fol. 106r)"
        ),
        "kategoria": "Wyrok kondescencyjny o łąki Brykowską i Zadrzykowską (1729)",
        "opis_sprawy": "Dalsza część wyroku z 1729 r. dotycząca spornych gruntów i łąk (z powołaniem na erekcję z 1468 r. i Liber Beneficiorum z 1486 r.): sąd po wizji lokalnej przysądza łąkę Brykowską (między rzeką ze Stróży a łąkami klasztornymi) Ordynatowi Zamoyskiemu (odrzucając roszczenie konwentu), a także rozpatruje spór o łąkę Zadrzykowską, domek ubogich pod murem przy Bramie Sandomierskiej oraz stajnie rotmistrza tatarskiego zbudowane przy ul. Sandomierskiej (ciąg dalszy na fol. 106r).",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Conventus exhibuit... Erectione per olim Joannem de Tenczyn [?] in A° 1468 Feria quarta post Festum S. Sophiae,\n"
            "nec non excerpto ex Libro Beneficiorum A° 1486...\n"
            "Pratum Brykowskie et pomarium Zadrzykowskie... domunculam civitatensem circa portam Sandomiriensem...\n"
            "et strenuo Rotmagistro Tartarico hic in custodia subsistenti stabulum in fundo civitatensi...\n"
            "ideo idem Pratum Brykowskie Illustri et Magnifico Venatori Regni Ordinato in Zamoście adjudicat..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "217",
        "pagina": "fol. 106r",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Agnieszka Zadrzykówna (żona Jakuba Łagany); "
            "Jakub Łagana (mąż Agnieszki); "
            "Grzegorz Piotrowski (ks. były przeor); "
            "N. Więczorek (mieszczanin kraśnicki)"
        ),
        "kategoria": "Wyrok o łąkę Zadrzykowską, ogród Gabrysiowski i domy przy ul. Sandomierskiej",
        "opis_sprawy": "Dokończenie wyroku o gruntach: łąkę Zadrzykowską sąd przysądza dziedzicznie Agnieszce Zadrzykównie żonie Jakuba Łagany; ogród Gabryszewski za Bramą Sandomierską nakazuje konwentowi ustąpić Ordynacji; dom ubogich przy Bramie Sandomierskiej (powstały za zgodą byłego przeora ks. Grzegorza Piotrowskiego) uznaje za miejski; rozstrzyga własność 4 domów przy ul. Sandomierskiej (w tym stajni rotmistrza tatarskiego i domu odkupionego przez Więczorka od Bractwa Różańcowego za 20 fl.; dokończenie na fol. 106v).",
        "kwoty_i_podatki": "20 fl. (wykup domu przez Więczorka)",
        "transkrypcja": (
            "honestam Agnetam Zadrzykówna Jacobi Łagana Consortem una cum Marito... Pratum Zadrzykowskie...\n"
            "Hortum Gabryszewski extra Portam Sandomiriensem... per Conventum in instanti deoccupandum...\n"
            "Casam circa Portam Sandomiriensem... olim Gregorii Piotrowski protunc Praepositi... fundo civitatensi esse...\n"
            "quatuor casas... in qua Strenuus Rotmagister Tartarus... Quartam per famatum Więczorek a Confraternitate S. Rosarii viginti florenis redemptam..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "218",
        "pagina": "fol. 106v",
        "data_rok": "1729 (1644–1709)",
        "osoby_i_podmioty": (
            "N. Więczorek (z fol. 106r); "
            "Michał Piotrowczyk; "
            "Miernicki (komisarz z 1709 r.); "
            "Szymon Zawacki (ks. prepozyt); "
            "Wawrzyniec Michorek [? / Cichocki]; "
            "Andrzej Betzycki; "
            "N. Cząstkowiczowa (wdowa); "
            "Regina z Miedzeszyna"
        ),
        "kategoria": "Ocena ekstraktów i zapisów wyderkafowych konwentu (1644–1709)",
        "opis_sprawy": "Dokończenie wyroku o domkach; następnie weryfikacja przez sąd zapisów z lat 1644–1709 przedstawionych przez konwent: zapis Michała Piotrowczyka na 90 fl. z 1709 r. (za zgodą komisarza Miernickiego, już spłacony ks. Zawackiemu), zapis Wawrzyńca Michorka [?] na 200 fl. z 1647 r. (ekstrakt bez pieczęci), zapis Andrzeja Betzyckiego i Zofii (50 fl., 1644, 1660) oraz ekstrakty bez pieczęci z 1649 i 1651 r. (Cząstkowiczowa z legatu Reginy z Miedzeszyna).",
        "kwoty_i_podatki": "90 fl. (Piotrowczyk 1709); 200 fl. / 14 fl. czynszu (1647); 50 fl. (Betzycki, Cząstkowiczowa)",
        "transkrypcja": (
            "A° 1709 Feria 3tia post Festum Sacri Pentecostes... Michael Piotrowczyk in Summa Nonaginta florenorum...\n"
            "Generosus Miernicki uti Commissarius... Rdo Zawacki Crasn. Praeposito... exolut...\n"
            "A° 1647... Laurentii Michorek... super Ducentos florenos... Extractus sine sigillo...\n"
            "Anno 1644... Andreas Betzycki et Zofia coniuges Xenodochio Crasnicensi florenorum Quinquaginta...\n"
            "A° 1649... Cząstkowiczowa vidua florenorum Quinquaginta ex legatione Reginae de Miedzeszyn... sine sigillo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "219",
        "pagina": "fol. 107r",
        "data_rok": "1729 (1611–1683)",
        "osoby_i_podmioty": (
            "Albert Kozda; "
            "Marianna Sorurkiewiczowa (1. voto za Kasprem malarzem, 2. voto za Stanisławem Sorurkiewiczem); "
            "N. Dubay (testator 1636); "
            "Bracia Wardęgowie (1682–1683)"
        ),
        "kategoria": "Bilans wyderkafów konwentu od 1611 r. (3806 fl.)",
        "opis_sprawy": "Dalszy ciąg oceny dokumentów konwentu (Albert Kozda z Katarzyną 100 fl., Marianna 1. voto Kasprowa 2. voto Sorurkiewiczowa, testament Dubaja z 25 III 1636 r., dekrety miejskie w sprawie braci Wardęgów z 1682 i 1683 r. na 50 fl.); sąd stwierdza, iż od 1611 r. mieszczanie bez zgody dziedzica i wbrew konstytucji 1676 r. zapisali na dobrach miejskich wyderkafy z legatów pieniężnych sięgające sumy 3806 fl. (Tria millia octingentos sex Florenos; ciąg dalszy na fol. 107v).",
        "kwoty_i_podatki": "100 fl. (Kozda); 50 fl. (Wardęgowie); 3806 fl. (łączna suma udowodnionych wyderkafów od 1611 r.)",
        "transkrypcja": (
            "Albertus Kozda et Catharina coniuges Conventui Centum florenorum...\n"
            "Marianna primo Gaspari Pictoris, secundo Stanislai Sorurkiewicz Consors...\n"
            "testamentum authenticum honesti Dubay in A° 1636 die 25 Martii...\n"
            "Decreta bina Civitatensia inter Conventum et Honestos Wardęgi Fratres unum Anni 1682, alterum Anni 1683...\n"
            "ab Anno 1611 in immensum Inscriptiones et Legationes per oppidanos...\n"
            "Ordinatione et Constitutione Anni 1676... Tria millia octingentos sex Florenos levasse..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "220",
        "pagina": "fol. 107v",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Anna Rylska (szlachetna, z fol. 107r); "
            "N. Sienicki (szlachetny); "
            "Michał Zdzisław Zamoyski (Ordynat); "
            "N. Piotrowczyk; "
            "N. Więczorek"
        ),
        "kategoria": "Rozliczenie legatów (1025 fl.) i obligacji żydowskich (1729)",
        "opis_sprawy": "Dokończenie wyroku z 1729 r.: uznanie ważności legatów pieniężnych zaciągniętych przez mieszczan od proboszcza wilkołaskiego (400 fl.), szlachetnej Rylskiej (575 fl.) i szlachetnego Sienickiego (50 fl.) — łącznie 1025 fl., z nakazem dla Ordynata wyegzekwowania od sukcesorów lub miasta spłaty albo 7% czynszu rocznego; potwierdzenie ważności zapisów i obligacji żydowskich; zwolnienie Piotrowczyka i Więczorka z czynszu po spłacie (ciąg dalszy na fol. 108r).",
        "kwoty_i_podatki": "400 fl. + 575 fl. + 50 fl. = 1025 fl. (legaty uznane na 7% czynszu)",
        "transkrypcja": (
            "a legato Admodum Rdi Plebani Wilkołazensis Florenos Quadringentos, a legato Nobili Rylska Florenos Quingentos Septuaginta Quinque,\n"
            "a legato Nobilis Sienicki pro Xenodochio Florenos Quinquaginta...\n"
            "Illustris Ordinatus Venator Regni successores inscribentium seu Communitatem ad exolvendam Summam Mille Viginti quinque florenorum...\n"
            "per florenos septem a Cento census pendi...\n"
            "Inscriptiones vero Judaeorum in suo robore ad satisfactionem iuxta eorum Inscriptiones et obligationes Judaeorum conservat..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "221",
        "pagina": "fol. 108r",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Konwent Kraśnicki Kanoników Regularnych (z fol. 107v); "
            "Ordynacja Zamoyska (z fol. 107v)"
        ),
        "kategoria": "Wyrok o dziesięciny ze stawu Łęgczysk, mąkę szpitalną, browar i kolędy",
        "opis_sprawy": "Dokończenie wyroku z 1729 r.: rozstrzygnięcie w sprawie dziesięcin z ogrodów i stawu Łęgczysk, potwierdzenie dawnej ordynacji o dostarczaniu 52 korcy mąki tygodniowo ze Stróży dla szpitala ubogich (lub 200 fl. rocznie), zachowanie konwentu przy spokojnym posiadaniu browaru/winiarni bez szkody dla arendy ordynackiej, uregulowanie opłat za spowiedź wielkanocną, kolędę i pogrzeby (zakaz wymuszania nadmiernych opłat) oraz spór o łąki w Wyżnicy i Rutce (ciąg dalszy na fol. 108v).",
        "kwoty_i_podatki": "52 korce mąki lub 200 fl. ze Stróży dla szpitala",
        "transkrypcja": (
            "Exdecimatio... ex hortis vero et ex stagnario alias Łęgczysk...\n"
            "pro interesse Xenodochii ratione pendendae farinae qualibet hebdomada... Quinquaginta Duos Corecos... Ducentos florenos...\n"
            "braxatorium alias Winiarnia... in possessione ejusdem braxatorii conservat...\n"
            "Columbationes et jura S. Petri... tantum ex liberalitate acceptanda sit non vero extorquenda...\n"
            "Prata in Wyżnica et Rutki..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "222",
        "pagina": "fol. 108v",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Andrzej z Tęczyna (dawny dziedzic); "
            "Szymon Zawacki (ks. prepozyt); "
            "Andrzej Michał Cichowski (sędzia grodzki krasnostawski)"
        ),
        "kategoria": "Wyrok o łąki w Wyżnicy i cło (Theloneum) oraz zakończenie kondescencji (1729)",
        "opis_sprawy": "Dokończenie wyroku z 1729 r.: wobec braku dowodów posiadania łąk w Wyżnicy i Suchyni sąd wyznacza konwentowi termin na przedłożenie dokumentów; potwierdza prawo konwentu do poboru cła (Theloneum) od przejezdnych kupców i bydła na mocy przywileju królewskiego i panów z Tęczyna i Rabsztyna, zakazując jednak naruszania jarmarków (Foralia) i odsyłając strony z inkwizycjami do Trybunału Lubelskiego (podpisy komisarzy na fol. 109r).",
        "kwoty_i_podatki": "Cło (Theloneum) od kupców przejezdnych i bydła",
        "transkrypcja": (
            "ex Erectione Anni 1468 et visitatione 1486 Anni... Nec Conventus in planicie post aggerem...\n"
            "Quo vero spectat Theloneum quoniam per Privilegium Sacrae Regiae Maiestatis et olim Illustrissimi de Tenczyn Andreae Rabsztyński...\n"
            "Judicium circa Theloneum publicum a transeuntibus Mercatoribus tractu publico tum et a bobus...\n"
            "Foralia vero ne praetendat serio Judicium inhibet...\n"
            "Admodum Rdus Simon Zawacki Praepositus... ad Judicia Tribunalia Regni Lublinensia...\n"
            "Andreas Michael a Cichów Cichowski Tribunus Podoliae Vicecapitaneus..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "223",
        "pagina": "fol. 109r",
        "data_rok": "1729",
        "osoby_i_podmioty": (
            "Michał Trzciński (stolnik parnawski, sędzia grodzki lubelski); "
            "Andrzej Korzman (pisarz grodzki krasnostawski)"
        ),
        "kategoria": "Podpisy sędziów grodzkich pod wyrokiem kondescencyjnym (1729)",
        "opis_sprawy": "Zakończenie wyroku sądu kondescencyjnego z 1729 r. — własnoręczne podpisy sędziego grodzkiego lubelskiego Michała Trzcińskiego oraz pisarza grodzkiego krasnostawskiego Andrzeja Korzmana; pozostała część strony pusta.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "et Judex Castrensis Crasnostaviensis Michael Trzciński Dapifer Palatinatus et Judex Castrensis\n"
            "Capitanealis Lublinensis manu propria\n"
            "Andreas Korzman Notarius Castrensis Crasnostaviensis manu propria\n"
            "[Pozostała część karty pusta]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "224",
        "pagina": "fol. 109v",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Kazimierzowa Solecka (sławetna, wdowa, sprzedająca); "
            "Mikołaj Przepad (pracowity, nabywca); "
            "Marianna Młynarczykówna (żona Mikołaja Przepada); "
            "Adam Soponiak [? / Possoniak] (obecny przy sprzedaży); "
            "Ewa Soponiakowa (żona Adama)"
        ),
        "kategoria": "Rezygnacja chałupy z ogrodem przy drodze od Bramy Lubelskiej (80 zł)",
        "opis_sprawy": "Feria Tertia ante Festum Annunciationis Beatissimae Mariae Virginis Proxa 1734 — sławetna Kazimierzowa Solecka wdowa (w obecności Adama i Ewy Soponiaków [? Possoniaków], rodziców) sprzedaje chałupę z ogrodem z jednej strony drogi publicznej od Bramy Lubelskiej a wedle drogi ku łaźni żydowskiej do rzeki pracowitemu Mikołajowi Przepadowi i Maryannie Młynarczykównie małżonkom za 80 zł polskich (dokończenie na fol. 110r).",
        "kwoty_i_podatki": "80 zł polskich (cena chałupy z ogrodem przy Bramie Lubelskiej)",
        "transkrypcja": (
            "Actum Crasnicy Coram Officio Composito Jurato Crasnicensi\n"
            "Feria Tertia ante Festum Annunciationis Beatissimae Mariae Virginis Proxa 1734 Anno.\n"
            "Przed tenże Urząd Obojny przysięgły Kraśnicki personaliter stanąwszy\n"
            "Sławetna Kazimierzowa Solecka wdowa wespół z pracowitym Mikołajem Przepadem\n"
            "y Maryanną Młynarczykówną tudzież przy bytności Adama y Ewy Soponiaków [?]\n"
            "małżonków a rodziców pomienionego Mikołaja Przepada y Maryanny Młynarczykówny\n"
            "małżonków. Który to pomieniony Mikołaj Przepad ze swą małżonką kupili\n"
            "chałupę z ogrodem z jednej strony drogi publicznej ciągnącej się od Bramy\n"
            "Lubelskiej jako też wedle drogi ku łaźni żydowskiej ciągnącej się do rzeki\n"
            "którą to chałupę przedała y z ogrodem pomieniona Kazimierzowa Solecka wdowa\n"
            "pomienionym Mikołajowi Przepadowi y Maryannie Młynarczykównie za summę\n"
            "złotych polskich po gr 30 rachując w złoty ieden za złotych ośmdziesiąt do której\n"
            "chałupy y ogroda nic sobie własności nie zostawuje ani sukcessorom swym czasy\n"
            "wiecznemi przedaje z której summy pomienionych kupców swoich pomieniona..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "225",
        "pagina": "fol. 110r",
        "data_rok": "1734",
        "osoby_i_podmioty": (
            "Kazimierzowa Solecka (z fol. 109v); "
            "Wawrzyniec Pilaszkiewicz (sławetny, wójt); "
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Adam Wilczyński (sławetny, burmistrz); "
            "Szymon Marszałek (sławetny, burmistrz); "
            "Andrzej Zdybiowicz (sławetny, burmistrz); "
            "Andrzej Sadowski (sławetny, pisarz); "
            "Andrzej Gawlik (opatrzny, woźny miejski); "
            "Agnieszka Woytowiczka Tyrawska (uczciwa, żona zbiegłego męża)"
        ),
        "kategoria": "Dokończenie intromisji / Oświadczenie Agnieszki Woytowiczki Tyrawskiej",
        "opis_sprawy": "Dokończenie sprzedaży chałupy z ogrodem z fol. 109v (obecni: wójt Wawrzyniec Pilaszkiewicz, burmistrzowie Szymon Frankiewicz, Adam Wilczyński, Szymon Marszałek, Andrzej Zdybiowicz, pisarz Andrzej Sadowski, przez Andrzeja Gawlika woźnego miejskiego pod zieloną rózgą); poniżej Feria Secunda post Dominicam Passionis Proxima 1734 — uczciwa Agnieszka Woytowiczka Tyrawska stawia się przed urzędem w nieobecności męża, który zostawił ją z trojgiem małoletnich dzieci i pojechał na wyrobek, nie płacąc podymnego ani innych podatków (dokończenie na fol. 110v).",
        "kwoty_i_podatki": "Podymne i podatki miejskie (zaległości męża Tyrawskiej)",
        "transkrypcja": (
            "przedawczyni y ich sukcessorów kwituje y od wszelkich impetycyi alias długów\n"
            "gdyby się miał kto odzywać taż pomieniona Solecka deklarowała bronić\n"
            "aby bez żadnej aggrawacyi spokojnie mogli mieszkać w tej chałupie\n"
            "pomienieni kupcowie lub ich sukcessorowie teraz y na potem będący.\n"
            "Do której chałupy y ogroda dopuszcza wolnej Urzędownej Intromissyi\n"
            "y spokojnej possessyi na której Intromissyi byli Sławetni Mężowie Wa-\n"
            "wrzyniec Pilaszkiewicz Wójt, Szymon Frankiewicz, Adam Wilczyński,\n"
            "Szymon Marszałek, Andrzej Zdybiowicz Burmistrze, Andrzej Sadowski\n"
            "Pisarz którzy zeszedłszy na pomieniony grunt y chałupę według Prawa May-\n"
            "deburskiego po trzykroć obwoławszy przez Opatrznego Andrzeja Gawlika\n"
            "Woźnego Miejskiego pod Zieloną ruzgą oddali.\n"
            "Actum Crasnicy Coram Officio Advocatiali Feria Secunda\n"
            "post Dominicam Passionis Proxima 1734 Anno.\n"
            "Przed tenże Urząd personaliter stanąwszy Ucciwa Agnieszka Woy-\n"
            "towiczka Tyrawska w niebytności swego męża który z dziatkami\n"
            "trojgiem małoletniemi zostawiwszy na burkę pojechał w którym to\n"
            "żaden podymne y inne podatki..."
        ),
        "link_swa": LINK_SWA,
    },
]

all_records = prev_records + part9_records
assert len(all_records) == 225, f"Oczekiwano 225 rekordow lacznie, jest {len(all_records)}"

with open("main_data_j29_part9.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(all_records)} rekordow do main_data_j29_part9.json")
