#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 6 Jednostki 27 (skany 126-157 z 157, fol. 62r-77r + metryka końcowa, rok 1701 / 1827 / 1959).
Dopisuje 32 skany (#126-#157) do main_data_j27_part5.json -> main_data_j27_part6.json (100% jednostki).
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990213"

with open("main_data_j27_part5.json", "r", encoding="utf-8") as f:
    records = json.load(f)

assert len(records) == 125, f"Oczekiwano 125 rekordow z Partii 5, jest {len(records)}"

new_records = [
    {
        "nr_skanu": "126",
        "pagina": "fol. 62r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Sławetna Ewa Szafrankowa], [Baltazar Szafranek], [Tomasz Anczarek?], [Uczciwy Marcin Rymarczyk Wójt], [Jakub Kłopot], [Grzegorz Piskorek?]",
        "kategoria": "Dekret / Obdukcja",
        "opis_sprawy": "Dokończenie sprawy Ewy Szafrankowej (wdowy po Baltazarze Szafranku) z Tomaszem Anczarkiem? o dług i wydanie kontraktu. Sprawa Marcina Rymarczyka z Jakubem Kłopotem o szkodę w żyto przez bydło. Obdukcja ran Grzegorza Piskorka? (głowa, ręka, lewa noga, wyrwane włosy z brody). Na dole nagłówek z 29 VI 1701 (środa w oktawie śś. Piotra i Pawła).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[62.]\n"
            "...Sławetnej Ewy [Szafrankowej]... Baltazara Szafranka... Tomasza [Anczarka?]... terminum conservatur.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie z Aktów między Uczciwym Marcinem Rymarczykiem Przedmieszczaninem Wójtem... a Jakubem Kłopotem "
            "Przedmieszczaninem o szkodę w żyto przez bydło... aby zapłacił...\n\n"
            "Obdukcja [Grzegorza Piskorka?]: na głowie na ciemieniu na dłoni, lewa noga stłuczona, włosów wyrwanie w brodzie...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quarta infra Octavas Apostolorum "
            "Petri et Pauli Anno Domini Millesimo Septingentesimo Primo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "127",
        "pagina": "fol. 62v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Sławetna Cecylia Gucka wdowa], [Grzegorz Gucki], [Agnieszka Gucka], [Jan Gucki], [Jadwiga], [Marcin Rymarczyk], [Salomon?], [Szmul Żyd], [Kazimierz Maziarzyk], [Jakub Kłopot], [Jakub Warda], [Sławetna Ewa Szafrankowa], [Baltazar Szafranek], [Tomasz Anczarek?]",
        "kategoria": "Protestacja / Manifestacja / Ewikcja",
        "opis_sprawy": "Protestacja Cecylii Guckiej z córką Agnieszką przeciw Jadwidze o obelgi. Actum z 1 VII 1701: manifestacje z instancji Marcina Rymarczyka, Szmula Żyda, Kazimierza Maziarzyka i Jakuba Kłopota; ewikcja Marcina Rymarczyka przeciw Jakubowi Wardzie. Actum z 11 VII 1701: początek rozprawy Ewy Szafrankowej przeciw Tomaszowi Anczarkowi?.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[62v]\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Sławetna Cecylia Gucka niegdy Sławetnego Grzegorza Guckiego pozostała wdowa, z Agnieszką córką... "
            "przeciwko Uczciwej [Jadwidze?]...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Sexta in Vigilia Festi Visitationis "
            "Beatissimae Mariae Virginis Anno Domini Millesimo Septingentesimo Primo.\n"
            "Na Instancję Uczciwego Marcina Rymarczyka, Uczciwy [Salomon?] manifestatur.\n"
            "Ex Instantia Szmul Żyd, Kazimierz Maziarzyk, Jakub Kłopot manifestatur de diligentia...\n"
            "Videatur hoc loco Evictio facta Uczciwego Marcina Rymarczyka Wójta Przedmieścia... przeciwko Jakubowi Wardzie...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Secunda post Festum Sancti Kiliani "
            "proxima ac de decima Julii 1701.\n"
            "Na terminie dzisiejszym Sławetna Ewa Szafrankowa niegdy Sławetnego Baltazara Szafranka pozostała wdowa "
            "przeciwko Uczciwemu Tomaszowi [Anczarkowi?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "128",
        "pagina": "fol. 63r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Ewa Szafrankowa], [Tomasz Anczarek?], [Pan Tyrawski], [Uczciwy Maciej Kępa Przedmieszczanin Kraśnicki], [Uczciwy Tomasz Jayczyk?], [Wojciech Baranek? Wójt Kraśnicki], [Wojciech Kuśmierz], [Krzysztof Drozdak?], [Jakub Wardęga?]",
        "kategoria": "Dylacja / Inkwizycja",
        "opis_sprawy": "Dokończenie rozprawy Ewy Szafrankowej (z opiekunem Tyrawskim) przeciw Tomaszowi Anczarkowi?. Poniżej Actum z 18 VII 1701 (poniedziałek przed św. Marią Magdaleną): na żądanie Macieja Kępy zeznają trzej starsi świadkowie (Tomasz Jayczyk? pamiętający 70 lat wstecz służbę u wójta Wojciecha Baranka?, Krzysztof Drozdak? i Jakub Wardęga?) co do przynależności ogrodów przy Bednarczykowskim i Monarowskim oraz stodoły na Nowakówce.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[63.]\n"
            "...w przytomności Pana Tyrawskiego opiekuna... Aktorka contumax...\n\n"
            "Actum Coram Officio Composito Crasnicensi Feria Secunda Ante Festum Sanctae Mariae Magdalenae "
            "proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Na affektację Uczciwego Macieja Kępy Przedmieszczanina Kraśnickiego, Uczciwy [Tomasz Jayczyk?] "
            "tacto pectore zeznał iż pamięta od lat siedmdziesiąt służąc naówczas u niegdy [Wojciecha Baranka?] "
            "Wójta Kraśnickiego... przyjął ogród od podzamcza ciągący się koło ogrodu Bednarczykowskiego "
            "do ogrodu Monarowskiego... za Woytka Kuśmierza... karczmarzach na Staromieściu...\n"
            "2dus Testis Krzysztof [Drozdak?] też zeznał.\n"
            "3tius Testis Jakub [Wardęga?] też zeznał że tę stodołę Kępa na Nowakówce budował..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "129",
        "pagina": "fol. 63v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Wojciech Jardyk], [Tomasz Celej], [Starozakonny Pinchas Dawidowicz Arendarz Kraśnicki], [Uczciwy Stanisław Maziarzyk mieszczanin Kraśnicki], [Szymon Moszkowicz Żyd], [Uczciwy Kazimierz Maziarzyk], [Niewierny Szmul Żyd], [Leybuś], [Uczciwy Surtek]",
        "kategoria": "Dekret / Dylacja",
        "opis_sprawy": "Actum z 18 VII 1701: 1) Spór Wojciecha Jardyka z Tomaszem Celejem o znieważenie żony i parobka (dylacja inkwizycji); 2) Dekret dla arendarza Pinchasa Dawidowicza przeciw Stanisławowi Maziarzykowi o 70 zł za wódkę z spustu; 3) Sprawa Szymona Moszkowicza Żyda z Kazimierzem Maziarzykiem o 15 zł za dwa spusty wódki; 4) Sprawa Szmula Żyda z Kazimierzem Maziarzykiem; 5) Sprawa Surtka z Jardykiem o kalumnię.",
        "kwoty_i_podatki": "70 zł za wódkę; 15 zł za dwa spusty wódki",
        "transkrypcja": (
            "[63v]\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Secunda Ante Festum Sanctae Mariae "
            "Magdalenae proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "W sprawie między Uczciwym Wojciechem [Jardykiem] aktorem a Tomaszem Celejem pozwanym względem "
            "znieważenia żony aktora... datur dilatio inkwizycji.\n\n"
            "W sprawie z Aktów między Starozakonnym Pinchasem Dawidowiczem Arendarzem Kraśnickim aktorem "
            "a Uczciwym Stanisławem Maziarzykiem mieszczaninem Kraśnickim pozwanym o oddanie złotych siedmdziesiąt "
            "polskich za wódkę z spustu według regestru piątkowego... Decreti praesentis vigore.\n\n"
            "W sprawie z Aktów między Szymonem Moszkowiczem Żydem aktorem a Uczciwym Kazimierzem Maziarzykiem "
            "o summę złotych piętnaście... na Narodzenie Panny Maryi...\n"
            "Inter Szmul et Casimirum Maziarzyk... za wódkę [Leybuś]...\n"
            "W sprawie z Aktów między Uczciwym [Surtkiem] a [Jardykiem] o kalumnię... datur dilatio inkwizycji."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "130",
        "pagina": "fol. 64r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Szmul Żyd], [Kazimierz Zdeb?], [Wawrzyniec Kolanko], [Błażej Drabik?], [Joannes Smółka], [Andreas Stolarczyk], [Sławetny Pan Jan Barankowicz Podwójci], [Stefan Cieszkowic Ławnik], [Joannes Majewski Advocatus Crasnicensis], [Starozakonny Izaak Herszowicz Arendarz], [Sławetny Pan Wojciech Grzymałowski]",
        "kategoria": "Dylacja / Kontumacja / Relacja rewizji",
        "opis_sprawy": "Drobne sprawy z 18 VII 1701 (Szmul Żyd, Kazimierz Zdeb?, Wawrzyniec Kolanko vs Błażej Drabik?, kontumacja Andrzeja Stolarczyka z instancji Jana Smółki). Poniżej Actum z 19 VII 1701 (wtorek przed św. Marią Magdaleną): podwójci Jan Barankowicz i ławnik Stefan Cieszkowic z mandatu wójta Jana Majewskiego dokonują na żądanie arendarza Izaaka Herszowicza urzędowej rewizji i opisu stanu technicznego domu Wojciecha Grzymałowskiego.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[64.]\n"
            "W sprawie z Aktów między Niewiernym Szmulem Żydem...\n"
            "W sprawie z Aktów między [Fojtów?] a Kazimierzem [Zdebem?]...\n"
            "W sprawie z Aktów między Uczciwym Wawrzyńcem Kolanko a Błażejem [Drabikiem?]... datur dilatio visionis damni.\n"
            "Ex Instantia Joannis Smółka Andreas Stolarczyk Contumax primo.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Tertia Ante Festum Sanctae Mariae "
            "Magdalenae proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi w osobach swoich stanąwszy "
            "Sławetni Panowie Jan Barankowicz Podwójci, Stefan Cieszkowic Ławnik, ex mandatu Spectabilis ac Honorati "
            "Joannis Majewski Advocati Crasnicensis deputowani, uczynili relację iż na affektację Starozakonnego "
            "Izaaka Herszowicza Arendarza y Obywatela Kraśnickiego zeszli do domu Sławetnego Pana Wojciecha Grzymałowskiego... "
            "w mieście Kraśniku... w izbie piec zły, okna, dach, wrota tylne..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "131",
        "pagina": "fol. 64v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Izaak Herszowicz], [Wojciech Grzymałowski], [Honestus Sebastianus Jardyk incola Crasnicensis], [Honestus Josephus Macała Lanio Civis Crasnicensis], [Pani Gabryszewska?]",
        "kategoria": "Relacja rewizji / Protestacja",
        "opis_sprawy": "Dokończenie szczegółowej rewizji domu Wojciecha Grzymałowskiego oddanego w posesję Izaakowi Herszowiczowi (komora, okiennice, sienie, browar z kotłem i kadziami, piwnica murowana). Poniżej wpis protestacji Sebastiana Jardyka przeciw rzeźnikowi Józefowi Macale o grunt i dom z Panią Gabryszewską?.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[64v]\n"
            "...w tym budynku komora, okiennice, sienie, izba... browar (kocioł, rury, kadzie, belki, dach), "
            "piwnica murowana... Omnia debite conspecta videntur eaque pntis ad Acta ipsorum relatio.\n\n"
            "Videatur hoc loco Protestatio facta Honesti Sebastiani Jardyk incolae Crasnicensis contra Honestum "
            "Josephum Macała Laniorem Civem Crasnicensem ratione fontanationis... z Panią [Gabryszewską?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "132",
        "pagina": "fol. 65r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Albertus Jardyk Actor], [Thomas Celej], [Honestus Christophorus Srogiak? Suburbanus], [Stanisław Chmielnik?], [Jeleń parobek], [Jadwiga Jasińska służebnica Wojciecha Jardyka], [Honesta Sophia Grabkowa], [Stanisław Grabek], [Paweł Grabek]",
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Actum z 20 VII 1701 (środa przed św. Marią Magdaleną): zeznania czterech świadków (Krzysztof Srogiak?, Stanisław Chmielnik?, służebnica Jadwiga Jasińska oraz Zofia i Stanisław Grabkowie) z instancji Wojciecha Jardyka przeciw Tomaszowi Celejowi w sprawie zniewagi słownej, pobicia i parobków (Jelenia oraz Pawła Grabka).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[65.]\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quarta Ante Festum Sanctae Mariae "
            "Magdalenae proxima Anno Domini Millesimo Septingentesimo [Primo].\n"
            "Inter Jardyk et Celej. Ex Instantia Alberti Jardyk Actoris contra Thomam Celej:\n"
            "1mus Testis: Honestus Christophorus [Srogiak?] Suburbanus tacto pectore...\n"
            "2dus Testis: Stanisław [Chmielnik?] widziałem idąc do stodoły Celejowej że Wojciech Jardyk miał z parobkiem Jeleniem...\n"
            "3tius Testis: Jadwiga [Jasińska?] służebnica Wojciecha Jardyka Recognovit: we wtorek w południe szedł "
            "Tomasz Celej z miasta pijany, wołał i wyzywał różne słowa... tacto pectore.\n"
            "4tus Testis: Honesta Sophia [Grabkowa], Stanislaus Grabek Recognovit: Paweł Grabek parobek u mnie służący... "
            "Celej nie zapłacił..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "133",
        "pagina": "fol. 65v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Wojciech Jardyk], [Tomasz Celej], [Jeleń parobek], [Judaeus Izrael], [Honesta Catharina Chudkowa vidua], [Marcin Panek], [Uczciwy Tomasz Kępka], [Sławetny Pan Adam Połokowicz Burmistrz], [Sławetny Pan Jan Barankowicz Podwójci Kraśnicki], [Adam Michał Chmielowicz Pisarz Kraśnicki], [Wawrzyniec Błaszkiewicz?], [Sławetny Pan Jan Majowski Wójt Kraśnicki]",
        "kategoria": "Dekret / Inkwizycja / Relacja kryminalna",
        "opis_sprawy": "Dekret w sprawie Wojciecha Jardyka przeciw Tomaszowi Celejowi (nakaz przeprosin i zapłaty kosztów sądowych). Zeznanie wdowy Katarzyny Chudkowej z instancji Żyda Izraela o zabiciu konia Marcina Panka oraz kontumacja Marcina Panka. Odroczenie sprawy Tomasza Kępki z burmistrzem Adamem Połokowiczem. Poniżej Sub Eodem Actu: relacja podwójciego Jana Barankowicza i pisarza Adama Michała Chmielowicza o odnalezieniu zwłok z czterema ranami w studni w ogrodzie Wawrzyńca Błaszkiewicza?, spisanych przez wójta Jana Majewskiego.",
        "kwoty_i_podatki": "zakład 7 grzywien",
        "transkrypcja": (
            "[65v]\n"
            "Inter Albertum Jardyk Actorem et Thomam Celej... aby przeprosił powoda y parobka Jelenia... sub poena Officii Arbitraria.\n\n"
            "Ex Instantia Judaei Izrael: Honesta Catharina [Chudkowa?] vidua Recognovit że zabił konia Marcina Panka... tacto pectore.\n"
            "Honestus Martinus Panek ex Instantia Infidelis Izrael Contumax primo.\n"
            "Sub Eodem Actu... Contumaces... poena septem marcarum.\n"
            "Sprawa między Uczciwym Tomaszem Kępką aktorem a Sławetnym Panem Adamem Połokowiczem Burmistrzem... terminum conservatur.\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobach swoich przyszedłszy "
            "Sławetni Panowie Jan Barankowicz Podwójci Kraśnicki, Adam Michał Chmielowicz Pisarz Kraśnicki... "
            "znalazł się trup w ogrodzie [Wawrzyńca Błaszkiewicza?] w studni... cztery rany, które spisał "
            "Sławetny Pan Jan Majowski Wójt Kraśnicki."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "134",
        "pagina": "fol. 66r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Honestus Casimirus Skiba suburbanus], [Franciszek Ruskiewicz Krawiec], [Jan Majowski Wójt Kraśnicki], [Honestus Mathias Abel], [Stanisław Luterek], [Honestus Sebastianus Paluch]",
        "kategoria": "Inkwizycja nocna / Straż ogniowa",
        "opis_sprawy": "Actum z 20 VII 1701 (środa przed św. Marią Magdaleną): zeznania strażników nocnych przeciwpożarowych (Kazimierza Skiby, Macieja Abela i Sebastiana Palucha) złożone przed sądem w sprawie nocnego alarmu, krzyku «Złodzieju!» i podejrzanych osób krążących przy Bramie Lubelskiej oraz przed domem wójta Jana Majowskiego.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[66.]\n"
            "Actum Coram Officio Composito Crasnicensi Feria Quarta Pridie Festi Sanctae Mariae Magdalenae "
            "Anno Domini Millesimo Septingentesimo Primo.\n"
            "1. Testis Honestus Casimirus Skiba suburbanus: we środę na północy przed św. Marią Magdaleną będąc na straży "
            "dla przypadku ogniowego w mieście Kraśniku z krawcem Franciszkiem [Ruskiewiczem?] idąc przed domem "
            "Jana Majowskiego Wójta Kraśnickiego słyszeliśmy krzyk... Ultra nihil.\n"
            "2. Ex Instantia Eiusdem: Honestus Mathias Abel Recognovit: będąc na straży od ogniowego przy Bramie Lubelskiej "
            "słyszał hałas od Stanisława Luterka... Ultra nihil.\n"
            "3tius Testis Honestus Sebastianus Paluch Recognovit: leżąc w stodole swojej koło północy usłyszał krzyk Złodzieju!..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "135",
        "pagina": "fol. 66v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Sebastian Paluch], [Jan Wiertelak?], [Wojciech Kłopotek?], [Infidelis Jacobus Rubinowicz incola Crasnicensis], [Stanisław Ruskiewicz?], [Sławetna Ewa Szafrankowa wdowa], [Baltazar Szafranek], [Pan Stanisław Tyrawski], [Tomasz Anczarek?], [Sławetny Pan Jan Majowski Wójt], [Tomasz Matkowicz?]",
        "kategoria": "Inkwizycja nocna / Dylacja",
        "opis_sprawy": "Dokończenie zeznania Sebastiana Palucha oraz 4. świadek Żyd Jakub Rubinowicz o nocnym krzyku pod Bramą Lubelską. Poniżej Actum z 27 VII 1701 (środa nazajutrz po św. Annie): rozprawa Ewy Szafrankowej (z opiekunem Stanisławem Tyrawskim) przeciw Tomaszowi Anczarkowi? o wykupno dóbr za 300 zł oraz odroczenie sprawy wójta Jana Majowskiego z Tomaszem Matkowiczem? o szkodę w ogrodzie.",
        "kwoty_i_podatki": "300 zł (wykupno dóbr)",
        "transkrypcja": (
            "[66v]\n"
            "...[Sebastiana Palucha]... [Jana Wiertelaka?] y [Wojciecha Kłopotka?]...\n"
            "4tus Testis Infidelis Jacobus Rubinowicz incola Crasnicensis: siedząc w domu swoim słyszałem krzyk "
            "pod Bramą Lubelską... Ultra nihil sciens.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quarta in Crastino Festi Sanctae "
            "Annae Matris Anno Domini Millesimo Septingentesimo Primo.\n"
            "Na terminie dzisiejszym z przypozwania się stron przez Sławetną Ewę Szafrankową niegdy Uczciwego "
            "Baltazara Szafranka pozostałą wdowę, z asystencją Pana Stanisława Tyrawskiego opiekuna swego, "
            "przeciwko Uczciwemu Tomaszowi [Anczarkowi?] do wykupna dóbr za summę złotych trzechset... terminum conservatur.\n\n"
            "W sprawie między Sławetnym Panem Janem Majowskim Wójtem aktorem a Tomaszem [Matkowiczem?] pozwanym "
            "względem szkody w ogrodzie... datur dilatio inquisitionis, terminum conservatur."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "136",
        "pagina": "fol. 67r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Pinchas Dawidowicz Obywatel Kraśnicki], [Honestus Mathias Macała], [Tomasz Tatarzyk], [Joannes Majowski Advocatus], [Laurentius Pielaszkowicz Proconsul], [Albertus Grzymałowski Consul], [Stanislaus Jesiurkiewicz Consul], [Joannes Barankowicz Viceadvocatus], [Stephanus Cieszkowic Scabinus], [Blasius Stachowicz]",
        "kategoria": "Dekret / Protestacja / Inkwizycja",
        "opis_sprawy": "Dokończenie wpisu z 27 VII 1701 oraz sprawa Pinchasa Dawidowicza o siano i kosę. Actum z 28 VII 1701: Maciej Macała protestuje przeciw Tomaszowi Tatarzykowi o pobicie w Wilkołazie. Poniżej Actum z 29 VII 1701 przed pełnym składem sądu złożonego (J. Majowski, L. Pielaszkowicz, W. Grzymałowski, S. Jesiurkiewicz, J. Barankowicz, S. Cieszkowic): zeznanie Błażeja Stachowicza z instancji wójta Jana Majowskiego o dwóch stajach żyta.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[67.]\n"
            "Na Instancję Pinchasa Dawidowicza Obywatela Kraśnickiego...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quinta post Festum Sanctae Annae "
            "Matris proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Honestus Mathias Macała Confessus et Thomam Tatarzyk protestatur...\n\n"
            "Actum Coram Officio Composito Crasnicensi Spectabilibus ac Honoratis Joanne Majowski Advocato, "
            "Laurentio Pielaszkowicz Proconsule, Alberto Grzymałowski, Stanislao Jesiurkiewicz Consulibus, "
            "Joanne Barankowicz Viceadvocato, Stephano Cieszkowic Scabino, Feria Sexta post Festum Sanctae Annae "
            "Matris proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Ex Instantia Spectabilis Joannis Majowski Advocati. Testis: Blasius Stachowicz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "137",
        "pagina": "fol. 67v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Blasius Stachowicz], [Tomasz Matkowicz], [Uczciwy Tomasz Topór Przedmieszczanin Kraśnicki], [Sławetny Adam Połokowicz Burmistrz Kraśnicki], [Regina Połokowiczowa], [Paweł Pączek?], [Wawrzyniec Bułka?]",
        "kategoria": "Inkwizycja / Dekret",
        "opis_sprawy": "Dokończenie zeznania Błażeja Stachowicza o szkodzie Tomasza Matkowicza. Poniżej sprawa Tomasza Topora przedmieszczanina przeciw burmistrzowi Adamowi Połokowiczowi i jego żonie Reginie o niwkę gruntową na Podlesiu (między Pawłem Pączkiem? a Wawrzyńcem Bułką?) oraz rozliczenie kompromisu na sumę 475 zł i 25 zł polskich.",
        "kwoty_i_podatki": "475 zł i 25 zł polskich",
        "transkrypcja": (
            "[67v]\n"
            "...[Tomasza Matkowicza]... Ultra nihil.\n\n"
            "W sprawie z Aktów między Uczciwym Tomaszem [Toporem?] Przedmieszczaninem Kraśnickim aktorem "
            "a Sławetnym Adamem Połokowiczem Burmistrzem Kraśnickim y Reginą małżonkami pozwanymi, "
            "o niwkę gruntową na Przedmieściu Podlesiu między miedzami niegdy Pawła [Pączka?] a Wawrzyńca [Bułki?]...\n\n"
            "Sąd niniejszy Urzędu Kraśnickiego... summę złotych czterysta siedmdziesiąt y pięć polskich "
            "oraz złotych dwadzieścia pięć polskich... per medium..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "138",
        "pagina": "fol. 68r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Tomasz Topór], [Adam Połokowicz], [Zacna Ewa Szafrankowa wdowa], [Baltazar Szafrankowicz], [Stanisław Tyrawski], [Uczciwy Tomasz Anczarek?]",
        "kategoria": "Dekret / Dylacja / Protestacja",
        "opis_sprawy": "Dokończenie dekretu w sprawie Tomasza Topora z Adamem Połokowiczem. Sprawa Ewy Szafrankowej (wdowy po Baltazarze Szafrankowiczu, z opiekunem Stanisławem Tyrawskim) przeciw Tomaszowi Anczarkowi? o pokazanie praw i inwentarza (dylacja). Protestacja Stanisława Tyrawskiego przeciw Tomaszowi Anczarkowi? o kalumnię oraz wpis instygatora o karę 3 grzywien.",
        "kwoty_i_podatki": "kara 3 grzywny",
        "transkrypcja": (
            "[68.]\n"
            "...Decreti praesentis vigore.\n\n"
            "Inter Successores olim Baltasari Szafrankowicz.\n"
            "W sprawie z Aktów między Zacną Ewą niegdy Baltazara Szafrankowicza wdową w asystencji Stanisława Tyrawskiego "
            "jako opiekuna, a Uczciwym Tomaszem [Anczarkiem?] pozwanym... o pokazanie praw y inwentarza... termin zawity.\n\n"
            "Videatur hoc loco Protestatio facta per Stanislaum Tyrawski contra Thomam [Anczarek?] ratione sui calumniae...\n"
            "Na Instancję Instygatora Urzędowego... grzywien trzy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "139",
        "pagina": "fol. 68v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Sławetny Pan Wawrzyniec Pielaszkowicz Rezydent Kraśnicki], [Sławetny Stanisław Solecki Dawny Burmistrz Kraśnicki], [Gucka], [Jardyk], [Herszko Dawidowicz Żyd], [Boruch Żyd], [Honestus Thomas Anczarek], [Szafrankowa], [Tyrawski]",
        "kategoria": "Protestacja / Dylacja / Manifestacja",
        "opis_sprawy": "Actum z 1 VIII 1701 (poniedziałek po św. Piotrze w Okowach): rezydent Wawrzyniec Pielaszkowicz protestuje przeciw dawnemu burmistrzowi Stanisławowi Soleckiemu o publiczne obelgi na ulicy i próbę bicia. Poniżej Actum z 3 VIII 1701: odroczenie sprawy Guckiej z Jardykiem, kontumacja Borucha na instancję Herszka Dawidowicza, manifestacja Tomasza Anczarka w sprawie Szafrankowej oraz kontrprotestacja Stanisława Soleckiego przeciw Wawrzyńcowi Pielaszkowiczowi.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[68v]\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Secunda post Festum Sancti Petri "
            "ad Vincula Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Sławetny Pan Wawrzyniec Pielaszkowicz Rezydent Kraśnicki solennie przeciwko Sławetnemu Stanisławowi "
            "Soleckiemu Dawnemu Burmistrzowi Kraśnickiemu o zniewagę na honor ludzki y do bicia się porwanie...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quarta post Festum Sancti Petri "
            "ad Vincula proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Sprawa z Aktów między Uczciwą [Gucką] a [Jardykiem]... remittitur ob spem concordiae.\n"
            "Na Instancję Żyda Herszka Dawidowicza Obywatela Kraśnickiego Contumax Boruch.\n"
            "Manifestatur de diligentia Honestus Anczarek Thomas in causa inter Szafrankowa et Tyrawski.\n"
            "Sub Eodem Actu. Famatus Stanislaus Solecki Consul antiquus ex Instantia Famati Laurentii Pielaszkowicz "
            "ratione calumniae..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "140",
        "pagina": "fol. 69r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Stanisław Maziarek?], [Niewierny Joel Dawidowicz?], [Mikołaj Jakubowicz?], [Uczciwy Bartłomiej Mendala], [Maciej Karaś?], [Uczciwy Tomasz Jayczyk?], [Szymon Biernacki?], [Pan Matyasz Noska?]",
        "kategoria": "Protestacja / Inkwizycja",
        "opis_sprawy": "Protestacja przeciwko Joelowi Dawidowiczowi? z wzmianką Mikołaja Jakubowicza?. Poniżej zapis z 15 VIII 1701: na żądanie Bartłomieja Mendali przed wójtem zeznają świadkowie Tomasz Jayczyk? i Matyasz Noska? przeciwko Maciejowi Karasiowi? w sprawie zajścia przed jarmarkiem i w chałupie Biernackiego.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[69.]\n"
            "Sub Eodem Actu.\n"
            "Protestował się przeciwko Niewiernemu [Joelowi Dawidowiczowi?]... Mikołaja [Jakubowicza?]...\n\n"
            "Roku 1701 Dnia Sierpnia 15.\n"
            "Przyszedłszy Uczciwy Bartłomiej Mendala u Pana Wójta aby ci świadkowie zeznali przeciwko "
            "[Maciejowi Karasiowi?]:\n"
            "Pierwszy Świadek Uczciwy [Tomasz Jayczyk?] zeznał: na niedzielę przed jarmarkiem z Pielaszkowiczem "
            "y Panem Mendalą widzieli [Szymona Biernackiego?]...\n"
            "Drugi Świadek Pan Matyasz [Noska?] tak zeznał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "141",
        "pagina": "fol. 69v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Marek Zdebik?], [Kurdup], [Wojciech Skiba], [Uczciwa Zofia Rymarska?], [Jan Pielaszkowicz?]",
        "kategoria": "Protestacja i obdukcja",
        "opis_sprawy": "Trzy wpisy wójtowskie z sierpnia 1701 r.: 1) 22 VIII 1701 — Marek Zdebik? protestuje przeciw Kurdupowi; 2) 25 VIII 1701 — mieszczanin Wojciech Skiba protestuje przeciw Wojciechowi? o szkodę i zabicie; 3) 30 VIII 1701 — Zofia Rymarska? okazuje obdukcję ran pobicia (lewy bok, ręka, głowa), oskarżając Jana Pielaszkowicza?.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[69v]\n"
            "Roku 1701 Dnia Sierpnia 22.\n"
            "Przyszedłszy do Sławetnego Pana Wójta Uczciwy [Marek Zdebik?] protestował się na Kurdupa...\n\n"
            "Item dnia Sierpnia 25 w niedzielę: [Wojciech Skiba] mieszczanin protestował się przeciwko Uczciwemu Wojciechowi...\n\n"
            "Roku 1701 Dnia 30 Sierpnia.\n"
            "Przyszedłszy u Pana Wójta... Uczciwa [Zofia Rymarska?] pokazała obdukcję ran: na lewej stronie w boku, "
            "na ręce, w głowie... [Jana Pielaszkowicza?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "142",
        "pagina": "fol. 70r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Zofia Rymarska?], [Joannes Majowski Advocatus], [Laurentius Pielaszkowicz Proconsul], [Stanislaus Solecki Consul], [Stephanus Cieszkowic Scabinus], [Adamus Chmielowicz Notarius], [Albertus Boszkiewicz Scabinus], [Mathias Kępa], [Joannes Rycerski?], [Stanisław Makowski?], [Jakub Górka mularz], [Mikołaj Pełka], [Wojciech Pełka], [Maryna Pełkowa], [Wojciech Kowal Obywatel Kraśnicki]",
        "kategoria": "Obdukcja / Zabójstwo (wizja zwłok)",
        "opis_sprawy": "Dokończenie obdukcji ran Zofii Rymarskiej?. Poniżej Actum z 29 VIII 1701 przed pełnym składem sądu złożonego (J. Majowski, L. Pielaszkowicz, S. Solecki, S. Cieszkowic, A. Chmielowicz, W. Boszkiewicz): z instancji Macieja Kępy, Jana Rycerskiego?, Stanisława Makowskiego? i mularza Jakuba Górki obdukcja zwłok 30-letniego Mikołaja Pełki (syna Wojciecha i Maryny), zamordowanego przez obywatela kraśnickiego Wojciecha Kowala.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[70.]\n"
            "...[Zofii Rymarskiej?]... na lewej stronie, w włosach wyrwanych...\n\n"
            "Actum Coram Officio Composito praesentibus Spectabilibus ac Honoratis Joanne Majowski Advocato, "
            "Laurentio Pielaszkowicz Proconsule, Stanislao Solecki antiquo Consule, Stephano Cieszkowic Scabino, "
            "Adamo Chmielowicz Notario, Alberto Boszkiewicz, Feria Tertia post Festum Sancti Bartolomaei Apostoli "
            "proxima Die Vigesima Nona Augusti Millesimo Septingentesimo Primo.\n"
            "Ex Instantia Mathiae Kępy, Joannis [Rycerski?], Stanislai [Makowski?], Jakuba Górki Mularza: "
            "Ciało Mikołaja Pełki niegdy Wojciecha y Maryny małżonków spłodzonego syna w lat trzydzieści "
            "przez Wojciecha Kowala Obywatela Kraśnickiego zamordowanego, jako obdukcja opiewa: "
            "naprzód Sławetni Panowie Stefan Cieszkowic..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "143",
        "pagina": "fol. 70v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Stefan Cieszkowic], [Wojciech Boszkiewicz], [Mikołaj Pełka], [Maciej Łukasik?], [Józef Macała Rzeźnik Kraśnicki], [Kazimierz Maziarzyk rzeźnik Kraśnicki]",
        "kategoria": "Zabójstwo (wizja zwłok) / Protestacja i obdukcja",
        "opis_sprawy": "Dokończenie obdukcji zwłok Mikołaja Pełki przez ławników Stefana Cieszkowica i Wojciecha Boszkiewicza. Wpis z 5 IX 1701: obdukcja ran nad kolanem i na ręce z oskarżeniem rzeźnika Macały. Poniżej Actum z 9 IX 1701 (piątek nazajutrz po Narodzeniu NMP): rzeźnik Józef Macała protestuje przeciw rzeźnikowi Kazimierzowi Maziarzykowi o pobicie w drodze na jarmark.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[70v]\n"
            "...Wojciech Boszkiewicz... po lewej ręce... zmarł dla... protestatur.\n\n"
            "Roku 1701 Dnia Września 5.\n"
            "Przyszedłszy przed Urzędem Sławetnego Pana Wójta... rany nad kolanem y na ręce... nikomu nie daję winy "
            "tylko Macale Rzeźnikowi.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Sexta in Crastino Festi Nativitatis "
            "Beatissimae Mariae Virginis Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Uczciwy Józef Macała Rzeźnik Kraśnicki solennie z wielkim żalem protestował się przeciwko Uczciwemu "
            "Kazimierzowi Maziarzykowi Rzeźnikowi Kraśnickiemu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "144",
        "pagina": "fol. 71r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Józef Macała], [Kazimierz Maziarzyk], [Krystyna Gucka?], [Marcin Surtek?], [Jan Barankowicz Podwójci Kraśnicki], [Wojciech Grzymałowski Burmistrz], [Adam Michał Chmielowicz Pisarz], [Wojciech Piasecki? Wójt Przedmieścia], [Uczciwy Augustyn Pielaszkowicz mieszczanin Kraśnicki], [Maryna Pielaszkowiczowa z Prokopków], [Wawrzyniec Prokopek], [Agnieszka Łukasikowa?], [Maciej Prokopek Przedmieszczanin Kraśnicki]",
        "kategoria": "Obdukcja / Komplanacja spadkowa",
        "opis_sprawy": "Dokończenie obdukcji Józefa Macały przeciw Kazimierzowi Maziarzykowi. Wpis z 14 IX 1701: Krystyna Gucka? skarży się na pobicie w głowę przez Marcina Surtka?. Wpis z 24 IX 1701 przed urzędnikami (J. Barankowicz, W. Grzymałowski, A. M. Chmielowicz, W. Piasecki?): początek ugody spadkowej między Augustynem Pielaszkowiczem i jego żoną Maryną (córką Wawrzyńca Prokopka i Agnieszki Łukasikowej?) a jej bratem Maciejem Prokopkiem.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[71.]\n"
            "...krew pod okiem lewym... Offerens se.\n\n"
            "Roku 1701 Dnia Września 14.\n"
            "Przyszedłszy do Sławetnego Pana Wójta [Krystyna Gucka?] o pobicie na lewej stronie głowy... "
            "nikomu nie daję winy tylko jednemu Marcinowi [Surtkowi?].\n\n"
            "Roku 1701 Dnia Września 24.\n"
            "Za wolą Sławetnego Pana Wójta Kraśnickiego y Urzędu... Sławetni Panowie Jan Barankowicz Podwójci Kraśnicki, "
            "Wojciech Grzymałowski Burmistrz, Adam Michał Chmielowicz Pisarz, [Wojciech Piasecki?] Wójt Przedmieścia... "
            "stanęła pewna komplanacja między Uczciwym Augustynem Pielaszkowiczem mieszczaninem Kraśnickim y Maryną "
            "niegdy Uczciwego Wawrzyńca [Prokopka?] Przedmieszczanina Kraśnickiego z niegdy Uczciwej Agnieszki [Łukasikowej?] "
            "zrodzoną córką, a [Maciejem Prokopkiem?] Przedmieszczaninem Kraśnickim bratem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "145",
        "pagina": "fol. 71v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Wawrzyniec Prokopek], [Maciej Prokopek], [Maryna Pielaszkowiczowa], [Augustyn Pielaszkowicz], [Wojciech Szlachetka Wójt Przedmieścia], [Stanisław Jesiurkiewicz Burmistrz Kraśnicki], [Mathias Stalmachowicz], [Laurentius?]",
        "kategoria": "Komplanacja spadkowa / Inkwizycja",
        "opis_sprawy": "Dokończenie ugody spadkowej Prokopków (Maciej Prokopek zobowiązuje się zapłacić siostrze Marynie i Augustynowi Pielaszkowiczowi 32 zł w trzech ratach: 10 zł na Trzech Króli, 10 zł na Kwietną Niedzielę i 12 zł na Wniebowzięcie NMP 1702 r., wobec wójta przedmieścia Wojciecha Szlachetki i burmistrza Stanisława Jesiurkiewicza). Poniżej Actum z 23 IX 1701: początek zeznań świadka z instancji Macieja Stalmachowicza.",
        "kwoty_i_podatki": "32 zł w 3 ratach (10 zł, 10 zł, 12 zł)",
        "transkrypcja": (
            "[71v]\n"
            "...niegdy Wawrzyńca [Prokopka?]... aby pomieniony [Maciej Prokopek] brat... Marynie Pielaszkowiczowej "
            "oddał złotych trzydzieści dwa: pierwszą ratę złotych dziesięć na święto Trzech Króli, drugą ratę złotych "
            "dziesięć na Kwietną Niedzielę, trzecią y ostatnią ratę złotych dwanaście na święto Wniebowzięcia Panny Maryi "
            "roku przyszłego 1702... przy bytności Wójta Przedmiejskiego Wojciecha Szlachetki, Stanisława Jesiurkiewicza "
            "Burmistrza Kraśnickiego... Connotatur.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Sexta post Festum Sancti Matthaei "
            "Apostoli et Evangelistae proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "1mus Testis Ex Instantia Mathiae [Stalmachowicz?] Socii: [Laurentius?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "146",
        "pagina": "fol. 72r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Maciej Stalmachowicz], [Starozakonny Izrael Żyd Obywatel Kraśnicki], [Uczciwy Józef Macała], [Honestus Michael Kopećka Actor], [Honestus Sebastianus Podzonek], [Infidelis Eyzyk? Żyd], [Maciej Długopolski]",
        "kategoria": "Inkwizycja / Dylacja",
        "opis_sprawy": "Dokończenie zeznania z instancji Macieja Stalmachowicza (zajście w karczmie u Żyda). Sprawa Izraela Żyda przeciw Józefowi Macale o 8 zł i wóz (dylacja inkwizycji). Sprawa Michała Kopećki przeciw Sebastianowi Podzonkowi o szkody i zniewagę (dylacja inkwizycji). Zeznanie Żyda Eyzyka? o pijanym Macieju Długopolskim tańczącym u Żyda.",
        "kwoty_i_podatki": "8 zł (Izrael vs Macała)",
        "transkrypcja": (
            "[72.]\n"
            "...w domu [Żyda] przy biesiadzie... Ultra nihil sciens.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie z Aktów między Starozakonnym Izraelem Żydem Obywatelem Kraśnickim aktorem a Uczciwym "
            "Józefem Macałą o pewne złotych ośm... datur dilatio inkwizycji, terminum conservatur peremptorius.\n\n"
            "Inter Honestum Michaelem [Kopećka] Actorem et Honestum Sebastianum [Podzonek] ratione damni et confusionis... "
            "datur dilatio inkwizycji, terminum conservatur peremptorius.\n\n"
            "Ex Instantia [Stalmachowicz?]: Infidelis [Eyzyk?] Recognovit: w niedzielę niedawno przeszłą u Żyda... "
            "Maciej Długopolski począł tańcować pijany..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "147",
        "pagina": "fol. 72v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Krzysztof Sierotka?], [Anna Gucka?], [Jakub Sierotka?], [Kucharz Nowy Klasztorny], [Marina Łukasikowa?], [Uczciwy Paweł Rymarczyk Przedmieszczanin Kraśnicki], [Uczciwy Jakub Wojtalowicz? kucharz klasztorny]",
        "kategoria": "Inkwizycja / Protestacja i obdukcja",
        "opis_sprawy": "Zeznania świadków (Anny Guckiej? i Mariny Łukasikowej?) w sprawie pobicia na rynku przez kucharza klasztornego z instancji Krzysztofa Sierotki?. Poniżej Actum z 28 IX 1701 (środa przed św. Michałem): Paweł Rymarczyk protestuje przeciw Jakubowi Wojtalowiczowi? kucharzowi klasztornemu o pobicie w drodze z miasta (z obdukcją ran na karku, za uchem, na ręce i plecach).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[72v]\n"
            "1. Ex Instantia Christophori [Sierotka?]: [Anna Gucka?] Recognovit: będąc w mieście u Żyda na Rynku... "
            "przyszli kucharz klasztorny... Jakub [Sierotka?]... kucharz rąbnął... tacto pectore Recognovit.\n"
            "2. Ex Instantia [Mathiae?]: [Marina Łukasikowa?] Recognovit że żadnej rzeczy nie widziała...\n\n"
            "Sub Actu Feria Quarta Ante Festum Sancti Michaelis Archangeli Anno Domini 1701.\n"
            "Do Urzędu y Akt niniejszych w osobie swojej przyszedłszy Uczciwy Paweł Rymarczyk Przedmieszczanin Kraśnicki "
            "solennie z wielkim żalem protestował się przeciwko Uczciwemu Jakubowi [Wojtalowiczowi?] kucharzowi "
            "klasztoru tutejszego, iż ten wczorajszego dnia idącego z miasta pobił... na karku y za uchem lewym, "
            "na ręce lewej, w plecy y boku..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "148",
        "pagina": "fol. 73r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Paweł Rymarczyk], [Jakub kucharz], [Uczciwy Kazimierz Kołtuński? mieszczanin Kraśnicki], [Starozakonny Izaak Dawidowicz Obywatel Kraśnicki], [Uczciwy Tomasz Nowacki mieszczanin Kraśnicki], [Uczciwa Zofia Kopytkowa?]",
        "kategoria": "Obdukcja / Oblig",
        "opis_sprawy": "Dokończenie obdukcji ran Pawła Rymarczyka przeciw kucharzowi Jakubowi. Poniżej Actum z 26 IX 1701 (poniedziałek przed św. Michałem): Kazimierz Kołtuński? zeznaje dług 60 zł wobec Izaaka Dawidowicza płatny na św. Tomasza. Następnie Tomasz Nowacki zeznaje dług 4 zł 20 gr wobec Zofii Kopytkowej? oraz 45 zł wobec Izaaka Dawidowicza (podpis † Tomasz Nowacki).",
        "kwoty_i_podatki": "60 zł; 4 zł 20 gr; 45 zł",
        "transkrypcja": (
            "[73.]\n"
            "...Jakub kucharz... Offerens se.\n\n"
            "Sub Eodem Actu Feria Secunda Ante Festum Sancti Michaelis Anno Domini 1701.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi w osobie swojej stanąwszy "
            "Uczciwy Kazimierz [Kołtuński?] mieszczanin Kraśnicki... Starozakonnemu Izaakowi Dawidowiczowi "
            "Obywatelowi Kraśnickiemu złotych polskich sześćdziesiąt... oddać na dzień świętego Tomasza Apostoła.\n\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami niniejszymi w osobie swojej stanąwszy Uczciwy Tomasz Nowacki mieszczanin Kraśnicki "
            "zeznał iż Uczciwej [Zofiej Kopytkowej?] winien długu złotych polskich cztery y groszy dwadzieścia, "
            "a Izaakowi Dawidowiczowi złotych polskich czterdzieści y pięć... † Tomasz Nowacki."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "149",
        "pagina": "fol. 73v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Starozakonny Izrael Chajmowicz], [Uczciwy Józef Macała Rzeźnik Kraśnicki], [Michał Kopećka], [Sebastian Podzonek], [Uczciwy Błażej Stalmachowicz], [Gucka], [Honestus Stanislaus Bartoszek Sutor], [Honesta Marina Wawrzynkówna?], [Wojciech Auryłko], [Krzysztof Świeczek?], [Matyasz Stalmachowicz]",
        "kategoria": "Manifestacja / Dylacja / Inkwizycja",
        "opis_sprawy": "Manifestacja Izraela Chajmowicza przeciw rzeźnikowi Józefowi Macale. Odroczenie sprawy Michała Kopećki z Sebastianem Podzonkiem o płot w ogrodzie. Manifestacja Błażeja Stalmachowicza. Zeznanie Mariny Wawrzynkówny? (żony Wojciecha Auryłki) z instancji szewca Stanisława Bartoszka o uderzeniu laską dębową przez Macieja Stalmachowicza. Na dole nagłówek z 29 IX 1701 (środa w dzień św. Michała).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[73v]\n"
            "Sub Eodem Actu.\n"
            "Starozakonny Izrael Chajmowicz przeciwko Uczciwemu Józefowi Macale Rzeźnikowi Kraśnickiemu manifestatur ratione damni...\n\n"
            "Między Michałem Kopećką Przedmieszczaninem Kraśnickim a Sebastianem [Podzonkiem] o płot w ogrodzie... "
            "terminum conservatur peremptorius.\n\n"
            "Sub Eodem Actu.\n"
            "Uczciwy Błażej Stalmachowicz... manifestował się...\n\n"
            "Ex Instantia Honesti Stanislai Bartoszka Sutoris: Honesta Marina [Wawrzynkówna?] Uczciwego Wojciecha "
            "Auryłki Przedmieszczanina Kraśnickiego małżonka Recognovit: w niedzielę przeszłą w sieni u Żyda... "
            "Matyasz Stalmachowicz uderzył laską dębową dwa razy...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quarta In Die Festi Sancti Michaelis "
            "Archangeli A.D. 1701."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "150",
        "pagina": "fol. 74r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Honestus Michael Kopećka Suburbanus Crasnicensis], [Stanisław Lis?], [Sebastian Podzonek], [Izrael Żyd], [Infidelis Berek Moszkowicz], [Józef Macała Rzeźnik]",
        "kategoria": "Inkwizycja / Dekret",
        "opis_sprawy": "Zeznanie Stanisława Lisa? z instancji Michała Kopećki o wyrywaniu marchwi w jego ogrodzie przez Sebastiana Podzonka z żoną. Zeznanie Berka Moszkowicza z instancji Izraela Żyda o rzuceniu polanem i szarpaniu za brodę przed chałupą rzeźnika Józefa Macały. Poniżej początek dekretu w sprawie Michała Kopećki przeciw Sebastianowi Podzonkowi.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[74.]\n"
            "Ex Instantia Honesti Michaelis Kopećka Suburbani Crasnicensis: 1. Testis [Stanisław Lis?] Recognovit: "
            "w poniedziałek niedawno przeszły idąc w pole widziałem że Sebastian Podzonek z żoną wyrywał marchew "
            "w ogrodzie Michała Kopećki... tacto pectore Recognovit.\n\n"
            "Sub Eodem Actu Ex Instantia Izraelis: Infidelis Berek Moszkowicz Recognovit: będąc po potrzebie u Macały "
            "Rzeźnika konia najmując od tegoż Izraela Żyda... przyszedł przed chałupę Macałową... rzucił na niego polano... "
            "Ultra nihil Recognovit.\n\n"
            "W sprawie z Aktów między Uczciwym Michałem Kopećką Przedmieszczaninem Kraśnickim aktorem a Sebastianem "
            "Podzonkiem pozwanym z matką..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "151",
        "pagina": "fol. 74v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Michał Kopećka], [Sebastian Podzonek], [Starozakonny Izrael Obywatel Kraśnicki], [Józef Macała Rzeźnik], [Berek Moszkowicz]",
        "kategoria": "Dekret / Apelacja",
        "opis_sprawy": "Dokończenie dekretu w sprawie Michała Kopećki z Sebastianem Podzonkiem (zapłata 3 grzywien i przeproszenie). Poniżej Sub Eodem Actu: dekret w sprawie Żyda Izraela przeciw rzeźnikowi Józefowi Macale o zniewagę i pobicie — sąd skazuje Macałę na 4 grzywny na Bractwo Różańcowe przy kościele oraz 3 dni aresztu; pozwany apeluje do sądów burmistrzowskich i radzieckich.",
        "kwoty_i_podatki": "3 grzywny; 4 grzywny na Bractwo Różańcowe",
        "transkrypcja": (
            "[74v]\n"
            "...[Sebastiana Podzonka]... grzywien trzy... przeproszenie...\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie z Aktów między Starozakonnym Izraelem Obywatelem Kraśnickim o zniewagę a zadanie rany "
            "aktorem a Józefem Macałą Rzeźnikiem pozwanym... Sąd niniejszy nakazuje aby pozwany dał do kościoła tutejszego "
            "do Bractwa Różańcowego grzywien cztery y trzy na Bractwo... aby go o trzy dni na więzieniu chowano. "
            "Decreti praesentis vigore. Od którego dekretu appellował pozwany do Sądów tutejszych Burmistrzowskich "
            "y Radzieckich Kraśnickich."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "152",
        "pagina": "fol. 75r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Józef Macała], [Izrael Żyd], [Krzysztof Sierotka?], [Maciej Stalmachowicz], [Mucha Żyd], [Posoniak], [Adam Michał Chmielowicz Pisarz], [Wojciech Boszkiewicz Ławnik], [Uczciwy Wojciech Szlachetka Przedmieszczanin Kraśnicki], [Tomasz Zdeb], [Uczciwy Sebastian Skiba?], [Niewierny Hychiel]",
        "kategoria": "Dekret / Relacja wizji / Submisja",
        "opis_sprawy": "Dokończenie apelacji Józefa Macały. Dekret w sprawie Krzysztofa Sierotki? przeciw Maciejowi Stalmachowiczowi o pobicie (przysięga powoda, zapłata 8 zł). Kontumacja z instancji Żyda Muchy i Posoniaka. Actum z 30 IX 1701: relacja pisarza A. M. Chmielowicza i ławnika W. Boszkiewicza z oględzin szkody w potrawie Wojciecha Szlachetki przez konie Tomasza Zdeba (oszacowanej na 2 zł). Submisja Sebastiana Skiby? na 8 zł dla Żyda Hychla.",
        "kwoty_i_podatki": "8 zł (Stalmachowicz); 2 zł szkody; 8 zł (Skiba dla Hychla)",
        "transkrypcja": (
            "[75.]\n"
            "...de damnis et his expensis.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie z Aktów między Krzysztofem [Sierotką?] aktorem a Uczciwym Maciejem Stalmachowiczem... "
            "aby Stalmachowicz dał złotych ośm y koszta prawne...\n"
            "Ex Instantia Judaei Mucha et Posoniak Contumax.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Sexta in Crastino Festi Sancti "
            "Michaelis Archangeli Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych w osobach swoich przyszedłszy Sławetni Panowie Adam Michał Chmielowicz "
            "Pisarz Miasta Kraśnika, Wojciech Boszkiewicz Ławnik... na affektację Uczciwego Wojciecha Szlachetki "
            "Przedmieszczanina Kraśnickiego... na wizję szkody w potrawie przez Uczciwego Tomasza Zdeba sąsiada jego "
            "konie... na złotych dwa... de quo pntis relatio.\n\n"
            "Sub Eodem Actu. Submittował się Uczciwy Sebastian [Skiba?] Niewiernemu Hychlowi złotych ośm oddać..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "153",
        "pagina": "fol. 75v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Bartłomiej Mendala], [Maciej Kraś?], [Katarzyna Kotarska?], [Maryna wdowa], [Tomasz Matkowicz?], [Panowie Tyrawscy], [Uczciwy Maciej Kępa], [Uczciwy Adam Ciężki?], [Paweł Boranek?]",
        "kategoria": "Dylacja / Protestacja i obdukcja",
        "opis_sprawy": "Odroczenie sprawy Bartłomieja Mendali z Maciejem Krasiem? o ukopanie w miedzy oraz Katarzyny Kotarskiej? z Tomaszem Matkowiczem? o szkodę w ogrodzie Panów Tyrawskich. Poniżej Actum z 3 X 1701 (poniedziałek przed św. Franciszkiem): Maciej Kępa protestuje przeciw Adamowi Ciężkiemu? i Pawłowi Borankowi? o pobicie w polu przy oraniu (obdukcja ran na policzku, dłoni i nodze).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[75v]\n"
            "Sub Eodem Actu.\n"
            "W sprawie z Aktów między Uczciwym Bartłomiejem Mendalą aktorem a Maciejem [Krasiem?] sąsiadem "
            "o szkodę w ogrodzie... terminum conservatur pro Feria Quarta proxime ventura.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie z Aktów między Uczciwą [Katarzyną Kotarską?] z jednej a Tomaszem [Matkowiczem?] "
            "o szkodę w ogrodzie y sadzie Panów Tyrawskich... datur dilatio inquisitionis.\n\n"
            "Actum Coram Officio Feria Secunda Ante Festum Sancti Francisci Confessoris proxima Anno Domini "
            "Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych w osobie swojej przyszedłszy Uczciwy Maciej Kępa "
            "żałośnie protestował się przeciwko Uczciwemu Adamowi [Ciężkiemu?] y Pawłowi [Borankowi?] o pobicie w polu... "
            "na policzku gęby prawej siniec krwawy, na dłoni, na nodze..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "154",
        "pagina": "fol. 76r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Maciej Kępa], [Jakub Budka?], [Uczciwy Szymon Kępa? Obywatel Kraśnicki]",
        "kategoria": "Protestacja i obdukcja",
        "opis_sprawy": "Dokończenie obdukcji ran Macieja Kępy. Poniżej Actum z 3 X 1701 (poniedziałek w wigilię św. Franciszka): Maciej Kępa w imieniu pobitego sługi swego Jakuba Budki? protestuje przeciwko Szymonowi Kępie? o pobicie sługi na drodze (szczegółowa obdukcja ran na łopatce, lewym boku, krzyżach, biodrze, prawej nodze i głowie).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[76.]\n"
            "...Offerens se pro Violentia Jure mediante vindicaturum velle.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Secunda Pridie Festi Sancti Francisci "
            "Confessoris Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Uczciwy Maciej Kępa Przedmieszczanin Kraśnicki... dla pobicia niejakiego Jakuba [Budki?] sługi swego... "
            "solennie protestował się przeciwko Uczciwemu Szymonowi [Kępie?] Obywatelowi Kraśnickiemu... "
            "na lewej stronie na łopatce raz krwawy, na boku lewym raz krwawy na trzy członki, na krzyżach, "
            "na prawej nodze, na głowie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "155",
        "pagina": "fol. 76v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Sławetny Pan Wojciech Boszkiewicz Ławnik Kraśnicki], [Uczciwy Jan Grymuza Mieszczanin Kraśnicki], [Bartłomiej Mendala], [Wojciech Sokołowicz?], [Marcin Zdeb?]",
        "kategoria": "Protestacja / Inkwizycja",
        "opis_sprawy": "Protestacja ławnika Wojciecha Boszkiewicza przeciw Janowi Grymuzie o budowę szopy na pogorzelisku i niedopuszczenie do placu; równolegle kontrprotestacja Jana Grymuzy przeciw Wojciechowi Boszkiewiczowi. Poniżej Actum z 5 X 1701 (środa nazajutrz po św. Franciszku): zeznanie Wojciecha Sokołowicza? z instancji Bartłomieja Mendali o wjechaniu wozem przed miedzę po żniwach (ostatni wpis protokołów z 1701 r.).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[76v]\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Sławetny Pan Wojciech Boszkiewicz Ławnik Kraśnicki solennie protestował się przeciwko Uczciwemu "
            "Janowi Grymuzie Mieszczaninowi Kraśnickiemu... na miejscu pogorzeliska...\n\n"
            "Videatur hoc loco protestatio facta et Joannis Grymuza Civis Crasnicensis contra Albertum Boszkiewicz Scabinum...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quarta in Crastino Festi Sancti "
            "Francisci Confessoris A.D. 1701.\n"
            "Ex Instantia Bartłomieja Mendala: 1. Testis [Albertus Sokołowicz?] Recognovit: "
            "rano po żniwach gospodarskich [Marcina Zdeba?] widziałem wozem przed miedzę..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "156",
        "pagina": "fol. 77r",
        "data_rok": "1827",
        "osoby_i_podmioty": "[Doliński? Sędzia Pokoju Powiatu Kraśnickiego]",
        "kategoria": "Metryka urzędowa / Poświadczenie (1827 r.)",
        "opis_sprawy": "Karta poświadczeniowa Sądu Pokoju Powiatu Kraśnickiego z 10 X 1827 r. (na mocy reskryptu Trybunału Cywilnego Województwa Lubelskiego z 14 VII 1827 r., nr 3076), stwierdzająca stan zachowania księgi (76 kart, brak początku i końca, nadbutwiałe brzegi, oprawa w tekturkę) z podpisem sędziego pokoju Dolińskiego? i odciskiem pieczęci.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[77]\n"
            "Niniejsza Księga Akt Miasta Kraśnika Dekreta, Intromissye, Manifesta od Roku 1700 do 1701 Obejmująca, "
            "liczbę od Karty 1. do 76. włącznie oznaczoną — z tem nadmienieniem ani początku ani końca nie ma, "
            "jest nadbutwiała, brzegi y na rogach karty uszkodzone — w tekturkę oprawna — "
            "Co wskutek polecenia Wyż: Trybunału Cyw: Województwa Lubelskiego z daty 14 Lipca 1827 Nr 3076 "
            "przy podpisaniu y zatwierdzeniu pieczęci Sądu Pokoju Powiatu Kraśnickiego dopełniono.\n"
            "Dan na Posiedzeniu dnia 10 Pazd: 827 [10 X 1827]\n"
            "[Doliński? / Dolnicki?] SP [Sędzia Pokoju]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "157",
        "pagina": "Metryka końcowa",
        "data_rok": "1959",
        "osoby_i_podmioty": "[Brak podmiotów osobowych — metryka mikrofilmu WAP Lublin]",
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": "Karta końcowa mikrofilmu nr 110360 Wojewódzkiego Archiwum Państwowego w Lublinie (Akta Miasta Kraśnika, nr tomu 11), sporządzona w Laboratorium Mikrofilmowym Archiwum Dokumentacji Mechanicznej dnia 11 IX 1959 r.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 11\n"
            "NR MIKROFILMU 110360\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\n"
            "Koniec\n"
            "DN. 11 M-C 9 ROK 1959 r."
        ),
        "link_swa": LINK_SWA,
    },
]

records.extend(new_records)
assert len(records) == 157, f"Oczekiwano 157 rekordow, jest {len(records)}"

with open("main_data_j27_part6.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"OK: Zapisano {len(records)} rekordow do main_data_j27_part6.json")
