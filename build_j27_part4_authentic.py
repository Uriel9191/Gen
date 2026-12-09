#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 4 Jednostki 27 (skany 76-100 z 157, fol. 37r-49r, rok 1701).
Dopisuje 25 skanow (#76-#100) do main_data_j27_part3.json -> main_data_j27_part4.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990213"

with open("main_data_j27_part3.json", "r", encoding="utf-8") as f:
    records = json.load(f)

assert len(records) == 75, f"Oczekiwano 75 rekordow z Partii 3, jest {len(records)}"

new_records = [
    {
        "nr_skanu": "76",
        "pagina": "fol. 37r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Anna Pelaszyńska? / Peleszyna], [Ewa Bębenkowa?], [Katarzyna Grzegorzowa], [Maryna Grzegorzowa], [Uczciwy Sebastian Łopatka], [Zofia Łopatkowa], [Jan Łopatka], [Sławetny Pan Stanisław Solecki], [Sławetny Pan Jan Barankowicz], [Bartłomiej Piasecki], [Stanisław Jesiurkiewicz Burmistrz], [Wojciech Piasecki], [Tomasz Kępka], [Wawrzyniec Auryłko?]",
        "kategoria": "Komplanacja / Ugoda",
        "opis_sprawy": "Ciąg dalszy wpisu z 12 IV 1701 r.: spadkobiercy (Anna Pelaszyńska, Ewa Bębenkowa, Katarzyna i Maryna Grzegorzowe) zawierają ugodę z Sebastianem Łopatką i jego żoną Zofią o ćwierć roli i chałupę na Przedmieściu Polesie (według zapisu z 1664 r. po Janie Łopatce, między miedzami S. Soleckiego, J. Barankowicza i B. Piaseckiego) za 35 zł polskich, przy udziale przyjaciół S. Jesiurkiewicza, S. Soleckiego, W. Piaseckiego, T. Kępki i W. Auryłki.",
        "kwoty_i_podatki": "35 zł polskich",
        "transkrypcja": (
            "[fol. 37r]\n"
            "...Septingentesimo Primo.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi w osobach swoich "
            "stanąwszy Uczciwa [Anna Pelaszyńska?], [Ewa Bębenkowa?], Katarzyna Grzegorzowa wdowa, Maryna Grzegorzowa małżonka... "
            "z jednej, a Uczciwy Sebastian Łopatka Przedmieszczanin Kraśnicki y Zofia małżonkowie z drugiej strony, "
            "jasnie, jawnie, dobrowolnie zeznali... odwołując się do zapisu... "
            "Coram Judicio Advocatiali et Scabinali Crasnicensi Feria Quarta post Festum Sanctae Dorotheae "
            "Virginis et Martyris proxima Anno Domini Millesimo Sexcentesimo Sexagesimo Quarto... "
            "Jana Łopatki brata swego rodzonego y Zofiej małżonków... na Przedmieściu Polesie nazwanym... "
            "ćwierć roli y chałupa na tym gruncie będąca między miedzami z jednej Sławetnego Pana Stanisława Soleckiego "
            "Radcy Dawnego Kraśnickiego, a z drugiej Sławetnego Pana Jana Barankowicza Podwójciego Kraśnickiego "
            "y Bartłomieja Piaseckiego... przy przyjaciołach: Sławetnym Panu Stanisławie Jesiurkiewiczu Burmistrzu, "
            "Stanisławie Soleckim Radcy, [Marynie Jurskiej?], Wojciechu Piaseckim, Tomaszu Kępce, Wawrzyńcu [Auryłku?]... "
            "za złotych trzydzieści y pięć polskich..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "77",
        "pagina": "fol. 37v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Sebastian Łopatka], [Wdowa Maryna Dzierlatczyna], [Jakub Dzierlatka], [Kasper Sawka?], [Uczciwy Andrzej Panek], [Zofia Pankowa], [Tomasz Zdebik Przedmieszczanin Kraśnicki]",
        "kategoria": "Komplanacja / Kontrakt kupna-sprzedaży",
        "opis_sprawy": "Zakończenie ugody spadkowej z Sebastianem Łopatką (kompromis pod wadium 3 grzywien i prawo dożywotniego mieszkania w połowie domu). Poniżej Sub Eodem Actu: wdowa Maryna Dzierlatczyna (po Jakubie Dzierlatce, z bratem Kasprem Sawką?) sprzedaje z biedy ogród z chałupką na Przedmieściu Za Bramą Lubelską (przy Tomaszu Zdebiku i drodze zaklikowskiej) Andrzejowi i Zofii Pankom za 30 zł.",
        "kwoty_i_podatki": "zakład 3 grzywny; sprzedaż za 30 zł polskich",
        "transkrypcja": (
            "[37v]\n"
            "...do roku 1701... na osobie pomienionego Sebastiana Łopatki y małżonki jego... "
            "Ex his compromissum sub vadio trium marcarum... aby połowę mieszkać w domu...\n\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi w osobie swojej stanąwszy "
            "Wdowa Maryna Dzierlatczyna, niegdy Jakuba Dzierlatki Przedmieszczanina Kraśnickiego małżonka, "
            "z [Kasprem Sawką?] bratem swoim, jasnie, jawnie, dobrowolnie zeznała iż ona z potrzeby na sustencję "
            "życia swego w tych latach drogich, będąc zdrowa... Uczciwemu Andrzejowi Pankowi y Zofiej małżonkom... "
            "na Przedmieściu Za Bramą Lubelską między miedzami Tomasza Zdebika Przedmieszczanina Kraśnickiego, "
            "przy drodze ku [Zaklikowskiej?] idącej... chałupkę z tym gruntem za summę złotych polskich trzydzieści..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "78",
        "pagina": "fol. 38r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Maryna Dzierlatczyna], [Jakub Dzierlatka], [Sławetny Pan Jan Barankowicz Podwójci], [Stefan Cieszkowic Ławnik], [Adam Michał Chmielowicz Pisarz], [Uczciwy Andrzej Panek], [Zofia Pankowa], [Anna z Gnińskich Zamoyska Podskarbina Wielka Koronna]",
        "kategoria": "Kontrakt / Intromisja",
        "opis_sprawy": "Zakończenie sprzedaży ogrodu i chałupki Maryny Dzierlatczyny Andrzejowi i Zofii Pankom za 30 zł. Poniżej Sub Eodem Actu: relacja sądu (J. Barankowicz, S. Cieszkowic, A. M. Chmielowicz) z intromisji małżonków Panków w zakupiony grunt na Przedmieściu Za Bramą Lubelską za powagą podskarbinej Anny z Gnińskich Zamoyskiej.",
        "kwoty_i_podatki": "30 zł polskich",
        "transkrypcja": (
            "[38.]\n"
            "...za summę złotych trzydzieści... quam plenissima et perfectissima.\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobach swoich przyszedłszy "
            "Sławetni Panowie Jan Barankowicz Podwójci, Stefan Cieszkowic Ławnik, Adam Michał Chmielowicz Pisarz "
            "Miasta Kraśnika przysięgły... na rekwizycję Uczciwych Andrzeja Panka Przedmieszczanina Kraśnickiego "
            "y Zofiej małżonków... do zapisu z wdową Maryną Dzierlatczyną, niegdy Jakuba Dzierlatki Przedmieszczanina "
            "Kraśnickiego małżonką, tu na Przedmieściu Za Bramą Lubelską naprzeciwko drogi ku [Zaklikowu?]... "
            "za powagą Jaśnie Wielmożnej Jejmości Pani z Gnińskich Zamoyskiej Podskarbinej Wielkiej Koronnej "
            "y Jaśnie Wielmożnego Pana Ordynata... intromisję..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "79",
        "pagina": "fol. 38v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Famatus Albertus Karaszkiewicz?], [Grzegorz Gucki], [Stanisław Grymuza?], [Uczciwy Andrzej Panek], [Wdowa Gucka], [Sławetna Pani Anna Kłosowa? wdowa], [Matyasz?]",
        "kategoria": "Inkwizycja / Dylacja",
        "opis_sprawy": "Zakończenie intromisji Andrzeja Panka. Poniżej Actum z 15 IV 1701 (piątek po Misericordia): zeznania świadków Wojciecha Karaszkiewicza? i Stanisława Grymuzy? w sprawie ogrodu Pankowskiego sprzedanego Grzegorzowi Guckiemu (70 zł i 40 zł); odroczenie sprawy Andrzeja Panka z wdową Gucką oraz Anny Kłosowej wdowy z Matyaszem?.",
        "kwoty_i_podatki": "70 zł, 6 zł, 40 zł",
        "transkrypcja": (
            "[fol. 38v]\n"
            "...za summę złotych polskich trzydzieści... nihil contradicente.\n\n"
            "Actum Coram Officio Composito Crasnicensi Feria Sexta post Dominicam Misericordiae "
            "Decima Quinta Aprilis Anno Domini Millesimo Septingentesimo Primo.\n"
            "1. Testis ex parte Honesti Andreae [Gucki?]: Famatus Albertus [Karaszkiewicz?] Recognovit: "
            "iż gdy Pankowa matka Uczciwego Andrzeja Panka wdowa będąc przedała nieboszczykowi Grzegorzowi Guckiemu "
            "ogród za kościołem za złotych siedmdziesiąt... zostało przy nim złotych sześć...\n"
            "2. Juratus Testis Stanislaus [Grymuza?] Recognovit: iż zapamiętał nieboszczyk Pan Grzegorz Gucki "
            "przed nim że szacował ogród Pankowski za czterdzieści złotych. Ultra nihil Recognovit.\n\n"
            "W sprawie między Uczciwym Andrzejem Pankiem z jednej a Wdową Gucką z drugiej... terminum conservatur.\n\n"
            "W sprawie z Aktów między Sławetną Panią Anną [Kłosową?] wdową... a Uczciwym [Matyaszem?]... "
            "terminum conservatur."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "80",
        "pagina": "fol. 39r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Jan Karwowski?], [Adam?], [Uczciwy Wojciech Dalmatyk], [Sławetny Pan Jan Barankowicz Podwójci Kraśnicki], [Paweł Łęcki?], [Trybunał Państwa Zamoyskiego]",
        "kategoria": "Dekret / Apelacja",
        "opis_sprawy": "Sprawa Jana Karwowskiego? z Adamem? o pobicie (termin zawity). Poniżej dekret w sprawie Wojciecha Dalmatyka przeciw podwójciemu Janowi Barankowiczowi: Barankowicz był gotów złożyć przysięgę przy świadku Pawle Łęckim?, lecz Dalmatyk nie chciał jej słuchać i zaapelował do Najwyższego Trybunału Państwa Zamoyskiego.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[39.]\n"
            "W sprawie z Aktów między Uczciwym [Janem Karwowskim?], aktorem, a [Adamem?]... o pobicie... "
            "terminum conservatur peremptorius.\n\n"
            "W sprawie z Aktów między Uczciwym Wojciechem Dalmatykiem aktorem, a Sławetnym Panem Janem Barankowiczem "
            "Podwójcim Kraśnickim... iż za kontumację w piątek przeszły... do złożenia juramentu gotów jest "
            "przy sobie Uczciwego Pawła [Łęckiego?]... Sąd niniejszy zważywszy kontrowersje stron wysłuchawszy... "
            "który aktor od Sądu Najwyższego Trybunału Państwa Zamoyskiego appellował, którą to appellację "
            "sąd dopuścił..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "81",
        "pagina": "fol. 39v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Sławetny Pan Jan Barankowicz], [Sławetny Pan Adam Połokowicz Burmistrz Kraśnicki], [Pan Stanisław Grymuza Radca Dawny], [Wojciech Boszkiewicz Ławnik Kraśnicki]",
        "kategoria": "Dekret / Protestacja",
        "opis_sprawy": "Dokończenie dekretu dla Jana Barankowicza. Sprawa burmistrza Adama Połokowicza przeciw radcy Stanisławowi Grymuzie? i ławnikowi Wojciechowi Boszkiewiczowi o nieprawną rewizję i słowne obelgi (oraz protestacja Połokowicza o tumult). Na dole nagłówek z 18 IV 1701 (poniedziałek po II niedzieli po Wielkanocy).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[fol. 39v]\n"
            "Decreti praesentis vigore.\n"
            "Sub Eodem Actu. Videatur hoc loco pro parte Sławetnego Pana Jana Barankowicza...\n\n"
            "W sprawie z Aktów między Sławetnym Panem Adamem Połokowiczem Burmistrzem Kraśnickim, "
            "a Sławetnym Panem Stanisławem [Grymuzą?] Radcą Dawnym a Wojciechem Boszkiewiczem Ławnikiem Kraśnickim "
            "pozwanymi o nieprawną rewizję... tarda pectore... Decreti praesentis vigore.\n\n"
            "Sub Eodem Actu.\n"
            "Videatur Protestatio facta Spectabilis ac Honorati Adami Połokowicz Consulis Crasnicensis "
            "contra Famatos Stanislaum [Grymuza?]... o tumult...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Secunda post Dominicam "
            "Secundam proxima Anno Domini 1701."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "82",
        "pagina": "fol. 40r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Thomas], [Albertus Kowaczek?], [Uczciwy Andrzej Panek], [Zofia Gucka wdowa], [Grzegorz Gucki], [Zacna Sławetna Pani Anna Kłosowa? wdowa], [Paweł Mazurek]",
        "kategoria": "Dekret / Dylacja",
        "opis_sprawy": "Sprawa Tomasza i Wojciecha Kowaczka? o 35 zł. Poniżej Sub Eodem Actu: dekret w sporze Andrzeja Panka z wdową Zofią Gucką (po Grzegorzu Guckim) o Ogród Pankowski na Podlesiu — nakaz zapłaty 30 zł w 4 ratach lub wymierzenia gruntu. Następnie odroczenie sprawy Anny Kłosowej wdowy z Pawłem Mazurkiem.",
        "kwoty_i_podatki": "35 zł; 30 zł w 4 ratach",
        "transkrypcja": (
            "[40.]\n"
            "Inter... D. Thomae... et Albertus [Kowaczek?]... złotych trzydzieści pięć polskich... "
            "Decreti praesentis vigore.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie z Aktów między Uczciwym Andrzejem Pankiem Przedmieszczaninem Kraśnickim aktorem, "
            "a Sławetną Zofią Gucką, niegdy Sławetnego Pana Grzegorza Guckiego mieszczanina Kraśnickiego wdową, "
            "o Ogród Pankowski nazwany na Podlesiu leżący... aby w czterech ratach złotych trzydzieści oddała...\n\n"
            "W sprawie z Aktów między Zacną Sławetną Panią Anną [Kłosową?] wdową, aktorem, a Pawłem Mazurkiem "
            "pozwanym... terminum conservatur."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "83",
        "pagina": "fol. 40v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Sławetny Pan Jan Barankowicz Podwójci], [Wojciech Dalmatyk], [Joannes Kusakiewicz?], [Mendelina], [Spectabilis Albertus Grzymałowski Proconsul], [Famatus Stanislaus Olchowski?], [Uczciwy Maciej Kłopot], [Anna Kłopotowa], [Paweł Mazurek]",
        "kategoria": "Dylacja / Protestacja / Zastaw",
        "opis_sprawy": "Dylacja inkwizycji w sprawie Jana Barankowicza z Wojciechem Dalmatykiem. Kontumacja z instancji Jana Kusakiewicza? i manifestacja Mendeliny przeciw matce. Protestacja prokonsula Wojciecha Grzymałowskiego przeciw Stanisławowi Olchowskiemu?. Poniżej Sub Eodem Actu: Maciej Kłopot z Podlesia zeznaje obciążenie swojej ćwierci roli (między Pawłem Mazurkiem).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[40v]\n"
            "W sprawie z Aktów między Sławetnym Panem Janem Barankowiczem Podwójcim Kraśnickim powodem, "
            "a Wojciechem Dalmatykiem... datur dilatio inkwizycji, terminum conservatur.\n\n"
            "Ex Instantia Joannis [Kusakiewicz?]... Contumax...\n"
            "Mendelina manifestatur de diligentia parendo Juri contra Mendelinam Matkę...\n\n"
            "Videatur hoc loco Protestatio Spectabilis Alberti Grzymałowski Proconsulis... contra Famatum "
            "Stanislaum [Olchowski?]...\n\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi w osobie swojej stanąwszy Uczciwy Maciej Kłopot "
            "z [Anną?] małżonką z Przedmieścia Podlesia nazwanego... iż on na ćwierci roli swojej własnej... "
            "między miedzami... Pawła Mazurka..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "84",
        "pagina": "fol. 41r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Maciej Kłopot], [Jan Marowski?], [Starozakonny Izaak Herszowicz Arendarz Kraśnicki], [Moszko Izaakowicz], [Uczciwy Józef Wilk młynarz pod miastem]",
        "kategoria": "Zastaw / Protestacja i obdukcja",
        "opis_sprawy": "Dokończenie zapisu Macieja Kłopota na rzecz Jana Marowskiego? na 15 zł (podpisane krzyżykiem). Poniżej Sub Eodem Actu: Starozakonny Izaak Herszowicz arendarz kraśnicki w imieniu syna Moszka Izaakowicza protestuje przeciw młynarzowi Józefowi Wilkowi o pobicie syna przy młynie pod miastem, z obdukcją ran (krwawe sińce na głowie, wybity ząb, rany od bata na grzbiecie).",
        "kwoty_i_podatki": "15 zł polskich",
        "transkrypcja": (
            "[41.]\n"
            "...Jana [Marowskiego?] Obywatela Kraśnickiego... złotych polskich piętnaście... † Maciej Kłopot.\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych w osobie swojej przyszedłszy Starozakonny Izaak Herszowicz Obywatel, "
            "Arendarz Kraśnicki, ojciec imieniem syna swego [Moszka Izaakowicza] solennie protestował się "
            "z wielkim żalem przeciwko Uczciwemu Józefowi Wilkowi młynarzowi Kraśnickiemu, iż on nie wiedząc dla jakiej "
            "okazji syna jego z tegoż młyna pod miastem będącego... pod pretekstem zbił y obdukcję ran pokazał: "
            "na głowie po lewej stronie raz na pół łokcia krwawy... we środku gęby raz krwawy, ząb wybity, "
            "krew z nosa, na grzbiecie dwa razy od bata..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "85",
        "pagina": "fol. 41v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Józef Wilk młynarz], [Izaak Herszowicz], [Moszko Izaakowicz], [Bartholomaeus Mendala], [Sebastian Mendala]",
        "kategoria": "Protestacja / Testament",
        "opis_sprawy": "Kontrprotestacja młynarza Józefa Wilka przeciwko Żydowi Izaakowi Herszowiczowi i jego synowi o kalumnię i rzekome pobicie. Poniżej: Bartłomiej Mendala wnosi do ksiąg (ingrossacji) testament swego zmarłego ojca Sebastiana Mendali (dyspozycja pogrzebu przy kościele farnym za jednego wołu i obiadu za drugiego wołu, zapis półanka roli dla syna Bartłomieja).",
        "kwoty_i_podatki": "dwa woły (na pogrzeb i stypę)",
        "transkrypcja": (
            "[fol. 41v]\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy Uczciwy "
            "Józef Wilk młynarz pod miastem w Kraśnickim młynie... protestował się przeciwko sobie przez Niewiernego "
            "Izaaka Herszowicza ojca y syna jego... o kalumnię...\n\n"
            "Ad Officium et Acta praesentia Advocatialia et Scabinalia Crasnicensia personaliter veniens "
            "Bartholomaeus Mendala olim Honesti Sebastiani Mendala suburbeani Crasnicensis filius petiit "
            "a se offerente Testamentum eiusdem Patris sui ad Acta praesentia suscipi et in eosdem ingrossari...\n"
            "Ja Sebastian Mendala będąc zdrowy na ciele y umyśle... aby ciało moje przy kościele farnym po Katolicku "
            "pochowane było. Na pogrzeb ciała mego wołu oddaję jednego, na obiad za duszę moją drugiego wołu... "
            "Przy półanku roli syna mego Bartłomieja zostawuję..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "86",
        "pagina": "fol. 42r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Sebastian Mendala], [Anna Mendalowa?], [Bartłomiej Mendala], [Katarzyna], [Zacna Sławetna Pani Anna Foxowa wdowa], [Grzegorz Fox Burmistrz Kraśnicki], [Pan Stanisław Piwowarski?], [Anna z Foxów Piwowarska], [Uczciwy Paweł Mazurek], [Zofia Mazurkowa], [Matyasz Zięba?]",
        "kategoria": "Testament / Submisja",
        "opis_sprawy": "Dokończenie testamentu Sebastiana Mendali (żona, córki, syn Bartłomiej, kwitacja z odbioru oryginału). Poniżej Actum z 19 IV 1701 (wtorek przed św. Wojciechem): Anna Foxowa (wdowa po burmistrzu Grzegorzu Foxie) wraz z zięciem Stanisławem Piwowarskim? i córką Anną zawierają ugodę (submisję) z Pawłem i Zofią Mazurkami o czynsz dworski z gruntów.",
        "kwoty_i_podatki": "czynsz dworski po 8 gr",
        "transkrypcja": (
            "[42.]\n"
            "...originale idem Offerens rursus ad se recepit et de recepto Officium pntes Quietavit.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Tertia Ante Festum Sancti "
            "Adalberti proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Zacna Sławetna Pani Anna [Foxowa?] niegdy Sławetnego Grzegorza [Foxa?] Burmistrza Kraśnickiego "
            "pozostała wdowa, tudzież z Panem Stanisławem [Piwowarskim?] zięciem jej y małżonką jego Anną "
            "de gente [Foxowa] z jednej, a Uczciwym Pawłem Mazurkiem mieszczaninem Kraśnickim y Zofią małżonkami "
            "z drugiej strony, stanęło wieczne postanowienie... czynszu dworskiego po groszy ośm... "
            "[Matyasza Zięby?] Przedmieszczanina Kraśnickiego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "87",
        "pagina": "fol. 42v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Anna Foxowa], [Stanisław Piwowarski?], [Paweł Mazurek], [Sławetna Pani Cecylia Gucka wdowa], [Grzegorz Gucki Burmistrz Kraśnicki], [Jan Gucki], [Agnieszka Gucka], [Uczciwy Andrzej Panek], [Zofia Pankowa], [Krystyna Sawicka?]",
        "kategoria": "Submisja / Kwitacja",
        "opis_sprawy": "Zakończenie submisji Anny Foxowej i Stanisława Piwowarskiego z Pawłem Mazurkiem (grunty Podleskie, podpis † Paweł Mazurek). Poniżej Sub Eodem Actu: Cecylia Gucka (wdowa po burmistrzu Grzegorzu Guckim) z synem Janem i jego żoną Agnieszką kwitują Andrzeja i Zofię Panków z odbioru 46 zł za ogród na Podlesiu (przy Krystynie Sawickiej?).",
        "kwoty_i_podatki": "46 zł polskich",
        "transkrypcja": (
            "[42v]\n"
            "...na gruntach Podleskich leżącego... Anna [Foxowa?], Stanisław [Piwowarski?], † Paweł Mazurek.\n\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi w osobach swoich stanąwszy "
            "Sławetna Pani Cecylia Gucka niegdy Sławetnego Grzegorza Guckiego Burmistrza Kraśnickiego małżonka "
            "pozostała wdowa y z synem swym Uczciwym Janem... z Agnieszką małżonką... jasnie, jawnie, dobrowolnie "
            "zeznali iż oni od Uczciwego Andrzeja Panka y Zofiej małżonków Przedmieszczanów Kraśnickich "
            "summę złotych czterdzieści y sześć polskich odebrali względem kupienia ogrodu na Przedmieściu Podlesie "
            "nazwanym pod miastem Kraśnikiem leżącego między miedzami Uczciwej Krystyny [Sawickiej?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "88",
        "pagina": "fol. 43r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Cecylia Gucka], [Famatus Joannes Barankowicz Viceadvocatus], [Honestus Valentinus Gordel ex Cives Crasnicensis], [Wojciech Dalmatyk Krawiec], [Agnieszka Barankowiczowa]",
        "kategoria": "Kwitacja / Inkwizycja",
        "opis_sprawy": "Dokończenie kwitacji Cecylii Guckiej dla Panków. Poniżej Actum z 23 IV 1701 (piątek w dzień św. Wojciecha): 1. świadek Walenty Gordel (z instancji Jana Barankowicza) zeznaje przebieg zajścia na podsieniu domu Barankowicza przy kupowaniu chleba między Agnieszką Barankowiczową a krawcem Wojciechem Dalmatykiem.",
        "kwoty_i_podatki": "46 zł polskich",
        "transkrypcja": (
            "[43.]\n"
            "...quam plenissima et perfectissima.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Sexta In Die Festi Sancti "
            "Adalberti Anno Domini Millesimo Septingentesimo Primo.\n"
            "1. Ex Instantia Famati Joannis Barankowicz Viceadvocati. Testis: Honestus Valentinus Gordel "
            "ex Cives Crasnicensis Recognovit: iż siedząc za chlebem na podsieniu pod domem Sławetnego Pana "
            "Jana Barankowicza w Kraśniku... przyszedł Dalmatyk Krawiec na podsienie kupić chleba, "
            "w tym Pani Barankowiczowa kupowała chleb... stąd zwada poszła, a Pani Barankowiczowa wzięła za ręce "
            "Dalmatyka y zawołała o złodziejstwo..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "89",
        "pagina": "fol. 43v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Walenty Gordel], [Regina Bąkówna?], [Agnieszka Barankowiczowa], [Wojciech Dalmatyk], [Honesta Sophia Odolanka?], [Uczciwy Stanisław Jasiński?], [Tomasz Anczarik?], [Famosus Stanislaus Jesiurkiewicz], [Laurentius Strażnik?], [Sławetny Pan Wojciech Grzymałowski Rezydent]",
        "kategoria": "Inkwizycja / Kontumacja / Protestacja",
        "opis_sprawy": "Dalsze zeznania świadków (Regina Bąkówna? z instancji Barankowicza oraz Zofia Odolanka? z instancji Dalmatyka) w sprawie zwady o chleb na podsieniu. Sprawa Stanisława Jasińskiego? z Tomaszem Anczarikiem? o grunt na Podlesiu. Kontumacja z instancji Stanisława Jesiurkiewicza i Wawrzyńca Strażnika?. Początek protestacji rezydenta Wojciecha Grzymałowskiego.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[43v]\n"
            "...Quid facti.\n"
            "2. Ex Instantia Eiusdem: [Regina Bąkówna?] Recognovit o tejże zwadzie na podsieniu u Barankowicza...\n"
            "3. Testis ex Instantia Alberti Dalmatyk: Honesta Sophia [Odolanka?] Recognovit: "
            "widziałam że Pani Barankowiczowa na podsieniu wzięła za ręce Dalmatyka gdy szedł chleb kupić. Ultra nihil.\n\n"
            "W sprawie z Aktów między Uczciwym Stanisławem [Jasińskim?] a Tomaszem [Anczarikiem?] względem gruntu "
            "na Przedmieściu Podlesie... terminum conservatur peremptorius.\n\n"
            "Ex Instantia Famosi Stanislai Jesiurkiewicz et Laurentii [Strażnik?], Contumax...\n\n"
            "Do Urzędu y Akt niniejszych w osobie swojej przyszedłszy Sławetny Pan Wojciech Grzymałowski Rezydent..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "90",
        "pagina": "fol. 44r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Wojciech Grzymałowski Rezydent Kraśnicki], [Niewierny Żyd Herszko], [Katarzyna Nowacka], [Sławetny Pan Jan Majowski Wójt Kraśnicki]",
        "kategoria": "Protestacja / Kontumacja",
        "opis_sprawy": "Dokończenie pierwszej protestacji W. Grzymałowskiego przeciw Żydowi Herszkowi oraz wpis kontumacji z instancji Katarzyny Nowackiej. Poniżej Actum z 25 IV 1701 (poniedziałek po św. Wojciechu): Wojciech Grzymałowski protestuje przeciw Żydowi Herszkowi o unikanie egzekucji dekretu na 90 zł w domu wójta Jana Majowskiego.",
        "kwoty_i_podatki": "90 zł polskich",
        "transkrypcja": (
            "[44.]\n"
            "...nie oddaje Żydowi Herszkowi... de damnis et expensis.\n\n"
            "Sub Eodem Actu. Ex Instantia Famosae Nowacka Contumax primo.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Secunda post Festum Sancti "
            "Adalberti Episcopi proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Sławetny Pan Wojciech Grzymałowski Rezydent Kraśnicki solennie protestował się przeciwko "
            "Niewiernemu Żydowi Herszkowi Obywatelowi Kraśnickiemu... w domu Sławetnego Pana Jana Majowskiego "
            "Wójta Kraśnickiego... na złotych 90..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "91",
        "pagina": "fol. 44v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Wojciech Grzymałowski], [Żyd Herszko], [Honesta Mendalina], [Honestus Joannes Smółka], [Uczciwy Andrzej Gładyszewicz? Bednarz], [Jakub Kłopot Przedmieszczanin Kraśnicki], [Pan Zalewski?]",
        "kategoria": "Protestacja / Manifestacja",
        "opis_sprawy": "Dokończenie protestacji W. Grzymałowskiego. Dwa wpisy odsyłające: protestacja i manifestacja Mendeliny przeciw Janowi Smółce o rolę Baranowską. Poniżej Actum z 4 V 1701 (środa po oktawie św. Wojciecha): bednarz Andrzej Gładyszewicz? spod klasztoru kanoników laterańskich protestuje przeciw Jakubowi Kłopotowi o grunt i ogród.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[44v]\n"
            "...de damnis et expensis.\n\n"
            "Videatur hoc loco protestatio facta per Honestam Mendalina contra Honestum Joannem Smółka...\n"
            "Sub Eodem Actu. Videatur hoc loco manifestatio facta per eandem Mendalina contra eundem Joannem Smółka "
            "o roli Baranowskiej...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quarta post Octavam Sancti "
            "Adalberti Episcopi proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Uczciwy Andrzej [Gładyszewicz?] Bednarz Obywatel Kraśnicki pod Klasztorem Konwentu tutejszego "
            "Kraśnickiego Ordinis Canonicorum Lateranensium... przeciwko Jakubowi Kłopotowi Przedmieszczaninowi Kraśnickiemu "
            "o grunt... do Pana [Zalewskiego?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "92",
        "pagina": "fol. 45r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Bartłomiej Mendala], [Marcin Borowiec?], [Sebastian Mendala], [Uczciwa Elżbieta Mendalina wdowa], [Jan Smółka], [Jan Nowaczek], [Katarzyna Mendalowa]",
        "kategoria": "Dekret / Opieka rodzinna",
        "opis_sprawy": "Sub Eodem Actu: 1) Sprawa Bartłomieja Mendali z Marcinem Borowcem? o dług z 1700 r. (półkopa żyta) po ojcu Sebastianie Mendali — nakaz komplanacji; 2) Sprawa wdowy Elżbiety Mendaliny (z opiekunami Janem Smółką i Janem Nowaczkiem) przeciw synowi Bartłomiejowi Mendali i jego żonie Katarzynie o alimenty i dział majątku (deputacja sąsiadów).",
        "kwoty_i_podatki": "półkopa żyta",
        "transkrypcja": (
            "[45.]\n"
            "Sub Eodem Actu.\n"
            "W sprawie z Aktów między Uczciwym Bartłomiejem Mendalą Przedmieszczaninem Kraśnickim a Marcinem [Borowcem?] "
            "względem nieoddania długu z roku przeszłego 1700 przy ś.p. ojcu Sebastianie Mendali... półkopa żyta... "
            "do komplanacji przystąpić między sobą sub poena Officii Arbitraria.\n\n"
            "W sprawie z Aktów między Uczciwą Elżbietą Mendaliną wdową niegdy Sebastiana Mendali pozostałą, "
            "w słabości zdrowia y podeszłych latach, z opiekunów swoich Jana Smółki y Jana Nowaczka brata rodzonego, "
            "przeciwko Bartłomiejowi Mendali synowi swemu y Katarzynie małżonkom...\n\n"
            "W sprawie z Aktów między Uczciwą Elżbietą Mendaliną wdową z asystencją Jana Smółki y Jana Nowaczka "
            "przeciwko Bartłomiejowi synowi... deputowani przed dwóch sąsiadów... terminum conservatur."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "93",
        "pagina": "fol. 45v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Pan Stanisław Tyrawski], [Uczciwy Adam Fox], [Sławetny Pan Jan Barankowicz], [Wojciech Dalmatyk], [Wojciech Śniarski z Zaklikowa]",
        "kategoria": "Inkwizycja / Dekret",
        "opis_sprawy": "Sprawa Stanisława Tyrawskiego z Adamem Foxem oraz odroczenie w sprawie Barankowicza z Dalmatykiem. Poniżej Actum z 6 V 1701 (piątek po oktawie św. Wojciecha): zeznanie świadka Wojciecha Śniarskiego z Zaklikowa w sprawie groźby spalenia stodoły przez Adama Foxa wobec szwagra Stanisława Tyrawskiego; odesłanie sprawy przed sąd.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[45v]\n"
            "W sprawie z Aktów między Panem Stanisławem Tyrawskim a Adamem Foxem...\n"
            "Sprawa między Sławetnym Panem Janem Barankowiczem aktorem a Wojciechem Dalmatykiem... terminum conservatur.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Sexta post Octavam Sancti "
            "Adalberti Episcopi proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Ex Instantia Stanislai Tyrawski contra Honestum Adamum Fox. Testis: Albertus [Śniarski?] z Zaklikowa "
            "Recognovit: przed południem w stodole przyszedł Panu Tyrawskiemu szwagier jego Adam Fox... "
            "powiedział: gdyby nie to, spaliłbym... Ultra nihil Recognovit.\n\n"
            "W sprawie z Aktów między Panem Stanisławem Tyrawskim aktorem z jednej a Uczciwym Adamem Foxem "
            "pozwanym o violencję... do sądu wójtowskiego y ławniczego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "94",
        "pagina": "fol. 46r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Stanisław Tyrawski], [Adam Fox], [Sławetny Pan Jan Barankowicz], [Uczciwy Wojciech Dalmatyk], [Maciej Mogiłak?], [Uczciwy Tomasz Matkowicz / Maćkowicz Przedmieszczanin Kraśnicki], [Uczciwy Błażej Stachowicz], [Katarzyna Matkowiczowa]",
        "kategoria": "Apelacja / Protestacja",
        "opis_sprawy": "Zakończenie sprawy Tyrawskiego z Foxem. Odesłanie sprawy Barankowicza i Dalmatyka do Sądu Najwyższego Trybunału Zamku Zamoyskiego. Protestacja Macieja Mogiłaka?. Poniżej Actum z 2 V 1701 (poniedziałek Dni Krzyżowych): Tomasz Matkowicz (Maćkowicz) z żoną Katarzyną protestuje przeciw Błażejowi Stachowiczowi o najście i pobicie kijem.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[46.]\n"
            "...sub poena arbitraria.\n\n"
            "Sprawa między Sławetnym Panem Janem Barankowiczem aktorem a Uczciwym Wojciechem Dalmatykiem pozwanym... "
            "do Sądu Najwyższego Trybunału Państwa Zamoyskiego appellował...\n\n"
            "Protestatur Mathias [Mogiłak?] contra...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Secunda Rogationum "
            "Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych w osobie swojej przyszedłszy Uczciwy Tomasz Matkowicz [Maćkowicz] "
            "Przedmieszczanin Kraśnicki żałośnie protestował się przeciwko Uczciwemu Błażejowi Stachowiczowi "
            "Przedmieszczaninowi Kraśnickiemu... z żoną swoją Katarzyną... do domu jego przyszedłszy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "95",
        "pagina": "fol. 46v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Tomasz Matkowicz], [Błażej Stachowicz], [Uczciwy Bartłomiej Mendala], [Uczciwy Jan Smółka], [Starozakonny Izaak Herszowicz? Obywatel Kraśnicki], [Sławetny Pan Wojciech Grzymałowski Rezydent], [Sławetna Pani Katarzyna Nowacka]",
        "kategoria": "Dylacja / Protestacja / Manifestacja",
        "opis_sprawy": "Dylacja w sprawie Tomasza Matkowicza z Błażejem Stachowiczem. Poniżej Actum z 4 V 1701 (środa Dni Krzyżowych): Bartłomiej Mendala protestuje przeciw Janowi Smółce o bezprawne wchodzenie na grunt i łąkę. Następnie manifestacja Żyda Izaaka Herszowicza?, iż był gotów złożyć przysięgę według dekretu zamojskiego w sporze z W. Grzymałowskim, lecz Katarzyna Nowacka nie stawiła się.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[46v]\n"
            "Sub Eodem Actu.\n"
            "W sprawie z Aktów między Uczciwym Tomaszem Matkowiczem Przedmieszczaninem Kraśnickim "
            "a Błażejem Stachowiczem... terminum conservatur.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quarta Rogationum "
            "Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Uczciwy Bartłomiej Mendala Przedmieszczanin Kraśnicki solennie z wielkim żalem protestował się "
            "przeciwko Uczciwemu Janowi Smółce mieszczaninowi Kraśnickiemu... o szkody w ogrodzie...\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Starozakonny [Izaak Herszowicz?] Obywatel Kraśnicki solennie manifestował się iż on według "
            "Dekretu Sądów Asesorskich Zamkowych Zamoyskich między sobą a Sławetnym Panem Wojciechem Grzymałowskim "
            "Rezydentem Kraśnickim ferowanego gotów był Jurament... ale Zacna Sławetna Pani Katarzyna Nowacka "
            "nie stawiła się do słuchania..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "96",
        "pagina": "fol. 47r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Stanisław Cieszkowic? Mieszczanin Kraśnicki], [Sławetny Pan Stanisław Solecki], [Szymon Solecki], [Honestus Paulus Nowaczek?], [Anna Popłakowa?], [Bartłomiej Kępka?], [Tomasz Matkowicz], [Błażej Stachowicz], [Starozakonny Szmul Moszkowicz Żyd Kraśnicki]",
        "kategoria": "Protestacja / Inkwizycja",
        "opis_sprawy": "Actum z 4 V 1701 (środa przed Wniebowstąpieniem): Stanisław Cieszkowic? protestuje przeciw braciom Stanisławowi i Szymonowi Soleckim o ścianę domu. Zeznania świadków Pawła Nowaczka? i Bartłomieja Kępki? w sprawie pobicia Tomasza Matkowicza przez Błażeja Stachowicza za Bramą Sandomierską. Sprawa Szmula Moszkowicza o 22 zł?.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[47.]\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quarta Pridie Festi Ascensionis "
            "Christi Domini nostri Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Uczciwy Stanisław [Cieszkowic?] Mieszczanin Kraśnicki solennie protestował się przeciwko Sławetnemu Panu "
            "Stanisławowi Soleckiemu, Szymonowi Soleckiemu bratu rodzonemu... o ścianę domu...\n\n"
            "Ex Instantia Matkowiczowej: 1. Testis Honestus Paulus [Nowaczek?] Recognovit: "
            "w niedzielę niedawną przeszłą na starowskim placu widziałem zarzynającego Matkowicza... "
            "Błażej Stachowicz porwał się z kijem... Ultra nihil.\n"
            "Ex Instantia Eiusdem: Anna [Popłakowa?] et Bartholomaeus [Kępka?] Recognovit: "
            "widziałem za Bramą Sandomierską idących Stachowicza y Matkowicza...\n\n"
            "W sprawie z Aktów między Uczciwymi Matkowiczem y Stachowiczem... datur dilatio inkwizycji...\n"
            "W sprawie z Aktów między Starozakonnym Szmulem Moszkowiczem Żydem Kraśnickim..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "97",
        "pagina": "fol. 47v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Szmul Moszkowicz], [Maciej Jaroszyk?], [Szymon Górski?], [Gabryel Pokrzywka?], [Uczciwy Stanisław Odomowski?], [Lejzor? Starszy Synagogi Kraśnickiej], [Jakub Kocot], [Jan Pielaszkowicz], [Kazimierz Maziarzyk], [Szymon Justek?], [Jakub Kłopot]",
        "kategoria": "Dekret / Protestacja",
        "opis_sprawy": "Dokończenie sprawy Szmula Moszkowicza. Sprawa Macieja Jaroszyka? z Szymonem Górskim?. Submisja Gabryela Pokrzywki? na 30 zł do św. Jana 1701. Protestacja Stanisława Odomowskiego? przeciw Lejzorowi? Starszemu Synagogi o przechowywanie rzeczy kradzionych (z Jakubem Kocotem). Sprawa Jana Pielaszkowicza z Kazimierzem Maziarzykiem oraz Szymona Justka? z Jakubem Kłopotem o 10 zł.",
        "kwoty_i_podatki": "30 zł na św. Jana; 10 zł",
        "transkrypcja": (
            "[47v]\n"
            "...sub sequestratione...\n"
            "W sprawie z Aktów między Maciejem [Jaroszykiem?] przeciwko Szymonowi [Górskiemu?]... terminum suspensum.\n\n"
            "Sub Eodem Actu.\n"
            "Submittował się Gabryel [Pokrzywka?]... oddać na święty Jan 1701 złotych 30.\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Uczciwy Stanisław [Odomowski?] solennie protestował się przeciwko Niewiernemu [Lejzorowi?] Starszemu "
            "Synagogi Kraśnickiej, iż on poważył się rzeczy kradzione przyjmować y przechowywać... od Jakuba Kocota...\n\n"
            "W sprawie z Aktów między Janem Pielaszkowiczem z Kazimierzem Maziarzykiem... terminum conservatur.\n"
            "W sprawie z Aktów między Uczciwym Szymonem [Justkiem?] a Jakubem Kłopotem... złotych 10..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "98",
        "pagina": "fol. 48r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Marcin Kościelewski?], [Opatrzny Matyasz Mogiłak], [Mateusz Mogiłak], [Uczciwa Maryna], [Józef Madejczyk], [Uczciwy Kazimierz Maziarzyk rzeźnik]",
        "kategoria": "Dekret / Kontrakt kupna-sprzedaży / Protestacja",
        "opis_sprawy": "Sprawa o 180 zł i 10 zł na św. Jana 1701. Poniżej Sub Eodem Actu: Matyasz Mogiłak (syn Mateusza Mogiłaka) ustępuje wdowie Marynie ogrodu na Przedmieściu Zarzecze (przy Józefie Madejczyku) za 20 zł polskich. Na dole początek protestacji rzeźnika Kazimierza Maziarzyka.",
        "kwoty_i_podatki": "180 zł, 10 zł; sprzedaż ogrodu za 20 zł",
        "transkrypcja": (
            "[48.]\n"
            "Sub Eodem Actu.\n"
            "W sprawie z Aktów między [Marcinem Kościelewskim?]... złotych sto ośmdziesiąt... "
            "zostało złotych dziesięć na święto świętego Jana Chrzciciela roku teraźniejszego 1701.\n\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi w osobie swojej stanąwszy "
            "Opatrzny Matyasz Mogiłak niegdy Uczciwego Mateusza Mogiłaka syn, jasnie, jawnie, dobrowolnie "
            "zeznał iż on Uczciwej Marynie, niegdy Uczciwego Marcina... pozostałej wdowie, względem ogrodu "
            "tu na Przedmieściu Zarzeczu nazwanym między Józefem Madejczykiem z jednej a błonią publiczną z drugiej "
            "strony... po odebraniu złotych dwudziestu... kwituje quam plenissime.\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych przyszedłszy Uczciwy Kazimierz Maziarzyk rzeźnik obywatel Kraśnicki "
            "solennie z wielkim żalem protestował się przeciwko..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "99",
        "pagina": "fol. 48v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Kazimierz Maziarzyk], [Stanisław Maziarzyk], [Marianna Maziarzykowa], [Uczciwy Stanisław Tomaszewski mieszczanin urzędowski], [Izrael Żyd], [Joannes Piskorek?], [Joannes Smoczek de Wyżnica]",
        "kategoria": "Protestacja i obdukcja / Manifestacja / Inkwizycja",
        "opis_sprawy": "Dokończenie protestacji Kazimierza Maziarzyka i obdukcja ran jego oraz żony Marianny Maziarzykowej i parobka Stanisława Maziarzyka po pobiciu na placu w mieście. Manifestacja Stanisława Tomaszewskiego z Urzędowa przeciw Żydowi Izraelowi o niezapłaconego konia. Poniżej Actum z 6 V 1701 (piątek nazajutrz po Wniebowstąpieniu): początek zeznania Jana Smoczka z Wyżnicy z instancji Jana Piskorka?.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[48v]\n"
            "...[Kazimierza Maziarzyka]... na prawym boku, na lewej ręce y palcach, na prawej stronie ramię stłuczone... "
            "parobka Stanisława Maziarzyka...\n\n"
            "Sub Eodem Actu.\n"
            "Marianna Maziarzykowa z Kazimierzem Maziarzykiem pokazała rany na lewej ręce pod łokciem...\n\n"
            "Sub Eodem Actu.\n"
            "Manifestował się Uczciwy Stanisław Tomaszewski mieszczanin Urzędowski iż [Izrael?] Żyd kupił konia "
            "y nie oddał pieniędzy...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Sexta in Crastino Festi "
            "Ascensionis Christi Domini Anno Domini Millesimo Septingentesimo Primo.\n"
            "1. Ex Instantia Joannis [Piskorek?] contra Laboriosum Joannem Smoczek de Wyżnica Recognovit: "
            "w niedzielę niedawno przeszłą wyszedłszy od..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "100",
        "pagina": "fol. 49r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Jan Smoczek], [Stanisław Maziarzyk], [Jan Jacniak z Suchyni], [Grzegorz Pawik?], [Bartłomiej Młynarczyk z Zarzyckich], [Jan Posoniak?], [Kazimierz Maziarzyk], [Franciszek Smoczek z Wyżnicy], [Pani Onufrowa?]",
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Dokończenie zeznania Jana Smoczka z Wyżnicy w sprawie bójki z udziałem Stanisława Maziarzyka. 2. świadek Jan Jacniak z Suchyni zeznaje o bójce u chałupy z udziałem Grzegorza Pawika?, Bartłomieja Młynarczyka, Jana Posoniaka? oraz braci Kazimierza i Stanisława Maziarzyków. 3. świadek Franciszek Smoczek z Wyżnicy zeznaje o zajściu przed Żydem (ciąg dalszy na fol. 49v).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[49.]\n"
            "...[Jana Smoczka]... brata Stanisława Maziarzyka... Ultra nihil scit.\n\n"
            "2. Ex Instantia Eiusdem: Joannes [Jacniak?] z Suchyni Recognovit: "
            "w niedzielę zabawiwszy się z dzieciem u chałupy wyszedłszy naprzeciwko widziałem Grzegorza [Pawika?], "
            "Bartłomieja Młynarczyka z Zarzyckich y Jana [Posoniaka?] y Kazimierza Maziarzyka z bratem Stanisławem, "
            "jak parobka pobili... Ultra nihil Juramento corporali.\n\n"
            "3. Ex Instantia Eiusdem: Franciscus Smoczek z Wyżnicy Recognovit: "
            "w niedzielę niedawno przeszłą wyszedłszy od Pani [Onufrowej?] na podsieniu przed Żydem widziałem "
            "stojących [Posoniaka?], Kazimierza Maziarzyka, Stanisława brata jego..."
        ),
        "link_swa": LINK_SWA,
    },
]

records.extend(new_records)
assert len(records) == 100, f"Oczekiwano 100 rekordow, jest {len(records)}"

with open("main_data_j27_part4.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"OK: Zapisano {len(records)} rekordow do main_data_j27_part4.json")
