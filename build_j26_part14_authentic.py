#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 14 (skany #326-#350) Jednostki 26 (Akta Miasta Kraśnika, 1698-1737).
Łączy Partię 13 (skany 1-325) z pełnymi, dyplomatycznymi transkrypcjami
i analizami skanów #326-#350 (fol. 160v-172v).
"""

import json
import os

BASE_DIR = "/home/ubuntu/workspace/Gen"
PART13_JSON = os.path.join(BASE_DIR, "main_data_j26_part13.json")
PART14_JSON = os.path.join(BASE_DIR, "main_data_j26_part14.json")
SYGN = "35/40/0/1/26 (Nr 13)"
SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

NEW_SCANS = [
    {
        "nr_skanu": 326,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 160v",
        "data_rok": "1724",
        "data_szczegolowa": "23 VIII – 28 VIII 1724",
        "kategoria": "Kwitacje, wizje szkód i protestacje",
        "osoby_i_podmioty": "Józef Jakubowicz [Józef Jakubowicz]; Tomasz Zdyb [Zdyb]; Adam Wilczyński [Wilczyński]; Wojciech Tokarz [Tokarz]; Jakub Zysk [Zysk]; Mikołaj Okoń [Okoń]; Stanisław Balasa [Balasa]; Jan Kaczorek [Kaczorek]; Kasper Frankiewicz [Frankiewicz]",
        "kwoty_podatki": "talarów bitych 20 (po 10 na bóżnicę kraśnicką i zamek)",
        "opis_pozycji": "Trzy wpisy z 23–28 VIII 1724 r.: 1) kwitacja (z podpisem hebrajskim) [Józef Jakubowicz] alias Kapłowicza z zadośćuczynienia od synagogi kraśnickiej za białego konia z 1723 r., z obowiązkiem dostarczenia świadectwa z synagogi opolskiej pod zakładem 20 talarów bitych; 2) 28 VIII 1724 (Feria 6ta post Festum S. Bartholomaei): wizja szkód polnych [Tomasz Zdyb] (kopa owsa, tatarki 50 snopów z winą [Mikołaj Okoń] i [Stanisław Balasa]) oraz pszenicy [Adam Wilczyński] (40 snopów) przez przysięgłych [Adam Wilczyński], [Wojciech Tokarz] i [Jakub Zysk]; 3) 23 VIII 1724 (in Vigilia S. Bartholomaei): zeznanie sługi miejskiego [Jan Kaczorek] o doręczeniu pozwu trybunalskiego wójtowi [Kasper Frankiewicz].",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Ja niżej na podpisie wyrażony y jego własną ręką podpisany Jozef Jakubowicz alias Kapłowicz [Józef Jakubowicz] personaliter stanąwszy przed Urzędem y Aktami Ninieyszemi iż mi się stało zadość od Synagogi Krasnickiey za konia białego ktorego mi winni byli Roku przeszłego 1723 y z innych pretensyi onych Urzędownie kwituię y nie powinien sobie żadnych napotym pretensyi rościć albo sam moy zamiernie się o tym upominać pod zakładem dwudziestu talerow bitych ktore tak się obrócić maią: dziesięć na reparacyą Bóżnice Krasnickiey drugie 10 na Zamek. Równie to się też obliguię żem powinien przynieść testimonium od Synagogi Opolskiey iako oddać do Opola podatki na to wszystko ręką moią własną podpisuię się.\n"
            "[podpis hebrajski: יוסף יעקב קפלויץ / Jozef Jakubowicz Kapłowicz]\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Feria 6ta post Festum Sancti Bartholomaei Proxima 1724 Ano [28 VIII 1724].\n"
            "Visia szkody poczynioney Uciwemu Tomaszowi Zdybiowi [Zdyb] na ktorey byli Sławetni Adam Wilczyński [Wilczyński] B. Woyciech Tokarz [Tokarz] Jakub Zysko [Zysk] ciż taką szkodę uznali w grochu iest na kopę, owsa przez cztery zagony przez całe staie wypasionego uznali kopę, tatarki snopow 50 tey szkodzie daie winę Sław. Mikołaiowi Okoniowi [Okoń] Młynarce y St. Balassie [Balasa]. Item ciż mężowie uznali szkody w pszenicy Sław. Adama Wilczyńskiego [Wilczyński] snopow Nro 40.\n\n"
            "Actum Coram Officio Consulari in Vigilia Sancti Bartholomaei Apostoli Proxima 1724 [23 VIII 1724].\n"
            "Do Urzędu y Akt Ninieyszych Radzieckich Przysięgłych Krasnickich personaliter stanąwszy Opatrzny Jan Kaczorek [Kaczorek] Sługa Mieyski sponte palam publice recognovit ac libere recognoscit iż on wydał pozew attermiacyi od Trybunału Naywyższych Są..."
        ),
        "uwagi": "Na skanie #326 zachował się rzadki, autentyczny podpis w alfabecie hebrajskim pod aktem kwitacji dla synagogi kraśnickiej.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 327,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 161r (pag. 161)",
        "data_rok": "1724",
        "data_szczegolowa": "23 VIII – 29 VIII 1724",
        "kategoria": "Szkody polne i inkwizycje wojskowe",
        "osoby_i_podmioty": "Kasper Frankiewicz [Frankiewicz]; Józef Jardzyk [Jardzyk]; Bartosz Rymarczyk [Rymarczyk]; Adam Wilczyński [Wilczyński]; Wojciech Tokarz [Tokarz]; Jakub Zysk [Zysk]; Dawid Herw [Herw]; Michał Żminda [Żminda]; Rudnicki [Rudnicki]",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie zeznania sługi miejskiego o pozwie trybunalskim od [Józef Jardzyk] przeciw wójtowi [Kasper Frankiewicz] (z odpowiedzią Jardzyka: 'bom ia chłop'). 2) Wizja szkód [Bartosz Rymarczyk] przez ławników [Adam Wilczyński], [Wojciech Tokarz] i [Jakub Zysk] oraz ugodowe oddanie 40 snopów owsa przez przedmieszczan. 3) 29 VIII 1724 (Feria 3tia in Crastino post Festum S. Augustini): inkwizycja z instancji pana [Dawid Herw] przeciw [Rudnicki] o słowa przeciw komendzie regimentu — zeznaje sław. [Michał Żminda] o piciu miodu w jego domu.",
        "transkrypcja": (
            "...dów Miast Państwa Zamoyskiego od Sławetnego Kaspra Frankiewicza [Frankiewicz] Woyta Kras. Uciwemu Jozefowi Jardzykowi [Jardzyk] ktory pozew odebrał y tak powiedział że ia do Trybunału nie stawę bom ia chłop rzekł w Trybunał z tym do Pana Ekonoma to stanę skargą pozwu iest tenor takowy.\n"
            "Sub Eodem Actu.\n\n"
            "Visia szkody Uciwego Bartosza Rymarczyka [Rymarczyk] ktorey szkody uznali mężowie z Urzędu deputowani Sław. Adam Wilczynski [Wilczyński], Woyciech Tokarz [Tokarz], Jakub Zysko [Zysk] Ławnicy przy prezencyi Panow Administratorow dwoch Struckim y Wyżnickim tegoż owsa uznali wypasionego półtory kopy a co z łaski aby przedmieszczanie albo wypaśli albo wykosili sobie, potem zaś zgodnie y uznaniu pogodzili się między sobą Rymarczyk y przedmieszczanie także y Woytowie wszyscy aby Rymarczyk na zadki sobie wykosił a przedmieszczanie aby oddali Rymarczykowi snopow owsa Nro 40 szkody zaś większey powinni przedmieszczanie przestrzegać aby się mu nie działa pod przepadkiem bydlęcia albo konia czyli też cokolwiek w tey szkodzie zaymie.\n\n"
            "Actum Coram Officio Composito Feria 3tia in Crastino post Festum Sancti Augustini Proxima 1724 Ano [29 VIII 1724].\n"
            "Na instancyą Jmci Pana Dawida Herwa [Herw] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Sławetny Michał Zminda [Żminda] sub juramento hac formalia recognovit: iż my z Rudnickim [Rudnicki] w domu moim pili miod y na ten czas właśnie słyszał tenże Rudnicki to mówił będąc podpiły a na ten czas miał komendę Jegomość tego nie pamiętam zaczyj komendy dają iem te słowa słyszał że Rudnicki mówił te słowa żem ia tego dokonał żem porucznikowi szewinga wypożyczył od Regimentu a to go co komendę trzymają co należycie trzymać nie ma..."
        ),
        "uwagi": "Paginacja 161 u góry i u dołu. Wzmianka o sądzie Trybunału Ordynacji Zamoyskiej ('Trybunał Miast Państwa Zamoyskiego').",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 328,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 161v",
        "data_rok": "1724",
        "data_szczegolowa": "29 VIII 1724",
        "kategoria": "Inkwizycje, długi i kontumacje",
        "osoby_i_podmioty": "Walenty Mijkiewicz [Mijkiewicz]; Wawrzyniec Pilaszkowicz [Pilaszkowicz]; Kasper Frankiewicz [Frankiewicz]; Marcinowa Szymkowa [Szymkowa]; Józef Jardzyk [Jardzyk]; Giziński [Giziński]; Maryanka [Maryanka]; Jan Grymuza [Grymuza]; Stanisław Stankiewicz [Stanisław Stankiewicz]; Stanisław Kozon [Kozon]; Kazimierz Łabęcki [Łabęcki]; Szymon Łabęcki [Szymon Łabęcki]; Marcin Cwik [Cwik]; Wojciech Kawka [Kawka]; Jakub Trojczak [Trojczak]; Andrzej Peronek [Peronek]",
        "kwoty_podatki": "gr 40; zł 12 gr 3; gr 6; grzywien 2",
        "opis_pozycji": "Pięć wpisów z 29 VIII 1724 r.: 1) zeznanie [Walenty Mijkiewicz] z Miśkocina o podatku za pana Malborskiego na rzecz burmistrza [Wawrzyniec Pilaszkowicz]; 2) inkwizycja wójta [Kasper Frankiewicz] — zeznanie [Marcinowa Szymkowa] o groźbach [Józef Jardzyk] wobec pozwu do Trybunału Zamoyskiego i roli [Giziński]; 3) inkwizycja na instancję [Maryanka] — [Jan Grymuza] i [Stanisław Kozon] zeznają o rozliczeniu z [Wawrzyniec Pilaszkowicz] (zł 12, reszta od [Stanisław Stankiewicz] gr 3 i nowe zł 6); 4) kontumacja [Szymon Łabęcki] i [Marcin Cwik] na instancję [Kazimierz Łabęcki]; 5) kontumacja [Jakub Trojczak] i [Andrzej Peronek] na instancję [Wojciech Kawka].",
        "transkrypcja": (
            "Uciwy Walenty Miykiewicz [Mijkiewicz] z Miskocina hac formalia recognovit: iż Sław. Wawrzyniec miał włością za Pana Malborskiego do domu uczynił do stancyi musiał zanieść go płacić P. Pilaszkiewiczowi [Pilaszkowicz] dał go zaś do kasy gr 6 na sprawę weiskankach gr 40. Sub Eodem Actu.\n\n"
            "Na instancyą Sław. Kaspra Frankiewicza [Frankiewicz] Woyta Krasnickiego wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Uciwa Marcinowa Szymkowa [Szymkowa] sub juramento hac formalia recognovit: iż ia to słyszałam u Żyda na gospodzie od Jozefa Jardzyka [Jardzyk] co mówił dał mi Pan Woyt pozew do Trybunału Zamoyskiego ia teraz czasu nie mam do Zamościa iachać y podobno nie poiądę ia to mówię że Pan Woyt nie ma złości nic na sprawie ale Pan Gizinski [Giziński]. Sub Eodem Actu.\n\n"
            "Na instancyą Niewierney Maryanki [Maryanka] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Sław. Jan Grymuza [Grymuza] sub juramento hac formalia recognovit: iż byłem na ten czas kiedy się rachowała Pilaszkiewiczowa [Pilaszkowicz] z Maryanką taki dług przyznała Maryance dawnego długu zł gr 12 resztę co dała Sław. Stankiewiczowa [Stanisław Stankiewicz] gr 3 a przy tym wzięła de novo zł Nro 6.\n"
            "2dus Testis Uciwy Stanisław Kozon [Kozon] sub juramento hac similia recognovit. Sub Eodem Actu.\n\n"
            "Na instancyą Sławetnego Kazimierza Łabęckiego [Łabęcki] będąc przypozwani Uciwi Szymon Łabęcki [Szymon Łabęcki] Truskawka y Marcin Cwik [Cwik] za dwoma pozwami a nie stanęli do sprawy in quorum contumaciam decernitur poena duo Marcarum parti per medium et Judicio. Sub Eodem Actu.\n\n"
            "Na instancyą Uciwego Woyciecha Kawki [Kawka] będąc przypozwani Uciwi Jakub Troyczak [Trojczak] y Andrzej Peronek [Peronek] dwiema pozwami a nie stanęli in quorum contumaciam decernitur poena duo Marcarum parti et Judicio per medium."
        ),
        "uwagi": "Potwierdzenie aktywności Trybunału Zamoyskiego w sprawach miejskich Kraśnika.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 329,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 162r (pag. 162)",
        "data_rok": "1724",
        "data_szczegolowa": "4 X – 6 X 1724",
        "kategoria": "Protestacje i obdukcje",
        "osoby_i_podmioty": "Stanisław Biegaj [Biegaj]; Marcin Kępa [Kępa]; Rozwowa Mankowa [Rozwowa Mankowa]; Jędrzej Bordziejowski [Bordziejowski]; Jan Jędrzejczyk [Jędrzejczyk]; Jakub Ponarek [Ponarek]; Matyjasz Mazurek [Mazurek]; Józef Wrona [Wrona]; Franciszek Mazurek [Franciszek Mazurek]; Małgorzata Młynarczykowa [Młynarczykowa]; Rogalski [Rogalski]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Cztery wpisy z października 1724 r.: 1) protestacja [Stanisław Biegaj] (Biegajelianek) przeciw [Marcin Kępa] o obelgę dotyczącą kradzionej tatarki w Stróży; 2) 4 X 1724 (ipso Festo S. Francisci): protestacja wdowy [Rozwowa Mankowa] przeciw [Jędrzej Bordziejowski] o pobicie kijem na rynku podczas jarmarku; 3) 6 X 1724 (Feria 6ta post Festum S. Francisci): obdukcja ran dziewczyny pracowitego [Jan Jędrzejczyk] (dwa palce na prawej ręce, cztery razy na lewej ręce i łokciu); 4) zeznania [Franciszek Mazurek] i [Małgorzata Młynarczykowa] w sprawie bójki [Józef Wrona] (włodarza) z [Jakub Ponarek] i [Matyjasz Mazurek] w lesie pod łąką.",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwy Stanisław Biegayelianek [Biegaj] solennie się protestował przeciw Uciwemu Marcinowi Kępie [Kępa] o te słowa przeciw protestantowi będąc w Stróży u begulni że tatarkę brał kradzionym sposobem z popkowskich pol protestant ktorzy tatarki wzięli szeląg na nocie stoi na to protestant swiadectwo ma iako przed niemi mówił.\n\n"
            "Actum Coram Officio Advocatiali Ipso Festo Sancti Francisci Proxima 1724 Ano [4 X 1724].\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwa Rozwowa Mankowa [Rozwowa Mankowa] Wdowa z wielkim żalem solennie się protestowała przeciw Uciwemu Jędrzeiowi Bordziejowskiemu [Bordziejowski] iż pobił podczas jarmarku publice na rynku bilą protestantkę kijem na co protestantka ma swiadectwo y razy odbicia na rękach.\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sancti Francisci Proxima 1724 [6 X 1724].\n"
            "Obductio razow dziewczyny Pracowitego Jana Jędrzejczyka [Jędrzejczyk] ktora dziewczyna takowe pokazała razy: naprzod na prawey ręce palcow dwa brzegiem przeciętych trzeci palec brzegiem podbity tego bicia się na drugiey ręce raz przecięty wzdłuż na trzy członki brzegiem na łokciu lewym raz brzegiem zażyty na paznogciach.\n\n"
            "Sub Eodem Actu.\n"
            "Stanąwszy się skarga między Wroną Włodarzem [Wrona] a Jakuba Ponarka [Ponarek] Matyasza Mazurka [Mazurek] pod łąką leżącego na szkodę zaszli mnie wziąwszy Matyasz Mazurek [Mazurek] ktorzy zaszli stała się między niemi do bicia skarga naprzod Mazurek bił a Jakub Ponarek także ich począł bić aż włodarz pod drzewo Jozef Wrona [Wrona] Włodarz z te słowa Wrona widział y zeznał sub juramento Franciszek Mazurek [Franciszek Mazurek].\n"
            "2dus Testis Małgorzata Młynarczykowa [Młynarczykowa] sub juramento hac formalia recognovit: iż Rogalski [Rogalski] nogami bił y kopał za włosy targał..."
        ),
        "uwagi": "Paginacja 162 u góry i u dołu. Dalszy ciąg zeznań o bójce w lesie i sprawach wojskowych przechodzi na fol. 162v (skan #330).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 330,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 162v",
        "data_rok": "1724",
        "data_szczegolowa": "6 X 1724",
        "kategoria": "Inkwizycje wojskowe i rzemiosło",
        "osoby_i_podmioty": "Herszek Moszkowicz [Herszek Moszkowicz]; Gorliński [Gorliński]; Abram Jozefowicz [Abram Jozefowicz]; Icek Chaimowicz [Icek Chaimowicz]; Rudnicki [Rudnicki]; Chorąży Gordan [Chorąży Gordan]",
        "kwoty_podatki": "srebra łutów 26",
        "opis_pozycji": "Kontynuacja inkwizycji (6 X 1724 r.) w sprawie konfliktu między żołnierzami a żydowskimi złotnikami/rzemieślnikami pracującymi dla oficerów: 2) [Herszek Moszkowicz] zeznaje o wezwaniu przez pana chorążego [Gorliński] do Abnosia (złotnika kraśnickiego); 3) [Abram Jozefowicz] zeznaje o wykonaniu z własnego srebra (26 łutów) nagłówka i podogonia dla pana porucznika; 4) [Icek Chaimowicz] zeznaje o rozmowie na Leyzorowym rogu z żołnierzem [Rudnicki] i pobiciu go przez chorążego [Chorąży Gordan].",
        "transkrypcja": (
            "...tym ich lepiej komendy trzymać na nich żeby to dzieci wsio się dopiero zeszło y powychodzili. Sub Eodem Actu.\n"
            "2dus Testis Herszek Moskowicz [Herszek Moszkowicz] sub juramento hac formalia recognovit: iż będąc proszony od Imci Pana Gorlinskiego [Gorliński] abym poszedł do Abnosia złotnika krasnickiego po ktorego dwa razy chodził wymawiał się że nie mam czasu do pilney roboty w tym za trzecim razem z Jmcią P. Chorążym Gorlinskim [Gorliński] ze szkoły idąc ia y z Abnosiem pokazałem mu go ten złotnik ze mną nowym wozem rozmawiał a ia do swego domu poszedłem.\n"
            "3tius Testis sub juramento hac formalia recognovit Abram Jozefowicz [Abram Jozefowicz]: iż ia będąc proszony po trzy razy do Jmci Pana Gorlinskiego [Gorliński] abym się z nim widział co za tym obaczywszy mnie takie słowa do mnie mówił iakim czasem abym go robił Panu Porucznikowi tom odpowiedział iż ze swego własnego srebra robiłem buł miał iuż gotowy nagłowek y podogonie co zaś pod gurscach dorabiać do tego rzędzika z swego srebra a mnie Jegomość Pan Porucznik zapłacił mnie co ważyło to srebro wszystko zosi ważyło łutow Nro 26.\n"
            "4tus Testis hac formalia recognovit sub juramento Jcek Chaimowicz [Icek Chaimowicz]: iż na Leyzorowym rogu Rudnicki [Rudnicki] tom od niego słyszał iż ia zrobiłem Panu Porucznikowi w Regimencie że iest abdakowany po tym zaś tak go kazał bić Pan Chorąży Gordan [Chorąży Gordan] to mówił że poczekay łodzieju na ia guziki ofiarował u Regimentu dla moidów y udania mego musiał pojechać y lubo ia w sercu idę to usłyszawszy Pan Chorąży Gordan [Chorąży Gordan] kazał go lepiej bić y podarunek od niego odebrał."
        ),
        "uwagi": "Cenny zapis o żydowskim złotnictwie w Kraśniku (nagłówek i podogonie rzędu końskiego z 26 łutów srebra) oraz konfliktach z oficerami regimentu.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 331,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 163r (pag. 163)",
        "data_rok": "1724",
        "data_szczegolowa": "31 VIII – 1 IX 1724",
        "kategoria": "Szkody polne, inkwizycje i długi",
        "osoby_i_podmioty": "Kazimierz Łabęcki [Łabęcki]; Wojciech Tokarz [Tokarz]; Jakub Zysk [Zysk]; Berek [Berek]; Jan Chordejowski [Chordejowski]; Szymon Stankiewicz [Szymon Stankiewicz]; Józef Kowalski [Kowalski]; Wojciech Kawka [Kawka]; Kielman [Kielman]; Berdys Łabusiowicz [Berdys Łabusiowicz]",
        "kwoty_podatki": "zł 22 gr 16; zł 150; gr 6; zł 28; zł 29 gr 10",
        "opis_pozycji": "Cztery wpisy z 31 VIII – 1 IX 1724 r.: 1) 31 VIII 1724 (Feria 5ta post Festum S. Augustini): wizja szkód [Kazimierz Łabęcki] w owsie i tatarce przez ławników [Wojciech Tokarz] i [Jakub Zysk]; 2) dylacja w sprawie niewiernego [Berek], arendarza rzeczyckiego, przeciw sław. [Jan Chordejowski] o zł 22 gr 16 sochacznego; 3) inkwizycja burmistrza [Szymon Stankiewicz] — [Józef Kowalski] zeznaje o rozmowie u [Kielman] na gospodzie, gdzie [Wojciech Kawka] zarzucał Stankiewiczowi konszachty z 'Moskalami'; 4) 1 IX 1724: początek procesu niewiernego [Berdys Łabusiowicz] o bicie wieprzków i dawny dług (zł 150, gr 6 od wieprza, zł 28 u Łonickiego, zł 29 gr 10 u Macałowej).",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 5ta post Festum Sancti Augustini Proxima 1724 Ano [31 VIII 1724].\n"
            "Visia szkody poczynioney Sławetnemu Kazimierzowi Łabęckiemu [Łabęcki] y Marce iego na ktorey visyi deputowani byli Sławetni Mężowie Woyciech Tokarz [Tokarz] Jakub Zysko [Zysk] Ławnicy y Przedmieszczan Stróża ktorzy uznali szkody w owsie kopy półtrzeciey tatarki półkopy Marce zaś iego uznali szkody w tatarce snopow 10.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewiernym Berkiem [Berek] Arendarzem Rzeczyckiego Aktorem a Pozwanym Sławetnym Janem Chordejowskim [Chordejowski] oto ratione sochacznego za ktore Aktor pretenduie sobie złotych 22 gr 16 a Pozwany w tey sprawie daie się dylacyi obuma stronom aby swiadectwo stawili na piątek blisko przyszły iż mógł zabić wieprza pozwanego zaś tak na to aby swiadectwo stawił iż mógł wieprzow zabić. Sub Eodem Actu.\n\n"
            "Na instancyą Sławetnego Szymona Stankiewicza [Szymon Stankiewicz] Bur. wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Jozef Kowalski [Kowalski] tacto pectore hac formalia recognovit: iż na Gospodzie u Kielmana [Kielman] to słyszał że mówił piiąc na Woyciecha Kawkę [Kawka] iżby mówił te słowa nie gwałcił się za tak matki żoniney a po tym z córki się ożenił z tymi Dadykyszami Woyciech Kawka to nie było inszego rzecz ale o zysku wziął żytko od Stankiewicza to mówił Moskalowi on się mu wymawiał sam wziął zysk wziął a to dla tego wszystkiego że ci gardło zapchał coś ich zebrał z Matki żebyś nie ożenił po tym za to słowo plunął Moskalowi w pysk.\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sancti Augustini Proxima 1724 [1 IX 1724].\n"
            "W sprawie y Akcyi między Niewiernym Berdysem Łabusiowiczem [Berdys Łabusiowicz] Aktorem a Pozwanemi wszystkiemi ktorzy na rzeź wieprzki biią oto ratione że Aktorowi pozwani od bicia wieprzkow nie płacą należytości iako się należy to iest od wieprzka po gr 6 u Zaprzalana Chordejowskiego [Chordejowski] rachuiąc sobie Aktor za Nro 150 y dawnego długu złotych 40, Pozwany nie przyznaie tylko wieprzkow 48 iako z inkwizycyi pokazało się u Łonickiego zł 28 y orłowych zł 29 gr 10 zauważenia u Macałowey pretenduie Aktor za zł 27 pozwana..."
        ),
        "uwagi": "Paginacja 163 u góry i u dołu. Dokończenie sprawy o opłatę od bicia wieprzków przechodzi na fol. 163v (skan #332).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 332,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 163v",
        "data_rok": "1724",
        "data_szczegolowa": "1 IX – 4 IX 1724",
        "kategoria": "Obdukcje, długi i inkwizycje",
        "osoby_i_podmioty": "Berdys Łabusiowicz [Berdys Łabusiowicz]; Paweł Gorczyca [Gorczyca]; Bartosz Kładkowski [Kładkowski]; Marcinowa Grymkowa [Grymkowa]; Andrzej Peronek [Peronek]; Wojciech Kawka [Kawka]; Andrzejowa Peronkowa [Peronkowa]",
        "kwoty_podatki": "zł 24; zł 29; zł 13; zł 1 gr 5",
        "opis_pozycji": "Trzy wpisy z 1–4 IX 1724 r.: 1) dokończenie wyroku w sprawie [Berdys Łabusiowicz] o taksę od bicia wieprzów (nakaz przysięgi rzeźnikom, że więcej nie bili i natychmiastowa zapłata); 2) 4 IX 1724 (Feria 2da ante Festum Nativitatis B.M.V.): obdukcja ran syna [Paweł Gorczyca] (pokrwawiony policzek, oczy sine, sukmana zakrwawiona) zadanych przez [Bartosz Kładkowski] w obronie bydła; 3) inkwizycja z instancji uczciwej [Marcinowa Grymkowa] — [Andrzej Peronek] zeznaje o najściu do chałupy [Wojciech Kawka] w sprawie dziewki i córki Grymkowej, ze świadkiem [Andrzejowa Peronkowa].",
        "transkrypcja": (
            "...przyznaie zł 4 o czym między niemi sprzeczka od czworga przykrywanych gr 24 co Aktorowi od nich należy, a Pawłowi zaś pretenduie sobie Aktor zł 29 pozwana nie przyznaie tylko zł 13 na to dała Aktorowi zł 1 gr 5 z pośrodku między niemi o sztuk zł 19.\n"
            "Sąd Ninieyszy między stronami sprawy wyrozumiawszy y one zruinowawszy nakazuie aby Pozwani o sprzeczne wieprzki y ofiarę na dzień dzisieyszego za dni sześć to iest w dzień środowy przyszły przysięgli że iako więcey nie bili wieprzkow tylko to co przyznaie a przyznane zaś aby in instanti zapłacili Aktorowi.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Feria 2da ante Festum Nativitatis B.M.V. Proxima 1724 [4 IX 1724].\n"
            "Obductio razow Pawła Gorczyce Syna [Gorczyca] ktory takowe pokazał razy: y skrwawiony policzek prawy na jagodzie siny y krwią zaszły y oczy obiedwie sine krwią zaszłe sukmana wkrwawiona po głowie bity y za włosy był targany temu pobiciu daie winę U. Bartoszowi Kładkowskiemu [Kładkowski] ktore razy otrzymał od niego na błoniu zastąpiwszy mu tak bydło gnał z pola także y w sobotni dzień gonił go po wygonie.\n\n"
            "Sub Eodem Actu.\n"
            "Na instancyą Uciwey Marcinowey Grymkowey [Grymkowa] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Uciwy Andrzej Peronek [Peronek] sub juramento hac formalia recognovit: iż podczas wieczory michałowych przyszła Grymkowa do moiey chałupy do sieni z U. Woyciechem Kawką [Kawka] tam wszedłszy do sieni od stołu stali izby aż poki słońce nie zeszło po tym żona moia rzekła do mnie co to za gorzałka tobi nie weźmiesz kiia, day mi pokoy żono to szwagier to sąsiada alboż ich na taki uczynek zastała powiedziała że nie tylko swoicich zastałam potem zaraz zeznał iż iakoby moia dziewczyna konik wzięła dziewczynie Grymkowey, Grymkowa swoią dziewczynę biła a za to swoie biłowe synowie Grymkowey corka wyszedłszy z chałupy swoiey poczęli wołać na moią żonę ty żydowska kulbudku wytrym sie co mia na to odpowiedziała że ia żydowskich kęsow nie wyjadałam iako..."
        ),
        "uwagi": "Ostatnie zdanie inkwizycji przechodzi na fol. 164r (skan #333).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 333,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 164r (pag. 164)",
        "data_rok": "1724",
        "data_szczegolowa": "4 IX 1724",
        "kategoria": "Spory cywilne i protestacje",
        "osoby_i_podmioty": "Andrzejowa Peronkowa [Peronkowa]; Jan Potokowicz [Potokowicz]; Jan Ćwiek [Ćwiek]; Lachmanowa [Lachmanowa]; Marcin Kępa [Kępa]; Andrzej Peronek [Peronek]; Stanisław Relianek [Relianek]",
        "kwoty_podatki": "zł 4 gr 18",
        "opis_pozycji": "Cztery wpisy z 4 IX 1724 r.: 1) potwierdzenie zeznań przez [Andrzejowa Peronkowa]; 2) wyrok w sprawie [Jan Potokowicz] z małżonką przeciw [Jan Ćwiek] o wspólne zasianie owsa (nakaz zapłaty zł 4 gr 18 za oranie i koszenie oraz zwrot długu żonie Lachmana [Lachmanowa] po św. Franciszku); 3) zeznanie [Marcin Kępa] podczas przysięgi, iż słyszał krzyk [Andrzej Peronek] na [Marcinowa Grymkowa] z powodu słupka w chałupie; 4) protestacja [Marcin Kępa] przeciw [Stanisław Relianek] o czynienie szkód w kapuście wierzbami, wywołanie na polu ('ty psie') i nazwanie pijakiem w niedzielę.",
        "transkrypcja": (
            "...wasza matka one kęsy wyjadała z żydowskiej bramy a w tym.\n"
            "2dus Testis Uciwa Andrzejowa Peronkowa [Peronkowa] sub juramento hac similia recognovit. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Uciwym Janem Potokowiczem [Potokowicz] y Małżonką iego Aktorami a Pozwanym Uciwym Janem Cwiekiem [Ćwiek] oto ratione zasianego owsa dwoyga stany na wsi Aktorow ieno Pozwany poorał Aktorowie zaś rolę dali swego owsa korcy dwa a pozwany dał ośmin kosiarza dali Aktorowie iednego a pozwany drugiego. Sąd Ninieyszy sprawy między stronami wyrozumiawszy y one zruinowawszy nakazuie aby Aktorowie za zasiewek owego pola oddali pozwanemu za oranie koszenie iednego y owsa ośminę złotych Nro 4 gr 18 a Aktorowie aby sobie owies sprzątnęli y czynsz dworski oddali ktorą pieniądze obliguią się Aktorowie oddać pozwanemu dług żony Lachmanowey [Lachmanowa] małżonce po jarmarku naszym to iest po Swiętym Franciszku nazaiutrz w roku ninieyszym.\n\n"
            "Sub Eodem Actu.\n"
            "Przy wykonaney przysiędze Uciwy Marcin Kępa [Kępa] to zeznał iż wołał U. Andrzej Peronek [Peronek] na Grymkowę że ci się słupki stanęły w moiey chałupie całą noc pokorny cóż mi nie dali w domu za to a ona druga przede dniem. Sub Eodem Actu.\n\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwy Marcin Kępa [Kępa] solennie się protestował przeciw Uciwemu Stanisławowi Reliankowi [Relianek] iż on protestantowi szkody czyniąc w kapuście wierzbami co mu protestant mówił za co mnie ty szkody czynisz y przed wszystkiemi ludźmi złą sławą okrył ten odiachawszy wołał na protestanta ty psie pieniądze ci ludzie rozbadaią y wyiachawszy insze duby w pole wołał y gwizdał chociałam psie. Tenże powtóre protestant idąc z Miasta w dzień niedzielny w te słowa z Dworna wołał na niego tenże Relianek idąc pijany z Miasta z synem swym to mówił a za pies nie człowiek idzie."
        ),
        "uwagi": "Paginacja 164 u góry i u dołu.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 334,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 164v",
        "data_rok": "1724",
        "data_szczegolowa": "6 IX – 11 IX 1724",
        "kategoria": "Manifestacje, protestacje i inkwizycje",
        "osoby_i_podmioty": "Jan Chodowski [Chodowski]; Wdowa Minczowa [Minczowa]; Berek [Berek]; Stanisław Biegaj [Biegaj]; Marcin Kępa [Kępa]; Andrzej Ignatowicz [Ignatowicz]; Stanisław Relianek [Relianek]; Laybuś Boruchowicz [Laybuś Boruchowicz]; Jan Grymuza [Grymuza]; Andrzej Jankowicz [Jankowicz]",
        "kwoty_podatki": "zł 50",
        "opis_pozycji": "Cztery wpisy z 6–11 IX 1724 r.: 1) 6 IX 1724 (Feria 4ta ante Festum Nativitatis B.M.V.): manifestacja sław. [Jan Chodowski] i wdowy [Wdowa Minczowa] przeciw niewiernemu [Berek], kramarzowi, który mimo dekretu odjechał nie słuchając przysięgi; 2) 11 IX 1724 (Feria 2da ante Festum S. Crucis): protestacja [Stanisław Biegaj] przeciw wójtowi przedmiejskiemu [Marcin Kępa] o wyzwanie od złodzieja przed szafarzem i ludźmi oraz spór o granice pól; 3) początek inkwizycji [Stanisław Biegaj] — zeznają szafarz [Andrzej Ignatowicz] (o rozmowie pod kościołem św. Ducha i o sumie zł 50 za bydło i 3 kury) oraz [Stanisław Relianek] (o rozmowie z [Jan Grymuza], [Andrzej Jankowicz] i [Marcin Kępa] przed gospodą syna [Laybuś Boruchowicz]).",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Nativitatis B.M.V. Proxima 1724 [6 IX 1724].\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Jan Chodowski [Chodowski] y Uciwa Wdowa Minczowa [Minczowa] manifestowali się przeciw Niewiernemu Berkowi [Berek] Kramarzowi iż według dekretu na dzień dzisieyszy stanął do przysięgi Manifestant stanął a Berek przysięgi słuchać nie stanął na ten czas w drogę odiachał.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sanctae Crucis Proxima 1724 Ano [11 IX 1724].\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwy Stanisław Biegay [Biegaj] solennie się protestował przeciw Uciwemu Marcinowi Kępie [Kępa] Woytowi Przedmieyskiemu iż on na protestanta ostatnie mówił przed Ignatowiczem y przed innemi ludźmi ten pies szczeka szelma półpięty ćwierci ieszcze mu dano y na czwarty łan bez tego protestant popuszczał pola y ieszcze mówił że y z tego pola mu się usypie własnego na co swiadectwo ma y dzieci moie chce rozganiać ode mnie. Sub Eodem Actu.\n\n"
            "Na instancyą Uciwego Stanisława Biegaya [Biegaj] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Sław. Andrzej Ignatowicz [Ignatowicz] tacto pectore hac formalia recognovit: iż ia idąc z Uciwym St. Biegayem [Biegaj] w dzień niedzielny do Kościoła do Swiętego Ducha na wielu się wypytali na kury tom odpowiedział że na zł Nro 50 a coż to iest mnie dał Woyt za trzy kury po tym zaś z kościoła idąc obaczyłem Woyta aż Woyt mi rzekł wesoło Panie Szafarzu ode mnie zł Nro 50 gdyż tego nie mam gdzie podzieć gożem ia temu rzekłem po trzy kury dacie a pieniądze mi oddaycie po tym spytał kto to powiedział powiedziałem u Biegaya co słyszał rzekł mu dał za trzy kury to mu dym y na czwarty bo on siie półpięty bo...\n"
            "2dus Testis Uciwy Stanisław Relianek [Relianek] tacto pectore hac formalia recognovit: iż ia idąc z kościoła przytrafiło mi się stanąć przed Leybusia synem Boruchowem [Laybuś Boruchowicz] stał tam Jan Grymuza [Grymuza] Andrzej Jankowicz [Jankowicz] U. Marcin Kępa [Kępa] ia z daleka stoiąc..."
        ),
        "uwagi": "Wzmianka o kościele Św. Ducha i szafarzu miejskim Andrzeju Ignatowiczu. Koniec zeznania przechodzi na fol. 165r (skan #335).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 335,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 165r (pag. 165)",
        "data_rok": "1724",
        "data_szczegolowa": "11 IX – 15 IX 1724",
        "kategoria": "Sprawy cywilne, długi i szkody polne",
        "osoby_i_podmioty": "Stanisław Relianek [Relianek]; Marcin Kępa [Kępa]; Stanisław Biegaj [Biegaj]; Szymon na Wiatrze [Szymon]; Maryanka [Maryanka]; Wawrzyńcowa Pilaszkiewiczowa [Pilaszkiewiczowa]; Kazimierz Łabęcki [Łabęcki]; Szymon Truskawka [Truskawka]; Marcin Cwik [Cwik]",
        "kwoty_podatki": "zł 12; zł 6; zł 11 gr 29; zł 10; zł 2",
        "opis_pozycji": "Cztery wpisy z 11–15 IX 1724 r.: 1) dokończenie zeznania [Stanisław Relianek] o słowach [Marcin Kępa]; 2) dylacja dla [Stanisław Biegaj] przeciw [Marcin Kępa] na świadka [Szymon] na Wiatrze; 3) 15 IX 1724 (Feria 6ta post Festum S. Crucis): wyrok w sprawie niewiernej [Maryanka] przeciw sław. [Wawrzyńcowa Pilaszkiewiczowa] o dług zł 12 i porachunek w owsie (nakaz spłaty zł 10 po ś. Franciszku i zł 2 po wypłacie); 4) początek wyroku w sprawie [Kazimierz Łabęcki] przeciw [Szymon Truskawka] i [Marcin Cwik] o szkodę w owsie i tatarce.",
        "transkrypcja": (
            "...tom tylko słyszał że Marcin Kępa [Kępa] mówił do nich na Biegaya ten pies skurwie szczeka dałem mu za trzy kury dam mu i tak y na czwartą ale sieć półpięty co zły syn swoy to prawił po kilka razy. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Uciwym Stanisławem Biegayem [Biegaj] Aktorem a Pozwanym Uciwym Marcinem Kępą [Kępa] oto ratione daie się dylacyi w tey sprawie aby Pozwany stawił Uciwego Szymona na Wiatrze [Szymon] iako on powiedział przed pozwanym na Aktora że ztąd nie dojdzie synowi iego ślachectwa y na kury gdyż oni biorą półpięty bo...\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sanctae Crucis Proxima 1724 Ano [15 IX 1724].\n"
            "W sprawie y Akcyi między Niewierną Maryanką [Maryanka] Aktorką a Pozwaną Sław. Wawrzyńcową Pilaszkiewiczową [Pilaszkiewiczowa] oto ratione długu zł Nro 12 albo się z sobą porachowali gdzie z niemi siedział przy albo czary ktory porachunek w owsach żyta przy ludziach w tenże przy tym z bel nad pożyczkę Aktor dał pozwaney zł Nro 6. Sąd Ninieyszy sprawy między stronami wyrozumiawszy y one zruinowawszy ponieważ się pokazało w inkwizycyi że sobie zostali długu alias zawana Aktorce zł Nro 11 gr 29 do dała Aktorka zł gr 3 aby było spełna zł 12. Więc sąd nakazuie aby pozwana oddała zł 10 po świętym Franciszku nazaiutrz w tym roku wyżey wyrażonym zł 6 nieszłoszy pożyczki drugi zaś złoty oddała pozwana przy oddaniu pieniędzy swiezo pożyczonych to iest zł 12 oddała pozwana Aktorce vel co się należy Aktorowi długu zł 12 od pozwaney koszta prawne wszystkie pozwana aby Aktorowi oddała. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Sław. Kazimierzem Łabęckim [Łabęcki] Aktorem a Pozwanemi Uciwymi Szymonem Truskawką [Truskawka] y Marcinem Cwikiem [Cwik] oto ratione szkody poczynioney Aktorowi to iest w owsie na półtrzeciey kopy w tatarce na półkopy iako się z urzędowey y sądowey visyi pokazało Panami przysięgłemi do tey szkody że ią czynili..."
        ),
        "uwagi": "Paginacja 165 u góry i u dołu. Dokończenie wyroku dla Kazimierza Łabęckiego przechodzi na fol. 165v (skan #336).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 336,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 165v",
        "data_rok": "1724",
        "data_szczegolowa": "15 IX – 18 IX 1724",
        "kategoria": "Wizje szkód, obdukcje i wyroki",
        "osoby_i_podmioty": "Kazimierz Łabęcki [Łabęcki]; Szymon Truskawka [Truskawka]; Marcin Cwik [Cwik]; Michał Żminda [Żminda]; Słupski [Słupski]; Słupska [Słupska]; Stanisław Relianek [Relianek]; Józef Jardzyk [Jardzyk]; Wojciech Jardzyk [Jardzyk]; Łukasz Wójcik [Wójcik]; Stanisław Relianek [Relianek]; Kazimierz Tchorz [Tchorz]; Stanisław Biegaj [Biegaj]; Marcin Kępa [Kępa]",
        "kwoty_podatki": "zł 9; grzywien 4",
        "opis_pozycji": "Trzy wpisy z 15–18 IX 1724 r.: 1) dokończenie wyroku dla [Kazimierz Łabęcki] (nakaz zapłaty odszkodowania i kosztów [Szymon Truskawka] oraz [Marcin Cwik]); 2) wizja uszkodzeń i obdukcja najścia w domu sław. [Michał Żminda] (wybite okno z 9 szyb, rozlana gorzałka za 20 gr, rozbite szklanki i skradzione rzeczy z komory; pobita rodzina [Słupski] i [Słupska] z podejrzeniem o udział [Stanisław Relianek], [Józef Jardzyk], [Wojciech Jardzyk], [Łukasz Wójcik], [Kazimierz Tchorz]); 3) 18 IX 1724 (Feria 2da ante Festum S. Matthaei): wyrok w sprawie [Stanisław Biegaj] przeciw [Marcin Kępa] o publiczną zniewagę na rynku (1 dzień więzienia, przeprosiny i vadium 4 grzywien).",
        "transkrypcja": (
            "...szkodę czynili w tymże owsie y tatarce. Sąd Ninieyszy sprawy wyrozumiawszy nakazuie aby Pozwani Aktorowi według visyi przyzwoitą oddali tych wszystkich aby do tey szkody pociągali ktorzy ią czynili z tych wszystkich z regestru wizyi że szkodę aby Aktorowi oddana była y koszta prawne. Sub Eodem Actu.\n\n"
            "Visia powybijanych okien y innych szkod poczynionych w domu Sławetnego Michała Zmindy [Żminda] naprzod okno całe wybite w ktorym oknie tylko zostało szyb całych Nro 9 to okno było w ołow robione gorzałki pięciu kwartowy z dylami w żymie na nim nie było szklanki zginęły ktore sprzęże byli za stanem wszystkich pięciu żupany koszule na nim Słupskim [Słupski] podarli za włosy Słupską [Słupska] targał St. Relianek [Relianek] y oney dał raz przez rękę kto ma pokazała na piądź sini y krwią zaszły y nogą ią kopał. Ci ktorzy tę szkodę czynili y hałasy: Jozef Jardzyk [Jardzyk] Woyciech Jardzyk [Jardzyk] Łukasz Woycik [Wójcik] Stanisław Relianek [Relianek] Kazimierz Tchorz [Tchorz] y innych także wiele.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Feria 2da ante Festum Sancti Matthaei [18 IX 1724].\n"
            "W sprawie y Akcyi między Uciwym Stanisl. Biegayem [Biegaj] Aktorem a Pozwanym Uciwym Marcinem Kępą [Kępa] oto ratione zniewagi Aktora publiczney na rynku publice podczas dnia niedzielnego iako się w inkwizycyi pokazało. Sąd Ninieyszy sprawy wyrozumiawszy y one zruinowawszy nakazuie aby Pozwany za tę zniewagę Aktora na dzień ieden poszedł na dobrowolne więzienie po wyściu zaś z więzienia aby w domu Aktora przeprosił przy ludziach. Vadia napotym między stronami gdyby strony między sobą miały się wadzić zakłada się po grzywien 4 a osobliwie na pozwanego aby się nie ważył nikogo znieważać ale się powinien ustrzegać koszta prawne aby wrocił pozwany Aktorowi."
        ),
        "uwagi": "Wyjątkowo dokładna wizja zdewastowania szynku Michała Żmindy (okno w ołowiu, 5 kwart gorzałki, szklanki, żupan i koszule).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 337,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 166r (pag. 166)",
        "data_rok": "1724",
        "data_szczegolowa": "18 IX – 22 IX 1724",
        "kategoria": "Obdukcje, protestacje i wizje szkód",
        "osoby_i_podmioty": "Antoni Słupski [Słupski]; Józef Jardzyk [Jardzyk]; Stanisław Relianek [Relianek]; Łukasz Wójcik [Wójcik]; Michał Grządka [Grządka]; Mikołaj Okoń [Okoń]; Wojciech Tokarz [Tokarz]; Jakub Zysk [Zysk]; Adam Wilczyński [Wilczyński]; Wawrzyniec Rymarczyk [Rymarczyk]; Szymon Stankiewicz [Szymon Stankiewicz]; Marcin Kępa [Kępa]; Jan Pyzik [Jan Pyzik]; Andrzej Boguta [Boguta]; Andrzej Sadowski [Sadowski]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Siedem wpisów z 18–22 IX 1724 r.: 1) dylacja dla [Antoni Słupski] z małżonką przeciw [Józef Jardzyk], [Stanisław Relianek] i towarzyszom; 2) obdukcja ran [Józef Jardzyk] (na prawej ręce, dłoni, lewej goleni i łopatce) zadanych przez [Antoni Słupski]; 3) obdukcja ran [Łukasz Wójcik] (nos, dwa palce lewej dłoni) od [Antoni Słupski]; 4) protestacja [Michał Grządka] przeciw [Mikołaj Okoń] o niegodziwe słowa; 5) protestacja ławnika [Wojciech Tokarz] przeciw [Mikołaj Okoń] o znieważenie jego oraz [Jakub Zysk] i burmistrza [Adam Wilczyński] ('bodaj mnie diabli ziedli'); 6) 22 IX 1724 (Feria 6ta post Festum S. Matthaei): wizja szkód w tatarce [Wawrzyniec Rymarczyk] (30 snopów, wina [Marcin Kępa], [Jan Pyzik]); 7) wizja szkód w tatarce [Andrzej Boguta] przez [Andrzej Sadowski] i [Jakub Zysk].",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uciwym Antonim Słupskim [Słupski] y Małżonką iego Aktorami a Pozwanemi Uciwemi Jozefem Jardzykiem [Jardzyk] Stanisławem Reliankiem [Relianek] y Innemi oto ratione pobicia nieobronnym na to w tey sprawie daie się dylacyi dla zwadzenia do piątku przyszłego ze obiedwie strony aby swiadectwa stawili zkąd się okazya zaczęła między niemi. Sub Eodem Actu.\n\n"
            "Obductio razow pobitego Uciwego Jozefa Jardzyka [Jardzyk] ktory pokazał takowe razy: naprzod na prawey ręce raz siny krwią zaszły na chromą piądź wszerz na dłoń na lewey ręce raz przecięty na członek wzdłuż na samey goleni na łopatce lewey trzy razy temu pobiciu daie winę Uciwemu Antoniemu Słupskiemu [Słupski]. Sub Eodem Actu.\n\n"
            "Obductio razu uderzonego kwiotą Uciwego Łukasza Woycika [Wójcik] na nosie raz przecięty na dwa członki wzdłuż temu pobiciu daie winę U. Antoniemu Słupskiemu [Słupski]. Sub Eodem Actu.\n\n"
            "Protestatio Uciwego Michała Grządki [Grządka] przeciw Sławetnemu Mikołaiowi Okoniowi [Okoń] iż on zapomniawszy boiaźni Bożey przeciw protestantowi mówił przy ludziach niegodziwe słowa ia wiem ia na niego mam okazyi na co protestant ma swiadectwo. Sub Eodem Actu.\n\n"
            "Protestatio Sławetnego Woyciecha Tokarza [Tokarz] przeciw Sławetnemu Okoniowi [Okoń] ktory przeciw protestantowi mówił y przeciw Sław. Zyskowi [Zysk] Ławnikowi będąc deputowanemi bodaj zeście po szyię diablo wzięli a Sławetny Adam Wilczynski [Wilczyński] B. bodaj mi łon diabeł ziadł za Waszę takiey szkody uznanie.\n\n"
            "Actum Coram Officio Advocatiali Feria 6ta post Festum Sancti Matthaei Proxima 1724 [22 IX 1724].\n"
            "Visia szkody w tatarce Uciwego Wawrzyńca Rymarczyka [Rymarczyk] ktorey uznali Sławetni Mężowie Szymon Stankiewicz [Szymon Stankiewicz] B. Jakub Zysko [Zysk] Ławnik snopow tatarki Nro 30 ktorey szkodzie daie winę Uciwemu Marcinowi Kępie [Kępa] Janowi Pyzikowi [Jan Pyzik] y inszym.\n\n"
            "Sub Eodem Actu.\n"
            "Visia szkody w tatarce poczynioney Uciwemu Andrzejowi Bogucie [Boguta] ktorey szkody uznali Sławetni Andrzej Sadowski [Sadowski] P. Jakub Zysko [Zysk] Ławnik kopę tey szkodzie daie winę..."
        ),
        "uwagi": "Paginacja 166 u góry i u dołu. Dokończenie listy winnych szkody przechodzi na fol. 166v (skan #338).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 338,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 166v",
        "data_rok": "1724",
        "data_szczegolowa": "22 IX – 26 IX 1724",
        "kategoria": "Spory, taksacje odzieży i elekcja cechowa",
        "osoby_i_podmioty": "Jan Tarachowski [Tarachowski]; Matyjasz Lis [Lis]; Boruchowa [Boruchowa]; Matyjasz Zagoyski [Zagoyski]; Maryanka [Maryanka]; Szymon Dutkowski [Dutkowski]; Leybuś Markowicz [Leybuś Markowicz]; Marcin Chudek [Chudek]; Jan Suromiński [Suromiński]; Jan Kwaśnica [Kwaśnica]",
        "kwoty_podatki": "zł 3 gr 24; zł 14; zł 6; zł 3 gr 20; 42 korce żyta; 26 korcy jęczmienia",
        "opis_pozycji": "Sześć wpisów z 22–26 IX 1724 r.: 1) dokończenie wizji szkody (winni [Jan Tarachowski], [Matyjasz Lis]); 2) dylacja dla niewiernej [Boruchowa] z synem przeciw [Matyjasz Zagoyski] o poswar i pobicie; 3) wyrok dla [Maryanka] przeciw [Szymon Dutkowski] o dług zł 3 gr 24 (przysięga na świętych); 4) taksacja odzieży [Matyjasz Zagoyski] (żupan ciemnozielony zł 14, drugi żupan żydowski nadarty podbity zł 6, czapka białogłowska niebieska zł 3 gr 20); 5) nakaz wydania zboża przez [Marcin Chudek] niewiernemu [Leybuś Markowicz] (42,5 korca żyta i 26 korcy jęczmienia); 6) 26 IX 1724 (Feria 3tia ante Festum S. Michaelis): zatwierdzenie wyboru cechmistrza kowalskiego [Jan Kwaśnica] na miejsce [Jan Suromiński] za zgodą młodszych braci.",
        "transkrypcja": (
            "...Janowi Tarachowskiemu [Tarachowski] Matyaszowi Lisowi [Lis] y innym. Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewierną Boruchową [Boruchowa] y Synem iey Aktorami a Pozwanym Uciwym Matyaszem Zagoyskim [Zagoyski] y Małżonką iego oto ratione poswaru y pobicia się między sobą w tey sprawie daie się dylacyi do poniedziałku blisko przyszłego Obiedwie stronom aby swiadectwo stawili zkąd się okazya wszczęła poswaru y pobicia y kto kogo pierwey uderzył. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Niewierną Maryanką [Maryanka] Aktorką a Pozwanym Uciwym Szymonem Dutkowskim [Dutkowski] oto ratione długu złotych Nro 3 gr 24 ktory Aktorka pretenduie u Pozwanego Pozwany nie przyznaie. Sąd Ninieyszy między stronami zważywszy sprawę y one zruinowawszy nakazuie aby Aktorka po swych świętach przysięgła a Pozwany aby iey oddał ten dług po wykonaney przysiędze y koszta prawne aby pozwany wrocił Aktorce. Sub Eodem Actu.\n\n"
            "Taxa Odzienia Uciwego Matyasza Zagoyskiego [Zagoyski] żupan ciemnozielony oszacowano zł Nro 14, druga żupan żydowski kramarzowa dużo nadwyrężona z králikami podbity oszacowano zł 6, czapka białogłowska niebieska zł 3 gr 20 spinka srebrna zł 1 gr 20. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Niewiernym Leybusiem Markowiczem [Leybuś Markowicz] y Małżonką iego Aktorami a Pozwanym Uciwym Marcinem Chudkiem [Chudek] oto ratione żyta korcy Nro 42 y pół jęczmienia korcy Nro 26 ktore zboże przy pozwanym iest. Sąd Ninieyszy sprawy między stronami wyrozumiawszy nakazuie aby pozwany wymierzył Aktorom to zboże a in quantum czego nie dostanie aby pozwany albo zboże za zboże Aktorom oddał albo pieniędzmi zapłacił.\n\n"
            "Actum Coram Officio Composito Feria 3tia ante Festum Sancti Michaelis Proxima 1724 [26 IX 1724].\n"
            "Tenże Urząd będąc upraszony od Młodszych Braci aby porządek y rachunek oddał Sław. Jan Surominski [Jan Suromiński] Cechmistrz kowalskiego bractwa obrali między sobą Sław. Jana Kwaśnicę [Jan Kwaśnica] za Starszego Cechmistrza Rzemiosła Kowalskiego co Urząd na to zgodnie pozwolił."
        ),
        "uwagi": "Cenna elekcja cechmistrza kowalskiego (Jan Kwaśnica po Janie Suromińskim) oraz szczegółowa wycena odzieży mieszczańskiej (żupany, czapka ze srebrną spinką).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 339,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 167r (pag. 167)",
        "data_rok": "1724",
        "data_szczegolowa": "26 IX – 4 X 1724",
        "kategoria": "Inkwizycje i obyczajowość",
        "osoby_i_podmioty": "Maryanka [Maryanka]; Marcinowa Grymkowa [Grymkowa]; Jan Kołodziej [Kołodziej]; Łucya Wujakówna [Wujakówna]; Katarzyna Atcorkówna [Atcorkówna]; Józef Jardzyk [Jardzyk]; Kasper Frankiewicz [Frankiewicz]; Stanisław Relianek [Relianek]; Jakub Giziński [Giziński]; Józef Kowalski [Kowalski]; Antoni Sroczyński [Sroczyński]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Pięć wpisów z przełomu września i października 1724 r.: 1) rękojmia [Marcinowa Grymkowa] za posądzoną dziewkę [Maryanka]; 2) rękojmia [Jan Kołodziej] za dziewkę [Łucya Wujakówna]; 3) zeznanie [Katarzyna Atcorkówna] o przyjściu [Józef Jardzyk] w zapusty (mięsopusty) w sprawie brata; 4) inkwizycja wójta [Kasper Frankiewicz] — zeznanie [Stanisław Relianek] o odmowie wykonania dekretu przez [Józef Jardzyk] ('niechay czyni co chce'); 5) 4 X 1724 (Feria 4ta post Festum S. Michaelis): początek inkwizycji burmistrza [Jakub Giziński] — [Józef Kowalski] zeznaje o rozmowie przy półgarcówce piwa o zuchwałym [Antoni Sroczyński].",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "Będąc posądzona dziewka Grymkowey imieniem Maryanka [Maryanka] za ktorą ręczy Uciwa Marcinowa Grymkowa [Grymkowa] do Bog in quantum by się co po niey pokazało powinna stanie albo za się odpowiadać. Sub Eodem Actu.\n\n"
            "W teyże materyi będąc także dziewka posądzona Uciwego Jana Kołodzieia [Kołodziej] imieniem Łucya Wuiakowna [Wujakówna] za ktorą ręczył tenże Jan Kołodziey do dwoch niedziel. Sub Eodem Actu.\n\n"
            "Będąc przywołana przed Sąd Katarzyna Atcorkowna [Atcorkówna] to zeznała że w Mięsopusty po południu nie pamiętam w ktory dzień przyszedł Uciwy Jozef Jardzyk [Jardzyk] y spytał się mnie o brata mego a nie było nikogo w izbie po tym przyszła dziewczyna iego y rzekła podźcież Jasiu do domu dziewczyno rzekł idź moia do domu idę ia zaraz za tobą co się nie długo bawił poszedł do domu. Sub Eodem Actu.\n\n"
            "Na instancyą Sław. Kaspra Frankiewicza [Frankiewicz] Woyta Krasnickiego wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Uciwy Stanisław Relianek [Relianek] sub juramento hac formalia recognovit: iż ia będąc proszony od Pana Woyta abym poszedł do Jozefa Jardzyka [Jardzyk] w tych punktach ktore były w dekrecie y czemu dekretowi zadosyć nie uczynił na to mi tak odpowiedział: że Pan Woyt niechay czyni iako żyw co chce z ożogiem dekretowi zadosyć czynić nie będę bom nie powinien a woźnikowi wszystkiemu co winien niechay sobie y kobyłę weźmie.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta post Festum Sancti Michaelis Proxima 1724 Ano [4 X 1724].\n"
            "Na instancyą Sławetnego Jakuba Gizinskiego [Giziński] Bur. wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Jozef Kowalski [Kowalski] tacto pectore hac formalia recognovit: iż przyszedłszy na Gospodę y kazaliśmy sobie piwa półgarca dać zastaliśmy Piewnego [Antoni Sroczyński] podpitego przyszedł do nas y rzekł a to co to ten Gizinski zrobił że kazał do matki brankę zrobić to nie masz nic żeby on rzekł mu pić podać a ten hultay tam może siedzieć..."
        ),
        "uwagi": "Paginacja 167 u góry i u dołu. Dalszy ciąg zeznań przechodzi na fol. 167v (skan #340).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 340,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 167v",
        "data_rok": "1724",
        "data_szczegolowa": "4 X – 16 X 1724",
        "kategoria": "Protestacje i inkwizycje",
        "osoby_i_podmioty": "Antoni Kowalski [Kowalski]; Antoni Nowacki [Nowacki]; Wojciech Jardzyk [Jardzyk]; Jan Rodzonek [Rodzonek]; Józefowa Macałowa [Macałowa]; Stanisław Kozon [Kozon]; Janowa Chordejowska [Chordejowska]; Marcinowa Pankowa [Pankowa]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Cztery wpisy z 4–16 X 1724 r.: 1) dokończenie zeznania o pobiciu [Antoni Kowalski] z potwierdzeniem przez [Antoni Nowacki]; 2) protestacja [Wojciech Jardzyk] przeciw [Jan Rodzonek] o publiczną obelgę dotyczącą jego małżonki i utraty dworu przez dziadów; 3) 16 X 1724 (Feria 2da ante Festum S. Lucae): inkwizycja na instancję wdowy [Józefowa Macałowa] przeciw [Janowa Chordejowska] o pobicie na jarmarku na dzień św. Franciszka — zeznają [Stanisław Kozon] i [Marcinowa Pankowa] o kłótni przy sprzedaży słoniny i pobiciu kijem; 4) dylacja dla [Józefowa Macałowa] przeciw [Janowa Chordejowska] na świadków.",
        "transkrypcja": (
            "...usłyszawszy Antoni Kowalski [Kowalski] to mu powiedział że nie gadaj o Burmistrzu bo ci dam tak w gębę aż ci spuchnie.\n"
            "2dus Testis Antoni Nowacki [Nowacki] hac similia. Sub Eodem Actu.\n\n"
            "Przed tymże Urzędem solennie się protestował Uciwy Woyciech Jardzyk [Jardzyk] przeciw Janowi Rodzonkowi [Rodzonek] iż on przeciw Małżonki protestanta mówił y wołał publice przy ludziach że straciła będzie przez Panow dwor dziad straciła w dziesiątku na protestanta wołał nieuczciwe rzeczy y na Matkę żony protestanta na co ma swiadectwo protestant do ktorey protestacyi dał protestant pozew nie stawił.\n\n"
            "Actum Coram Officio Advocatiali Feria 2da ante Festum Sancti Lucae Proxima 1724 Ano [16 X 1724].\n"
            "Na instancyą Uciwey Jozefowey Macałowey [Macałowa] Wdowy wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Uciwy Stanisław Kozon [Kozon] tacto pectore hac formalia recognovit: iż w dzień świętego Franciszka przyszedłem na dokończeniu Jarmarku tom widział iż żona Chordejowskiego [Chordejowska] była Macałową kijem naprzod ią po spódnik niemal biła a potem ią y popchała aż obadwa Macałowa zięta y poszła uskarżyć się na rezydencyą.\n"
            "2dus Testis Uciwa Marcinowa Pankowa [Pankowa] hac formalia tacto pectore recognovit: iż Macałowa swe drągi maiąc na ktorych słonina wisiała podczas Jarmarku po tym słoninę swą przedawszy chciała wziąć swe drągi więc się między niemi hałas stał y zięć ią wadzili między sobą po tym Macałowa wzięła iako swoie drągi za niemi skoczywszy Chordejowska kijem biła aż obiedwie Macałowa zięta y poszła się skarżyć.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uciwą Jozefową Macałową [Macałowa] Aktorką a Pozwaną Sławetną Janową Chordejowską [Chordejowska] oto ratione pobicia Aktorki na rynku publicznie w Jarmark w tey sprawie daie się dylacyi do soboty blisko przyszłey aby pozwana swiadectwo stawiła iako by Aktorka..."
        ),
        "uwagi": "Dokończenie dylacji przechodzi na fol. 168r (skan #341).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 341,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 168r (pag. 168)",
        "data_rok": "1724",
        "data_szczegolowa": "16 X – 18 X 1724",
        "kategoria": "Dekrety karne i inkwizycje",
        "osoby_i_podmioty": "Janowa Chordejowska [Chordejowska]; Józefowa Macałowa [Macałowa]; Matyjasz Mazurek [Mazurek]; Jakub Zdyb [Zdyb]; Józef Woźnica [Woźnica]; Jakub Rymek [Rymek]; Walenty Rogalski [Rogalski]; Wojciech Jardzyk [Jardzyk]; Stanisław Relianek [Relianek]",
        "kwoty_podatki": "grzywien 4; grzywien 6",
        "opis_pozycji": "Cztery wpisy z 16–18 X 1724 r.: 1) dylacja wzajemna dla [Janowa Chordejowska] przeciw [Józefowa Macałowa]; 2) manifestacja [Matyjasz Mazurek] o niestawiennictwo [Jakub Zdyb] z rękojmi za syna; 3) wyrok w sprawie [Józef Woźnica] (kantor) przeciw [Matyjasz Mazurek], [Jakub Rymek] i [Walenty Rogalski] (młodzianom) o pobicie śpiącego powoda w kościele/gospodzie — kara 4 grzywien, więzienie do zaspokojenia oraz przeproszenie urzędu i księdza; 4) 18 X 1724 (Feria 4ta ante Festum S. Hedvigis): początek inkwizycji [Wojciech Jardzyk] — [Stanisław Relianek] zeznaje o obeldze [Jan Rodzonek] wobec żony Jardzyka.",
        "transkrypcja": (
            "...znała donicę z ławey zkąd się między niemi okazya wszczęła gdyż i Aktorka ma swe swiadectwo. Sub Eodem Actu.\n\n"
            "W pomienioney Akcyi P. Chodowskiey [Chordejowska] Aktorki a Pozwaney Uciwey Jozefowey Macałowey [Macałowa] daie się dylacyi Obu stronom aby pokazała swiadectwo na sobotę blisko przyszłą zkąd się poswar między niemi stanął. Sub Eodem Actu.\n\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwy Matyasz Mazurek [Mazurek] iż według rękoimiy syna swego na dzień dzisieyszy stanął a rękoimia Jakuba Zdybka [Zdyb] nie stanęła przez co manifestant ma w tym omieszkanie. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Jozefem Woźnicą Kantorem [Woźnica] Aktorem a Pozwanemi Matyaszem Mazurkiem [Mazurek] Jakubem Rymkiem [Rymek] y Walentym Rogalskim [Rogalski] Młodzianami oto ratione pobicia Aktora spiącego zaszedszy iako iest obductio opisana y inkwizycya wysłuchana iest pozwanych skarga się wszczęła. Sąd Ninieyszy między stronami sprawy wyrozumiawszy za to że Pozwani Aktora bezbronnego śpiącego nogą popchnęli za włosy targali nogami kopali za to cierpliwość aby Pozwani dali Aktorowi grzywien cztery y przeprosić publice Aktora przy Urzędzie tudzież y Jmci Xędza przez godnych ludzi aby przeprosili a teraz maią pójść na więzienie z ktorego nie wynidą aż uspokoją Aktora. Vadia zaś napotym in quantum by strona stronie okazyą dała albo się nie uspokoiła ma dać grzywien nieodpuszczonych sześć per medium parti et Judicio y więzienia tydzień siedzieć za zamek z Rogalskim zaś maią pozwani napotym także dwie niedzieli wolne prawo.\n\n"
            "Actum Coram Officio Advocatiali Feria 4ta ante Festum Sanctae Hedvigis Proxima 1724 [18 X 1724].\n"
            "Na Affektacyą Woyciecha Jardzyka [Jardzyk] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Uciwy Stanisław Relianek [Relianek] sub juramento hac formalia recognovit: iż ia tom słyszał z Pana co wołał Jan Rodzonek [Rodzonek] na Woyciechową Jardzykowę że straciła..."
        ),
        "uwagi": "Paginacja 168 u góry i u dołu. Dalszy ciąg inkwizycji przechodzi na fol. 168v (skan #342).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 342,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 168v",
        "data_rok": "1724",
        "data_szczegolowa": "18 X – 20 X 1724",
        "kategoria": "Inkwizycje, protestacje i obdukcje",
        "osoby_i_podmioty": "Stanisław Relianek [Relianek]; Walenty Salamon [Salamon]; Jan Rodzonek [Rodzonek]; Wojciech Jardzyk [Jardzyk]; Marcin Kępa [Kępa]; Szymon Wiatr [Wiatr]; Jakubowski [Jakubowski]; Adam Wilczyński [Wilczyński]; Jan Jardzyk [Jardzyk]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Pięć wpisów z 18–20 X 1724 r.: 1) dokończenie zeznania [Stanisław Relianek] (z powołaniem na [Walenty Salamon]) o zarzutach wobec żony [Wojciech Jardzyk] i obeldze 'kurwo'; 2) dylacja dla [Wojciech Jardzyk] przeciw [Jan Rodzonek]; 3) protestacja [Stanisław Relianek] przeciw [Marcin Kępa] o obelgę kradzieży pary wołów na polu kudrelikowskim w Piaskach; 4) zeznanie [Wojciech Jardzyk] z instancji [Stanisław Relianek] o rozmowie u [Marcin Kępa] i odpowiedzi [Szymon Wiatr] o wołach; 5) 20 X 1724 (Feria 6ta ante Festum S. Hedvigis, sub Residentia Adami Wilczyński [Wilczyński]): obdukcja ran córki burmistrza [Jakubowski] (ramię lewe, łokieć, ręka prawa) zadanych kijem przez [Jan Jardzyk].",
        "transkrypcja": (
            "...dziesięć dwoie a w tem z wielkim hałasem nie słychać gdzie y iako się wzięła druga okazya się między niemi wszczęła że prosił go na noc nie tam powiadał to me zeznał iż słyszałem od Walentego Salamona [Salamon] młodego u mnie to powiadał o tem że słyszałem od Rodzonkowey że dwor chciała stracić posyłała dziewkę do Chorążego co zeznał u mnie za to zaś zadała Rodzonkowey że nie rzekła kurwo za to się zeznałem. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Uciwym Woyciechem Jardzykiem [Jardzyk] Aktorem a Pozwanym U. Janem Rodzonkiem [Rodzonek] oto ratione zadania słow nieuczciwych Małżonce Aktora w tey sprawie daie się dylacyi obuma stronom aby strona Aktorowa więcey swiadectwa stawiła w tey Akcyi y zadaniu Małżonce iego. Sub Eodem Actu.\n\n"
            "Przed tymże Urzędem solennie z wielkim żalem protestował się Uciwy Stanisław Relianek [Relianek] przeciw Uciwemu Marcinowi Kępie [Kępa] iż on wołał na protestanta że ukradł parę wołow na polu Kudrelikowskim w Piaskach doł na co ma swiadectwo protestant. Sub Eodem Actu.\n\n"
            "Na instancyą Uciwego Stanisława Relianka [Relianek] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Uciwy Woyciech Jardzyk [Jardzyk] sub juramento hac formalia recognovit: iż ia przyszedłem do Marcina Kępy [Kępa] przy nieboszczyku żyta na obiedwie strony wymawiali po tym słyszałem od Szymona Wiatra [Wiatr] Marcina Kępy pamiętasz ty Szymonie kiedy lubaszowi chcieli wziąć woły cóż mogę pamiętać bo rękoimie oparło poprawiałem mu wdzięczno coż by przyiął areszty by u Pana Dzierżawcy w tym co wołowie chcieli wziąć onego woły aż rzekł Marcin Kępa do Szymona Wiatra nie rzekła była sprawa tylko żebym tylko Reliankowi że on ich ukradł.\n\n"
            "Actum Sub Residentia Famati Adami Wilczyński [Wilczyński] Feria 6ta ante Festum Sanctae Hedvigis Proxima 1724.\n"
            "Przed tymże Urzędem per...\n"
            "Obductio razow corki Sławetnego Jakubowskiego [Jakubowski] Burmistrza ktora takowe pokazała razy: naprzod ramię lewe kijem stłuczone łokieć na teyże ręce zrysły kijem stłuczony na trzy członki wzdłuż dłoni na dwa członki ktoremu pobiciu daie winę Janowi Jardzykowi [Jan Jardzyk]."
        ),
        "uwagi": "Wzmianka o polu Kudrelikowskim w Piaskach (przedmieście Kraśnika) oraz obdukcja córki burmistrza Jakubowskiego.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 343,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 169r (pag. 169)",
        "data_rok": "1724",
        "data_szczegolowa": "20 X 1724",
        "kategoria": "Inkwizycje i obelgi",
        "osoby_i_podmioty": "Stanisław Relianek [Relianek]; Sobestyjan Madeyczyk [Madeyczyk]; Marcin Kępa [Kępa]; Wojciech Jardzyk [Jardzyk]; Walenty Salamon [Salamon]; Jan Rodzonek [Rodzonek]; Jan Barankowicz [Barankowicz]; Jan Chordejowski [Chordejowski]; Marcinowa Cwikowa [Cwikowa]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Cztery wpisy z 20 X 1724 r. (Feria 6ta ante Festum S. Hedvigis): 1) inkwizycja [Stanisław Relianek] — zeznanie [Sobestyjan Madeyczyk] o rozmowie [Marcin Kępa] z żoną [Stanisław Pyzik] i starą Kiełbasową na temat rzekomej kradzieży; 2) inkwizycja [Wojciech Jardzyk] — [Walenty Salamon] zeznaje o obelgach żony [Jan Rodzonek] ('kurwo bestyo niegodnica', 'nie chciey tu handlować towarzem') podczas młocki u [Stanisław Relianek]; 3) dylacja dla [Marcin Kępa] przeciw [Stanisław Relianek]; 4) początek inkwizycji [Jan Barankowicz] / [Jan Chordejowski] — zeznanie [Marcinowa Cwikowa] o jarmarku.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Feria 6ta ante Festum Sanctae Hedvigis Proxima 1724 [20 X 1724].\n"
            "Na instancyą U. Stanisława Relianka [Relianek] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis U. Sobestyan Madeyczyk [Madeyczyk] sub juramento hac formalia recognovit: iż ia stoiąc z daleka tom słyszał a Marcin Kępa [Kępa] stał z Panią Pyzikową [Pyzikowa] y z starą Kiełbasową tom słyszał a między nimi ta rzecz była że nie przepadła co brał z popkowskich pol Relianek. Sub Eodem Actu.\n\n"
            "Na instancyą U. Woyciecha Jardzyka [Jardzyk] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Walenty Salamon [Salamon] hac formalia sub juramento recognovit: iż ia to słyszałem młócąc u żniwa u U. Stanisława Relianka [Relianek] z Janaszkową w ten czas słowa naybardziey Rodzonkowa [Rodzonek] w duszę na Jardzykową to mówiła: ty kurwo bestyo niegodnica niegodna smurdziczony dziury nami porabiałas ponadłas nie towarzysz sobie a lubo nasz pracy niech prosię y kurczę na sam ram ten koniec handlować towarzem. Sub Eodem Actu.\n\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwy Marcin Kępa [Kępa] prosił będąc zawzięty na niego Uciwy Stanisław Relianek [Relianek] o zadanie słow ktore U. Marcin Kępa nie tylko z ludzi więc z sprawy y zadania onego prosił o dylacyą do dwoch niedziel aż sobie zaiśćie. Sub Eodem Actu.\n\n"
            "Na instancyą Sław. Jana Chordejowskiego [Chordejowski] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Uciwa Marcinowa Cwikowa [Cwikowa] tacto pectore hac for..."
        ),
        "uwagi": "Paginacja 169 u góry i u dołu. Dokończenie zeznania Marcinowej Cwikowej przechodzi na fol. 169v (skan #344).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 344,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 169v",
        "data_rok": "1724",
        "data_szczegolowa": "20 X 1724",
        "kategoria": "Dekrety i długi",
        "osoby_i_podmioty": "Marcinowa Cwikowa [Cwikowa]; Józefowa Macałowa [Macałowa]; Janowa Chordejowska [Chordejowska]; Jan Chordejowski [Chordejowski]; Lachman Słomowicz [Lachman Słomowicz]; Antoni Słupski [Słupski]",
        "kwoty_podatki": "grzywien 2; grzywien 6; zł 29",
        "opis_pozycji": "Trzy wpisy z 20 X 1724 r.: 1) dokończenie zeznania [Marcinowa Cwikowa] o sprzedaży słoniny i donicy z mięsem w sporze między [Józefowa Macałowa] a [Janowa Chordejowska]; 2) wyrok w sprawie [Józefowa Macałowa] przeciw [Jan Chordejowski] z małżonką o pobicie na jarmarku — zasądzenie 2 grzywien za cierpliwość i kosztów, vadium 6 grzywien oraz apelacja pozwanych do burmistrzów na najbliższy wtorek; 3) wyrok w sprawie niewiernego [Lachman Słomowicz] z małżonką przeciw [Antoni Słupski] z małżonką o dług zł 29 rozłożony na cztery raty (na św. Marcina zł 7, na Trzech Króli zł 7, na Wielkanoc / Przewodnią Niedzielę zł 7, na św. Jana zł 7 gr 13).",
        "transkrypcja": (
            "...malia recognovit: iż to widziałem że Rozwowa Macałowa [Macałowa] swą maiąc na rynku z wierzchtania słoninę niebieską miała u niej Sław. Janowa Chordejowska [Chordejowska] po tym słoninę przedawszy Jozefowa Macałowa społem słoniny wzięła drzewce Jana Chordejowskiego ten potem słoniny oderwała Macałowa y porzuciła na stołku na ławie zaś Macałowa miała donicę z mięsem ktorą donicę wziąwszy na ziemię rzuciła ale nie wiem gdzie znikła.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uciwą Jozefową Macałową [Macałowa] Aktorką a Pozwanymi Janem Chordejowskim [Chordejowski] y Małżonką iego Aktorami oto ratione pobicia publice na rynku w jarmark Aktorki na co Aktorka swiadectwo ma iako się w inkwizycyi pokazało. Sąd Ninieyszy sprawy między stronami wyrozumiawszy y one zruinowawszy iednakowo z Luboli się pokazało na Aktorkę iż ona na ow czas z przykrości mogła słowo iakie wymówić y do niey z ructą mowy swoiey pozwanej gdyż y ona także bez pozwolenia Aktorki opowiedzi swe polerki na iey drągach także y na iey ławie przedawał mięso. Więc też nie powinna się była sprzeciwiać Pozwana Aktorce y bić iey publice podczas jarmarku ale z tym więc za tę panę nakazuie aby Pozwani dali Aktorce za cierpliwość y omieszkanie daley koszta prawne grzywien dwie. Vadia napotym gdyby strona stronie okazyą dała ta strona ma dać grzywien 6 y więzienia tydzień siedzieć. Nie kontenta pars pozwana z dekretu appellowała do Panow Burmistrzow do wtorku blisko przyszłego.\n\n"
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Niewiernym Lachmanem [Lachman Słomowicz] y Małżonką iego Aktorami a Pozwanym Antonim Słupskim [Słupski] y Małżonką iego oto ratione długu zł 29 ktory winien Aktorom. Sąd Ninieyszy sprawy między stronami wyrozumiawszy aby pozwani dług Aktorom na raty oddawali: pierwsza rata na Swięty Marcin aby oddali zł 7, drugą ratę aby dali na Swięto Trzech Krolow zł 7, trzecią ratę zł 7..."
        ),
        "uwagi": "Dokończenie rat Antoniego Słupskiego przechodzi na fol. 170r (skan #345).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 345,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 170r (pag. 170)",
        "data_rok": "1724",
        "data_szczegolowa": "23 X 1724",
        "kategoria": "Inkwizycje, kontumacje i wyroki",
        "osoby_i_podmioty": "Antoni Słupski [Słupski]; Marcin Kępa [Kępa]; Jan Pyzik [Jan Pyzik]; Jan Rodzonek [Rodzonek]; Stanisław Relianek [Relianek]; Józef Jardzyk [Jardzyk]; Lachman Słomowicz [Lachman Słomowicz]; Jakub Giziński [Giziński]",
        "kwoty_podatki": "zł 7 gr 13; grzywien 4; grzywien 2",
        "opis_pozycji": "Cztery wpisy z 23 X 1724 r. (Feria 2da post Festum S. Hedvigis): 1) dokończenie rat [Antoni Słupski] (na Przewodnią Niedzielę zł 7, czwarta rata na św. Jana zł 7 gr 13); 2) inkwizycja [Marcin Kępa] — zeznają [Jan Pyzik] (o ugodzie [Antoni Słupski] i plotkach [Jan Rodzonek] o kradzieży z popkowskich pól), [Jan Rodzonek] (o snopach pod oknem [Stanisław Relianek]) oraz [Jan Pyzik] (o namawianiu przez [Józef Jardzyk] w sprawie kradzieży wołów grabarskich); 3) kontumacja [Józef Jardzyk] na pozew niewiernych [Lachman Słomowicz] z małżonką (4 grzywny); 4) początek wyroku w sprawie burmistrza [Jakub Giziński] z małżonką przeciw [Jan Jardzyk] z małżonką o pobicie kijem dziewczyny powodów.",
        "transkrypcja": (
            "...na Przewodnią Niedzielę także zł 7, czwartą ratę na święty Swiętego Jana zł 7 gr 13.\n\n"
            "Actum Coram Officio Composito Feria 2da post Festum Sanctae Hedvigis Proxima 1724 Ano [23 X 1724].\n"
            "Na instancyą Uciwego Marcina Kępy [Kępa] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "1mus Testis Uciwy Jan Pyzik [Jan Pyzik] tacto pectore hac formalia recognovit: iż będąc na przeprosinach y ugodzie U. Antoniego Słupskiego [Słupski] na ten czas tak było ludzi będąc tom słyszał od U. Jana Rodzonka [Rodzonek] że mówił iakoby miał znosić z popkowskich pol tatarkę skradłszy Relianek [Relianek]. Sub Eodem Actu.\n"
            "2dus Testis U. Jan Rodzonek [Rodzonek] tacto pectore hac formalia recognovit: iż ia tego widział że wiozł U. Relianek [Relianek] na kłosiu snopkow cztery z popkowskich pol o com się iego pytał na co mi odpowiedział że na mych wiozę. Sub Eodem Actu.\n"
            "3tius Testis Uciwy Jan Pyzik [Jan Pyzik] w drugiey Akcyi zeznał Uciwy Jan Pyzik iż na stoyce D. Jardzyka Jozef [Jardzyk] przyszedłszy odwołał Mar. Kępę [Kępa] y powiedział mu po cichu do ucha iam zaś usłyszał od niego oświadczył nam że iakoby miał Relianek [Relianek] woły grabarskie ukraść. Sub Eodem Actu.\n\n"
            "Będąc przypozwany U. Jozef Jardzyk [Jardzyk] od Niewiernego Lachmana [Lachman Słomowicz] y Małżonki iego trzema pozwami a nie stanął Contumax in cuius contumaciam decernitur poena quatuor Marcarum oto nieposłuszeństwo do sądu że nie stanie. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Sław. Jakubem Gizinskim [Giziński] y Małżonką iego Aktorami a Pozwanym U. Janem Jardzykiem [Jan Jardzyk] y Małżonką iego oto ratione pobicia kijem dziewczyny Aktorow przez Małżonkę Pozwanego ktora nie winna na ten czas szkody żadney nie uczyniwszy pobiła a choć by szkodę miała iaką kolwiek uczynić powinna się była szkody sądownie..."
        ),
        "uwagi": "Paginacja 170 u góry i u dołu. Dokończenie wyroku dla Jakuba Gizińskiego przechodzi na fol. 170v (skan #346).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 346,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 170v",
        "data_rok": "1724",
        "data_szczegolowa": "18 X – 23 X 1724",
        "kategoria": "Inkwizycje i wyroki",
        "osoby_i_podmioty": "Jakub Giziński [Giziński]; Jan Jardzyk [Jan Jardzyk]; Jan Leśniczy [Leśniczy]; Marcinowa Tokarczykowa [Tokarczykowa]; Jan Janicki [Janicki]; Antonikowa [Antonikowa]; Marcinowa Wardzycha [Wardzycha]; Jan Barankowicz [Barankowicz]; Marcin Kępa [Kępa]; Stanisław Relianek [Relianek]; Paweł Własek [Własek]; Jan Rodzonek [Rodzonek]; Wojciech Jardzyk [Jardzyk]",
        "kwoty_podatki": "grzywien 2; zł 40",
        "opis_pozycji": "Cztery wpisy z października 1724 r.: 1) dokończenie wyroku dla [Jakub Giziński] przeciw [Jan Jardzyk] z małżonką (2 grzywny, dzień więzienia dla żony i przeproszenie w domu); 2) 18 X 1724 (ipso Festo S. Lucae): inkwizycja na instancję [Jan Leśniczy] zamoyskiego/kraśnickiego — zeznaje [Marcinowa Tokarczykowa] o krowie w potrawie pana [Jan Janicki] i kłótni z [Antonikowa]; 3) zeznanie [Marcinowa Wardzycha] o słowach [Jan Barankowicz] wobec [Marcin Kępa] ('wisi nad nim zł 40 za woły grabarskie') i wypowiedziach [Stanisław Relianek]; 4) zeznanie [Paweł Własek] o kłótni [Jan Rodzonek] z [Wojciech Jardzyk] o dziewczynę.",
        "transkrypcja": (
            "...upominać a sobie sprawiedliwości nad cudzym dziecięciem nie czynić. Sąd Ninieyszy sprawy między stronami wyrozumiawszy nakazuie aby Pozwany za tę winę dał Aktorom grzywien dwie y Małżonka aby dzień więzienia siedziała po wyściu zaś z więzienia aby przeprosiła z ludźmi godnemi w domu ich Aktorow.\n\n"
            "Actum Coram Officio Advocatiali Ipso Festo Sancti Lucae Proxima 1724 [18 X 1724].\n"
            "Na instancyą Pana Jana Lesniczego [Leśniczy] Krasni. wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "Uciwa Marcinowa Tokarczykowa [Tokarczykowa] tacto pectore hac formalia recognovit: iż z dziecięciem swym wyszłam y krowę zawracałam a corka Skarbnego Jana Janickiego [Janicki] potraw suszyła y Antonikowa [Antonikowa] po tym wlazła krowa w potraw Pana Janickiego Antonikowa do domu owę krowę grabiami corka to rzekła za co ty krowę biiesz grabiami mułowej kulawy co byś diabła ziadła a Antonikowa takiego inszego powiedziała iey smakuje ci moia kura coś ią ziadła więc co iey corka Pana Janickiego dowiedziesz mi tego powiedziała to że dowiodę to oświadczyła mnie y komornicy y oycowi iey a one znowu to powiedziała że tych swiadkow na krzyż okalę. Sub Eodem Actu.\n\n"
            "Uciwa Marcinowa Wardzyna [Wardzycha] tacto pectore hac formalia recognovit: iż w bożę przy schadzce tom słyszała od Pana Jana Barankowicza [Barankowicz] co mówił na Marcina Kępę [Kępa] że nie wie co nad nim wisi aż we gromadzkich zł 40 wypaść sobie woły podobrał się alić oddał Uciwy Stani. Relianek [Relianek] usłyszawszy moią oświadczył ale y mówił do Pana Barankowicza czy to do kaczki mówił że do ten. Sub Eodem Actu.\n\n"
            "Uciwy Paweł Własek [Własek] tacto pectore hac formalia recognovit: iż ia przyszedłem po klucz od sklepu do Rodzonka [Rodzonek] to mi widzę rzekł powiadał iżem się powadził z Jardzykiem [Jardzyk] sam rzekł tay wdał w gębę a to mi dziewczynę pobił Woyciech Jardzyk [Jardzyk] y pokazywał to pobicie ale moich żadnych znakow nie widział sinaiego."
        ),
        "uwagi": "Na marginesie skanu #346 zanotowano pełne streszczenia spraw sądowych.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 347,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 171r (pag. 171)",
        "data_rok": "1724",
        "data_szczegolowa": "23 X 1724",
        "kategoria": "Dekrety karne i długi",
        "osoby_i_podmioty": "Jan Janicki [Janicki]; Bartosz Chrościk [Chrościk]; Lachman Słomowicz [Lachman Słomowicz]; Józef Jardzyk [Jardzyk]; Michał Żminda [Żminda]",
        "kwoty_podatki": "grzywien 2; zł 30; zł 15",
        "opis_pozycji": "Trzy wpisy z 23 X 1724 r.: 1) wyrok w sprawie szlachetnego pana [Jan Janicki] z małżonką przeciw [Bartosz Chrościk] z małżonką o zniewagę słowami nieuczciwymi i złodziejskimi — kara dla pozwanej: odszczekać pod ławą lub 2 grzywny, 3 dni więzienia, przeproszenie przy sąsiadach pod vadium 6 grzywien i tygodnia więzienia; 2) dylacja dla niewiernego [Lachman Słomowicz] z małżonką przeciw [Józef Jardzyk] o wybicie okna i szkodę na świadków; 3) wyrok w sprawie [Lachman Słomowicz] przeciw sław. [Michał Żminda] o roczny kontrakt szynkowania piwa i gorzałki (zł 30, z czego odjęto zł 15 z powodu przeszkody od Żydów kraśnickich, zakaz dalszego szynkowania na rzecz innych poza tymi dwoma Żydami).",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Szlachetnie Urodzonym Panem Janickim [Janicki] y Małżonką iego Aktorami a Pozwanym Bartoszem Chrościkiem [Chrościk] y Małżonką iego oto ratione słow nieuczciwych złodzieyskich zadanych Aktorom ktore się nie pokazały iako się w inkwizycyi pokazało y pozwana zeznała żem nie słusznie zadała. Sąd Ninieyszy między stronami wyrozumiawszy y one zruinowawszy nakazuie aby lubo zadała pozwana całe domowi Aktorow po trzy razy a niedokazała ale że zaś nie była przypozwana dopiero pierwszy raz za co miała być panowana taką karą aby była odszczekiwała pod ławą to co zadała ale iey to sąd daruie to odszczekiwanie za konfuzyą zaś Aktorow ma dać grzywien dwie Aktorom za koszta y omieszkania y więzienia pokorowana trzy dni siedziała po wyściu zaś z więzienia aby publice w domu Aktorow przeprosiła przy sąsiadach y sąsiadkach swoich, napotym zaś in quantum by albo Aktorow albo kogo inszego wołać a niedokazać to będzie odszekiwała pod ławą y więzienia tydzień siedzieć będzie. Sub Eodem Actu.\n\n"
            "Między Niewiernym Lachmanem Słomowiczem [Lachman Słomowicz] y Małżonką iego Aktorami a Pozwanym Uciwym Jozefem Jardzykiem [Jardzyk] oto ratione okna wybicia y inszey szkody poczynioney w tey sprawie daie się dylacyi obuma stronom do piątkowych dni aby pozwany ponieważ się na swiadectwo odwołuje więc aby go stawił. Sub Eodem Actu.\n\n"
            "W sprawie y Akcyi między Niewiernym Lachmanem Słomowiczem [Lachman Słomowicz] y Małżonką iego Aktorami a Pozwanym Sław. Michałem Zmindą [Żminda] oto ratione kontraktu uczynionego na cały rok za złotych Nro 30 ktore iuż piniądze odebrał pozwany y kwitował Aktorow a teraz nie może szynkować obawiając się przeszkody od Żydow konwentu krasnickiego. Sąd Ninieyszy między stronami sprawy wyrozumiawszy nakazuie aby pozwany oddał Aktorom zł 15 po S. Marcinie nazaiutrz a Aktorowie od tego dnia aby piwa y gorzałki więcey nie dawali na wyszynk okrom tych dwoch mieszczan ktore wybrali."
        ),
        "uwagi": "Paginacja 171 u góry i u dołu. Rzadka w praktyce sądowej groźba kary 'odszczekiwania pod ławą' za rzucone bezpodstawnie pomówienie o złodziejstwo.",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 348,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 171v",
        "data_rok": "1724",
        "data_szczegolowa": "23 X – 25 X 1724",
        "kategoria": "Dekrety karne, protestacje i wizje",
        "osoby_i_podmioty": "Wojciech Jardzyk [Jardzyk]; Jan Rodzonek [Rodzonek]; Michał Żminda [Żminda]; Lachman Słomowicz [Lachman Słomowicz]; Jakub Giziński [Giziński]; Szymon Frankiewicz [Szymon Frankiewicz]; Adam Potokowicz [Potokowicz]; Wojciech Tokarz [Tokarz]; Jakub Zysk [Zysk]",
        "kwoty_podatki": "grzywien 3; grzywien 2; grzywien 10; półbeczek 1 piwa",
        "opis_pozycji": "Cztery wpisy z 23–25 X 1724 r.: 1) wyrok w sprawie [Wojciech Jardzyk] z małżonką przeciw [Jan Rodzonek] z małżonką o zniewagę słowną — 3 grzywny powodom, 2 grzywny sądowi, 3 dni więzienia, przeprosiny oraz vadium 10 grzywien na naprawę murów; 2) 25 X 1724 (Feria 4ta post Festum S. Lucae): protestacja sław. [Michał Żminda] przeciw [Lachman Słomowicz] o najście domu, wyzwiska ('ty psie Cyganie, hultaju') i wylewanie piwa; 3) wizja wyroczonego i rozlanego piwa (półbeczek w piwnicy i 1 faska mała) w domu [Michał Żminda] przez burmistrzów [Jakub Giziński], [Szymon Frankiewicz], deputowanego [Adam Potokowicz] oraz ławników [Wojciech Tokarz] i [Jakub Zysk]; 4) początek reprotestacji [Lachman Słomowicz] przeciw [Michał Żminda] o wylewanie piwa przez szynkarkę i wyzwiska żony.",
        "transkrypcja": (
            "Sub Eodem Actu.\n"
            "W sprawie y Akcyi między Uciwym Woyciechem Jardzykiem [Jardzyk] y Małżonką Aktorem a Pozwanym Uciwym Janem Rodzonkiem [Rodzonek] y Małżonką iego oto ratione zadania słow nieuczciwych na Aktorkę w tey sprawie sądownie się okazało. Sąd Ninieyszy sprawy między stronami wyrozumiawszy inkwizycye przeczytawszy nakazuie aby pozwany za publikę Aktorow dał Aktorom grzywien 3 za koszta y omieszkania sądowi 2 więzienia 3 dni z ktorego nie wynidzie aż uspokoi po wyściu zaś z więzienia aby przeprosili Aktorow w domu ich przy sąsiadach. Vadia napotym in quantum by strona stronie okazyą dała ta strona ma dać grzywien 10 na reparacyą murow y więzienia tydzień siedzieć za zamek z tego.\n\n"
            "Actum Coram Officio Advocatiali et Scab. Feria 4ta post Festum Sancti Lucae Proxima 1724 Ano [25 X 1724].\n"
            "Przed tymże Urzędem personaliter stanąwszy Sław. Michał Zminda [Żminda] protestował się przeciwko Niewiernemu Lachmanowi Słomowiczowi [Lachman Słomowicz] iż on dom protestanta naszedłszy y mówił mu przy ludziach: ty psie Cyganie hultaju nie miałeś się w co ubrać porządnego poganinie tys mnie tego piwa wytoczył y co więcey mówił przeciw protestantowi y sama wołała po rynku na to swiadectwo ma. Sub Eodem Actu.\n\n"
            "Visia wytoczonego piwa ze mniey półbeczka w piwnicy u tegoż Michała Zmindy [Żminda] iakossmy tam widzieli że w niebytności było faska mała na ktorą visią byli deputowani z Urzędu Sławetni Jakub Gizinski [Giziński] Szymon Frankiewicz [Szymon Frankiewicz] Burmistrzowie, Sław. Adam Potokowicz [Potokowicz] Deputat Sław. Woyciech Tokarz [Tokarz] Jakub Zysko [Zysk] Ławnicy. Sub Eodem Actu.\n\n"
            "Przed tymże Urzędem personaliter stanąwszy Niewierny Lachman Słomowicz [Lachman Słomowicz] reprotestował się przeciw Sławetnemu Michałowi Zmindzie [Żminda] iż protestantowi stanęła się szkoda że toy mu szynkarkę gonił dał iey szynkować małżonkę przyszedłszy do niego to mówił..."
        ),
        "uwagi": "Ciekawa wizja piwnicy z rozlanym piwem przez komisję magistracką; reprotestacja Lachmana przechodzi na fol. 172r (skan #349).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 349,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 172r (pag. 172)",
        "data_rok": "1724",
        "data_szczegolowa": "25 X 1724",
        "kategoria": "Protestacje i inkwizycje",
        "osoby_i_podmioty": "Lachman Słomowicz [Lachman Słomowicz]; Michał Żminda [Żminda]; Stanisław Relianek [Relianek]; Marcin Kępa [Kępa]; Jan Barankowicz [Barankowicz]; Augustyn Parowczyk [Parowczyk]",
        "kwoty_podatki": "—",
        "opis_pozycji": "Pięć wpisów z 25 X 1724 r.: 1) dokończenie reprotestacji [Lachman Słomowicz] przeciw [Michał Żminda] o wylanie piwa w ziemię i najście domu z obelgą ('ty psie złodzieju'); 2) dodatkowa protestacja [Lachman Słomowicz] przeciw [Michał Żminda] o słowa rzucone u Żyda; 3) protestacja [Stanisław Relianek] przeciw [Marcin Kępa] o złamanie dawnego dekretu wójtowskiego z vadium; 4) inkwizycja [Stanisław Relianek] — zeznanie byłego burmistrza [Jan Barankowicz] o tym, jak za jego rezydencji [Marcin Kępa] donosił mu na pospólstwo za pieniądze i musiał zająć fanty na bydle; 5) początek inkwizycji [Marcin Kępa] — zeznaje [Augustyn Parowczyk].",
        "transkrypcja": (
            "...że ty dwor piwo wyniosła ostatek wylałas na ziemię ty szelmo protestant zaś przyszedłszy powtore za małżonkę swoią to powiedział: ty psie złodzieju za co mi dom nachodzisz y chciał bić protestanta w sieni swoiey gdyby był na podworze nie uciekł byłbym był wziął od niego. Sub Eodem Actu.\n\n"
            "Iterum tenże protestant protestował się przeciw Michałowi Zmindzie [Żminda] że mu przy Żydzie to mówił że choć byś był wziął ode mnie ktory raz żeby było przepadło. Sub Eodem Actu.\n\n"
            "Przed tymże Urzędem personaliter stanąwszy Uciwy Stanisław Relianek [Relianek] solennie się protestował przeciw Uciwemu Marcinowi Kępie [Kępa] iż on według dawnego dekretu złamał w ktorym dekrecie wadia są na nich pod grzywnami trzydziestą ktora by strona stronie okazyą dała miała mieć te rzeczy wspomniane ale teraz wznawiając stare. Sub Eodem Actu.\n\n"
            "Na instancyą Uciwego Stanisława Relianka [Relianek] wysłuchana iest inkwizycya ktorey inkwizycyi iest tenor takowy.\n"
            "Sław. Jan Barankowicz [Barankowicz] sub juramento hac formalia recognovit: iż za moiey rezydencyi przyszedł do mnie Uciwy Marcin Kępa [Kępa] to rzekł do mnie Panie Burmistrzu zmiłuy się postaray się o to ażeby były oddane te pieniądze, tylko tego nie pamiętam kto na ten czas po pieniądze był bom miał żatką ktorych pospolstwu atem ich udał na bydle za to że nieboże w tym nie poważył albo bydło przeday albo się zastaw a pieniądze odday ale tego nie wiem czy te pieniądze oddał czy nie a my ludzi innych musieli grabić y zastawiać te fanty na pieniądze bo ich na ten czas było bardzo potrzebne. Sub Eodem Actu.\n\n"
            "Na instancyą Marcina Kępy [Kępa] wysłuchana iest inkwizycya ktorey tenor iest takowy.\n"
            "1mus Testis Uciwy Augustyn Parowczyk [Parowczyk] sub juramento..."
        ),
        "uwagi": "Paginacja 172 u góry i u dołu. Dalszy ciąg zeznań Augustyna Parowczyka przechodzi na fol. 172v (skan #350).",
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 350,
        "sygnatura_arch": SYGN,
        "pagina": "fol. 172v",
        "data_rok": "1724",
        "data_szczegolowa": "25 X – 26 X 1724",
        "kategoria": "Inkwizycje, kontumacje i dekrety karne",
        "osoby_i_podmioty": "Augustyn Parowczyk [Parowczyk]; Jan Rodzonek [Rodzonek]; Józef Jardzyk [Jardzyk]; Marcin Kępa [Kępa]; Maryanka [Maryanka]; Kazimierz Łysak [Łysak]; Wawrzyniec Kępa [Wawrzyniec Kępa]; Marcin Kępa [Kępa]",
        "kwoty_podatki": "grzywien 4; grzywien 30; grzywien 15; grzywien 4 na Bramę Krakowską; grzywien 5 sądowi; grzywien 2 na naprawę murów",
        "opis_pozycji": "Cztery wpisy z 25–26 X 1724 r.: 1) dokończenie zeznania [Augustyn Parowczyk] (o rozmowie z [Jan Rodzonek] i [Józef Jardzyk] w sprawie [Marcin Kępa] i powiadaniu [Maryanka] o kradzieży żyta na polach) oraz potwierdzenie przez [Kazimierz Łysak]; 2) kontumacja [Józef Jardzyk] za niestawiennictwo z dwoma pozwami (kara 4 grzywien); 3) 26 X 1724 (Feria 5ta post Festum S. Lucae Evangelistae): wyrok w sprawie [Wawrzyniec Kępa] (syna Kiliana) z małżonką przeciw [Marcin Kępa] o złamanie dawnego dekretu z 1720 r. (Feria 4ta ante Festum S. Nicolai 1720) pod vadium 30 grzywien — ponieważ powód sam jest skory do zwady, sąd nakłada nań 15 grzywien sądowi, 4 na naprawę Bramy Krakowskiej i tydzień więzienia, a na pozwanego 5 grzywien sądowi, 2 na naprawę murów i 3 dni więzienia.",
        "transkrypcja": (
            "...hac formalia recognovit: iż stoiąc przed sienią na ławie gadaliśmy o tatarce w tym powiedział U. Jan Rodzonek [Rodzonek] po czym przyszedł J. Jardzyk [Jardzyk] y wziął za ramię Marcina Kępę [Kępa] mówi ia ci powiem że ia przed kilka czasow miałem u swey gębie a tego nie wyjawię y ty to trzymay iam słyszał od Maryanki [Maryanka] że ta kobyła na polach kudrelikowskich czy znalazł czyli ukradł tego nie znał a Maryance Żydzi powiadali to tym Marcin Kępa wiedział wdrożywszy się nazad od Jardzyka.\n"
            "2dus Testis Uciwy Kazimierz Łysak [Łysak] sub juramento similia recognovit. Sub Eodem Actu.\n\n"
            "Lubo by nie powinien był chodzić po P. Jardzyka [Jardzyk] Szwagra swego powinien był według dylacyi sub Actum Ipso Festo Sancti Lucae Evangelistae zezwać do dwoch spraw Contumax in cuius contumaciam decernitur poena quatuor Marcarum.\n\n"
            "Actum Coram Officio Composito Feria 5ta post Festum Sancti Lucae Evangelistae Proxima 1724 [26 X 1724].\n"
            "W sprawie y Akcyi między Uciwym Wawrzyńcem Kępą [Wawrzyniec Kępa] Synem Kiliana Aktorem y Małżonką iego Aktorami a Pozwanym Uciwym Marcinem Kępą [Kępa] oto ratione zadania słow tak Aktor Pozwanemu iako y Pozwany Aktorowi na dekret zasławszy nie pamiętaiąc y Vadia ktore są opisane po dekrecie sub Acto Feria 4ta ante Festum Sancti Nicolai Episcopi 1720 Ano to iest grzywien Nro 30 y więzienia niedziel sześć siedzieć za pospolitym Vadiy między niemi opisanych iako się pokazało że iest skłonny do zwadki pierwszy Aktor. Więc uważaiąc teraznieysze niespokoyności między niemi ma dać grzywien Nro 15 Sądowi, na stronę zaś obronę ma dać Sądowi na reparacyą Bramy Krakowskiey 4 y więzienia tydzień za zamek ma siedzieć. Także pozwany ma dać grzywien 5 Sądowi y na reparacyą murow 2 y więzienia 3 dni siedzieć za zamek y z tego więzienia nie wynidą aż uspokoją według dekretu o rzeczonym poswarowi publiki sobie zadane y wołania na siebie publice."
        ),
        "uwagi": "Ostatni skan Partii 14 (350/835). Wyjątkowy wyrok nakładający grzywny celowe na naprawę Bramy Krakowskiej (4 grzywny) i murów miejskich (2 grzywny) z powołaniem na dawny dekret z 1720 r.",
        "link_swa": SWA_LINK,
    },
]


def main():
    with open(PART13_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    existing_scans = {int(item["nr_skanu"]) for item in data}
    added = 0
    for item in NEW_SCANS:
        if int(item["nr_skanu"]) not in existing_scans:
            data.append(item)
            added += 1

    data.sort(key=lambda x: int(x["nr_skanu"]))
    assert len(data) == 350, f"Oczekiwano 350 skanów, otrzymano {len(data)}"

    with open(PART14_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Zapisano {PART14_JSON}: łącznie {len(data)} skanów (dodano {added} nowych).")


if __name__ == "__main__":
    main()
