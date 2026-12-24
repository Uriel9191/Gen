#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 13 (skany #301-#325) Jednostki 26 (Akta Miasta Kraśnika, 1698-1737).
Łączy Partię 12 (skany 1-300) z pełnymi, dyplomatycznymi transkrypcjami
i analizami skanów #301-#325 (fol. 148r-160r).
"""

import json
import os

BASE_DIR = "/home/ubuntu/workspace/Gen"
PART12_JSON = os.path.join(BASE_DIR, "main_data_j26_part12.json")
PART13_JSON = os.path.join(BASE_DIR, "main_data_j26_part13.json")
SYGN = "35/40/0/1/26 (Nr 13)"
SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

NEW_SCANS = [
    {
        "nr_skanu": 301,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 148r (pag. 148)",
        "data_rok": "1724",
        "data_szczegolowa": "29 V – 30 V 1724",
        "kategoria": "Spory cywilne i inkwizycje",
        "osoby_i_podmioty": "Paweł Tokarz [Tokarz]; Kasper Frankiewicz [Frankiewicz]; Józef Jardzyk [Jardzyk]; Łukasz Wójcik [Wójcik]; Wojciechowa Tokarzowa [Tokarzowa]",
        "kwoty_podatki": "zł 24; fl. 30; zł 27",
        "opis_pozycji": "1) Dokończenie wyroku na Pawła Tokarza [Tokarz] (vadium przeciw słowom nieuczciwym wobec macochy Wojciechowey Tokarzowej [Tokarzowa] pod groźbą chłosty i wyświecenia). 2) 30 V 1724 (Feria 3tia ante Festa Solemnia Pentecostes): sprawa sław. wójta Kaspra Frankiewicza [Frankiewicz] przeciw Józefowi Jardzykowi [Jardzyk] o sprzedaż klaczy i publiczną obelgę (dylacja na świadków). 3) Początek inkwizycji wójta przeciw Jardzykowi [Jardzyk] — zeznanie Łukasza Wójcika [Wójcik] o targu o klacz (zł 24 / 27) i bójce przed dworem wójtowskim.",
        "transkrypcja": (
            "siedział deprekacyą czynił y Manę publiczną godnemi ludźmi na nie wyświeceny royzunie. Vadia napotym in quantum by się ważył przed kimkolwiek przeciwko Aktorce nieuczciwe słowa mówić będzie karany plagami kamiony ciężkiemi y więzieniem cztery niedziel siedzieć y wyświecon z kościoła być według zasługi iego.\n\n"
            "Actum Coram Officio Composito Feria 3tia ante Festa Solemnia Pentecostes Proxima 1724 Ano [30 V 1724].\n"
            "W sprawie y Akcyi między Zacnie Sławetnym Kasprem Frankiewiczem [Frankiewicz] Woytem Krasnickim Aktorem a Pozwanym Uciwym Jozefem Jardzykiem [Jardzyk] oto ratione klaczy którą klacz przedał był Aktor Pozwanemu y za to klacz stała się między Aktorem a Pozwanym kontrowersya że publikował Aktora przed ludźmi powtórnie, w tey sprawie daie się dylacyi do czwartku blisko przyszłego aby Aktor stawił swiadectwo o publike swą y ażeby konia nie chciał pozwany oddać Aktorowi ktorego mu dał tym czasem jeśli pieniędzy onemu nie odda. Sub Eodem Actu.\n\n"
            "Na instancyą Zacnie Sławetnego P. Woyta [Frankiewicz] wysłuchana iest inkwizycya ktorey iest takowy tenor.\n"
            "1mus Testis Uciwy Łukasz Woycik [Wójcik] tacto pectore hac formalia recognovit: idąc do domu wdrownego wezgrania spotkałem się z Jardzykiem [Jardzyk] więc mnie prosił żeby abym wstał na szkop albo tam poszedł, zochoty przyszedłszy do domu Pana Woyta P. Woyt spytał się co dał za nią Jozefie odpowiedział że 24 po tym zaś rzekł do niego Pan Woyt a toże ty pretenduiesz za tę klacz kup ią Wasze u mnie day mi zł 30 złotow a moie moy miły bracie widzisz moie pieniądze a na rozsądku a toż ci dam za to coś ią pasł zł 24 po tym zgodzić się chciała Pani Woytowa na sprzęż na chwacie y rzekła do mnie mówić do Jozefa aby kobyłę wziął dosyć będzie mnie nieoby ody widziec o nim a dla Pana proszę żeby ich odesłał a onie stały widziec o nim w izbie żegnając się iak przyszli teyże nie widział żeby bił Jardzyk..."
        ),
        "uwagi": "Paginacja 148 u góry i u dołu. Sprawa wójta Kaspra Frankiewicza kontynuowana na skanach #302–#304.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 302,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 148v",
        "data_rok": "1724",
        "data_szczegolowa": "30 V 1724",
        "kategoria": "Inkwizycje i bójki",
        "osoby_i_podmioty": "Kasper Frankiewicz [Frankiewicz]; Józef Jardzyk [Jardzyk]; Antoni Kowalik [Kowalik]; Józef Godowski [Godowski]",
        "kwoty_podatki": "zł 24; 2 czerwone złote; 4 korce owsa",
        "opis_pozycji": "Dokończenie zeznań Łukasza Wójcika [Wójcik] oraz zeznania dwóch kolejnych świadków w sprawie wójta Kaspra Frankiewicza [Frankiewicz] przeciw Józefowi Jardzykowi [Jardzyk]: 2) Antoni Kowalik [Kowalik] relacjonuje rozmowę o owsie, targ o 24 zł oraz bójkę pięściami w podwórzu wójta; 3) Józef Jardzyk Gołowski [Godowski] zeznaje o próbie zapłaty 2 czerwonymi złotymi za klacz.",
        "transkrypcja": (
            "...konia Pana Woytowego pięściami to zaś miey widzieć że mówił ja takiegoto słowa bom ia był podpiły żebym ia mówił Panu Woytowi że ieżeli mi pieniędzy iutro nie odda to koń iego u mnie przepada.\n"
            "2dus Testis Uciwy Antoni Kowalik [Kowalik] sub juramento hac formalia recognovit: iż ia będąc posłany do Jardzyka [Jardzyk] od Pana Woyta albo przyjechał do niego albo na klaczy przyjechał w tym to w takim interessie bom iuż gadał o tym z Panem Dziekańskim w tym przyszedłszy do domu Pana Woyta Pan Woyt go prosił ażeby na tey klaczy przyjechał przymuchowney klaczy poszukać poszedł do izby y rzekł mi miły bracie rzekł tedy wa w teyże chwili zayść a tak day mi Wasze zayść putawar thu dziewięćset a Pan mu na to słowo nic nie dał bydź by bo ia przez nikt troski maiąc się do bydła ze sześć a tak wiele tyś zarobił po tym zaś Pan Woyt rzekł miły bracie nie tak powiadasz to ty będziesz chcieć według Boga day mi Wasze owsa kor. 4 po tym zaś Pan Woyt rzekł przecież musiał mię sobić odpowiedział że tylko podczas w domu chodziła w tym wyszedł Józef z sieni na podwórze y rzekł do Jardzyka na mieysce końcami swymi dwiema korcami owsa albo za owies dwie groszy co rzekł Jardzyk nie chcę łaski groszy ale mi niech Pan Woyt da zł 24 a Pan Woyt na to przystał po tym zaś Pan Woyt do Jardzyka rzekł w. weź tey konia do iutra w tych pieniądzach to koń stoi na podwórzu wziął go Jardzyk y bił go pięściami poranem czy wart ty iusz zł 24 Pani Woytowa zobaczywszy albo im zapłać te kilka złotych pieniędzy a niechay się nie pastwi nad moim bydlęciem.\n"
            "3tius Testis Uciwy Jozef Jardzyk Gołowski [Godowski] tacto pectore hac formalia recognovit: iż ia w dzień Piątkowy wziąłem czerwonych zł Nro 2 od Pana Woyta y poszedłem z niemi do Jardzyka według prośby Pana Woyta przyszedłszy do Jardzyka rzekłem do niego oddaię W. czerwonych zł 2 a konia chcieć mi odprowadzić Panu Woytowi rzekł Jardzyk trudno mnie konia odprowadzać bo..."
        ),
        "uwagi": "Barwna relacja o konflikcie z wójtem Kasprem Frankiewiczem; ciekawy zapis podwójnego nazwiska/przydomka 'Józef Jardzyk Gołowski' (por. Józef Godowski na skanie #304).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 303,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 149r (pag. 149)",
        "data_rok": "1724",
        "data_szczegolowa": "30 V 1724",
        "kategoria": "Dekrety karne",
        "osoby_i_podmioty": "Kasper Frankiewicz [Frankiewicz]; Józef Jardzyk [Jardzyk]",
        "kwoty_podatki": "zł 24; zł 11; 2 czerwone złote; grzywien 8 (do kościoła, na zakrystię, do kaplicy NMP, sądowi 6)",
        "opis_pozycji": "Wyrok w sprawie sław. wójta Kaspra Frankiewicza [Frankiewicz] przeciw Józefowi Jardzykowi [Jardzyk] o zatrzymanie klaczy kupionej za zł 24, żądanie nadmiernego zarobku (zł 11 albo 4 korce owsa) oraz bicie konia pięściami i znieważenie wójta z małżonką. Sąd skazuje Jardzyka na grzywny (8 do kościoła, wosk do zakrystii i kaplicy NMP, 6 grzywien sądowi), tydzień więzienia, odbiór zł 24, odprowadzenie konia do domu wójta i przeproszenie z apelacją do Trybunału.",
        "transkrypcja": (
            "...że zaś czerwone złote kiedyby odbierał od Pana Woyta rzekł mi P. Woyt że Jardzyk niech trzyma te pieniądze u siebie a konia mi oddać albo te czerwone złote niech sobie zatrzyma.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Zacnie Sław. P. Woytem [Frankiewicz] Aktorem a Pozwanym Uciwym Jozefem Jardzykiem [Jardzyk] oto ratione klaczy ktorą był sprzedał Aktor Pozwanemu za złotych 24 po ktory to klacz przyszli ze Stronowa tey klaczy Aktorowi pozwany oddać nie chciał ale chciał zarobku na niey za niedziel 6 zł 11 bo chciał od Pana Woyta półczwarta dziesiątka albo cztery korce owsa za to iż chował przez niedziel 6 y do tego robot nią, że zaś Aktor dać 24 zł Pozwanemu za tę klacz na to zł 24 nie stąpił to wykoronował Aktora że oddał Pozwanemu czerwonych Nro 2 a wierzchowe pieniądze na zaświec odebrał y przed ludźmi upominalne one chciał wydać dnia wnieb. a Pozwany nie chciał pieniędzy wziąć y konia wydać nie chciał ktorego to naraził tylko dotąd poki ludziom chapca wiesia nie oddaiąc w zastawie niemal miał konia u ludzi nie mieć. Sąd Ninieyszy sprawy wyrozumiawszy y one między stronami zlustrowawszy nakazuie aby Pozwany za taką publikę Aktora y Małżonki iego przy ludziach Goscinnych że klaczy nie chciał oddać tak wielkiego zarobku pretenduiąc powtóre że konia bił pięściami po uszach y po bokach iako się w inkwizycyi pokazało mówiąc bodaj cię wilei ziedli co widząc Małżonka Aktora aż płakała y sam Aktor płakał co ludzie widząc goście y klaczy zupniędzowali mówiąc rewelony pies y tym co my wzięli od Urzędu zampayc takiem zaś pozycyą y zniewagę ktorą Wasze czynisz będzie skarga od tego człowieka za to ma być ponoszony karą grzywien na kościół 8 do kościoła krągłe dwie por medium do zakrystyi y do kaplicy NMP, Sądowi sześć y więzieniem tydzień siedzieć za tę klacz aby pozwany odebrał iako mu dał rany zł 24 Aktorowi a konia aby do domu odprowadził Aktorowego y tam wieloma ludźmi godnemi Aktora y Małżonkę iego przeprosił to uczynić ma zaraz od sądu ninieyszego ktorego nie wynidzie aż uspokoi tak w grzywnach. Appellacya wolna stronom do Trybunału."
        ),
        "uwagi": "Paginacja 149 u góry i u dołu. Rzadka wzmianka o dopuszczalnej apelacji do Trybunału.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 304,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 149v",
        "data_rok": "1724",
        "data_szczegolowa": "31 V – 10 VI 1724",
        "kategoria": "Protestacje i nieruchomości",
        "osoby_i_podmioty": "Kasper Frankiewicz [Frankiewicz]; Józef Jardzyk [Jardzyk]; Józef Godowski [Godowski]; Lubinek [Lubinek]; Michał Żminda [Żminda]; Berek [Berek]; Zoruchowa [Zoruchowa]; Zelman Laybowicz [Zelman Laybowicz]; Chana Szmulowna [Chana Szmulowna]; Laybuś Boruchowicz [Laybuś Boruchowicz]; Estera Dawidowiczowa [Estera Dawidowiczowa]; Maryanka Szymonowiczowa [Maryanka Szymonowiczowa]",
        "kwoty_podatki": "zł 22; siedemset złotych",
        "opis_pozycji": "Pięć wpisów z maja–czerwca 1724 r.: 1) protestacja wójta [Frankiewicz] po dekrecie przeciw [Jardzyk] (który mimo wysłania pieniędzy przez [Godowski] konia nie oddał); 2) 31 V 1724: dylacja w sprawie niewiernego [Lubinek] przeciw [Michał Żminda] o dług zł 22 na dwie karty; 3) ok. 10 VI 1724 (ante Festum S. Antonii): protestacja niewiernego [Berek] przeciw [Zoruchowa] o zawalenie drzewem przejścia i odpływu wody do łaźni oraz przejazdu przed bóżnicą; 4) intromisja domu w rynku sprzedanego przez [Zelman Laybowicz] i [Chana Szmulowna] małżonkom [Laybuś Boruchowicz] i [Estera Dawidowiczowa] za 700 zł; 5) początek sprawy [Maryanka Szymonowiczowa] przeciw [Jakub Zysk] (przed Bożym Ciałem 1724 r.).",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem Sław. Pan Woyt [Frankiewicz] solennie się protestował przeciw po Dekrecie Pozwanym przeciwko Jozefowi Jardzykowi [Jardzyk] iż konia nie chciał oddać przy ludziach goscinnych zniewagą Protestanta nakarmił y niedowiarstwem po ca to Protestant przed sądem nie może się wywiedzieć z czego tak zadano niedowiarstwo że ponieważ według słowa danego y ręki dania konia nie oddał Protestantowi nie chciał oddać chociaż Protestant pieniądze one mu odesłał do domu przez Uciwego Jozefa Godowskiego [Godowski].\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festa Solemnia Pentecostes Proxima 1724 Ano [31 V 1724].\n"
            "W sprawie y Akcyi między Niewiernym Lubinkiem [Lubinek] a Pozwanym Sław. Michałem Zmindą [Żminda] oto ratione długu zł 22 na ktory dług ma kart dwie z podpisem ręki pozwanego, w tey sprawie daie się dylacyi obuma stronom aby Aktor pokazał te karty pozwanemu wydał za ten dług lub z bożym czyli trunkiem.\n\n"
            "Actum Coram Officio Composito ante Festum S. Antonii Proxima 1724 Ano [ok. 10 VI 1724].\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Berek [Berek] solennie się protestował przeciw Niewierney Zoruchowey [Zoruchowa] iż protestant idąc po zawalenie drzewem na rynku y tamże zaniesiony drzewem którędy do łaźnie iść zysku z guślem zawaliła przez ktore zawalenie ona wielkie szkody protestantowi gdyż cała woda z gór wszystkich woda do łaźnie wali chociaż na dwa pole miała razy była napominana y od starszych aby tego nie zawalała. Rynną za tamże przed samym bóżniczym wrotami one taranu kładąc a ono ma tak murta po żydowsku co protestant zeznał że ią ich wszystkich gdzie indziey zastawić.\n\n"
            "Sub Eodem Actu.\n"
            "Intromissia Domu leżącego w Rynku między domami z iedney strony Leyzora z drugiey strony Zoruchowey [Zoruchowa] ten dom przedał Zelman Laybowicz [Zelman Laybowicz] y Chana Szmulowna [Chana Szmulowna] Małżonkowie Laybusiowi Boruchowiczowi [Laybuś Boruchowicz] y Esterze Dawidowiczowey [Estera Dawidowiczowa] Małżonkom y ich Sukcessorom za summę złotych in currenti moneta w każdy złoty po gr 30 siedemset.\n\n"
            "Actum Coram Officio Advocatiali ante Festum Corporis Christi Proxima 1724 [przed 15 VI 1724].\n"
            "W sprawie y Akcyi między Niewierną Maryanką Szymonowiczową [Maryanka Szymonowiczowa]..."
        ),
        "uwagi": "Ważna intromisja domu w rynku żydowskim za 700 zł oraz protestacja o drożność przejścia do łaźni i bóżnicy.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 305,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 150r (pag. 150)",
        "data_rok": "1724",
        "data_szczegolowa": "ok. 14 VI 1724",
        "kategoria": "Sprawy cywilne i długi",
        "osoby_i_podmioty": "Maryanka Szymonowiczowa [Maryanka Szymonowiczowa]; Jakub Zysk [Zysk]; Jan Barankowicz [Barankowicz]; Zoruchowa [Zoruchowa]; Tereń [Tereń]; Jan Kowalik [Kowalik]; Maryanka [Maryanka]; Józef Godowski [Godowski]; Szymanowski [Szymanowski]",
        "kwoty_podatki": "zł 10; zł 8; zł 2; zł 30; zł 7; zł 18; zł 22 gr 10; zł 20; zł 3 gr 15",
        "opis_pozycji": "1) Wyrok dla [Maryanka Szymonowiczowa] przeciw [Jakub Zysk] (nakaz spłaty zł 8 przyznanych po św. Janie oraz dowód na sporne zł 2). 2) Inkwizycja na instancję niewiernej [Zoruchowa] — zeznanie byłego podwójciego [Jan Barankowicz] o pożyczeniu zł 30 przez nieboszczyka [Tereń] żydowskiemu kowalowi [Jan Kowalik] (z czego kowal nie oddał i wolał ustąpić ogrodu). 3) Proces [Maryanka] (wspomniany też winiarz [Szymanowski]) przeciw [Józef Godowski] o jęczmień, żyto, gorzałkę i taraski (dług zł 22 gr 10, oddano zł 20, pozostało zł 3 gr 15; nakaz przysięgi stron).",
        "transkrypcja": (
            "...Aktorką a Pozwanym Sław. Jakubem Zyskiem [Zysk] oto ratione długu zł 10, Pozwany przyznaie zł 8 a o złotych 2 sprzecza. Sąd ninieyszy sprawy wyrozumiawszy y one zruinowawszy nakazuie aby Pozwany zł 8 przyznanych oddał na iutro po ś. Janie o sprzeczne zaś zł 2 aby Aktorka stawiła swiadectwo w piątek od tego piątku za tydzień.\n\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Niewierney Zoruchowey [Zoruchowa] wysłuchana iest inkwizycya ktorey inkwizycyi iest takowy tenor.\n"
            "1mus Testis Sław. Jan Barankowicz [Barankowicz] będąc na ten czas Podwoycim przy nieboszczyku Panu Woyciechu była sprawa w sądzie o złotych trzydzieści ktorych pożyczył Niewierny Teren [Tereń] Nieboszczykowi Janowi Kowalikowi [Kowalik] Kowalik nie miał ich oddać bo zubożał był y pisał Terenowi lubo się nie bał tych pieniędzy przy sądzie Żyd stawać musiał tym kontentować gdyż nie miał co wziąć. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Niewierną Maryanką [Maryanka] Aktorką a Pozwanym Uciwym Jozefem Godowskim [Godowski] oto ratione winiarzem Szymanowskim [Szymanowski] oto ratione zboża jęczmienia korcy 6 korzec jęczmienia po zł 1 gr 20 uczyni zł 10, żyta korcy 3 korzec po zł 2 gr 10 za nie uczyni zł 7, gorzałki spuściw trzy za nie zł 18 taraski zł 3 z tey zboża wszystkiego kram taraski winiarz nie przyznaie y dwoch spustow gorzałki trzeci przyznaie spust takim sposobem że mogło tey kwartana narbić się gdyż się nie zawsze dobrze udawała y pieniędzmi złotych 22 gr 10 na ktore zł 20 oddał Pozwany Aktorki zł 3 gr 15 restat ieszcze winien Aktorce zł 19 gr 5. Sąd ninieyszy sprawy wyrozumiawszy nakazuie aby Pozwany Jozef Godowski [Godowski] przysiągł iako nie winien oddał pustow korca do Winiarni Maryanczyney o drugiego zaś zboża taraski co to wybrał do siebie z winiarni Maryanczyney ten nie wie kiedy to brał Szymanowski zaś aby przysiągł z małżonką swoią iako nie winien żadnego zboża y ziarna y teyże dwoch gorzałki ktory przysięgę maią wykonać po..."
        ),
        "uwagi": "Paginacja 150 u góry i u dołu. Dokończenie sprawy Józefa Godowskiego przechodzi na fol. 150v (skan #306).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 306,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 150v",
        "data_rok": "1724",
        "data_szczegolowa": "ok. 14 VI 1724",
        "kategoria": "Szkody polne i inkwizycje",
        "osoby_i_podmioty": "Józef Godowski [Godowski]; Maryanka [Maryanka]; Franciszek Jardzyk [Jardzyk]; Kasper Frankiewicz [Frankiewicz]; Szymon Stankiewicz [Szymon Stankiewicz]; Marcin Kępa [Kępa]; Stanisław Tobiaszek [Tobiaszek]; Jakub Zysk [Zysk]; Giziński [Giziński]; Paweł Wiatr [Wiatr]; Jakub Giziński [Giziński]; Stanisław Relianek [Relianek]; Jan Barankowicz [Barankowicz]",
        "kwoty_podatki": "zł 19 gr 5; zł 6; zł 25 gr 5",
        "opis_pozycji": "Pięć wpisów z czerwca 1724 r. (ante Octavam Corporis Christi): 1) dokończenie wyroku dla [Józef Godowski] (spłata zł 25 gr 5 w dwie niedziele i kara więzienia); 2) wizja popasionego zboża (żyta i owsa na 8 zagonach) [Franciszek Jardzyk]; 3) inkwizycja z instancji wójta [Frankiewicz] i [Szymon Stankiewicz] — zeznają wójt zarzecki [Marcin Kępa] (o rozmowie ze [Stanisław Tobiaszek] o pieniądzach z komory) i [Jakub Zysk]; 4) zeznanie [Marcin Kępa] z instancji [Giziński] przeciw [Paweł Wiatr] o groźby wywleczenia [Jakub Giziński] z cmentarza; 5) początek protestacji [Marcin Kępa] przeciw [Stanisław Relianek] o obelgę za prezydentury [Jan Barankowicz].",
        "transkrypcja": (
            "...tak dług zaś zł 19 gr 5 y za spust gorzałki zł 6 co uczyni zł 25 gr 5 ten dług ma wypłacić za niedziel dwie a teraz ma pójść na więzienie za to że sobie posponował sąd y według komplanacyi nie sprawował się z ktorego nie wynidzie aż się za to czy zadość uczyni Aktorce.\n\n"
            "Actum Coram Officio Advocatiali ante Octavam Corporis Christi Proxima 1724 Ano [ok. 14 VI 1724].\n"
            "Visia popasionego zboża Uciwego Franciszka Jardzyka [Jardzyk] naprzód żyta spasionego y drogę przez niego uczynioną w tym życie na szkody na snopow 6 owsa spasionego przez staie ośmią zagonami. Sub Eodem Actu.\n\n"
            "Na instancyą Zacnie Sław. Kaspra Frankiewicza [Frankiewicz] Woyta y Szymona Stankiewicza [Szymon Stankiewicz] wysłuchana iest inkwizycya ktorey inkwizycyi iest takowy tenor.\n"
            "1mus Testis Marcin Kępa [Kępa] Woyt Zarzecki tacto pectore hac formalia recognovit: iż z Miasta idąc we żniwa pytał mnie Stanisław Tobiaszek [Tobiaszek] mówiąc czy coś dzicie bo ty tam y pisany y karzony a odpowiedziałem że nie wiem ale rzekł kto Pan Woyt y Pan Kowier y Pisarz położyli sobie stawieć ram pieniędze co są w komorze nakazane nareparacyą to mówi y po tym po drugi raz pytał.\n"
            "2dus Testis Sław. Jakub Zysko [Zysk] tacto pectore hac formalia recognovit. Sub Eodem Actu.\n\n"
            "Na instancyą Sław. Gizinskiego [Giziński] przeciwko Pawłowi Wiatrowi [Wiatr] Uciwy Mar. Kępa [Kępa] tacto pectore hac formalia recognovit: iż kunsens przywiozł Pan Skafka do Urzędu aby mu chałupę kazali postawić tam poszedł rozkazywać y tam słyszał żeby od Pawła Wiatrka [Wiatr] co mówił na Sław. Jakuba Gizinskiego [Giziński] aby go ołoką wywleczono ze cmentarza że zaraz pochwałaią. Sub Eodem Actu.\n\n"
            "Przed tymże Urzędem Uciwy Mar. Kępa [Kępa] personaliter stanąwszy solennie się protestował przeciw Stanisławowi Reliankowi [Relianek] iż on pro..."
        ),
        "uwagi": "Ostatnia protestacja Marcina Kępy przeciw Stanisławowi Reliankowi przechodzi na fol. 151r (skan #307).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 307,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 151r (pag. 151)",
        "data_rok": "1724",
        "data_szczegolowa": "28 VI – 30 VI 1724",
        "kategoria": "Spory sąsiedzkie i inkwizycje",
        "osoby_i_podmioty": "Marcin Kępa [Kępa]; Stanisław Relianek [Relianek]; Jan Barankowicz [Barankowicz]; Wawrzyniec Bzdzik [Bzdzik]; Łukaszowa Zarabiaczka [Zarabiaczka]; Łukasz Kamiński [Kamiński]; Marcinowa Kępina [Kępina]; Stanisławowa Pyzikowa [Pyzikowa]; Piotr Kubinek [Kubinek]; Anna Sosnowikowa [Sosnowikowa]; Bartłomiej Kowalczyk [Kowalczyk]",
        "kwoty_podatki": "grzywien 4",
        "opis_pozycji": "1) Dokończenie protestacji [Marcin Kępa] przeciw [Stanisław Relianek] o zniewagę na gospodzie w sprawie pieniędzy miejskich za prezydentury [Jan Barankowicz]. 2) 28 VI 1724 (Feria 4ta ante Festum SS. Apostolorum Petri et Pauli): wyrok w sprawie [Wawrzyniec Bzdzik] i jego siostry wdowy [Łukaszowa Zarabiaczka] przeciw [Łukasz Kamiński], [Marcinowa Kępina] i [Stanisławowa Pyzikowa] o wyprowadzenie z domu oraz pobicie kamieniami (nakaz przeprosin i 1 dzień więzienia dla Pyzikowej). 3) Początek inkwizycji na instancję niewiernego [Piotr Kubinek] o kradzież krowy — zeznają [Bartłomiejowa Kowalczykowa] oraz (30 VI 1724) wdowa [Anna Sosnowikowa].",
        "transkrypcja": (
            "...testantowi zadał publice na Gospodzie przy ludziach że zjadłby za pospolstwe pieniądze kiedy kupił za Rezydencyi Sław. Jana Barankowicza [Barankowicz].\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Sanctorum Apostolorum Petri et Pauli Proxima 1724 Ano [28 VI 1724].\n"
            "W sprawie y Akcyi między Uciwym Wawrzyńcem Bzdzikiem [Bzdzik] y Siostrą iego Łukaszową Zarabiaczkową [Zarabiaczka] Wdową Aktorami a Pozwanemi Uciwym Łukaszem Kamińskim [Kamiński] Małżonką iego Marcinową Kępiną [Kępina] Stanisławową Pyzikową [Pyzikowa] oto ratione poswaru między niemi. Sąd między stronami sprawy wyrozumiawszy y one zruinowawszy nakazuie ażeby Łukasz Kamiński [Kamiński] wyprowadził się do swego inszego od Aktora od dnia dzisiejszego za tydzień, Aktor zaś aby szkody przestrzegał y sam nie czynił w zbożu pozwanego ktore na iego polu zasiał. Aktorowie y Pozwani aby się przeprosili między sobą publice przy Urzędzie zaś [Kępina] y Uciwa Pyzikowa [Pyzikowa] że się mieszała między tak bliskie pokrewieństwo y na dom ich nachodziła bezrządnie kamieniami zęby chciała wybijać za to maią pójść na więzienie na dzień ieden a tam ztąd wyszedłszy maią przeprosić Aktora y Siostrę w domu ich przy dwoch sąsiadach. Wadia napotym ktora by strona stronie okazyą dała ma bydź ta strona karana więzieniem przez cały tydzień y grzywien ma dać cztery per medium sądowi y stronie.\n\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Niew. Piotra Kubinka [Kubinek] wysłuchana iest inkwizycya.\n"
            "1mus Testis Bartłomieyowa Kowalczykowa [Kowalczyk]: w dzień rano wstawszy to iest w dzień sobotni weszli za mną na południe nieprzyszła wydoiłam iey y otworzywszy drzwi wygnałam krowę y słyszałam iż ten pastuch gadał z Kępiną [Kępina] o krowę.\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sancti Petri et Pauli Apost. Proxima 1724 Ano [30 VI 1724].\n"
            "2dus Testis Anna Sosnowikowa [Sosnowikowa] Wdowa sub juramento hac formalia recognovit: iusz temu dwie niedzieli iutro wyganiawszy do Słupkowskiego pastuchy krowy idąc nazad po południu Kaśkę Baranżankę odchybywała drzwi wygnała..."
        ),
        "uwagi": "Paginacja 151 u góry i u dołu. Dalszy ciąg zeznania Anny Sosnowikowej przechodzi na fol. 151v (skan #308).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 308,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 151v",
        "data_rok": "1724",
        "data_szczegolowa": "30 VI – 3 VII 1724",
        "kategoria": "Spory cywilne i obelgi",
        "osoby_i_podmioty": "Anna Sosnowikowa [Sosnowikowa]; Piotr Kubinek [Kubinek]; Moszko Kubinek [Moszko Kubinek]; Jan Garnczki [Garnczki]; Wojciech Siński [Siński]; Stanisław Decyk [Decyk]; Bartosz Decyk [Decyk]; Antoni Jajczyk [Jajczyk]; Stanisław Relianek [Relianek]; Stanisław Bzdzik [Bzdzik]; Stanisław Balasa [Balasa]; Janowa Pyzikowa [Pyzikowa]; Stanisław Podmiejski [Podmiejski]; Jan Pyzik [Pyzik]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Pięć wpisów z przełomu czerwca i lipca 1724 r.: 1) dokończenie zeznania [Anna Sosnowikowa] o krowie [Piotr Kubinek]; 2) dylacja dla [Moszko Kubinek] z małżonką przeciw [Jan Garnczki] i [Wojciech Siński] o zaginioną krowę; 3) 3 VII 1724 (Feria 2da post Festum Visitationis M.V.): protestacja [Stanisław Decyk] przeciw bratu [Bartosz Decyk] o obrazę w bóżnicy i słowa nieuczciwe; 4) dylacja dla [Antoni Jajczyk] przeciw [Stanisław Relianek] o pobicie na gospodzie; 5) dylacja dla [Stanisław Bzdzik] z małżonką przeciw [Stanisław Balasa] i [Janowa Pyzikowa] o poswar, oraz początek sprawy [Stanisław Podmiejski] przeciw [Jan Pyzik].",
        "transkrypcja": (
            "...tę krowę Kubinkową [Kubinek] pastucha ią do bydła zajął y bicem ią zgoriewi zaciął rzekł iey to powiedał krowo długo to ty z chłopem sypiasz iam się z tego rozśmiała wten ze drwi do tam krowę kerem nieczyną chromą rano y prosiła mnie aby z drogi dularzę zaiść pastucha. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Niewiernym Moszkiem Kubinkiem [Moszko Kubinek] y Małżonką iego Aktorami a Pozwanemi Janem Garnczkim [Garnczki] y Woyciechem Sińskim [Siński] oto ratione krowy ktora zginęła w sobotę iusz temu niedziel 3 daie dylacyi do poniedziałku blisko przyszłego aby pozwani stawili swiadectwo z tey strony na ktorą się zabieraią y stanęli z gotowością pod temi terminami.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Feria 2da post Festum Visitationis M.V. Proxima 1724 [3 VII 1724].\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwy Stanisław Decyk [Decyk] solennie protestował przeciw Uciwemu Bartoszowi Decykowi [Bartosz Decyk] iż on zapomniawszy boiaźni Bożey y miłości bliźniego protestanta w bożnicy publikował y słowami nieuczciwemi zbeształ. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Uciwym Antonim Jayczykiem [Jajczyk] Aktorem a Pozwanym Uciwym Stanisławem Reliankiem [Relianek] oto ratione pobicia Aktora na Gospodzie w tey sprawie daie się dylacyi do środy blisko przyszłey aby swiadectwo obiedwie strony stawiły y Aktor o pobicie Pozwany zaś o zadanie słow. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Stanisławem Bzdzikiem [Bzdzik] z Małżonką Aktorami a Pozwanemi Uciwym Stanisławem Balasą [Balasa] y Janową Pyzikową [Pyzikowa] oto ratione poswaru między sobą w tey sprawie daie się dylacyi obuma stronom aby swiadectwo stawiły na środę blisko przyszłą y stanęli z gotowością pod temi terminami. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Stanisławem Młynarzem Podmiejskim [Podmiejski] y Małżonką iego Aktorami a Pozwanym Uciwym Janem Pyzikiem [Jan Pyzik]..."
        ),
        "uwagi": "Ostatnia sprawa przechodzi na fol. 152r (skan #309).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 309,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 152r (pag. 152)",
        "data_rok": "1724",
        "data_szczegolowa": "3 VII 1724",
        "kategoria": "Spory domowe i służbowe",
        "osoby_i_podmioty": "Stanisław Podmiejski [Podmiejski]; Jan Pyzik [Jan Pyzik]; Wojciech Wolarczyk [Wolarczyk]; Mikołaj Nowaczyk [Nowaczyk]; Bartosz Mędala [Mędala]; Szymon Stankiewicz [Szymon Stankiewicz]; Kazimierz Kępka [Kępka]",
        "kwoty_podatki": "grzywien 6; grzywien 4",
        "opis_pozycji": "Trzy wpisy z 3 VII 1724 r.: 1) dokończenie sprawy [Stanisław Podmiejski] przeciw [Jan Pyzik] o poswar i wywołanie słów nieuczciwych przez czeladź (nakaz przeprosin w domu, tydzień więzienia i vadium 6 grzywien); 2) dylacja w sporze [Wojciech Wolarczyk] z [Mikołaj Nowaczyk] o sukcesję po rodzicach i poswar małżonek (świadek [Bartosz Mędala]); 3) wyrok w sprawie burmistrza [Szymon Stankiewicz] przeciw parobkowi [Kazimierz Kępka] o porzucenie służby przed żniwami (nakaz powrotu do służby i zapłaty całego roku, z zastrzeżeniem 4 grzywien dla ojca za podmawianie syna).",
        "transkrypcja": (
            "...oto ratione poswaru y wołania słow nieuczciwych za Aktora ktory to poswar stał się między nimi z dzieci in alias z chłopa pozwanego iż złe wyrządził chłopcu Aktorowemu. Sąd ninieyszy sprawy między stronami wyrozumiawszy nakazuie aby Pozwany Jan Pyzik [Jan Pyzik] z Małżonką swoią przeprosił Aktorow w domu ich w tymże dwie ludzi dnia dzisieyszego vadia napotym ktora by strona miała stronie dała okazyą na pozwanego więzienia tydzień siedzieć na Aktorow grzywien 6 po połowie stronie y sądowi. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Uciwym Woyciechem Wolarczykiem [Wolarczyk] Aktorem a Pozwanym Uciwym Mikołaiem Nowaczykiem [Nowaczyk] oto ratione poswaru między sobą y sukcesyi pozostałey po rodzicach Małżonki Aktora y Pozwanego daie się dylacyi w tey sprawie obuma stronom aby swiadectwo stawili Bartosza Mędalę [Mędala] na środę blisko przyszłą y stanęli do sprawy pod temi terminami. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Sław. Szymonem Stankiewiczem [Szymon Stankiewicz] Burmistrzem Aktorem a Pozwanym Kazimierzem Kępką [Kępka] parobkiem młodzieńcem. Aktor się skarżył na pozwanego że pozwany ze służby odszedł na czas dobry kiedy było roboty za żniwa, Pozwany zaś wymawia się tem iż starych skarży poszedł ze koń zachromał y konia nie miałem czym robić ani statku dobrego. Sąd ninieyszy sprawy wyrozumiawszy między stronami nakazuie aby Pozwany zaraz poszedł do Aktora y do służby aby dosłużył Aktor zaś aby pozwanemu tak zapłacił za rok cały iako insi gospodarze parobkom swym płacą. Vadia napotym gdyby się pokazało na oyca pozwanego aby go odmawiał albo przechowywał u siebie ma dać grzywien cztery Sądowi y więzienia trzy dni siedzieć także i na Pozwanego gdyby..."
        ),
        "uwagi": "Paginacja 152 u góry i u dołu. Wyrok chroniący ciągłość służby parobka przed żniwami.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 310,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 152v",
        "data_rok": "1724",
        "data_szczegolowa": "ok. 5 VII 1724",
        "kategoria": "Inkwizycje i bójki",
        "osoby_i_podmioty": "Antoni Jajczyk [Jajczyk]; Marcin Tasowicz [Tasowicz]; Stanisław Relianek [Relianek]; Jakub Świątek [Świątek]; Leybuś Boruchowicz [Laybuś Boruchowicz]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Inkwizycja na instancję [Antoni Jajczyk] w sprawie bójki ze [Stanisław Relianek] w szynku u syna [Laybuś Boruchowicz] (Leybusia Borachowego): zeznają [Marcin Tasowicz] (o piciu półkwarterka gorzałki i bójce na czupryny) oraz [Jakub Świątek] (o kłótni przy stole o 'pośladek' i uderzeniu w gębę).",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Cras. Proxima 1724 [ok. 5 VII 1724].\n"
            "Na instancyą Uciwego Antoniego Jayczyka [Jajczyk] wysłuchana iest inkwizycya ktorey inkwizycyi iest takowy tenor.\n"
            "1mus Testis Uciwy Mar. Tasowicz [Tasowicz] tacto pectore hac formalia recognovit: iż ia idąc w niedzielny dzień ku chacie moiey z tych wyszedł Stanisław Relianek [Relianek] y namawiał żeby gadali oba z Uciwym Antonim Jayczykiem [Jajczyk] w tym Stasiu prosił mnie na półkwarterek gorzałki iam pójść nie chciał wziąwszy czapkę Jayczyka poszli z sobą Jayczyk na mnie zawołał pójśćże wróć się tam wrocił do nich co zastałem w izbie kwaterkę wódki y pił do mnie widziałem że się dopił do mnie a łatwiej gorszy do niego w tym się zwałkał Stasiełko zaskoczywszy uchwycił go za rękę prawą Hałianka a on z lewą Antoniego Jayczyka uderzył w tym raz y drugi odchroniłem go od niego a co raz to go w głowę Jayczyka w drugą rękę pochwyciwszy się obadwa za czupryny na obadwa padli.\n"
            "2dus Testis Uciwy Jakub Swiątek [Świątek] tacto pectore hac formalia recognovit: iż ia przyszedłszy do Leybusia Borachowego [Laybuś Boruchowicz] syna y zastałem tamże Relianka y Jayczyka w tym mówił Relianek do Jayczyka co mi ty za pośladek pokarmiesz tego pośladka iednego drugiemu mówili ia mam pośladek com kupił y na nim siedzi a drugi ułożył w tym w gębę go wyciął naypierwey Stanisław Relianek [Relianek] Jayczyka y powtore znowu przy stole dał Jayczykowi w gębę Jayczyk zaś się uchwyciwszy za łby obadwa się wywrocili na ziemię."
        ),
        "uwagi": "Szczegółowy zapis bójki karczemnej u Leybusia Boruchowicza.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 311,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 153r (pag. 153)",
        "data_rok": "1724",
        "data_szczegolowa": "ok. 5 VII 1724",
        "kategoria": "Nieruchomości i długi",
        "osoby_i_podmioty": "Jakub Chutek [Chutek]; Kazimierz Młynarczyk [Młynarczyk]; Wawrzyniec Laskowski [Laskowski]; Zoruchowa [Zoruchowa]; Kowalik [Kowalik]; Maryanka [Maryanka]; Kazimierz Łabęcki [Łabęcki]; Tomichowa Wdowa [Tomichowa Wdowa]; Jan Kowalik [Kowalik]",
        "kwoty_podatki": "półtrzeciego talara; zł 9 gr 3; zł 30",
        "opis_pozycji": "Cztery wpisy z początku lipca 1724 r.: 1) ugoda [Jakub Chutek] z [Kazimierz Młynarczyk] o oddanie półtrzeciego talara; 2) zeznanie [Wawrzyniec Laskowski] o dzierżawie ogródka kowalikowskiego przez dwa lata od wdowy [Zoruchowa] za czynsz chłopców (po odejściu [Kowalik]); 3) sprawa niewiernej [Maryanka] przeciw sław. [Kazimierz Łabęcki] o dług zł 9 gr 3 (nakaz przysięgi); 4) początek sprawy niewiernej [Tomichowa Wdowa] przeciw [Jan Kowalik] o ogródek kowalikowski z długiem zł 30.",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uciwym Jakubem Chutkiem [Chutek] Aktorem a Pozwanym Uciwym Kazimierzem Młynarczykiem [Młynarczyk] oto ratione półtrzeciego talara ktorego Aktorowi należy rzekł Pozwany niech tego półtrzeciego talara oddał przy sądzie publice Aktorowi.\n\n"
            "Sub Eodem Actu.\n"
            "Uciwy Wawrzyniec Laskowski [Wawrzyniec Laskowski] to zeznał iż ia trzymaiąc Ogrodek Kowalikowski nazwany ktory w sekwestrze u Żydowki Zoruchowey [Zoruchowa] wdowy ten ogrodek trzymałem przez dwa roki u niey y zgodziłem się z nią od tego ogrodka czynszu na dwie pary trzewików na rok, w ieden ulgny par chłopcu y a drugie pare na sie samą y oddałem drugiego zaś roku nie dałem tylko iednę parę samey Zoruchowey a drugą nie dałem chłopcu bo się Kowalik z niey sprosił w to do mnie na trzy ten ogrodek był pusty iam go wyczyścił y wykopał także y ogrodziłem na mai rok Kowalik mi ogrody zapłacił na wiosnę.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewierną Maryanką [Maryanka] Aktorką a Pozwanym Sław. Kazimierzem Łabęckim [Łabęcki] oto ratione długu złotych Nro 9 gr 3 ktorych pozwany nie przyznaie Aktorce y do zabrania się do przysięgi. Sąd Ninieyszy sprawy wyrozumiawszy między stronami y one zruinowawszy nakazuie aby Pozwany na ten dług iako Aktorce nie winien jurament wypełnił w piątek blisko przyszły po wykonaney zaś przysiędze wolny iest od impetycyi Aktorki.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewierną Tomichową Wdową [Tomichowa Wdowa] Aktorką a Pozwanym Uciwym Janem Kowalikiem [Kowalik] oto ratione Ogrodka nazwanego Kowalikowski na ktorym dług ma..."
        ),
        "uwagi": "Paginacja 153 u góry i u dołu. Dokończenie sprawy o ogródek kowalikowski na skanie #312.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 312,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 153v",
        "data_rok": "1724",
        "data_szczegolowa": "ok. 5 VII 1724",
        "kategoria": "Nieruchomości i kontumacje",
        "osoby_i_podmioty": "Tomichowa Wdowa [Tomichowa Wdowa]; Jan Kowalik [Kowalik]; Tereń Kapłowicz [Tereń Kapłowicz]; Zoruch [Zoruch]; Wronina [Wronina]; Dawid Lisowski [Dawid Lisowski]; Jan Barankowicz [Barankowicz]; Tomasz Zdyb [Zdyb]; Maryanka [Maryanka]; Stanisław Balasa [Balasa]",
        "kwoty_podatki": "zł 30; grzywien 2",
        "opis_pozycji": "Trzy wpisy na fol. 153v: 1) wyrok w sprawie [Tomichowa Wdowa] przeciw [Jan Kowalik] o ogródek kowalikowski obciążony długiem zł 30 po nieboszczyku dziadzie [Tereń Kapłowicz] (wcześniej trzymany przez [Zoruch], wdowę [Wronina] i [Dawid Lisowski], z zeznaniem [Jan Barankowicz]) — nakaz oddania ogrodu powódce z powodu niemożności spłaty długu; 2) kontumacja i grabienie [Tomasz Zdyb] na instancję [Maryanka]; 3) początek kontumacji [Stanisław Balasa] za niestawiennictwo z dylacji.",
        "transkrypcja": (
            "...Aktorka złotych Nro 30 po Niewiernym Tereniu Kapłowiczu [Tereń Kapłowicz] dziadu swym iako się z inkwizycyi pokazało ktory to Ogrodek miał w possessyi swoiey Niewierny Zoruch [Zoruch] Mąż Aktorki y trzymała od niego nieboszka Wronina [Wronina] przed burkami po tym we ruinę pusto leżał po niey zaś trzymał ten ogrodek U. Dawid Lisowski [Dawid Lisowski] y ten także płacił z niego czynsz Aktorce przez dwa roki na co iest inkwizycya opisana. Pozwany zaś odebrał od Lisowskiego y do tych czas trzyma a Aktorce czynszu nie płaci mówiąc że to moia oycowizna długu ia żadnego sobie nie winien ani wiem o iakim długu. Sąd ninieyszy sprawy między stronami wysłuchawszy y one zruinowawszy ponieważ się pokazało z inkwizycyi Sław. Pana Barankowicza [Barankowicz] na ow czas y teraz Podwoycim będącego ktory zeznał że winien był długu złotych Nro 30 Niewiernemu Tereniowi Kapłowiczowi [Tereń Kapłowicz] Ociec nieboszczyk Pozwanego y nie miał czym płacić będąc przypozwany na ow czas do sądu gdzie sąd przyznał ten dobrowolnie zeznał że nie mam czym płacić w tych pieniądzach puszczam ten Ogrodek Tereniowi Kapłowiczowi lubo się tych pieniędzy nie stroił. Więc czy teraz Pozwany Jan Kowalik [Kowalik] tym się justifikuie że ia nie mam czym płacić tego długu ustępuie swey sukcesyi Aktorce. Sub Eodem Actu.\n\n"
            "Będąc przypozwany Uciwy Tomasz Zdyb [Zdyb] od Niewierney Maryanki [Maryanka] a nie stanął y sam za nieposłuszeństwo iest Contumax in cuius contumaciam decernitur pograbić go iako iuż był pograbiony ponieważ zadość nie czyni co winien y stawać nie chce rozprawić się. Sub Eodem Actu.\n\n"
            "Będąc przypozwany Uciwy Stanisław Balassa [Balasa] y z dylacyi onemu nakazano aby bez pozwu na dzień dzisieyszy stanął z swiadkami a nie stanął za nieposłuszeństwo iest Contumax in cuius..."
        ),
        "uwagi": "Dokończenie kontumacji Stanisława Balasy przechodzi na fol. 154r (skan #313).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 313,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 154r (pag. 154)",
        "data_rok": "1724",
        "data_szczegolowa": "ok. 5 VII 1724",
        "kategoria": "Spory cywilne i rodzinne",
        "osoby_i_podmioty": "Stanisław Balasa [Balasa]; Marcinowa Pankowa [Pankowa]; Matyjasz Rozyński [Rozyński]; Stanisław Decyk [Decyk]; Bartosz Decyk [Bartosz Decyk]",
        "kwoty_podatki": "grzywien 2; zł 6; gr 26; gr 50; zł 3 gr 15; gr 28",
        "opis_pozycji": "1) Dokończenie kontumacji [Stanisław Balasa] (2 grzywny dla strony i sądu). 2) Wyrok w sprawie [Marcinowa Pankowa] przeciw sław. [Matyjasz Rozyński] o sadło, słoninę, kiełbasy i wełnę (nakaz rozliczenia długu zł 3 gr 15 z potrąceniem za wełnę i zwrotu reszty). 3) Wyrok w sprawie braci [Stanisław Decyk] i [Bartosz Decyk] z małżonką o kłótnię i spór wybuchły z bójki żon — nakaz publicznych przeprosin przy urzędzie i zgody w domu pod groźbą tygodnia więzienia.",
        "transkrypcja": (
            "...Contumacionem decernitur poena duo Marcarum per medium parti et Judicio. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Uciwą Marcinową Pankową [Pankowa] Aktorką a Pozwanym Sław. Matyaszem Rozynskim [Rozyński] oto ratione sadła, słoniny ktore wziął Pozwany od Aktorki wełny funt przędziwney za ktorą pretenduie Aktorka zł 6 z konopią szorcową ktorą winien Aktorce a Pozwany przyznaie kiełbas 2 y słoniny gr 26 Pozwany zaś sobie pretenduie korców gr 50 y omieszkanie w robocie około Aktorki. Sąd Ninieyszy sprawy między stronami wyrozumiawszy nakazuie aby Aktorka oddała Pozwanemu długu złotych Nro 3 gr 15 wełna zaś kiełbasy słonina maią iść na stracenie na stronę pozwanego gr 28 aby oddał pozwany Aktorce ktore przyrzekł za kożuch także sadło y słoninę ktorą ma u siebie aby pozwany oddał Aktorce.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uciwym Stanisławem Decykiem [Decyk] Aktorem a Pozwanym Uciwym Bart. Decykiem [Bartosz Decyk] Bratem iego y Małżonką iego oto ratione poswaru między Bracią ktory poswar z żonek stał się. Sąd Ninieyszy sprawy między stronami wyrozumiawszy nakazuie aby się obie strony przeprosiły publice przy Urzędzie teraz zaraz y między niemi w domu była zgoda aby się nie wadziły tak Małżonki iako y Bracia. Vadia napotym ktora by strona stronie okazyą dała ma ta strona karana być więzieniem tydzień ieden."
        ),
        "uwagi": "Paginacja 154 u góry i u dołu. Charakterystyczny wyrok pojednawczy między zwaśnionymi rodzinami braci Decyków.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 314,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 154v",
        "data_rok": "1724",
        "data_szczegolowa": "7 VII 1724",
        "kategoria": "Dekrety karne i inkwizycje",
        "osoby_i_podmioty": "Antoni Jajczyk [Jajczyk]; Stanisław Relianek [Relianek]; Stanisław Młynarz Podmiejski [Podmiejski]; Stanisław Balasa [Balasa]",
        "kwoty_podatki": "grzywien 6",
        "opis_pozycji": "Dwa wpisy z 7 VII 1724 r. (Feria 6ta post Festum Visitationis B.M.V.): 1) wyrok w sprawie [Antoni Jajczyk] przeciw [Stanisław Relianek] o pobicie przy gorzałce na gospodzie — skazanie Relianka za samowolę („sobie urząd lekce ważył”) na 6 grzywien, 3 dni więzienia i przeprosiny; 2) początek procesu [Stanisław Młynarz Podmiejski] z małżonką przeciw [Stanisław Balasa] z małżonką o wzajemny poswar kobiet i obelgę o chłopie Pyzika.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Visitationis Beatae Mariae Virginis Proxima 1724 [7 VII 1724].\n"
            "W sprawie y Akcyi między Uciwym Antonim Jayczykiem [Jajczyk] Aktorem a Pozwanym Uciwym Stanisławem Reliankiem [Relianek] oto ratione pobicia w dzień niedzielny y przed tym Matki naywyższey Pozwany zaprosił się na gorzałkę Aktora przy ktorey gorzałce bił w gębę Aktora y za czuprynę uchwycił iako się w inkwizycyi pokazało a bron Boże na ten czas na mulcu większego przypadku albo z tey strony albo z tey żeby był ktory z nich poraniony albo broń Boże y na ten czas śmierci. Sąd Ninieyszy sprawy między stronami wysłuchawszy y one zruinowawszy nakazuie Pozwanemu za to że sobie urząd lekce ważył y posponował będąc pod prawem sobie sprawiedliwość uczynił na Gospodzie publice przy ludziach zacnych y innych przy tak wielkim święcie że na ten czas w ten dzień było święto uroczyste za tę panę powinien Pozwany dać grzywien sześć per medium parti et Judicio y więzieniem trzy dni siedzieć z ktorego nie wyjdzie ażby nie oddał tych grzywien albo się zadość złożył po wyściu zaś z więzienia aby publice Aktora przy Urzędzie przeprosił. In quantum Pozwany z tego zadanego słowa ma wolne prawo.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Stanisławem Młynarzem Podmieyskim [Podmiejski] y Małżonką iego Aktorami a Pozwanemi Uciwym Stanisławem Balasą [Balasa] y Małżonką oto ratione poswaru między sobą strony gąsienic y zadania żon iedna stronie z kąd wyszła niezgoda a Małżonki sobie zadały kurwstwo y wywoływały się na żadny nie pokazały y swiadectwa na to obie strony nie pokazały tylko Aktorka pokazała swiadectwo że chłopa Pyzikow to zgorę zabił..."
        ),
        "uwagi": "Dokończenie wyroku w sprawie Podmiejskiego przeciw Balasie przechodzi na fol. 155r (skan #315).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 315,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 155r (pag. 155)",
        "data_rok": "1724",
        "data_szczegolowa": "8 VII – 11 VII 1724",
        "kategoria": "Spory cywilne i nieruchomości",
        "osoby_i_podmioty": "Stanisław Podmiejski [Podmiejski]; Stanisław Balasa [Balasa]; Paweł Jedencarz [Jedencarz]; Stanisław Brzezin [Brzezin]; Jan Potokowski [Potokowski]",
        "kwoty_podatki": "grzywien 10; zł 30; zł 10",
        "opis_pozycji": "1) Dokończenie wyroku w sprawie [Stanisław Podmiejski] przeciw [Stanisław Balasa] (nakaz przeprosin przy ludziach w domu, zwrot kosztów i vadium 10 grzywien oraz tydzień więzienia). 2) 8 VII 1724 (Sabbatho ipso Festo S. Kiliani): wyrok dla [Paweł Jedencarz] przeciw [Stanisław Brzezin] ([Stanisław Brzezin Młynarz Podmiejski]) o klacz postawioną do konowała za zł 30 — nakaz zwrotu zł 10 za koszty i przeproszenia przy urzędzie. 3) 11 VII 1724 (Feria 3tia ante Festum S. Margaretae): intromisja placu pustego Sacrozowskiego bez sukcesorów nadanego przez urząd na budowanie się [Jan Potokowski] wedle baszty zwanej Baba.",
        "transkrypcja": (
            "Sąd Ninieyszy sprawy wyrozumiawszy nakazuie aby Pozwani Aktorow przeprosili y sławę dobrą przywrócili przy ludziach w tydzień gąsienica w domu Aktorow koszta wszystkie prawne aby Pozwany Aktorowi oddał, Vadia napotym grzywien ktora by strona dała okazyą inna ma dać grzywien 10 stronie y sądowi per medium y więzienia tydzień siedzieć.\n\n"
            "Actum Coram Officio Advocatiali Composito Feria die Sabbathi Ipso Festo Sancti Kiliani Proxima 1724 [8 VII 1724].\n"
            "W sprawie y Akcyi między Uciwym Pawłem Jedencarzem [Jedencarz] Furmanem Aktorem a Pozwanym Uciwym Stanisławem Brzezinem Młynarzem Podmieyskim [Brzezin] oto ratione klaczy w ktorey Pozwany się w pokrzywę żadnych dokumentow y swiadectwa na to zadanego nie maiąc iako by miała być chora Pozwany Aktora przyaresztował y tę klacz aby konowałowi stawił, Aktor według dylacyi sub Actum Feria 6ta post Festa Solemnia Resurrectionis Christi eodem Anno tę klacz stawiwszy Aktor Pozwany dokumentow do niey nie miał w czym Aktor pretenduie sobie kosztow zł Nro 30 w omieszkaniu y pismie tey expensy. Sąd Ninieyszy sprawy między stronami wysłuchawszy wyrozumiawszy y one zruinowawszy nakazuie aby Pozwany Aktorowi oddał za koszta zł Nro 10 teraz zaraz y aby przeprosił Aktora publice przy Urzędzie.\n\n"
            "Actum Coram Officio Composito Feria 3tia ante Festum Sanctae Margarethae Proxima 1724 Ano [11 VII 1724].\n"
            "Intromissia Placu nazwanego Sacrozowski ktory plac pusty był bez sukcessora puścił go Urząd Oboyga na budowanie się Uciwemu Janowi Potokowskiemu [Potokowski] wedle Baszty nazwaney Baba."
        ),
        "uwagi": "Paginacja 155 u góry i u dołu. Cenny wpis topograficzny o nadaniu pustego placu Sacrozowskiego przy baszcie 'Baba'.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 316,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 155v",
        "data_rok": "1724",
        "data_szczegolowa": "12 VII – 14 VII 1724",
        "kategoria": "Taksacje i spadki",
        "osoby_i_podmioty": "Wojciech Wolarczyk [Wolarczyk]; Mikołaj Nowaczyk [Nowaczyk]; Tomasz Nowaczyk [Nowaczyk]; Matyjasz Lis [Lis]; Kasper Frankiewicz [Frankiewicz]; Wojciech Potyrny [Potyrny]; Adam Wilczyński [Wilczyński]; Wojciech Tokarz [Tokarz]; Jakub Zysk [Zysk]; Antoni Jajczyk [Jajczyk]; Paweł Rymarczyk [Rymarczyk]",
        "kwoty_podatki": "zł 30; zł 400; zł 18; zł 9; zł 9 gr 10",
        "opis_pozycji": "Cztery wpisy z 12–14 VII 1724 r.: 1) dylacja dla [Wojciech Wolarczyk] przeciw [Mikołaj Nowaczyk] i bratu [Tomasz Nowaczyk] o sukcesję (zł 30), chałupę i stodołę; 2) 13 VII 1724: deklaracja [Matyjasz Lis] przed całym pospólstwem w sprawie wożenia drzewa (kaucja/kara zł 400); 3) 14 VII 1724 (Feria 6ta post Festum S. Margarethae): wizja szkód poczynionych wójtowi [Frankiewicz] przez [Wojciech Potyrny] w marchwi, prosie i jęczmieniu przez przysięgłych [Adam Wilczyński], [Wojciech Tokarz] i [Jakub Zysk]; 4) taksacja chałupy i stodoły Nowaczyków (stodoła zł 18, fundament chałupy zł 9, naprawa chałupy Wolarczykowej zł 9 gr 10) przy ławnikach i przyjaciołach [Antoni Jajczyk] i [Paweł Rymarczyk].",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Proxima Feria 4ta ante Festum Sanctae Margarethae Ano 1724 [12 VII 1724].\n"
            "W sprawie y Akcyi między Uciwym Woyciechem Wolarczykiem [Wolarczyk] a Pozwanemi Uciwym Mikołaiem Nowaczykiem [Nowaczyk] Młodzianem szwagrem Aktora oto ratione sukcesyi ktora się należy po Ich Rodzicach to iest po Matce Małżonki Aktora złotych Nro 30 wniesionych na grunt tudzież y zbudowania na tym gruncie Chałupy y Stodoły. W tey sprawie daie się dylacyi obuma stronom do piątku blisko przyszłego aby obu obiedwie strony wzięły z Urzędu ora Oszacowanie reparacyi Chałupy y Stodoły y dwoch sąsiadow ktorzy się znać mogą na tym teraz zaraz y aby stanęli Obiedwie strony z gotowością y brat młodszy pozwanego [Tomasz Nowaczyk] aby stawał w piątek przyszły na widzenie chałupy aby obiedwie strony należały do nich.\n\n"
            "Actum Coram Officio Composito Ipso Festo Sanctae Margarethae Proxima 1724 Ano [13 VII 1724].\n"
            "W ten dzień przy schadzce y całym Pospólstwie Matyasz Lis [Lis] to powiedział że ia wozić drzewa nie będę ani cegły a do tego tak powiedział a toż macie prawo na ktoreśmy dali złotych Nro 400.\n\n"
            "Actum Coram Officio Composito Feria 6ta post Festum Sanctae Margarethae V. et M. Proxima 1724 [14 VII 1724].\n"
            "Visia szkody poczynioney Sławetnemu Panu Woytowi [Frankiewicz] swinmi Uciwego Woyciecha Potyrnego [Potyrny] naprzod marchwie na trzech zagonach gorszej białey prosa wzdłuż połowę zagona ięczmienia połowę składu na ktorey visyi byli Sławetni Mężowie Adam Wilczynski [Wilczyński] B.J., Woyciech Tokarz [Tokarz], Jakub Zysko [Zysk] Ławnicy.\n\n"
            "Sub Eodem Actu.\n"
            "Taxa Chałupy y Stodoły Nowaczykow [Nowaczyk] naprzod Stodoła oszacowana zł Nro 18, Chałupa sam fundament złotych Nro 9 reparacyi około chałupy Wolarczykowey [Wolarczyk] dni 28 dzień po gr 10 uczyni zł 9 gr 10 słomy kop siedm snopkow poiedynkowych na ktorey taxie byli Sławetni Jakub Zysko [Zysk] Woyciech Tokarz [Tokarz] Ławnicy y z obudwoch stron przyjaciele z strony Nowaczykow Uci. Ant. Jayczyk [Jajczyk] z strony Wolarczka Uci. Paweł Rymarczyk [Rymarczyk] ktore strony takową obiedwie kontentowały..."
        ),
        "uwagi": "Cenna deklaracja Matyjasza Lisa na zgromadzeniu pospólstwa oraz szczegółowa taksacja budowlana (dniówka po 10 groszy).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 317,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 156r (pag. 156)",
        "data_rok": "1724",
        "data_szczegolowa": "14 VII 1724",
        "kategoria": "Spadki i szkody polne",
        "osoby_i_podmioty": "Wojciech Wolarczyk [Wolarczyk]; Mikołaj Nowaczyk [Nowaczyk]; Tomasz Nowaczyk [Nowaczyk]; Wojciech Potyrny [Potyrny]; Kasper Frankiewicz [Frankiewicz]; Wojciech Tokarz [Tokarz]; Andrzej Sadowski [Sadowski]",
        "kwoty_podatki": "zł 30; zł 9; zł 9 gr 10; zł 12; zł 46 gr 10; grzywien 10",
        "opis_pozycji": "1) Wyrok działowy między [Wojciech Wolarczyk] z małżonką a braćmi [Mikołaj Nowaczyk] i [Tomasz Nowaczyk] w sprawie spadku po dziadku i matce (rozliczenie zł 30 wniesionych na grunt, zł 9 za fundament chałupy, zł 9 gr 10 za reparację, słomy 8 kop i 12 zł ze stodoły — łącznie zł 46 gr 10 do wypłaty powodom w dwie niedziele pod vadium 10 grzywien i tygodnia więzienia). 2) Wizja szkody w grochu (4 snopy) i jęczmieniu (1 snop) [Wojciech Potyrny] wyrządzonej przez konie wójta [Frankiewicz] przez deputowanych [Wojciech Tokarz] i pisarza [Andrzej Sadowski].",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uciwym Woyciechem Wolarczykiem [Wolarczyk] y Małżonką iego Aktorami a Pozwanemi Mikołaiem [Nowaczyk] y Tomaszem Nowaczykami [Tomasz Nowaczyk] Bracią rodzonemi Aktorki oto ratione sukcesyi złotych trzydzieści albo posagu wniesionego na grunt za ktore złotych 30 wykupił kwaterę roli Dziad Aktorki y Pozwanych dla corki swey a matki ich na ktorey kwaterze postawił chałupę kosztem swym Dziad ich dla corki swey a matki ktoras chałupa zdekretowana tylko sam węgieł oszacowali za złotych Nro 9 reparacyi około tey chałupy ktorą reparował Aktor z Oyczyzmem swym dni 28 dzień po gr 10 uczyni zł 9 gr 10 iako ludzie oszacowali na tę chałupę dał Aktor kop 8 słomy poiedynkowych stodoły ktorą budował Ociec z matką ich to taxowali zł 18. Sąd Ninieyszy sprawy wyrozumiawszy y one zruinowawszy nakazuie aby Pozwani Aktorce oddali złotych 30 trzy części na Aktorkę czwarta na Pozwanych co uczyni na cztery części rozdzieliwszy złotych 22 Aktorce a na pozwanych zł 9 za węgieł chałupy aby spłacili zł 9 gdyż oni maią chałupę ktorą im Ociec z Matką postawił y wcale nie weszą reparacyą chałupy aby oddali Pozwani Aktorom zł 9 gr 10 y słomy kop 8, z stodoły aby oddali trzecią część złotych 6 a na nich zł 12 co uczyni wszystkiey summy ktorą maią Pozwani oddać Aktorom zł 46 gr 10 ktorą summę powinni wypłacić za niedziel dwie Aktorom y maią Aktorowie ustąpić aż Pozwani nie wypłacą zł 46 gr 10. Vadia między stronami in quantum by iakie hałasy albo czyni iakie miała być przez stronę ktora będzie winnieysza ma dać grzywien Nro 10 y więzienia tydzień siedzieć koszta prawne ktore maią Aktorowie aby pozwani wrocili Aktorom.\n\n"
            "Sub Eodem Actu.\n"
            "Visia szkody Uciwego Woyciecha Potyrnego [Potyrny] w grochu y ięczmieniu ktorą szkodę poczyniły konie Sław. Pana Woyta [Frankiewicz] naprzód szkody w grochu iest na snopow cztery w ięczmieniu zaś snop ieden na ktorey visyi byli deputowani Woyciech Tokarz [Tokarz] Ławnik Andrzej Sadowski [Sadowski] Pisarz."
        ),
        "uwagi": "Paginacja 156 u góry. Wzajemne rozliczenie szkód polnych wójta Frankiewicza i Wojciecha Potyrnego.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 318,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 156v",
        "data_rok": "1724",
        "data_szczegolowa": "17 VII 1724",
        "kategoria": "Dekrety karne i pojednania",
        "osoby_i_podmioty": "Piotr Chrapowicki [Chrapowicki]; Jakub Giziński [Giziński]; Wawrzyniec Pilaszkowicz [Pilaszkowicz]; Adam Wilczyński [Wilczyński]; Jan Barankowicz [Barankowicz]; Adam Potokowicz [Potokowicz]; Jan Grymuza [Grymuza]; Szymon Stankiewicz [Szymon Stankiewicz]; Jadwiga Śmigurowa [Śmigurowa]; Andrzej Śmigura [Śmigura]",
        "kwoty_podatki": "grzywien 10; grzywien 5",
        "opis_pozycji": "Akt z 17 VII 1724 r. (Feria 2da ante Festum S. Mariae Magdalenae): uroczysta publiczna deprekacja [Jadwiga Śmigurowa] (z małżonkiem [Andrzej Śmigura]) przed całym magistratem i w obecności ks. [Piotr Chrapowicki], burmistrzów [Jakub Giziński], [Wawrzyniec Pilaszkowicz], [Adam Wilczyński], podwójciego [Jan Barankowicz], deputowanych [Adam Potokowicz], [Jan Grymuza] i sław. [Szymon Stankiewicz] z małżonką za publiczną zniewagę burmistrza Stankiewicza; wadium 10 grzywien na naprawę murów i 4 niedziele więzienia, z własnoręcznymi podpisami ks. Chrapowickiego i burmistrzów.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sanctae Mariae Magdalenae V. Proxima 1724 [17 VII 1724].\n"
            "Przy prezencyi Jmci Xięgza Piotra Chrapowickiego [Chrapowicki] Kaznodziei y Sławetnych Jakuba Gizinskiego [Giziński] Wawrzyńca Pilaszkowicza [Pilaszkowicz] Adama Wilczyńskiego [Wilczyński] Burmistrzow, Sław. Jana Barankowicza [Barankowicz] Sław. Adama Potokowicza [Potokowicz] Deputata Jana Grymuzy [Grymuza] Sławetnych. Uczyniła deprekacyą Sławetnemu Szymonowi Stankiewiczowi [Szymon Stankiewicz] y Małżonce iego Uciwa Jadwiga Smigurowa [Śmigurowa] oto ratione zniewagi publiczney ktorą im zadała za tym teraz przy wyżey specyfikowanych Ichmosciach Sław. Pan Szymon Stankiewicz y Małżonka iego tę zniewagę darowali. Vadia napotym in quantum by powtore miała wyśmiewać te rzeczy ktorych nie dokazała gdyż przez to iest zniewaga y posponacya całego Magistratu ma dać grzywien Nro 10 na reparacyą murow to iest sądowi 5 y więzienia niedziel 4 co wzaiemnie tak grzywny tak więzienie darowane nie będzie, koszta zaś prawne powinna wrocić wszystkie in quantum by co ponowiła albo przed ludźmi gadała przeciw Sławetnemu Szymonowi Stankiewiczowi y Małżonce iego. Wzajemnie także to ieden zakłada się grzywien 5 bez wyjęcia na Sławetnego Szymona Stankiewicza y Małżonkę iego in quantum by iaką zniewagę uczynili Uciwemu Andrzejowi Smigurze [Śmigura] y Małżonce iego. Ktore dla lepszy wagi upraszani z obu stron przyiaciele rękami naszemi podpisuiemy się.\n"
            "X. Piotr Chrapowicki [Chrapowicki] Kanonik Reg. Lat. Konwentu Kraśnickiego Kaznodzieia proszony przyiaciel mp.\n"
            "Wawrzyniec Pilaszkiewicz R.\n"
            "Jakub Gizinski B. Kras.\n"
            "Adam Wilczynski B. K."
        ),
        "uwagi": "Cenny akt pojednania z czterema autografami: ks. Piotra Chrapowickiego oraz burmistrzów Wawrzyńca Pilaszkowicza, Jakuba Gizińskiego i Adama Wilczyńskiego.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 319,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 157r (pag. 157)",
        "data_rok": "1724",
        "data_szczegolowa": "24 VII 1724",
        "kategoria": "Spadki i protestacje",
        "osoby_i_podmioty": "Stanisław Pyzik [Pyzik]; Stanisław Relianek [Relianek]; Łukasz Relianek [Łukasz Relianek]; Kazimierz Relianek [Kazimierz Relianek]; Sobestyjan Madeyczyk [Madeyczyk]; Wojciech Kłos [Kłos]",
        "kwoty_podatki": "zł 37; zł 12 gr 10; zł 24 gr 20",
        "opis_pozycji": "Dwa wpisy z 24 VII 1724 r. (Feria 2da ante Festum S. Jacobi Apostoli): 1) wyrok działowy między [Stanisław Pyzik] z małżonką a [Stanisław Relianek] o podział dwóch beczek szronu na żarzynie (zł 37), zboża i radlicy po nieboszczyku [Kazimierz Relianek] (pierwszym mężu powódki, bracie pozwanego i [Łukasz Relianek]) — przydział 1/3 wartości (zł 12 gr 10) dla powódki i 2/3 (zł 24 gr 20) dla pozwanego wraz z oszacowaniem beczek i opieką do wyrośnięcia synowca; 2) protestacja uczciwego [Sobestyjan Madeyczyk] przeciw [Wojciech Kłos] z małżonką o pobicie chłopców i wyzwiska.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sancti Jacobi Apostoli Proxima 1724 [24 VII 1724].\n"
            "W sprawie y Akcyi między Uciwym Stanisławem Pyzikiem [Pyzik] y Małżonką iego Aktorami a Pozwanym Uciwym Stanisławem Reliankiem [Relianek] oto ratione beczek szronu na żarzyniu za ręką ktorych szronow iest dwie takie złotych 37 nakazanych dekretu Łukaszowi [Łukasz Relianek] bratu rodzonemu pozwanego ktorego na ten czas przy podziale ich nie było y do tego czasu nie ma takie beczek trzech w iedney korcy 4 w drugiey kor. 2 w trzeciey korcy półtora y tob w ktorym korcy 4 y radlica ktora to bałki pozostały y radlica po nieboszczyku Kazimierzu [Kazimierz Relianek] bracie rodzonym pozwanego a mężu pierwszym małżonki Aktorki. Sąd Ninieyszy sprawy między stronami wyrozumiawszy y one zruinowawszy nakazuie aby pozwany miała Małżonka Aktora trzecią małżonkowi w sumach półtory części a Pozwany półtrzeci części y powinien iey oddać z tychże półtory części to iest trzecią część Aktorce ponieważ pozwany nie chciał słuchać a zatem Małżonek zaś Aktorki powinien wrocić na rolę y oranie zaś złotych 39 mił ktore się miały dostać Łukaszowi z tych trzecią część ma dochować pozwany do wyrostu tey dziewczyny nieboszczyka Kazimierza swego Brata rodzonego pierwszego Małżonka Aktorki to iest zł Nro 12 gr 10 a na pozwanego przypada zł 24 gr 20 beczki zaś według taksacyi oszacowawszy połowę ma pozwany spłacić Aktorce a połowę drugą powinien dotrzymać do wzrostu synowca swego radlicę aby Pozwany wrocił Aktorce y koszta prawne aby pozwany oddał Aktorom.\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu personaliter stanąwszy Uciwy Sobestyan Madeyczyk [Madeyczyk] solennie się protestował przeciw Uciwego Woyciecha [Kłos] Małżonkę iego iż w piekarni iey czy w stajni swey pobił chłopca iego protestanta dziecię y na dom naszedłszy protestanta pobiła Małżonka protestanta y przed tym syna mego iż wołał na żonę swą żeby tego Żyda y te Żydzięta pobić na wodzie a Sukcessey chłopiec za świniami szedł y pytał go protestant na co to chł..."
        ),
        "uwagi": "Paginacja 157 u góry i u dołu. Dwa wiersze protestacji Sobestyjana Madeyczyka przechodzą na fol. 157v (skan #320).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 320,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 157v",
        "data_rok": "1724",
        "data_szczegolowa": "4 VIII – 7 VIII 1724",
        "kategoria": "Inkwizycje i kradzieże",
        "osoby_i_podmioty": "Jan Iwanicki [Iwanicki]; Wojciech Skałka [Skałka]; Mikołaj Koza [Koza]; Łukasz Skałka [Łukasz Skałka]; Walenty Bądzko [Bądzko]; Stanisław Kawka [Kawka]; Kazimierz Bakałarczyk [Bakałarczyk]; Michał Piotrowski [Piotrowski]; Adam Płownik [Płownik]; Jan Kudrelik [Kudrelik]",
        "kwoty_podatki": "zł 9",
        "opis_pozycji": "Trzy zeznania inkwizycyjne z 4 i 7 VIII 1724 r.: 1) 4 VIII 1724 (Feria 6ta post Festum S. Annae): z instancji podstarościego kraśnickiego [Jan Iwanicki] w sprawie zaginionego świdra u kowala — zeznaje pracowity [Wojciech Skałka] o odsyłaniu do Żyda i naprawie koła; 2) 7 VIII 1724 (Feria 2da ante Festum S. Dominici): pracowity [Mikołaj Koza] zeznaje na pańszczyźnie o odpowiedzi [Łukasz Skałka] i pogłosce od [Walenty Bądzko] przeciw [Stanisław Kawka]; 3) z instancji [Kazimierz Bakałarczyk] — zeznanie [Michał Piotrowski] (dziadka) o sukmanie zdjętej i otaksowanej przez [Adam Płownik] i [Jan Kudrelik] na zł 9.",
        "transkrypcja": (
            "...kę idziesz oto moich chłopcow pozabiję.\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sanctae Annae Proxima 1724 Ano [4 VIII 1724].\n"
            "Na instancyą Pana Jana Iwanickiego [Iwanicki] Podstarościego Krasnickiego wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Pracowity Woyciech Skałka [Skałka] sub juramento hac formalia recognovit: iż ia przyszedłem do kowala Grzesia z koły toczyć y zastałem tamże Woyciecha Kawkę [Kawka] burzował mu kowal poślednie koło y widziałem ucho od świdra ale nie wiem czy z tego świdra co zginął Jmci Xędzu Proboszczowi powtore znowu zdarzyłem się z nim w Modliborzycach aż mi rzekł Woyciech Kawka te słowa Woytku skąpuiąc na mnie idziesz podź ze mną do tego Żyda gdzie iam ten świder kupił ia z tobą do Żyda nie poydę day mi pokoy do mnie tam nic do tego.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sancti Dominici Proxima 1724 [7 VIII 1724].\n"
            "2dus Testis Pracowity Mikołay Koza [Koza] tacto pectore hac formalia recognovit: iż ia przyszedłem na Pańszczyznę y mowię zapytał Panow Podstarościego przez sługę Łukasz Skałka [Łukasz Skałka] a toż także się Wasze obrał z Kawką swony świdra a on tak powiedział przy wszystkich ludziach a bom miał powiedział żeby żelaza kupić a ia świder bym zrobił tom słyszał od Walentego Bądzka [Bądzko] że iako miał dać Pan Stanisławowi Kawce [Kawka] żelaza.\n\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Pracowitego Kazimierza Bakałarczyka [Bakałarczyk] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Uciwy Michał Piotrowski [Piotrowski] Dziadek hac formalia recognovit: iż będąc na Gospodzie u Komita to słyszał iż tę sukmanę ktorą zdjął Adam Płownik [Płownik] y Jana Kudrelika [Kudrelik] taxowali za złotych Nro 9."
        ),
        "uwagi": "Zeznania z dworu kraśnickiego i pańszczyzny o zaginionym świdrze proboszcza oraz kradzieży/zastawie sukmany.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 321,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 158r (pag. 158)",
        "data_rok": "1724",
        "data_szczegolowa": "7 VIII – 8 VIII 1724",
        "kategoria": "Protestacje i inkwizycje",
        "osoby_i_podmioty": "Wojciech Dubay [Dubay]; Kazimierz Bakałarczyk [Bakałarczyk]; Mikołaj Okoń [Okoń]; Wawrzyniec Lisowski [Lisowski]; Kielman Ayzykowicz [Kielman Ayzykowicz]; Maryanna Zagoyska Bednarka [Bednarka]; Wawrzyniec Pilaszkowicz [Pilaszkowicz]; Mikołaj Monczak [Monczak]; Gabryel Hendel [Hendel]; Jan Bochner [Bochner]",
        "kwoty_podatki": "zł 3",
        "opis_pozycji": "Cztery wpisy z 7–8 VIII 1724 r.: 1) drugi świadek [Wojciech Dubay] w sprawie [Kazimierz Bakałarczyk] (o sukmanie za zł 3); 2) manifestacja [Mikołaj Okoń] przeciw [Wawrzyniec Lisowski] o niestawiennictwo; 3) dylacja dla niewiernego [Kielman Ayzykowicz] z małżonką przeciw [Maryanna Zagoyska Bednarka] o pobicie w domu własnym oraz w domu [Wawrzyniec Pilaszkowicz] (i obelgi 'psia jucho'); 4) 8 VIII 1724 (Feria 3tia ante Festum S. Dominici): protestacja pracowitego [Mikołaj Monczak] z Ostroga przeciw kowalowi [Gabryel Hendel] i ślusarzowi [Jan Bochner] o pobicie na gospodzie.",
        "transkrypcja": (
            "2dus Testis Uciwy Woyciech Dubay [Dubay] to zeznał iż ta sukmana za tem iego odziana y to powtore zeznał że w tey sukmanie było w kuszeniu złotych trzy. Sub Eodem Actu.\n\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Mikołay Okon [Okoń] manifestował się przeciw U. Wawrzyńcowi Lisowskiemu [Lisowski] będąc przypozwany od niego pozwany stanął do sprawy a Aktor nie stanął. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Niewiernym Kielmanem Ayzykowiczem [Kielman Ayzykowicz] y Małżonką iego Aktorami a Pozwaną Uciwą Maryanną Zagoyską Bednarką [Bednarka] oto ratione pobicia y pogemkowania Aktorow w ich własnym domu y w domu postronnym Pana Wawrzyńca Pilaszkowicza [Pilaszkowicz] w tey sprawie daie się dylacyi obuma stronom z kąd się okazya wszczęła y zwadka Aktorow strona aby postawiła siłę rasy a tych pozwana razy uderzyła w gębę pozwana zaś aby stawiła swiadectwo iako iey Aktorowie mówili psia jucho y inne słowa nie poczciwe.\n\n"
            "Actum Coram Officio Composito Feria 3tia ante Festum Sancti Dominici Proxima 1724 Ano [8 VIII 1724].\n"
            "Pracowity Mikołay Monczak [Monczak] z Ostroga Mazury wielkim żalem protestował naprzeciw Uciwemu Gabryelowi Hendlowi [Hendel] Kowalowi Krasnickiemu y Janowi Bochnerowi [Bochner] Ślusarzowi ktorzy zapomniawszy boiaźni Bożey y miłości bliźniego protestanta na Gospodzie siedzącego spokoynie z oycem y towarzyszami swemi naprzod Jan Bochner uderzył protestanta w gębę ręką a Uciwy Gabryel Hendel oto czym zgotował protestanta in cuius verificationem takowy raz pokazał na lewey stronie raz na samey jagodzie przecięty ostrym żelazem iako y wraz powtornie protestuie się deklaruiąc to takiego pobicia gdziekolwiek upominać się."
        ),
        "uwagi": "Paginacja 158 u góry i u dołu. Rzemieślnicy kraśniccy (kowal Gabryel Hendel i ślusarz Jan Bochner) oskarżeni o napaść na przybysza z Ostroga.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 322,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 158v",
        "data_rok": "1724",
        "data_szczegolowa": "9 VIII 1724",
        "kategoria": "Inkwizycje i nieruchomości",
        "osoby_i_podmioty": "Mikołaj Monczak [Monczak]; Józef Kowalski [Kowalski]; Gabryel Hendel [Hendel]; Jan Bochner [Bochner]; Adam Potokowicz [Potokowicz]; Andrzej Sadowski [Sadowski]; Dzięgielski [Dzięgielski]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Dwa wpisy z 9 VIII 1724 r. (Feria 4ta ante Festum S. Dominici): 1) inkwizycja z instancji [Mikołaj Monczak] — zeznanie [Józef Kowalski] o przybyciu z Ostroga i awanturze przy piciu miodu, w której [Jan Bochner] uderzył Monczaka w gębę, a [Gabryel Hendel] chciał go uderzyć młotkiem z wierzchu; 2) dobrowolna rezygnacja przez burmistrza [Adam Potokowicz] (z własnoręcznym podpisem 'Adam Potokowicz Prpt') pustego placu w mieście między miedzami [Dzięgielski] i ulicą na rzecz pisarza [Andrzej Sadowski] w zamian za spadek i sekwestr żony pisarza.",
        "transkrypcja": (
            "Actum Coram Officio Composito Feria 4ta ante Festum Sancti Dominici Proxima 1724 Ano [9 VIII 1724].\n"
            "Na instancyą tegoż Mikołaia Monczaka [Monczak] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Jozef Kowalski [Kowalski] tacto pectore hac formalia recognovit: iż przyiechali z Ostroga z towarzyszem swym alias z kolegami stanąwszy na rynku po tym poszliśmy do Pinkwasa kazali dać sobie gorzałki po gorzałce ten miodu kwartę ten drugi półtora miodu po tym przyszedł U. Gabryel Hendel [Hendel] y Jan Bochner [Bochner] z małżonkami swemi kazali sobie dać miodu w tym pies Monczakow tego nie wiem czy zabiegł im tam szkodę uczynił czy co inszego uczynił z domu widział co Gabryel Hendel ścisnął młodzieńca za pierś co widząc Monczak rzekł temi słowy iesteś Wasze nieuczciwy to Wasze psów rubij to słowo usłyszawszy Jan Bochner skoczywszy do Monczaka dał mu w gębę po tym także Gabryel chcąc go młotkiem z wierzchu uderzyć tylko go my małżonki y przez nich szarpiąc go nie dali młotka.\n\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami ninieyszemi Woytowskiemi Radzieckiemi przyciętemi stanąwszy personaliter Sław. Pan Adam Potokowicz [Potokowicz] zdrowy będąc na ciele y umyśle nie przymuszony ani żadnym błędem uwiedziony ale iasnie y dobrowolnie zeznał y wypisaniem swoią wyznał iż ten plac pusty powodzien onemu należący leżący tu w mieście w tyłach między miedzami z iedney między Dziegielskiego [Dzięgielski] z drugiey strony ulicą idącey między miedzami z kami ten plac puszcza według Sław. Andrzejowi Sadowskiemu [Sadowski] oto za spadek ktora była w sekwestryi u Pana Adama Potokowicza na ten czas Woyta Grzech do aresztu małżonki Pana Andrzeia Sadowskiego na cześć własną ręką podpisuię roku y dnia iako wyżey opisano.\n"
            "Adam Potokowicz Prpt."
        ),
        "uwagi": "Wspaniały, duży autograf Adama Potokowicza oraz ciekawy epizod bójki u Pinkwasa z powodu psa przyjezdnego rzemieślnika.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 323,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 159r (pag. 159)",
        "data_rok": "1724",
        "data_szczegolowa": "ok. 11 VIII 1724",
        "kategoria": "Inkwizycje i spory cywilne",
        "osoby_i_podmioty": "Kazimierz Bakałarczyk [Bakałarczyk]; Adam Płownik [Płownik]; Jan Kudrelik [Kudrelik]; Kielman Ayzykowicz [Kielman Ayzykowicz]; Adam Tokarczyk [Tokarczyk]; Maryanna Zagoyska Bednarka [Bednarka]; Wawrzyniec Pilaszkowicz [Pilaszkowicz]",
        "kwoty_podatki": "zł 9; zł 6",
        "opis_pozycji": "Trzy wpisy z ok. 11 VIII 1724 r.: 1) dylacja w sprawie [Kazimierz Bakałarczyk] przeciw [Adam Płownik] o sukmanę (zł 9 wg taksacji [Jan Kudrelik] lub zł 6); 2) inkwizycja na instancję [Kielman Ayzykowicz] — zeznanie [Adam Tokarczyk] o awanturze w domu Żyda przy piciu trunku z [Maryanna Zagoyska Bednarka] i zrzucaniu jej z ławy po odesłaniu po burmistrza; 3) początek wyroku dla [Kielman Ayzykowicz] z małżonką przeciw [Maryanna Zagoyska Bednarka] o pobicie w domu własnym i u burmistrza [Wawrzyniec Pilaszkowicz].",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Pracowitym Kazimierzem Bakałarczykiem [Bakałarczyk] Aktorem a Pozwanym Uciwym Adamem Płownikiem [Płownik] oto ratione sukmany ktorą zdjął pozwany z Jana Kudrelika [Kudrelik] y tę sukmanę pozwany zdarł ktorą sukmanę taxowali przy ludziach iako się w inkwizycyi pokazało zł Nro 9 pozwany tego nie przyznaie tylko zł 6, w tey sprawie daie się dylacyi aż do św. Bartłomieia w tydzień owych niedzielach aby Pozwany stawił na swiadectwo kowala y innych iako tylko tę sukmanę taxowano zł 6.\n\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Niewiernego Kielmana Ayzykowicza [Kielman Ayzykowicz] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Uciwy Adam Tokarczyk [Tokarczyk] tacto pectore hac formalia recognovit: iż ia przyszedłszy po trunek do Kielmana [Kielman Ayzykowicz] y zjadłem sobie na ławie w ten czas się rachowali Bednarka [Bednarka] z Kielmanem między niemi szprachowano war się stał że maiąc pieniądze Bednarka w kieszeni a mówiła że mi nie chce dać w tym słowo od słowa Bednarka chciała bić Kielmana ale Kielman rękami się zasłaniał y tom powtore słyszał że Żydzi mówili na Bednarkę ty kurwo zdumko pijawko gdybyś ty dobra była to byś tego nie czyniła, przyszedłszy Żydówka od Pana Burmistrza poszli oboie do komory po tym zaś Żydówka wyszedłszy z komory dała Bednarce w gębę Żyd wybiegłszy począł samey ratować a po tym się znowu poczęli swarzyć.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewiernym Kielmanem Ayzykowiczem [Kielman Ayzykowicz] y Małżonką iego Aktorami a Pozwaną Maryanną Bednarką [Bednarka] oto ratione Aktorow pobicia y poswaru w domu ich własnych iako się z inkwizycyi pokazało tudzież y w domu Na ten czas będącego Pana Wawrzyńca Pilaszkowicza [Pilaszkowicz] przy iego prezencyi dała w gębę pozwana Aktorowi iako się sama pozwana przyznała przy sądzie. Sąd Ninieyszy sprawy wyrozumiawszy y one zruinowawszy między stronami zbadawszy y inkwizycya wysłuchawszy nakazuie aby Pozwana za taką konfuzyą Aktorow że ich pozwana biła w domu ich własnych y przez rynek publice chatały z niemi..."
        ),
        "uwagi": "Paginacja 159 u góry i u dołu. Dokończenie wyroku na Maryannę Bednarkę na fol. 159v (skan #324).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 324,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 159v",
        "data_rok": "1724",
        "data_szczegolowa": "ok. 11 VIII 1724",
        "kategoria": "Dekrety karne i taksacje",
        "osoby_i_podmioty": "Maryanna Zagoyska Bednarka [Bednarka]; Kielman Ayzykowicz [Kielman Ayzykowicz]; Mikołaj Monczak [Monczak]; Gabryel Hendel [Hendel]; Jan Bochner [Bochner]; Maryanka Szymonowiczowa [Maryanka Szymonowiczowa]",
        "kwoty_podatki": "grzywien 6 (po 2 do zakrystii, kaplicy NMP i sądowi); zł 6; zł 15; zł 4; zł 8",
        "opis_pozycji": "Trzy wpisy na fol. 159v: 1) dokończenie surowego dekretu na [Maryanna Zagoyska Bednarka] (skazanej na 3 dni więzienia za kłótkę, 20 plag przy wyjściu oraz publiczne przeprosiny i vadium 6 grzywien w razie dalszego szynkowania u Żydów); 2) wyrok w sprawie pracowitego [Mikołaj Monczak] przeciw [Gabryel Hendel] i [Jan Bochner] o pobicie na gospodzie (nakaz zapłaty zł 6 za cierpliwość i omieszkanie oraz odesłanie do sądu dzierżawcy); 3) taksacja zastawionego przez zbiegłego żupnika niebuskiego odzienia (żupan granatowy za zł 15, żupan przechodzony za zł 4, spodnie za zł 15, kożuch za zł 8) przyniesionego do rady przez [Maryanka Szymonowiczowa].",
        "transkrypcja": (
            "...y za to że się ważyła u Żydow szynkować y onym nadługować odrzekłszy się tak wiary żydowskiey akrat im nadługuie nakazuie siedzieć więzienia trzy dni za kłódkę ktory zaraz to się wręcza w domu Rezydenta y przy iego prezencyi dać w gębę Aktorowi tudzież y przy innych ludziach za to ma siedzieć więzienia dwadzieścia po wyściu zaś z więzienia aby sądowi publiczny deprekacyą uczyniła y Aktorow aby przeprosiła y nie ma się odzywać do tego przy ktory aby im dał upomnienie y oddalił od nich resztę Akcyi Vadia napotym in quantum by się ważyła szynkować u Żydow ma dać za to więzienia tydzień niedziel dwu y grzywien ma dać sześć ktore grzywny tak się obracać maią do zakrystyi dwie, do kaplicy NMP dwie, Sądowi dwie. Dług zaś rzemieślnicy ktory pozwana winna aby zregestrowawszy pod ręce swym Aktorom oddała y koszta prawne.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Pracowitym Mikołaiem Monczakiem [Monczak] Aktorem a Uciwymi Gabryelem Hendlem [Hendel] y Janem Bochnerem [Bochner] oto ratione pobicia Aktora na Gospodzie iako iest obductio zapisana y w inkwizycyi się pokazało z kąd się okazya wszczęła. Sąd Ninieyszy sprawy między stronami wyrozumiawszy y one zruinowawszy nakazuie aby Pozwani dali Aktorowi za cierpliwość omieszkanie y koszta złotych 6 et zł tych 6 maią per medium maią pozwani oddać Aktorowi. Kowalskiemu zaś maią wolne prawo do W. Jmci Pana Dzierżawcy za to że między niemi zwadkę uczynił y chwała Bogu że się przy życiu obeszło.\n\n"
            "Sub Eodem Actu.\n"
            "Taxa zupy Niebuskiey żupnika niebuskiego zwanego zbiega poddanego spodnicy grabrynowey czerwoney ktorą żupę niebuską żupanem tym oszacowano zł Nro 15 żupan przechodzony y dobrze nadarty zł 4, spodnie grabrynowe zł 15 to odzienie przyniosła do rady Maryanka Szymonowiczowa [Maryanka Szymonowiczowa] y kożuch u niego predki słowiański biały cały oszacowany zł osm."
        ),
        "uwagi": "Surowa kara zakazu wyszynku i posług u Żydów; niezwykła taksacja garderoby zbiegłego żupnika (żupany, spodnie grabrynowe i biały kożuch).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 325,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 160r (pag. 160)",
        "data_rok": "1724",
        "data_szczegolowa": "11 VIII – 21 VIII 1724",
        "kategoria": "Obdukcje i protestacje",
        "osoby_i_podmioty": "Anna Bartkówna [Bartkówna]; Leybuś Ayzykowicz [Leybuś Ayzykowicz]; Głęboczowski [Głęboczowski]; Wojciechowa Kozina [Kozina]; Stanisławowa Brzezinowa [Brzezinowa]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Trzy wpisy z sierpnia 1724 r.: 1) ok. 11 VIII 1724 (Feria 6ta post Festum S. Dominici): oczyszczenie z pomówienia o kradzież [Anna Bartkówna] w obecności kobiet miejskich (wypuszczona bez znaku piętna); 2) 11 VIII 1724 (Feria 6ta post Festum S. Laurentii): obdukcja ciężkich ran niewiernego [Leybuś Ayzykowicz] (siniak na prawej jagodzie, ręka krwią zaszła, rana na lewej dłoni od noża lub czekanika) zadanych przez pana [Głęboczowski], a z drugiej strony rany żony Głęboczowskiego; 3) 21 VIII 1724 (Feria 2da ante Festum S. Bartholomaei): protestacja uczciwej [Wojciechowa Kozina] przeciw [Stanisławowa Brzezinowa] Młynarce Podmiejskiej o zastąpienie drogi z lasu i pobicie drewnem po plecach.",
        "transkrypcja": (
            "Actum Coram Officio Composito Feria 6ta ipso Festo Sancti Dominici Proxima 1724 Ano [ok. 11 VIII 1724].\n"
            "Będąc posądzona od ludzi Anna Bartkowna [Bartkówna] że iako by miała być w ciąży ktorą z ludzkiej powieści kazał Urząd w Mieście osadzić po tym ią kazali opatrzyć mądrey białogłowie znaiącey się na tych rzeczach ktora białogłowa to zeznała że nie masz żadnego znaku ią dobrowolnie wypuścili na potym kto by iey to zadał tym ma być do sądu przypozwany to iest Akt ninieyszych zapisano.\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sancti Laurentii Proxima 1724 [11 VIII 1724].\n"
            "Obductio ranow Niewiernego Leybusia Ayzykowicza [Leybuś Ayzykowicz] z razy takowe uznał: na prawey jagodzie raz siny y krwią zaszły, drugi raz na ręce prawey także siny y na tey krzycząca rana na łokieć przecięta czekanikiem na palcu nogi została ktoremu pobiciu daie winę Niewierny Leybus Ayzykowicz [Leybuś Ayzykowicz] Jmci Panu Głęboczowskiemu [Głęboczowski] oto z tey racii żem miał z nim spór daie znać żona iego.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sancti Bartholomaei Apostoli Proxima 1724 [21 VIII 1724].\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwa Woyciechowa Kozina [Kozina] solennie się protestowała przeciw Stanisławowey Brzezinowey [Brzezinowa] Młynarki Podmieyskiey oto iż ona zastąpiła przed młynem na drodze publiczney protestantkę z koszem ią do domu idącą z lasem drzewa po plecach y po ręku biła od ktorego bicia protestantka raz pokazała na prawey ręce siny y krwią zaszły wszerz na dłoń wzdłuż na trzy piądze y słowami nieuczciwemi beształa na co protestacya i świadectwo ma."
        ),
        "uwagi": "Ostatni skan Partii 13 (325/835). Wyjątkowy wpis o badaniu przez 'mądrą białogłowę' posądzonej o ciążę Anny Bartkówny.",
        "link_swa": SWA_LINK,
    },
]


def main():
    with open(PART12_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    existing_scans = {int(item["nr_skanu"]) for item in data}
    added = 0
    for item in NEW_SCANS:
        if int(item["nr_skanu"]) not in existing_scans:
            data.append(item)
            added += 1

    data.sort(key=lambda x: int(x["nr_skanu"]))
    assert len(data) == 325, f"Oczekiwano 325 skanów, otrzymano {len(data)}"

    with open(PART13_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Zapisano {PART13_JSON}: łącznie {len(data)} skanów (dodano {added} nowych).")


if __name__ == "__main__":
    main()
