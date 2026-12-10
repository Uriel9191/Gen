#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 14 Jednostki 31 (skany 326-350 z 497, pag. 158v-170v, lata 1742-1743).
Łączy rekordy Partii 1-13 (#1-#325) z nowymi rekordami (#326-#350) do main_data_j31_part14.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part13.json", "r", encoding="utf-8") as f:
    part13 = json.load(f)

records_part14 = [
    {
        "nr_skanu": "326",
        "pagina": "pag. 158v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Dominik Frankiewicz (Sławetnie Urodzony, Organista Konwentu Kraśnickiego, aktor); "
            "Grzegorz Pilaszkiewicz (Sławetny, pozwany); Syn Grzegorza Pilaszkiewicza; "
            "Ks. Proboszcz Kraśnicki (deprekacja); "
            "Kazimierz Barankowicz (Sławetny, instancja); Marcin Morel (Uczciwy, 1mus Testis); "
            "Pilaszkiewiczowa (żona Grzegorza, broniąca Barankowicza); Chłopiec Pilaszkiewicza"
        ),
        "kategoria": "Dekret o spasienie tatarki i odbicie koni / Inkwizycja o pobicie",
        "opis_sprawy": (
            "1) Dokończenie dekretu Dominika Frankiewicza Organisty przeciw Sławetnemu Grzegorzowi Pilaszkiewiczowi o spasienie tatarki i odbicie koni ze szpitala przez syna pozwanego: 6 zł za pół korca tatarki, 2 zł za oranie, 2 zł za koszta prawne, 1 zł za łomienie, 1 zł za szkodzenie; pół kamienia wosku do zakrystii i deprekacja ks. Proboszczowi; 2 grzywny sądowi i 2 dni więzienia. "
            "2) Inkwizycja na instancję Sławetnego Kazimierza Barankowicza: 1mus Testis Uczciwy Marcin Morel zeznał, że w nocy przybiegł na gwałt i widział, jak Grzegorz Pilaszkiewicz bił Barankowicza kijem i kopał nogą na ziemi, a Pilaszkiewiczowa go broniła i chłopiec wołał „Tatusiu daj pokój”."
        ),
        "kwoty_i_podatki": "6 zł (tatarka) + 2 zł (oranie) + 2 zł (koszta) + 1 zł + 1 zł; pół kamienia wosku (zakrystia); 2 grzywny (sądowi)",
        "transkrypcja": (
            "158v\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Sławetnie Urodzonym Dominikiem Frankiewiczem Organistą Konwentu Kraśnickiego Aktorem Sprawy a Pozwanym Sławetnym Grzegorzem Pilaszkiewiczem oto ratione popasienia tatarki aktorowey... Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby pozwany aktorowi dał za pół korca tatarki złotych sześć a za oranie złotych dwa, za koszta prawne złotych dwa, za łomienie złoty ieden, za szkodzenie i wlecenie złoty ieden... Za wzięcie zaś koni z szpitala bez opowiedne że się ważył syn pozwanego wziąć... Sąd tedy nakazuie pozwanemu ażeby do zakrystyi na światło dał pół kamienia wosku y deprekacyą IMci Xięży Proboszczowi ażeby uczynił... Sądowi grzywien dwie ma dać pozwany y w więzieniu ma siedzieć dwa dni.\n"
            "Sub eodem Actu\n"
            "Na instancyą Sławetnego Kazimierza Barankowicza wysłuchana iest inkwizycya. Uczciwy Marcin Morel sub iuramento zeznał żem słyszał gwałt w nocy na który wybiegł rozumieiąc że złodzieie... aż Grzegorz Pilaszkiewicz Kazimierza Barankowicza biie, przy mnie go uderzył razy cztery kiiem y trzy razy na ziemi kopnął nogą a on gwałtu wołał. Pilaszkiewiczowa zbroniła go y chłopiec mówił Tatusiu day..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "327",
        "pagina": "pag. 159",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Marcin Morel (1mus Testis); Kazimierz Rachoń (sąsiad); Kazimierz Barankowicz (poszkodowany); Grzegorz Pilaszkiewicz (obwiniony); "
            "Augustyn Piasecki (pozwany); Paweł Świetliński (aktor); "
            "Mosiek Rzeźnik (Niewierny, aktor); Mikołaj Okoń (Sławetny, pozwany); Antoni Okoń (syn Mikołaja); "
            "Paweł Zychowski (świadek); Andrzej Jankowicz (świadek); Piotr Potokowicz (Sławetny, pozwany)"
        ),
        "kategoria": "Dekret o niewykonanie przysięgi / Dylacja / Dług rzeźnika",
        "opis_sprawy": (
            "1) Dokończenie zeznania Marcina Morela (przybył sąsiad Kazimierz Rachoń, przed którym Barankowicz uciekł, a Pilaszkiewicz krzyczał „da ci mój stryj złotych pięćset”). "
            "2) Dekret na Augustyna Piaseckiego za niewykonanie przysięgi z dwiema ludźmi: 3 zł kosztów Pawłowi Świetlińskiemu, 1 grzywna sądowi, 2 dni więzienia, deprekacja. "
            "3) Feria Sexta ante Festum Sanctorum Simonis et Judae [26 X] 1742: Dylacja w sprawie Niewiernego Mośka Rzeźnika przeciw Sławetnemu Mikołajowi Okoniowi o 9 zł długu za dwie skóry w Bychawie (świadkowie Paweł Zychowski i Andrzej Jankowicz). "
            "4) Początek dekretu Mośka Rzeźnika przeciw Sławetnemu Piotrowi Potokowiczowi o 12 zł 15 gr długu."
        ),
        "kwoty_i_podatki": "3 zł (koszta) + 1 grzywna (sądowi); 9 zł (dług za 2 skóry); 12 zł 15 gr (dług Potokowicza)",
        "transkrypcja": (
            "159\n"
            "pokoy przelazłszy przez płot Barankowicz... dobywał się sąsiad Kazimierz Rachoń gdzie był Barankowicz przed nim uciekł mówiąc te słowa Pilaszkiewicz że da ci móy stryy złotych pięćset y ia tobie dam a zabiję cię.\n"
            "Sub eodem Actu\n"
            "Ponieważ Augustyn Piasecki według dekretu naznaczonego ze dwiema ludźmi iuramentu nie wykonał... Więc Sąd temuż Piaseckiemu nakazuie ażeby za koszta Pawłowi Świetlińskiemu dał złotych trzy y sądowi grzywnę iednę, y więzienia za kłodą aby dwa dni siedział y deprekacyą Pawłowi Świetlińskiemu aby uczynił.\n"
            "Actum Crasnicij coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Festum Sanctorum Simonis et Judae Apostolorum pta Anno Dni 1742.\n"
            "W sprawie y Akcyi między Niewiernym Mośkiem Rzeźnikiem Aktorem a Pozwanym Sławetnym Mikołaiem Okoniem oto ratione długu złotych dziewięciu które został winien syn Antoni pozwanego aktorowi za dwie skóry w Bychawie... Sąd daie dyllacyą do środy ażeby aktor Pawła Zychowskiego y Andrzeia Jankowicza stawił na wyznanie przed Sądem.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między pomienionym Mośkiem Rzeźnikiem Aktorem a Pozwanym Sławetnym Piotrem Potokowiczem oto ratione długu przyznanego złotych 12 y groszy 15, który dług miał być wypłacony ieszcze na Wniebowzięcie NMP..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "328",
        "pagina": "pag. 159v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Mosiek Rzeźnik (Niewierny, aktor); Piotr Potokowicz (Sławetny, pozwany); "
            "Michał Pefsoniak (Uczciwy, pozwany); "
            "Paweł Świetliński (Uczciwy, aktor); Maciej Frug (Uczciwy, pozwany); Antoni Tokarczyk (Uczciwy, wskazany); "
            "Wulf Moskowicz (Niewierny, aktor)"
        ),
        "kategoria": "Dekrety długowe Mośka Rzeźnika / Wyrok o prosiaka / Spór o gorzałkę",
        "opis_sprawy": (
            "1) Dokończenie dekretu Mośka Rzeźnika przeciw Piotrowi Potokowiczowi (nakaz zapłaty 12 zł 15 gr po św. Marcinie). "
            "2) Dekret Mośka Rzeźnika przeciw Uczciwemu Michałowi Pefsoniakowi o przyznane 32 zł 5 gr (16 zł po niedzieli po jarmarku modliborzyckim, 16 zł 5 gr po św. Marcinie po jarmarku kraśnickim). "
            "3) Dekret Uczciwego Pawła Świetlińskiego przeciw Uczciwemu Maciejowi Frugowi o prosiaka zabitego: 1 zł 15 gr od Frugi, a 1 zł od Antoniego Tokarczyka za wołanie na pozwanego i podanie kija. "
            "4) Dylacja w sprawie Niewiernego Wulfa Moskowicza przeciw Maciejowi Frugowi o 5 spustów gorzałki, 10 garcy słodu i 2 ćwierci."
        ),
        "kwoty_i_podatki": "12 zł 15 gr; 32 zł 5 gr (16 zł + 16 zł 5 gr); 1 zł 15 gr + 1 zł (za prosiaka)",
        "transkrypcja": (
            "159v\n"
            "...ażeby bez żadney dyllacyi oddał nazaiutrz po Świętym Marcinie w roku ninieyszym złotych dwanaście y groszy piętnaście...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między pomienionym Niewiernym Mośkiem Aktorem a Pozwanym Uczciwym Michałem Pefsoniakiem oto ratione przyznanych złotych 32 y gr 5. Sąd nakazuie pozwanemu ażeby zł 16 oddał po niedzieli przyszłey po iarmarku modliborzyckim, drugie zaś zł 16 y gr 5 ma oddać po Świętym Marcinie po iarmarku kraśnickim.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Pawłem Świetlińskim Aktorem a Pozwanym Uczciwym Macieiem Frugą oto ratione prosięcia zabitego... ale Uczciwy Antoni Tokarczyk zawołał na pozwanego y ieszcze kiia dał do tegoż wieprzaka. Sąd tedy pozwanemu nakazuie ażeby za tego wieprzaka dał złotych ieden y gr 15 a Antoni Tokarczyk złoty ieden ma dać zato że wołał na pozwanego y kiia dawał.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Wulfem Moskowiczem Aktorem a Pozwanym Uczciwym Macieiem Frugą oto ratione piąciu spustów gorzałki popsowania y słodu garcy 10 y ćwierciach dwóch... daie Sąd dyllacyą do środy przyszłey..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "329",
        "pagina": "pag. 160",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Zawadzki (JM Pan, aktor); Wojciech Wilczyński (Sławetny, pozwany); Parobczak Wojciecha Wilczyńskiego; "
            "Grzegorz Pilaszkiewicz (Sławetny, pozwany); Syn Grzegorza Pilaszkiewicza; Pasierb Pana Wójta; "
            "Antoni Dudkowski (Uczciwy, młodszy brat szewski, protestant); Jędrzej Potokowicz (Uczciwy, młodszy brat szewski, protestant); "
            "Stanisław Kidacz (Sławetny, Cechmistrz starszy kunsztu szewskiego, pozwany)"
        ),
        "kategoria": "Dekret o spalenie jabłoni w sadzie / Protestacja młodszych braci szewskich",
        "opis_sprawy": (
            "1) Feria Quarta in Vigilia Omnium Sanctorum [31 X] 1742: Dekret JM Pana Zawadzkiego przeciw Sławetnym Wojciechowi Wilczyńskiemu i Grzegorzowi Pilaszkiewiczowi o wypasienie trawy i spalenie jabłoni przez pasierba pana wójta, syna Grzegorza Pilaszkiewicza i parobczaka Wojciecha Wilczyńskiego: 1 grzywna od pana wójta, 2 grzywny od Pilaszkiewicza za syna, 3 grzywny od Wilczyńskiego za parobczaka; nakaz grodzenia płotów pod karą 10 grzywien i tygodnia więzienia. "
            "2) Feria Secunda post Festum Sancti Martini [12 XI] 1742: Protestacja Uczciwych Antoniego Dudkowskiego i Jędrzeja Potokowicza młodszych braci kunsztu szewskiego przeciw Sławetnemu Stanisławowi Kidaczowi cechmistrzowi starszemu o targanie za czuprynę i pobicie."
        ),
        "kwoty_i_podatki": "1 grzywna + 2 grzywny + 3 grzywny; vadium 10 grzywien (za niegrodzenie płotów)",
        "transkrypcja": (
            "160\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta in Vigilia Omnium Sanctorum pta Anno Dni 1742.\n"
            "W sprawie y Akcyi między JM Panem Zawadzkim Aktorem a Pozwanymi Sławetnemi Woyciechem Wilczyńskim y Grzegorzem Pilaszkiewiczem oto ratione wypasienia trawy w sadku aktorowym y spalenia jabłoni którą jabłoń podpalili pasierb Pana Wóyta y syn Grzegorza Pilaszkiewicza, parobczak zaś Woyciecha Wilczyńskiego nałamawszy gałęzia ieszcze lepiey podpalił. Sąd nakazuie... ma dać za pasierba Pan Wóyt grzywnę 1, Grzegorz zaś Pilaszkiewicz za syna grzywien dwie, Woyciech zaś Wilczyński za swego parobczaka ma dać grzywien trzy... Na potem zaś in quantum by się na nich pokazało aby płoty wyłamywali y wganiali w sady lub w ogrody maią dać grzywien 10 per medium parti et iudicio y więzienia tydzień siedzieć.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Festum Sancti Martini pta Anno Dni 1742.\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwi Antoni Dudkowski y Jędrzey Potokowicz młodsi bracia solennie się z wielkim żalili przeciw Sławetnemu Stanisławowi Kidaczowi Cechmistrzowi kunsztu szewskiego który będąc starszym cechmistrzem... obu dwóch protestantów za czuprynę wziąwszy poturbował..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "330",
        "pagina": "pag. 160v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Józef Latoszowicz (Sławetny, manifestant); Stanisław Kilianek (Uczciwy, pozwany); "
            "Antoni Dudkowski (Uczciwy, młodszy brat szewski, instancja); Jędrzej Potokowicz (Uczciwy, młodszy brat szewski, instancja); "
            "Stanisław Kidacz (Sławetny, Cechmistrz szewski, obwiniony); "
            "Maciej Pryczek (Uczciwy, 1mus Testis); Kazimierz Młynarski (wzm. w cechu); Szymon Dudkowski (ojciec Antoniego); "
            "Jan Morel (Sławetny, 2dus Testis)"
        ),
        "kategoria": "Manifestacja o zły szóstak / Inkwizycja w cechu szewskim",
        "opis_sprawy": (
            "1) Feria Sexta post Festum Sancti Martini Episcopi [16 XI] 1742: Manifestacja Sławetnego Józefa Latoszowicza przeciw Uczciwemu Stanisławowi Kiliankowi o zadanie na gospodzie, że odmienił zły szóstak bity za dobry („ty Cyganie szalbierzu wykrętarzu”). "
            "2) Feria Quarta post Festum Sancti Martini [14 XI] 1742: Inkwizycja na instancję młodszych braci kunsztu szewskiego Antoniego Dudkowskiego i Jędrzeja Potokowicza przeciw cechmistrzowi Stanisławowi Kidaczowi: 1mus Testis Uczciwy Maciej Pryczek zeznał o kłótni przy oddawaniu długów rzeźnikowi i wpisie Kazimierza Młynarskiego do cechu, gdzie Kidacz pochwycił Dudkowskiego za czuprynę, a Szymon Dudkowski ujął się za synem; 2dus Testis Sławetny Jan Morel."
        ),
        "kwoty_i_podatki": "zły szóstak bity (spór)",
        "transkrypcja": (
            "160v\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Martini Episcopi pta Anno Dni 1742.\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Józef Latoszowicz z wielkim żalem żalił się y manifestował przeciw Uczciwemu Stanisławowi Kiliankowi iż on manifestantowi zadał na gospodzie żeś mi odmienił zły szóstak bity za moy dobry, przy którym zadaniu tegoż dnia manifestanta lżył y beształ przy ludziach: ty Cyganie szalbierzu wykrętarzu.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sancti Martini Episcopi pta Anno Dni 1742.\n"
            "Na instancyą Uczciwych Antoniego Dudkowskiego y Jędrzeia Potokowicza młodszych braci kunsztu szewskiego wysłuchana iest inkwizycya. 1mus Testis Uczciwy Maciey Pryczek zeznał że ia będąc w cechu... a Pan Cechmistrz na nich począł amurykować potym się oni żalili na Kazimierza Młynarskiego... y pochwycił Dudkowskiego za czuprynę aż się o ziemię powalił a potym Jędrzeia Potokowicza tylko drapnął po czuprynie bo się umknął, Szymon Dudkowski iako ociec za synem począł ow Panu Cechmistrzowi gadać ty kpie... z tym się bracia których było pięciu z zemstą ruszyli się y poszli.\n"
            "2dus Testis Sławetny Jan Morel zeznał że maiąc potrzebę do Pana Cechmistrza..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "331",
        "pagina": "pag. 161",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Jan Morel (2dus Testis); Wojciech Michotek (Uczciwy, 3tius Testis); Michał Pefsoniak (Uczciwy, 4tus Testis); "
            "Bracia wszyscy Cechu Szewskiego (aktorzy); Stanisław Kidacz (Sławetny, cechmistrz, pozwany); "
            "Antoni Dudkowski (poszkodowany); Jędrzej Potokowicz (poszkodowany); "
            "Pawłowa Świetlińska (Uczciwa, manifestantka); Maciej Latoszowicz (Uczciwy, pozwany)"
        ),
        "kategoria": "Dokończenie inkwizycji szewskiej / Dylacja / Manifestacja o kradzież sera",
        "opis_sprawy": (
            "1) Dokończenie inkwizycji (2dus Jan Morel, 3tius Uczciwy Wojciech Michotek, 4tus Uczciwy Michał Pefsoniak — potwierdzenie, że cechmistrz Stanisław Kidacz targnął za czuprynę Antoniego Dudkowskiego i Jędrzeja Potokowicza). "
            "2) Dylacja do piątku w sprawie braci wszystkiej cechu szewskiego przeciw Stanisławowi Kidaczowi cechmistrzowi o pobicie młodszych braci i nakaz przygotowania kalkulacji przychodów i ekspensów cechowych. "
            "3) Manifestacja Uczciwej Pawłowej Świetlińskiej przeciw Uczciwemu Maciejowi Latoszowiczowi o zadanie kradzieży sera z woza."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "161\n"
            "pchnął Dudkowskiego aż mi głową pod moie nogi upadł...\n"
            "3tius Testis Uczciwy Woyciech Michotek zeznał że przyszedłszy na gospodę z cechu bracia kunsztu szewskiego... odpowiadał mi: po co się w to wdaiasz co ci do tego.\n"
            "4tus Testis Uczciwy Michał Pefsoniak zeznał że będąc w cechu widziałem że Pan Cechmistrz wyszedłszy z za stoła wziął za czuprynę Antoniego Dudkowskiego y Jędrzeia Potokowicza...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między bracią wszystkiemi cechu szewskiego aktorami a pozwanym Sławetnym Stanisławem Kidaczem cechmistrzem oto ratione pobicia braci młodszych... daie Sąd dyllacyą do piątku blisko przyszłego... ażeby Pan Cechmistrz Panom braci wszystkim uczynił kalkulacyą z przychodów cechowych...\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwa Pawłowa Świetlińska z wielkim żalem manifestowała się przeciw Uczciwemu Maciejowi Latoszowiczowi że on zadał manifestantce że mu ukradła ser z woza."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "332",
        "pagina": "pag. 161v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Stanisław Kidacz (Sławetny, manifestant / cechmistrz pozwany); Szymon Dudek (Uczciwy, pozwany); "
            "Marcin Ćwieka (Uczciwy, aktor); Małżonka Marcina Ćwieki (aktorka); Kazimierz Słomkowski (pozwany); "
            "Bracia wszyscy kunsztu szewskiego (aktorzy)"
        ),
        "kategoria": "Manifestacja Kidacza / Dylacja o dług / Dekret na cechmistrza szewskiego",
        "opis_sprawy": (
            "1) Feria Sexta post Festum Sancti Martini Episcopi [16 XI] 1742: Manifestacja Sławetnego Stanisława Kidacza przeciw Uczciwemu Szymonowi Dudkowi o zniewagę w cechu („ty szelmo bestya”). "
            "2) Dylacja do środy w sprawie Uczciwego Marcina Ćwieki z małżonką przeciw Kazimierzowi Słomkowskiemu o długi: 25 zł na rolę, 6 zł 25 gr odwiezienia furami z Wisły i do Bychawy, 6 zł 9 gr od piwa, 2 zł 18 gr oraz 5 zł za żyto. "
            "3) Początek dekretu wszystkiej braci kunsztu szewskiego przeciw Sławetnemu Stanisławowi Kidaczowi cechmistrzowi starszemu o pobicie młodszych braci w domu swoim bez sołtysa lub sądu brackiego (nakaz 2 funtów wosku do Ołtarza św. Anny)."
        ),
        "kwoty_i_podatki": "25 zł + 6 zł 25 gr + 6 zł 9 gr + 2 zł 18 gr + 5 zł (dług Słomkowskiego); 2 funty wosku (Ołtarz św. Anny)",
        "transkrypcja": (
            "161v\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Martini Episcopi pta Anno Dni 1742.\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Stanisław Kidacz z wielkim żalem manifestował się przeciw Uczciwemu Szymonowi Dudkowi że manifestanta w cechu beształ ty szelmo bestya...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Marcinem Ćwieką z małżonką iego aktorami a pozwanym Kazimierzem Słomkowskim oto ratione długu złotych 25 na rolę, złotych 6 y gr 25 odwiozł furami z Wisły y do Bychawy, zł 6 y gr 9 należało by się aktorom od piwa nowego, zł 2 i gr 18... za żyto zł 5... daie Sąd dyllacyą do środy przyszłey.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między wszystkiemi bracią kunsztu szewskiego aktorami a pozwanym Sławetnym Stanisławem Kidaczem cechmistrzem starszym tegoż kunsztu oto ratione pobicia młodszych braci w domu swoim... Sąd tedy między stronami nakazuie ażeby Pan Cechmistrz położył natychmiast wosku do Ołtarza Anny Świętey fun-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "333",
        "pagina": "pag. 162",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Stanisław Kidacz (Sławetny, cechmistrz szewski, pozwany, apelujący); "
            "Bracia wszyscy kunsztu szewskiego (aktorzy); "
            "Antoni Dudkowski (wzm. o sprawie honorowej); Komisarz (JMć Pan, apelacja)"
        ),
        "kategoria": "Dokończenie dekretu i kalkulacja cechu szewskiego",
        "opis_sprawy": (
            "1) Dokończenie dekretu braci szewskiej przeciw Stanisławowi Kidaczowi: 2 funty wosku do Ołtarza św. Anny, 2 grzywny pobitym braciom młodszym za koszta, 1 grzywna sądowi, 2 dni więzienia i solenna deprekacja w cechu; dylacja na rachunki cechowe; apelacja pozwanego do JM Pana Komisarza. "
            "2) Feria Secunda ante Festum Sanctae Catharinae [19 XI] 1742: Dekret kalkulacji dochodów cechowych cechu szewskiego: 65 zł 29 gr percepty, 42 zł ekspensy + 7 zł darowanych = 49 zł, pozostaje 16 zł 29 gr u cechmistrza Kidacza — nakaz spłaty 8 zł w przyszłą niedzielę i 8 zł 29 gr do 6 niedziel."
        ),
        "kwoty_i_podatki": "2 grzywny (braciom) + 1 grzywna (sądowi); percepta 65 zł 29 gr, ekspensa 49 zł, reszta 16 zł 29 gr (8 zł + 8 zł 29 gr)",
        "transkrypcja": (
            "162\n"
            "tów dwa zato że według praw się ważył braci bić bez sołtysa brackiego. Tymże pobitym braciom młodszym grzywien dwie za ich koszt y omieszkanie, sądowi grzywnę iednę y więzienia dwa dni aby siedział a po wyściu z więzienia ażeby solenną uczynił w cechu tak ojcom iako y braci wszystkim deprekacyą... Pozwany dekretem nie kontentował się ale appellował do W. IMci Pana Kommissarza.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sanctae Catharinae pta Anno Dni 1742.\n"
            "W sprawie y Akcyi między wszystkiemi bracią kunsztu szewskiego aktorami a pozwanym Sławetnym Stanisławem Kidaczem cechmistrzem tegoż kunsztu... uczynił kalkulacyą z dochodów cechowych których dochodów percepty pokazali aktorowie przyznaney od Pana Cechmistrza złotych 65 y groszy 29, na tę zaś perceptę pokazał Pan Cechmistrz zł 42 przyłączywszy do tey expensy złotych siedm które wszyscy bracia darowali Panu Cechmistrzowi czyni zł 49, zostaie się ieszcze u Pana Cechmistrza zł 16 y groszy 29... nakazuie ażeby ten dług Pan Cechmistrz oddał braci na przyszłą niedzielę złotych ośm, drugie zaś ośm złotych y groszy 29 odkłada dla przypominania do niedziel sześciu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "334",
        "pagina": "pag. 162v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Stanisław Kidacz (cechmistrz szewski); Bracia wszyscy kunsztu szewskiego; "
            "Józef Latoszowicz (Sławetny, aktor); Stanisław Kilianek (Uczciwy, pozwany); "
            "Augustyn Piotrowczyk (Uczciwy, aktor); Maciej Frug (Uczciwy, pozwany); "
            "Arendarze kraśniccy (wzm.); Komisarz (WJMP, instancja); "
            "Lewkowa (Niewierna, wdowa, aktorka); Wojciech Zakowski (Uczciwy, pozwany)"
        ),
        "kategoria": "Rejestry cechowe / Dylacja / Odesłanie do dworu / Sprawa o zastawy",
        "opis_sprawy": (
            "1) Dokończenie dekretu kalkulacyjnego cechu szewskiego (nakaz spłaty 8 zł 29 gr po 6 niedzielach i prowadzenia rejestrów przychodów i ekspensów). "
            "2) Dylacja do piątku w sprawie Sławetnego Józefa Latoszowicza przeciw Uczciwemu Stanisławowi Kiliankowi o odmienienie szóstaka bitego. "
            "3) Odesłanie do rozsądku pańskiego (u WJM Pana Komisarza) sprawy Uczciwego Augustyna Piotrowczyka przeciw Stanisławowi Kiliankowi i Maciejowi Frugowi o mielenie słodu w Popkowicach ze szkodą arendarzów kraśnickich. "
            "4) Feria Secunda ante Festum Sanctae Luciae [10 XII] 1742: Początek dekretu Niewiernej Lewkowej wdowy przeciw Uczciwemu Wojciechowi Zakowskiemu o 40 zł 15 gr (spór o 17 zł 18 gr względem 22 zł 27 gr)."
        ),
        "kwoty_i_podatki": "8 zł 29 gr (reszta cechowa); 40 zł 15 gr (pretensja Lewkowej, w tym 22 zł 27 gr i 17 zł 18 gr)",
        "transkrypcja": (
            "162v\n"
            "...powinien będzie oddać po wyściu sześciu niedziel złotych ośm y gr 29. Na dalsze zaś czasy Sąd nakazuie... braci wszystkim cechowym tak Panom Cechmistrzom starszym y młodszemu ażeby sobie regestra kazali pisać tak przychodów iako y expensów...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Józefem Latoszowiczem Aktorem a Pozwanym Uczciwym Stanisławem Kiliankiem oto ratione zadania aktorowi że odmienił zły szóstak bity za dobry... daie Sąd dyllacyą do piątku przyszłego...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Augustynem Piotrowczykiem Aktorem a Pozwanemi Uczciwemi Stanisławem Kiliankiem y Macieiem Frugą oto ratione mielenia słodu w Popkowicach o który słód arendarze kraśniccy skarżyli się przed JMcią Panem Kommissarzem... Sąd sprawę do rozsądku pańskiego między niemi odsyła.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sanctae Luciae Virginis et Martyris pta Anno Dni 1742.\n"
            "W sprawie y Akcyi między Niewierną Lewkową Wdową Aktorką Sprawy a Pozwanym Uczciwym Woyciechem Zakowskim oto ratione złotych czterdziestu y groszy piętnastu... a pozwany nie przyznaie tylko złotych dwadzieścia dwa y groszy 27 o których siedmnaście y groszy ośm sprzeczka..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "335",
        "pagina": "pag. 163",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Lewkowa (Niewierna, wdowa, aktorka); Wojciech Zakowski (pozwany); "
            "Paweł Kudrel (obwiniony złodziej); Żona Pawła Kudrela; Matka Pawła Kudrela; "
            "Józef Jazdzyk (Sławetny, Ławnik, poszkodowany, 1mus); Przedmieszczanie kraśniccy (poszkodowani)"
        ),
        "kategoria": "Dekret Lewkowej vs Zakowski / Pretensje przedmieszczan do Pawła Kudrela",
        "opis_sprawy": (
            "1) Dokończenie dekretu Lewkowej wdowy przeciw Wojciechowi Zakowskiemu: nakaz przysięgi pozwanego na 22 zł 27 gr, które z prowizją 2 zł 21 gr dają 25 zł 18 gr, a po wykonanym juramencie wdowa ma oddać jego fanty. "
            "2) Feria Quinta in Festo Sanctae Luciae [13 XII] 1742: Pretensje przedmieszczan kraśnickich do obwinionego Pawła Kudrela: 1mus Sławetny Józef Jazdzyk Ławnik zeznał, że przed dwudziestu laty Kudrel ukradł mu 3 zł z komory, słoniny sztukę, masła w faskę, 3 ćwierci pszenicy i jęczmienia, 3 ćwierci żyta jarego oraz wyłupał pszczoły; a żona Kudrela wyrżnęła 46 głów kapusty (część sprzedała Żydom)."
        ),
        "kwoty_i_podatki": "22 zł 27 gr + 2 zł 21 gr prowizji = 25 zł 18 gr; 3 zł, 3 ćwierci pszenicy/jęczmienia, 3 ćwierci żyta, 46 głów kapusty",
        "transkrypcja": (
            "163\n"
            "Sąd między stronami sprawy wyrozumiawszy... pozwanemu nakazuie ażeby przysiągł w przyszły piątek in hanc iuramenti rotam iako więcey nie brał tylko złotych dwadzieścia dwa y gr 27 które powinien będzie przed iuramentem w sądzie odliczone położyć y prowizyi od tych pieniędzy według porachowania od którego czasu należy się złotych dwa y gr 21 które powinien będzie razem z pomienionemi 22 złotych y gr 27 oddać co uczyni summy z prowizyą złotych 25 y gr 18, po wykonanym zaś iuramencie żadney pretensyi nie powinna mieć pomieniona Lewkowa wdowa do pozwanego y wszystkie iego fanty powinna będzie w sądzie pozwanemu oddać.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta in Festo Sanctae Luciae Virginis et Martyris proxima Anno Dni 1742.\n"
            "Pretensye Przedmieszczan Kraśnickich do Obwinionego Pawła Kudrela:\n"
            "1mus Sławetny Józef Jazdzyk Ławnik te pretensye podał iż iemu iest lat ze dwadzieścia będąc młodzianem ieszce Paweł Kudrel to mi wziął złotych trzy z komory przez... y słoniny sztukę dużą w połciu wyrżnął y masła nabitą w faskę y zboża pszenicy y ięczmienia ćwierci trzy, drugim razem żyta iarego ćwierci trzy, trzeci raz siedm pniaków pszczół wyłupał... Tenże Jazdzyk zeznał że mu żona tegoż Kudrela wyrżnęła głów czterdzieści sześć którey ieszcze z teyże kapusty przedała Żydom..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "336",
        "pagina": "pag. 163v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Stanisław Wójcik (Uczciwy, 2dus); Świechowski (Pan, wzm. o żelazie płużnym); "
            "Paweł Biegaj (Uczciwy, 3tius); Mikołaj Biegaj (4tus); Grzegorz Kowal (świadek); "
            "Bartłomiej Troyczak (brat Mikołaja Biegaja); Wojciech Koza (Uczciwy, 5tus); Ciotka Wojciecha Kozy; "
            "Marcin Koza (Uczciwy, 6tus); Wawrzyniec (wzm. w cytacie Kudrela); Paweł Kudrel (obwiniony)"
        ),
        "kategoria": "Dalsze zeznania poszkodowanych przez Pawła Kudrela (#2–#6)",
        "opis_sprawy": (
            "Dalsze pretensje do Pawła Kudrela: "
            "2dus Uczciwy Stanisław Wójcik (kradzież żyta młóconego w stodole, kapusty i żelaza płużnego p. Świechowskiemu); "
            "3tius Uczciwy Paweł Biegaj (zabrane żyto z stodoły, złapany na gorącym uczynku); "
            "4tus Mikołaj Biegaj (wyłupane pszczoły pniate na polu przy Grzegorzu Kowalu, 1,5 kopy żyta w snopach, 40 snopów żyta i 1,5 kopy tatarki bratu Bartłomiejowi Troyczakowi); "
            "5tus Uczciwy Wojciech Koza (spotkany idąc od Matki z workiem zboża oraz 30 snopów tatarki przy stodole); "
            "6tus Uczciwy Marcin Koza (kradzież pszenicy jarej ojcu nieboszczykowi i 1,5 kopy żyta z pola)."
        ),
        "kwoty_i_podatki": "1,5 kopy żyta, 40 snopów żyta, 1,5 kopy + 30 snopów tatarki, 1,5 kopy żyta",
        "transkrypcja": (
            "163v\n"
            "2dus Uczciwy Stanisław Woycik zeznał iż nieboszczykowi oycu iego pokradł był żyto młócone w stodole z workami y kapustę powyrzynał na ogrodzie... w tymże samym czasie żelazo płużne pokradł Panu Świechowskiemu.\n"
            "3tius Uczciwy Paweł Biegay zeznał że mu żyto zabrał z stodoły młócone przy którym życia braniu złapał go y miał z nim dekret.\n"
            "4tus Mikołay Biegay zeznał że mu pszczół pniatych wyłupał w polu na iego własnym polu przy którym wyłupaniu zdybał go Grzegorz Kowal. Temuż Mikołajowi Biegaiowi wziął żyta w snopach półtory kopy... Item bratu memu Bartłomiejowi Troyczakowi wziął z gumna mego żyta snopów 40 y tatarki półtory kopy...\n"
            "5tus Uczciwy Woyciech Koza zeznał idąc od Matki potkał w nocy Pawła Kudrela iż niósł zboże w worku... wziął snopów 30 tatarki przy stodole...\n"
            "6tus Uczciwy Marcin Koza zeznał że oycu memu nieboszczykowi wziął pszenice iarey... Item żyta z pola wziął w snopach półkopy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "337",
        "pagina": "pag. 164",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Stanisław Piotrowczyk (Uczciwy, 7mus); Paweł Kudrel (obwiniony); Żona Pawła Kudrela; Córka Pawła Kudrela; "
            "Lewkowa (Niewierna, wdowa, protestantka); Wojciech Zakowski (Uczciwy, pozwany)"
        ),
        "kategoria": "Zakończenie spisu kradzieży Kudrela / Protestacja Lewkowej wdowy",
        "opis_sprawy": (
            "1) 7mus Uczciwy Stanisław Piotrowczyk: Paweł Kudrel ukradł mu 2 wozy owsa w stodole, 3 ćwiertnie jęczmienia, 3 sukmany za 30 zł, 2 pasy za 4 zł, 1,5 półsetka płótna, 2 chustki, 2 sznurówki i sukmanę okszowską za 12 zł; a żona Kudrela z córką w Piłce ukradła tatarkę i żydowskie rzeczy. "
            "2) Feria Sexta post Festum Sanctae Luciae [14 XII] 1742: Protestacja Niewiernej Lewkowej wdowy przeciw Uczciwemu Wojciechowi Zakowskiemu o nieprzyniesienie 25 zł 18 gr do sekwestru i wykręty z zastawem fantów."
        ),
        "kwoty_i_podatki": "30 zł (3 sukmany), 4 zł (2 pasy), 12 zł (sukmana okszowska); 25 zł 18 gr (sekwestr)",
        "transkrypcja": (
            "164\n"
            "7mus Uczciwy Stanisław Piotrowczyk zeznał że mi wziął tenże Paweł Kudrel dwa wozy owsa w stodole z plewami... Item trzy zimy ięczmienia y tatarki... Item z komory wziął sukman trzy przechodzonych warty były złotych 30, pasów dwa warty były zł 4, płótna półtora półsetka y sadło, chustek dwie, sznurówek dwie... sukmanę okszowską wartości zł 12... Item żona Kudrela z córką w Piłce wzięły mi tatarki dziesiątek...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sanctae Luciae V. et M. pta Anno Dni 1742.\n"
            "Przed tymże Urzędem osobiście stanąwszy Niewierna Lewkowa Wdowa solennie się protestowała przeciw Uczciwemu Woyciechowi Zakowskiemu iż on według dekretu naznaczonego nie przysiągł był ale pieniędzy zł 25 y gr 18 nie przyniósł... mówiąc do protestantki ażeby mu oddała fanty iego które mówił póydę zastawić do innego Żyda."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "338",
        "pagina": "pag. 164v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Maciej Frug (Uczciwy, manifestant); Jan Figutowicz (Uczciwy, pozwany); "
            "Stanisław Wójcik (Uczciwy, instancja); Mikołaj Grzymek (Ławnik, deputowany); Józef Jazdzyk (Ławnik, deputowany); Andrzej Sadowski (Pisarz, deputowany); "
            "Łukaszowa Wójcikowa (Uczciwa, chora, primo voto Sebastianowa Rabakowa); Sebastian Rabak (niegdy zmarły, pierwszy mąż); "
            "Maciej Kofijkowicz [Zofijkowicz?] (Uczciwy, strona); Zofia Kofijkowiczowa [Zofijkowiczowa?] (małżonka Macieja, siostra rodzona Sebastiana Rabaka)"
        ),
        "kategoria": "Novus Annus 1743 / Manifestacja / Zeznanie chorej Łukaszowej Wójcikowej",
        "opis_sprawy": (
            "1) NOVUS ANNUS 1743 (Feria Secunda post Epiphaniam [7 I] 1743): Manifestacja Uczciwego Macieja Fruga przeciw Uczciwemu Janowi Figutowiczowi o konfundowanie w dzień Trzech Króli („żebyś zjadł 300 kijów... na tym państwie”). "
            "2) Na instancję Uczciwego Stanisława Wójcika deputowani ławnicy Mikołaj Grzymek, Józef Jazdzyk i pisarz Andrzej Sadowski wysłuchali zeznania chorej Uczciwej Łukaszowej Wójcikowej (1 voto po niegdy zmarłym Sebastianie Rabaku) w sprawie pretensji Uczciwego Macieja Kofijkowicza [Zofijkowicza?] i Zofii małżonków (siostry Rabaka) o 40 zł (20 zł za dwa wieprzaki i 14 zł za sery): wyjaśnienie o opiece nad chorą matką i pochówku."
        ),
        "kwoty_i_podatki": "40 zł (20 zł za wieprzaki + 14 zł za sery)",
        "transkrypcja": (
            "164v\n"
            "NOVUS ANNUS 1743\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Epiphaniam.\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciey Frug solennie się manifestował przeciw Uczciwemu Janowi Figutowiczowi iż on bez dania okazyi w dzień Trzech Królów manifestanta na gospodzie w wieczór twardo konfundował mówiąc manifestantowi żebyś ziadł 300 kiiów...\n"
            "Sub eodem Actu\n"
            "Na instancyą Uczciwego Stanisława Wóycika deputowani byli sławetni mężowie Mikołay Grzymek y Józef Jazdzyk Ławnicy y Andrzej Sadowski Pisarz na zeznanie Uczciwey Łukaszowey Wóycikowey która w słabości zdrowia zostawała w pretensyach Uczciwego Macieia Kofijkowicza [Zofijkowicza?] y Zofii małżonków niegdy zmarłego Sebastyana Rabaka siostry... złotych czterdzieści za dwa wieprzaki zł 20 a sery zł 14 do pomienioney Łukaszowey Wóycikowey która była pierwszego małżeństwa za pomienionym Sebastianem Rabakiem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "339",
        "pagina": "pag. 165",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Łukaszowa Wójcikowa (chora, zeznająca); Katarzyna (siostra rodzona, żona Stanisława Grygora); Stanisław Grygor (szwagier); "
            "Sebastian Rabak (nieboszczyk); Józef Jazdzyk (Sławetny, sąsiad); "
            "Maciej Kofijkowicz [Zofijkowicz?] (Uczciwy, aktor); Zofia Kofijkowiczowa [Zofijkowiczowa?] (aktorka); Łukasz Wójcik (niegdy zmarły, drugi mąż)"
        ),
        "kategoria": "Dokończenie zeznania chorej / Dekret w sprawie Kofijkowiczów vs Wójcikowa",
        "opis_sprawy": (
            "1) Dokończenie zeznania Łukaszowej Wójcikowej (wzm. o siostrze Katarzynie za Stanisławem Grygorem, zmarłej za 50 zł długu, oraz sąsiedzie Sław. Józefie Jazdzyku). "
            "2) Feria Quarta post Epiphaniam [9 I] 1743: Początek dekretu w sprawie Uczciwego Macieja Kofijkowicza [Zofijkowicza?] i Zofii małżonków przeciw Uczciwej Łukaszowej Wójcikowej (wdowie po Łukaszu Wójciku, 1 voto po Sebastianie Rabaku) o 40 zł za wieprzaki i habiat sprzed 36 lat."
        ),
        "kwoty_i_podatki": "50 zł (wzm. długu); 40 zł (pretensja z 20 zł na krowę)",
        "transkrypcja": (
            "165\n"
            "...drugą pretensyą wniosła że za tey siostrę rodzoną Katarzynę która była za Stanisławem Grygorem za onym musiałam wypłacić już po śmierci męża nieboszczyka Rabaka będąc wdową złotych pięćdziesiąt... których pretensyi iest wiadomy Sławetny Józef Jazdzyk gdyż sąsiad bliski.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Epiphaniam proxima Anno Dni 1743.\n"
            "W sprawie y Akcyi między Uczciwym Macieiem Kofijkowiczem [Zofijkowiczem?] y Zofią małżonką iego niegdy aktorami a Pozwaną Uczciwą Łukaszową Wóycikową powtórnego małżeństwa niegdy zmarłego Łukasza Wóycika małżonką oto ratione złotych czterdziestu za wieprzaki y za habiat które pieniądze miały być dochowane na pomienioną Zofią Kofijkowiczową... co już temu lat może być 36 albo y więcey... pomieniona Łukaszowa Wóycikowa o tych pieniądzach nie słyszała..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "340",
        "pagina": "pag. 165v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Łukaszowa Wójcikowa (pozwana); Maciej Kofijkowicz [Zofijkowicz?] (aktor); Zofia Kofijkowiczowa [Zofijkowiczowa?] (aktorka); "
            "Jakub Cerulik (Starozakonny, manifestant); Wojciech Zakowski (Uczciwy, pozwany)"
        ),
        "kategoria": "Nakaz przysięgi / Manifestacja Jakuba Cerulika / Ugoda Kofijkowiczów",
        "opis_sprawy": (
            "1) Dokończenie dekretu: sąd nakazuje Łukaszowej Wójcikowej wykonać przysięgę, że o pieniądzach od pierwszego męża Sebastiana Rabaka dla Zofii nie słyszała. "
            "2) Feria Sexta post Epiphaniam [11 I] 1743: Manifestacja Starozakonnego Jakuba Cerulika przeciw Uczciwemu Wojciechowi Zakowskiemu o konfundowanie i szarpanie sukni. "
            "3) Feria Secunda post Dominicam 1mam post Epiphaniam [14 I] 1743: Początek dobrowolnej ugody Macieja i Zofii Kofijkowiczów z Łukaszową Wójcikową — darowanie przysięgi wobec jej słabości, aby uniknąć obrazy Pana Boga."
        ),
        "kwoty_i_podatki": "40 zł (przedmiot ugody)",
        "transkrypcja": (
            "165v\n"
            "...Więc Sąd nakazuie Łukaszowey Wóycikowey ażeby w piątek blisko przyszły przysięgła w tę rotę przysięgi iako nie słyszała o żadnych pieniądzach od męża swego nieboszczyka Sebastyana Rabaka na Zofią siostrę iego... po wykonanym iuramencie pomienieni Kofijkowicze z mężem swym nie maią iey więcey infestować.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Epiphaniam pta Anno Dni 1743.\n"
            "Przed tymże Urzędem osobiście stanąwszy Starozakonny Jakub Cerulik z wielkim żalem manifestował się przeciw Uczciwemu Woyciechowi Zakowskiemu iż on zapomniawszy boiaźni Bożey y miłości bliźniego bez dania okazyi manifestanta słowy nieuczciwemi konfundował... y suknię szarpał.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Dominicam 1mam post Epiphaniam pta Anno Dni 1743.\n"
            "My niżey na podpisach naszych wyrażeni znamy skryptem naszym iż my maiąc pieniężną pretensyą do Uczciwey Łukaszowey Wóycikowey... to iest o złotych 40 którey Urząd Wóytowski nakazał był dekretem aby była przysięgła... widząc skłonną do iuramentu... rozważyli aby nie przysięgała gdyż może w tym obrazę..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "341",
        "pagina": "pag. 166",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Maciej Kofijkowicz [Zofijkowicz?] (zeznający); Zofia Kofijkowiczowa [Zofijkowiczowa?] (zeznająca); "
            "Łukaszowa Wójcikowa (kwitowana); Stanisław Wójcik (syn); Jan Wąskowicz [Wątkowicz?] (syn); Wawrzyniec Wąskowicz [Wątkowicz?] (syn); "
            "Szachnowa Bakałarka (Starozakonna, protestantka); Adam Pefsoniak (Sławetny, pozwany); "
            "Franciszek Potokowicz (Sławetny, manifestant); Antoni Potokowicz (syn Franciszka); Maciej Frug (Uczciwy, pozwany)"
        ),
        "kategoria": "Kwitacja Kofijkowiczów / Protestacja o dług Pefsoniaka / Spór o woły",
        "opis_sprawy": (
            "1) Dokończenie ugody i kwitacji dla Łukaszowej Wójcikowej i jej syna Stanisława Wójcika za 1,5 korca żyta i 1,5 korca jęczmienia (wzm. o synach Janie i Wawrzyńcu Wąskowiczach; podpisy krzyżami: Maciej Kofijkowicz +, Zofia Kofijkowiczowa +). "
            "2) Feria Quarta post Dominicam 2dam post Epiphaniam [23 I] 1743: Protestacja Starozakonnej Szachnowej Bakałarki obywatelki kraśnickiej przeciw Sławetnemu Adamowi Pefsoniakowi o dług 50 zł od blisko dwóch lat. "
            "3) Feria Quarta ante Festum Conversionis Sancti Pauli [23 I] 1743: Manifestacja Sławetnego Franciszka Potokowicza przeciw Uczciwemu Maciejowi Frugowi o kupno wołów od syna Antoniego bez wiedzy ojcowskiej."
        ),
        "kwoty_i_podatki": "1,5 korca żyta + 1,5 korca jęczmienia; 50 zł (dług Pefsoniaka)",
        "transkrypcja": (
            "166\n"
            "Pana Boga [uniknąć] zaczęli nas zgodzić aby nam dała tak dla uniknienia sporów zboża półtora korca żyta y półtora korca ięczmienia które zboże według ugody odebraliśmy y też pomienioną Łukaszową Wóycikową kwituiemy ze wszystkich pretensyi y syna iey Stanisława Wóycika... tak my sami iako y synowie moi Jan y Wawrzyniec Wąskowicze... kładziemy znaki krzyża świętego: Maciey Kofijkowicz +, Zofia Kofijkowiczowa +.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Dominicam Secundam post Epiphaniam pta Anno Dni 1743.\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonna Szachnowa Bakałarka Obywatelka Kraśnicka z wielkim żalem protestowała się przeciw Sławetnemu Adamowi Pefsoniakowi który protestantce będąc winnym blisko dwa roki złotych pięćdziesiąt... długu oddać nie chce ani za pozwami do Sądu Wóytowskiego nie stawa...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Festum Conversionis Sancti Pauli Apostoli pta Anno Dni 1743.\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Franciszek Potokowicz solennie się manifestował przeciw Uczciwemu Maciejowi Frudze oto iż manifestant będąc w drodze nie wiedząc o tym aby syn iego Antoni miał przedawać woły które bez wiadomości oycowskiey pomienionemu Macieiowi Frudze przedał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "342",
        "pagina": "pag. 166v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Franciszek Potokowicz (manifestant); Maciej Frug (pozwany); "
            "Antoni Czernecki (Sławetny, mieszczanin miasta Janowa, instancja); "
            "Michał Grymuza (Sławetny, 1mus Testis); Stary Eliasz (Żyd, wzm. o domu pod murem); "
            "Zięć Peretowy [Perecowy?] (w siwej sukmanie); Szymon Dudkowski (Uczciwy, 2dus Testis); Antoni Zamojski (Uczciwy, 3tius Testis)"
        ),
        "kategoria": "Inkwizycja Antoniego Czerneckiego z Janowa",
        "opis_sprawy": (
            "1) Dokończenie manifestacji Franciszka Potokowicza przeciw Maciejowi Frugowi. "
            "2) Ipso Festo Conversionis Sancti Pauli [25 I] 1743: Inkwizycja na instancję Sławetnego Antoniego Czerneckiego mieszczanina miasta Janowa: 1mus Testis Sławetny Michał Grymuza zeznał, że po jarmarku w poniedziałek u Starego Eliasza pod murem doszło do kłótni przy stole między Czerneckim a zięciem Peretowym [Perecowym] ubranym w siwą sukmanę, który zarzucił mu kradzież towaru, po czym Czernecki dał mu policzek i oddano sobie ciosy, a świadek ich rozwadził; 2dus Testis Uczciwy Szymon Dudkowski; 3tius Testis Uczciwy Antoni Zamojski."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "166v\n"
            "na pomienionego Macieia Frugę że iako oyciec powinien się był opowiedzieć czyli ich kupić czyli nie ponieważ te woły bez oycowskiey woli nie są kupne.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Ipso Festo Conversionis Sancti Pauli Apostoli pta Anno Dni 1743.\n"
            "Na instancyą Sławetnego Antoniego Czerneckiego Mieszczanina Miasta Janowa wysłuchana iest inkwizycya którey inkwizycyi iest tenor takowy:\n"
            "1mus Testis Sławetnego Michała Grymuza tacto pectore zeznał żem przyszedł w dzień poniedziałkowy po iarmarku do Starego Eliasza pod mur tam zastałem braci swoich trzech y ianowskich trzech siedzących u stoła... przyszedł Antoni Czernecki y przyniósł dwa kawałki mięsa gotowanego... z zięciem Peretowym, w tym słowie zerwał się z nich ieden co był w siwey sukmanie y rzekł do Czerneckiego że my za swoią pracą żyiemy y piiemy a ty się ściskasz... Czerneckiemu w tym nie wiele myśląc dał Czernecki zięciowi Peretowemu policzek a on na odwrót oddał... iam ich rozwadził y bić się im nie dałem.\n"
            "2dus Testis Uczciwy Szymon Dudkowski similiter recognovit.\n"
            "3tius Testis Uczciwy Antoni Zamoyski recognovit..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "343",
        "pagina": "pag. 167",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Antoni Latoszowicz (Uczciwy, manifestant / pozwany); Małżonka Antoniego Latoszowicza; "
            "Maciej Latoszowicz (Uczciwy, pozwany / manifestant); Maciej Wilczyński (Uczciwy, sprzedawca świń); "
            "Berek Markowicz (Starozakonny, obywatel kraśnicki, manifestant); Adam Pefsoniak (Sławetny, pozwany); "
            "Mikołaj Grzymek (Sławetny, manifestant); Jakub Troyczak (Uczciwy, pozwany)"
        ),
        "kategoria": "Manifestacje Latoszowiczów o świnie / Dług Pefsoniaka / Kradzież słomy",
        "opis_sprawy": (
            "1) Feria Secunda ante Festum Purificationis BVM [28 I] 1743: Manifestacja Uczciwego Antoniego Latoszowicza przeciw Uczciwemu Maciejowi Latoszowiczowi o wypuszczenie z domu dwojga świń kupionych od Uczciwego Macieja Wilczyńskiego za 12 zł 15 gr. "
            "2) Wzajemna manifestacja Uczciwego Macieja Latoszowicza przeciw Antoniemu Latoszowiczowi o zniewagi i zelżenie. "
            "3) Manifestacja Starozakonnego Berka Markowicza przeciw Sławetnemu Adamowi Pefsoniakowi o dług 10 zł 6 gr. "
            "4) Feria Tertia ipso Festo Sanctae Agathae [5 II] 1743: Początek manifestacji Sławetnego Mikołaja Grzymka przeciw Uczciwemu Jakubowi Troyczakowi o zabranie różnej słomy."
        ),
        "kwoty_i_podatki": "12 zł 15 gr (dwoje świń); 10 zł 6 gr (dług Pefsoniaka)",
        "transkrypcja": (
            "167\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Purificationis Beatissimae Virginis Mariae pta Anno Dni 1743.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Antoni Latoszowicz solennie z wielkim żalem manifestował się przeciw Uczciwemu Macieiowi Latoszowiczowi oto że manifestantowa małżonka stargowawszy dwoie świni u Uczciwego Macieia Wilczyńskiego za zł 12 y gr 15 które świnie lubo pieniędzy nie dała ale iey kredytował tych świni pomieniony Maciey Wilczyński... pomieniony Maciey Latoszowicz poszedłszy do domu manifestanta y wypuścił świnie z domu...\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Maciey Latoszowicz manifestował się przeciw Uczciwemu Antoniemu Latoszowiczowi iż on zapomniawszy boiaźni Bożey y miłości bliźniego słowy nieuczciwemi beształ...\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Starozakonny Berek Markowicz Obywatel Kraśnicki solennie manifestował się przeciw Sławetnemu Adamowi Pefsoniakowi iż będąc manifestantowi winny złotych dziesięć y groszy sześć... oddać nie chce.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia ipso Festo Sanctae Agathae Virginis et Martyris pta Anno Dni 1743.\n"
            "Przed tymże Urzędem personaliter stanąwszy Sławetny Mikołay Grzymek solennie się z wielkim żalem manifestował przeciw Uczciwemu Jakubowi Troyczakowi oto że manifestant miał różney słomy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "344",
        "pagina": "pag. 167v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Mikołaj Grzymek (manifestant); Jakub Troyczak (pozwany); "
            "Icek Mendlowicz (Starozakonny, obywatel kraśnicki, instancja); Leybuś Maierowicz (Niewierny, gospodarz); Andrzej Sadowski (Sławetny, Pisarz miejski, deputowany); "
            "Maciej Frug (Uczciwy, manifestant); Tomasz Młynarczyk (Uczciwy, pozwany); "
            "Rozmarynowska (Uczciwa, wdowa, poszkodowana)"
        ),
        "kategoria": "Spór o komornika u Leybusia Maierowicza / Zniewaga / Kradzież spódnicy",
        "opis_sprawy": (
            "1) Dokończenie manifestacji Mikołaja Grzymka przeciw Jakubowi Troyczakowi (2 snopki słomy niesiono w nocy na ulicę). "
            "2) Feria Sexta post Festum Sancti Valentini [15 II] 1743: Skarga Starozakonnego Icka Mendlowicza o zakaz przyjmowania komornika do ciasnej izdebki Niewiernego Leybusia Maierowicza pod jednym dachem (deputowany pisarz miejski Andrzej Sadowski). "
            "3) Feria Sexta ante Festum Sancti Mathiae [22 II] 1743: Manifestacja Uczciwego Macieja Fruga przeciw Uczciwemu Tomaszowi Młynarczykowi o zniewagę i próbę policzkowania. "
            "4) Feria Quinta post [Cineres? — 28 II] 1743: Kradzież spódnicy niebieskiej żoromniszowskiej z przedniej izdebki u wdowy Uczciwej Rozmarynowskiej."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "167v\n"
            "y w stodole y pod szopą z tey słomy zabierano do tegoż Troyczaka czyli z iego wiadomością czyli nie... że z iego strony rzucono w nocy za miasto niesiono na ulicę słomy dwa snopki.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sancti Valentini Confessoris pta Anno Dni 1743.\n"
            "Przed tymże Urzędem Wóytowskim personaliter stanąwszy Starozakonny Icek Mendlowicz Obywatel Kraśnicki żądał od pomienionego Urzędu ażeby imieniem swym zakazał Niewiernemu Leybusiowi Maierowiczowi ażeby nie ważył komornika do swey izdebki przyimować widząc iż iest bardzo ciasna y na górze pod samym dachem wybudowana a do tego dla wielkiey ciasności nie warowna. Na tegoż pomienionego Icka Mendlowicza instancyą był deputowanym Sławetny Andrzej Sadowski Pisarz Mieyski do Leybusia Maierowicza aby komornika nie przyimował.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Festum Sancti Mathiae pta Anno Dni 1743.\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciey Frug solennie się z wielkim żalem manifestował przeciw Uczciwemu Tomaszowi Młynarczykowi który manifestanta słowy nieuczciwemi beształ... y chciał dać manifestantowi policzek...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Cinerum pta Anno Dni 1743.\n"
            "Taksa spódnicy niebieskiey żoromniszowey mało przechodzoney płótnem zgrzebnym podszytey, zastawney u wdowy Uczciwey Rozmarynowskiey."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "345",
        "pagina": "pag. 168",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Wojciech Potokowicz (Sławetny, Cechmistrz, protestant); Marcin Morel (Uczciwy, pozwany); "
            "Franciszek Potokowicz (Sławetny, kwitujący); Jadwiga Potokowiczowa (małżonka Franciszka, kwitująca); "
            "Franciszek Barankowicz (Uczciwy, kwitowany); Nawtole [Naftal] Leyzorowicz (Niewierny, odbiorca 2 zł); "
            "Marcin Zdyb (Uczciwy, sukcessor); Zofia Zdybowa (małżonka Marcina); "
            "Jan Jayczyk (Uczciwy, sukcessor); Katarzyna Jayczykowa (małżonka Jana); "
            "Maciej Czelej (Uczciwy, sukcessor); Jadwiga Czelejowa (małżonka Macieja); "
            "Stanisław Kilianek (Uczciwy, sukcessor); Maryanna Kiliankowa (małżonka Stanisława); "
            "Sebastian Sowa (niegdy zmarły, spadkodawca)"
        ),
        "kategoria": "Protestacja o pobicie na stypie / Kwitacja / Dział spadkowy po Sebastianie Sowie",
        "opis_sprawy": (
            "1) Feria Sexta ante Dominicam Quadragesimam [1 III] 1743: Protestacja Sławetnego Wojciecha Potokowicza cechmistrza przeciw Uczciwemu Marcinowi Morelowi o drapanie po głowie, twarzy i szyi podczas stypy po pogrzebie. "
            "2) Kwitacja Sławetnego Franciszka Potokowicza z żoną Jadwigą dla Uczciwego Franciszka Barankowicza z 2 zł zapłaconych Niewiernemu Nawtolemu Leyzorowiczowi. "
            "3) Die Sabbathi ante Dominicam Quadragesimam [2 III] 1743: Dział gruntów i budynków po niegdy zmarłym Sebastianie Sowie między sukcesorów: Stanisława Kilianka z Maryanną (ćwierć Kaganowska), Marcina Zdyba z Zofią, Jana Jayczyka z Katarzyną (czwarta część Kaganowskiego, połowa stodoły i chlewa) oraz Macieja Czeleja z Jadwigą (ćwierć pola Sowińskiego, Szczygłowskie, chałupa)."
        ),
        "kwoty_i_podatki": "2 zł (zapłacone Nawtolemu Leyzorowiczowi)",
        "transkrypcja": (
            "168\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Dominicam Quadragesimam proxima Anno Dni 1743.\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Woyciech Potokowicz Cechmistrz solennie się z wielkim żalem protestował przeciw Uczciwemu Marcinowi Morelowi który protestantowi zadał drapanie na głowie, na twarzy y szyi pite na gospodzie podczas stypy agituiącey się po pogrzebie.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem stanąwszy Sławetny Franciszek Potokowicz z Jadwigą małżonką swoią zeznali y wyznali iż odebrali od Uczciwego Franciszka Barankowicza złotych dwie które byli zapłacili za niego według dekretu naznaczonego pomienieni Potokowicze małżonkowie Niewiernemu Nawtolemu Leyzorowiczowi, z których odebrania... Franciszka Barankowicza kwituią.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Die Sabbathi ante Dominicam Quadragesimam pta Anno Domini 1743.\n"
            "Na instancyą Uczciwych Stanisława Kilianka, Marcina Zdyba, Jana Jayczyka, Macieia Czeleia byli zaproszeni niżey na podpisach wyrażeni na rozporządzenie tychże wyżey pomienionych w gruntach y w budynkach y w inszych rzeczach pozostałych po niegdy zmarłym Sebastianie Sowie: naprzód Stanisławowi Kiliankowi z Maryanną małżonką iego półwartek alias trzy części... od ćwierci Kaganowskiey, Marcinowi Zdybowi z Zofią małżonką iego także półwartek... Janowi Jayczykowi z Katarzyną małżonką iego czwarta część... temuż Janowi Jayczykowi połowę stodoły y chlewa... Macieiowi Czeleiowi z Jadwigą małżonką iego ćwierć pola Sowińskiego, w Szczygłowskiey ćwierci temuż Macieiowi Czeleiowi chałupę..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "346",
        "pagina": "pag. 168v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Marcin Zdyb (sukcesor); Jan Jayczyk (sukcesor); Stanisław Kilianek (sukcesor); Maciej Czelej (sukcesor); "
            "Mikołaj Biegaj (świadek działu); Mikołaj Nowak (świadek działu); Maciej Łapka (świadek działu); Antoni Tokarczyk (świadek działu); "
            "Michał Pefsoniak (Uczciwy, manifestant); Antoni Szulciński (Uczciwy, manifestant); "
            "Wojciech Potokowicz (Sławetny, Cechmistrz szewski, pozwany); Mikołaj Okoń (Sławetny, świadek)"
        ),
        "kategoria": "Dokończenie działu po Sebastianie Sowie / Manifestacja przeciw cechmistrzowi",
        "opis_sprawy": (
            "1) Dokończenie działu po Sebastianie Sowie: Marcin Zdyb ma dopłacić Janowi Jayczykowi 8 zł w Wielki Tydzień 1743 r., a ze sprzedaży klaczy (za 15 zł 29 gr na obiad ubogich) resztą podzielą się Stanisław Kilianek z Marcinem Zdybem; podpisy krzyżami świadków (Mikołaj Biegaj +, Mikołaj Nowak +, Maciej Łapka +, Antoni Tokarczyk +) i stron (Stanisław Kilianek +, Marcin Zdyb +, Jan Jayczyk +, Maciej Czelej +). "
            "2) Feria Tertia ante Dominicam Reminiscere [5 III] 1743: Manifestacja Uczciwych Michała Pefsoniaka i Antoniego Szulcińskiego przeciw Sławetnemu Wojciechowi Potokowiczowi cechmistrzowi szewskiemu o bezprawne skazanie na 3 dni więzienia i wosk (świadek Sławetny Mikołaj Okoń)."
        ),
        "kwoty_i_podatki": "8 zł (dopłata Zdyba Jayczykowi); 15 zł 29 gr (sprzedaż klaczy na obiad ubogich)",
        "transkrypcja": (
            "168v\n"
            "mu wolno będzie co chcieć czynić iako sukcesorowi, Marcinowi Zdybowi za pole iedno które na tymże polu stoi co mu przypadło w podziale. Tenże Marcin Zdyb powinien będzie dać szwagrowi swemu Janowi Jayczykowi złotych ośm które powinien oddać w Wielki Tydzień w roku ninieyszym 1743. Została się klacz ze Zrebięciem... 15 zł y gr 29 co wydali na obiad ubogich... Na którym podziale byli Uczciwi Mikołay Biegay +, Mikołay Nowak +, Maciey Łapka +, Antoni Tokarczyk +... Także y pomienieni Stanisław Kilianek +, Marcin Zdyb +, Jan Jayczyk +, Maciey Czeley + znaki krzyża świętego położyli.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia ante Dominicam Reminiscere proxima Anno Dni 1743.\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwi Michał Pefsoniak y Antoni Szulciński solennie się z wielkim żalem manifestowali przeciw Sławetnemu Woyciechowi Potokowiczowi Cechmistrzowi kunsztu szewskiego że on niewinnie protestantów bez wysłuchania słuszney inkwizycyi zdał ich na sąd braterski... przy posiedzeniu maią Sławetnego Mikołaia Okonia za świadka iż przeciwko P. Cechmistrzowi nic nie mówili, którym manifestantom nakazano było dekretem braterskim więzienia trzy dni siedzieć y wosk dawać..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "347",
        "pagina": "pag. 169",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Wojciech Potokowicz (Sławetny, Cechmistrz starszy szewski, manifestant / instancja); "
            "Stanisław Kidacz (Sławetny, manifestant); Antoni Szulciński (Uczciwy, pozwany); Michał Pefsoniak (Uczciwy, pozwany); "
            "Franciszek Panczyk (poszkodowany pogróżkami); "
            "Mordko Józefowicz (Starozakonny, obywatel kraśnicki, aktor); Adam Pefsoniak (Sławetny, pozwany); "
            "Andrzej Jankowicz (Sławetny, 1mus Testis); Mikołaj Okoń (Sławetny, wspomniany)"
        ),
        "kategoria": "Manifestacja cechmistrza / Dekret o dług trunkowy / Inkwizycja szewska",
        "opis_sprawy": (
            "1) Wzajemna manifestacja Sławetnych Wojciecha Potokowicza cechmistrza starszego i Stanisława Kidacza przeciw Antoniemu Szulcińskiemu i Michałowi Pefsoniakowi o tumult i hałas w cechu oraz pogróżki Franciszkowi Panczykowi. "
            "2) Feria Quarta ante Dominicam Reminiscere [6 III] 1743: Dekret Starozakonnego Mordki Józefowicza obywatela kraśnickiego przeciw Sławetnemu Adamowi Pefsoniakowi o 6 zł 5 gr długu za trunek (nakaz zapłaty 3 zł po niedzieli i 3 zł 5 gr po jarmarku kraśnickim). "
            "3) Feria Sexta ante Dominicam Reminiscere [8 III] 1743: Początek inkwizycji na instancję cechmistrza Wojciecha Potokowicza: 1mus Testis Sławetny Andrzej Jankowicz o robocie na warsztacie, gdy przyszedł pijany Mikołaj Okoń."
        ),
        "kwoty_i_podatki": "6 zł 5 gr (dług za trunek: 3 zł + 3 zł 5 gr)",
        "transkrypcja": (
            "169\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetni Woyciech Potokowicz Cechmistrz starszy kunsztu szewskiego y Stanisław Kidacz remanifestuią się przeciw Uczciwym Antoniemu Szulcińskiemu y Michałowi Pefsoniakowi... iż ciż pomienieni zadali tumult mistrzowi w tym fałsz y w cechu hałas uczynili y pogróżki Franciszkowi Panczykowi zadali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Dominicam Reminiscere pta Anno Dni 1743.\n"
            "W sprawie y Akcyi między Starozakonnym Mordkiem Józefowiczem Obywatelem Kraśnickim Aktorem a Pozwanym Sławetnym Adamem Pefsoniakiem oto ratione przyznanego długu złotych sześciu y groszy pięciu za trunek. Sąd nakazuie pozwanemu ażeby oddał aktorowi po niedzieli przyszłey nazaiutrz złotych trzy, drugie zaś złotych trzy y groszy pięć ażeby pozwany oddał po iarmarku kraśnickim także nazaiutrz.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Reminiscere pta Anno Dni 1743.\n"
            "Na instancyą Sławetnego Woyciecha Potokowicza Cechmistrza kunsztu szewskiego wysłuchana iest inkwizycya:\n"
            "1mus Testis Sławetny Andrzey Jankowicz tacto pectore recognovit iż nas trzech siedziało na warsztacie w ten czas kiedy przyszedł Mikołay Okoń z miasta podpiłym y rzekł..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "348",
        "pagina": "pag. 169v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Andrzej Jankowicz (1mus Testis); Syn Okoniów; Michał Pefsoniak (obwiniony / aktor); Antoni Szulciński (obwiniony / aktor); "
            "Franciszek Panczyk (Uczciwy, 2dus Testis); Wojciech Potokowicz (Sławetny, pozwany); Mikołaj Okoń (wezwany świadek); "
            "Łaskowa (Niewierna, wdowa, aktorka); Maciej Frug (Uczciwy, pozwany)"
        ),
        "kategoria": "Dokończenie inkwizycji / Dylacja szewska / Dekret Łaskowej wdowy vs Frug",
        "opis_sprawy": (
            "1) Dokończenie inkwizycji (syn Okoniów pytał ojca o Michała Pefsoniaka i Antoniego Szulcińskiego; 2dus Testis Uczciwy Franciszek Panczyk). "
            "2) Dylacja do środy w sprawie Antoniego Szulcińskiego i Michała Pefsoniaka przeciw Wojciechowi Potokowiczowi (przypozwanie Mikołaja Okonia). "
            "3) Dekret Niewiernej wdowy Łaskowej przeciw Uczciwemu Maciejowi Frugowi o 15 zł 18 gr długu (odliczone 5 zł za pół korca żyta i 2 zł 12 gr — pozostaje 7 zł 12 gr z 1 zł 12 gr sprzeczki; sąd nakazuje oddać 7 zł bez sprzecznych 1 zł 12 gr, unikając obrazy Pana Boga)."
        ),
        "kwoty_i_podatki": "15 zł 18 gr (dług pierwotny), 5 zł (żyto), 2 zł 12 gr, zasądzone 7 zł",
        "transkrypcja": (
            "169v\n"
            "...syn Okoniów pytał się oyca... odpowiedział że Michał Pefsoniak y Antoni Szulciński którzy mi powiedzieli że nie mieli za co pić aż sobie sprawili sedwołę za poduszki y pili na nie... 2dus Testis Uczciwy Franciszek Panczyk similia recognovit.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwemi Antonim Szulcińskim y Michałem Pefsoniakiem Aktorami a Pozwanym Sławetnym Woyciechem Potokowiczem oto ratione osądzenia aktorów w cechu... Sąd daie dyllacyą do środy blisko przyszłey aby aktorowie do Sądu przypozwali Mikołaia Okonia na wysłuchanie z niego inkwizycyi...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Niewierną Wdową Łaskową Aktorką Sprawy a Pozwanym Uczciwym Macieiem Frugą oto ratione złotych piętnastu y groszy ośmnaście które aktorce pozwany winien iest, na które zł 15 y gr 18 dał aktorce żyta pół korca za zł 5, drudzy powiada że aktorce dał złotych 4 y groszy 24, aktorka nie przyznaie tylko złotych 2 y gr 12... Sąd nakazuie ażeby pozwany oddał złotych siedm przyznanych... odcinaiąc te złotych dwa y gr 12 za sprzeczne w drodze bez unikaiący obrazy Pana Boga... które złotych siedm ma oddać od aktu dzisieyszego za niedziel dwie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "349",
        "pagina": "pag. 170",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Chaja Herszkowa (Niewierna, wdowa, obywatelka kraśnicka, manifestantka); Dawidowa (niewiasta Chai Herszkowej, poszkodowana); "
            "Rochla Szymonowa (Niewierna, pozwana); Córka Rochli Szymonowej (pozwana); "
            "Lewkowa (Niewierna, wdowa, zastawniczka); Wojciech Zakowski (Uczciwy, dłużnik); Szymon Szankiewicz (Sławetny, Wójt, taksator); Krawcy Żydzi (taksatorowie); "
            "Andrzej Boguta (Uczciwy, kwitujący); Wojciech Tokarczyk (Uczciwy, płatnik); Anna Tokarczykowa (małżonka Wojciecha); Stanisław Wolak (Uczciwy, wzm.)"
        ),
        "kategoria": "Manifestacja o pobicie / Taksa fantów Zakowskiego / Kwitacja Andrzeja Boguty",
        "opis_sprawy": (
            "1) Feria Quinta ante Dominicam Oculi [14 III] 1743: Manifestacja Niewiernej Chai Herszkowej wdowy z Dawidową przeciw Niewiernej Rochli Szymonowej i jej córce o pobicie i podrapanie Dawidowej po policzku i palcach. "
            "2) Taksa fantów zastawnych u Niewiernej Lewkowej wdowy za 4 zł szparogu Uczciwego Wojciecha Zakowskiego (kontusz niebieski za 20 zł, sukmana biała za 7 zł; taksowali wójt Szymon Szankiewicz i krawcy Żydzi). "
            "3) Feria Tertia ante Dominicam Passionis [26 III] 1743: Początek kwitacji Uczciwego Andrzeja Boguty z odebrania 40 zł od Uczciwych Wojciecha Tokarczyka i Anny jego małżonki na niwkę Lelaką zastawną (oddanych przez Stanisława Wolaka)."
        ),
        "kwoty_i_podatki": "4 zł (szparóg); 20 zł (kontusz) + 7 zł (sukmana); 40 zł (niwka Lelaka)",
        "transkrypcja": (
            "170\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta ante Dominicam Oculi pta Anno Dni 1743.\n"
            "Przed tymże Urzędem y aktami ninieyszemi personaliter stanąwszy Niewierna Chaia Herszkowa Wdowa Obywatelka Kraśnicka z Dawidową niewiastą swoią z wielkim żalem manifestowali się przeciw Niewierney Rochli Szymonowey y córce iey że ony zapomniawszy boiaźni Bożey y miłości bliźniego pomienioną Dawidową pobiły y razy krwawe zadały na policzku prawym drapów dwa, ieden na dwa członki długi, drugi drap na członek ieden, u ręki prawey na dwóch palcach członki dwa z skóry zbite na co manifestantki maią świadectwo.\n"
            "Sub eodem Actu\n"
            "Taxa kontusza niebieskiego z sznurkiem iedwabnym lubo mało przechodzonego ale we trzech mieyscach na boku y na plecach dziury, u tego kontusza załatane, a trzecia dziura na piersiach otworzona, który oszacowany złotych dwadzieścia; sukmana biała sukna grubego dużo przechodzona iest oszacowana złotych siedm, te fanty u szparóg są Uczciwego Woyciecha Zakowskiego... a zastawne u Niewierney Lewkowey wdowy, te fanty taksowali za... Sławetny Szymon Szankiewicz Wóyt teraz y krawców Żydów czterech, szparóg zł 4.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Tertia ante Dominicam Passionis proxima Anno Dni 1743.\n"
            "Przed tymże Urzędem oboygim przysięgłym kraśnickim personaliter stanąwszy Uczciwy Andrzey Boguta zdrowy będąc na ciele y umyśle nieprzymuszony... wyznał iż odebrał od Uczciwego Woyciecha Tokarczyka y Anny małżonki iego złotych czterdzieści które dał był na niwkę Lelaką zastawioną... Uczciwemu Stanisławowi Wolakowi z których odebrania pomienio-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "350",
        "pagina": "pag. 170v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Andrzej Boguta (kwitujący); Wojciech Tokarczyk (kwitowany); Anna Tokarczykowa (kwitowana); "
            "Konwent Kraśnicki (skarżący); Paweł Bieniek (Uczciwy, pozwany); Jadwiga Bieńkowa (małżonka Pawła, pozwana); "
            "Zofia Paluchowa (zmarła siostra Jadwigi); Jędrzej Korsak (Pracowity, ojczym na Budzyniu); Macocha Zofii na Budzyniu; "
            "Ks. Prepozyt Kraśnicki (przeprosiny); "
            "Pawłowa Tokarczykowa (Uczciwa, wdowa); Córka Pawłowej Tokarczykowej (pobita); Mikołaj Nowaczek (syn, obwiniony); "
            "Szymon Marszałek (Sławetny, Deputat); Andrzej Sadowski (Pisarz)"
        ),
        "kategoria": "Kwitacja / Skarga Konwentu o pochówek pod Figurą / Obdukcja i wizja pniaków",
        "opis_sprawy": (
            "1) Dokończenie kwitacji Andrzeja Boguty dla Wojciecha i Anny Tokarczyków (podpis krzyżem). "
            "2) Feria Quarta ante Dominicam Passionis [27 III] 1743: Skarga Konwentu Kraśnickiego przeciw Uczciwym Pawłowi Bieńkowi i Jadwidze małżonce o pochowanie zmarłej siostry Zofii Paluchowej pod Figurą na Budzyniu bez pozwolenia konwentowego i dworskiego (zmarła u pracowitego Jędrzeja Korsaka ojczyma i macochy na Budzyniu) — nakaz 9 zł na msze św., leżenia krzyżem przez 2 niedziele podczas sumy, przeproszenia ks. Prepozyta i 2 grzywien sądowi. "
            "3) Feria Tertia ante Dominicam Palmarum [2 IV] 1743: Obdukcja córki Uczciwej Pawłowej Tokarczykowej wdowy pobitej w głowę kawałkiem żerdzi przez Mikołaja Nowaczka; początek wizji pniaków z pszczołami przez Szymona Marszałka deputata i Andrzeja Sadowskiego pisarza."
        ),
        "kwoty_i_podatki": "9 zł (na msze święte), 2 grzywny (sądowi)",
        "transkrypcja": (
            "170v\n"
            "...nych małżonków Tokarczyków kwituie na co krzyż iako pisać nieumieiętny na extrakcie położył.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Dominicam Passionis proxima Anno Dni 1743.\n"
            "Przed tenże Urząd oboyg przysięgły kraśnicki wniesiona iest skarga od Konwentu Kraśnickiego przeciw Uczciwemu Pawłowi Bieńkowi y Jadwidze małżonce iego o zmarłą Zofią Paluchową siostrę rodzoną teyże Bieńkowey, która rozchorowawszy się u pomienionych Bieńków małżonków w tey chorobie poszła sama taż nieboszczka swoią mocą do pracowitego Jędrzeia Korsaka oyczyma y macochy swey na Budzyń, tamże u nich pomarła, tamże u nich pochowana pod Figurą bez pozwolenia Konwenckiego y Dworskiego przy którym pochowaniu była pomieniona Bieńkowa... Sąd tedy... nakazuie Pawłowi Bieńkowi y małżonce iego ażeby na msze święte dali złotych dziewięć, taż zaś ponieważ że była pomieniona Bieńkowa być przy tym pochowaniu kostry swey ma krzyżem leżeć podczas sumy przez niedziele dwie y W. IMci Xiędza Proboszcza przeprosić, sądowi zaś ciż Bieńkowie maią dać grzywien dwie.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia ante Dominicam Palmarum pta Anno Dni 1743.\n"
            "Obductio Uczciwey Pawłowey Tokarczykowey Wdowy córki iey która pokazała głowę żerdzi zgniłey kawałkiem przeciętą rana na członków dwa długa któremu poranieniu daie winę synowi Mikołaiowi Nowaczkowi.\n"
            "Sub eodem Actu\n"
            "Wizya pniaków z pszczołami nożem w krach porżniętych na którą wizyą byli deputowani Sławetni Szymon Marszałek Deputat y Andrzey Sadowski Pisarz..."
        ),
        "link_swa": LINK_SWA,
    },
]

merged = part13 + records_part14
out_path = "/home/ubuntu/workspace/Gen/main_data_j31_part14.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(merged, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(merged)} rekordów (skany 1-{len(merged)}).")
