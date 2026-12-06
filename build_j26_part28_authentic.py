#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 28 (skany #676-#700) — Pełna transkrypcja dyplomatyczna Jednostki 26
(fol. 331r-343r, lata 1733 i 1736 — przemieszana składka z 1733 r.).
Tworzy main_data_j26_part28.json na bazie main_data_j26_part27.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part27.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 675, f"Oczekiwano 675 skanów, jest {len(main_data)}"

part28_scans = [
    {
        "nr_skanu": 676,
        "pagina": "fol. 331r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Wawrzyniec Pilaszkiewicz / Wawrzyniec Pilaszkiewicz], [Wojciech Krasny / Woyciech Krasny?], [Szymon Szankiewicz / Szymon Szankiewicz], [Franciszek Kosiołta / Franciszek Kosiolto], [Marcin Rzepka / Marcin Rzepka], [Mikołaj Grzymek / Mikołay Grzymek], [Marcin Koza / Marcina Kozę], [Piotr Wolak / Piotr Wolak], [Bartosz Zdyb / Bartosz Zdyb], [Marcin Cwieka / Marcin Cwieka Stary], [Jan Cwieka / Jan Cwieka], [Błażej Zduncarz / Błazey Zduncarz]",
        "kategoria": "Poręczenie / Protestacja",
        "opis_pozycji": "Cofnięcie chronologiczne w księdze do października 1733 r.: poręczenie Marcina Rzepki i Mikołaja Grzymka za Marcina Kozę wypuszczonego z więzienia (przy wójcie Wawrzyńcu Pilaszkiewiczu, burmistrzach Wojciechu Krasnym? i Szymonie Szankiewiczu oraz ławniku Franciszku Kosiołcie); poniżej protestacja Piotra Wolaka przeciw Bartoszowi Zdybowi o zabranie żyta ze stodoły (świadkowie Marcin Cwieka Stary, Jan Cwieka, Błażej Zduncarz).",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Działo się w Krasniku w Dzień Sobotni po S[w.]\n"
            "Swiętego Łukasza Ewangelisty przy\n"
            "Wawrzyncu Pilaszkiewiczu Woycie Kras[nym?] 1733\n"
            "Sławetnym Szymonie Szankiewiczu B: K:\n"
            "y przy Sław: Franciszku Kosiolto Ławniku\n"
            "Przy tymze Urzędzie y przy tak Wielu Ludzi Staneło dwo[ch]\n"
            "Mężow ieden Marcin Rzepka y Mikołay Grzymek i[mie]\n"
            "nienia wyręczyli Marcina Kozę iako nie będzie nikomu\n"
            "szkodził iako na Zdrowiu tak na Fortunie iako się był\n"
            "wymowił kiedy był Osadzony w Więzieniu ze mnie O\n"
            "sadzaycie dobrze byles cie potym tego nieżałowali\n\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabi\n"
            "nali Jurato Crasnicensi Feria 2da ante Festum\n"
            "Sancti Simonis et Judae 1733 Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy U: Piotr Wolak\n"
            "Solennie protestował przeciw Bartoszowi Zdybiowi ktory to\n"
            "protestant nie bywszy nic winien y grosza iednego, no\n"
            "cnym sposobem do protestantowey Stodoły przyszedłszy Zy\n"
            "ta wyniosł co protestant nie wie silę mogł wyniesc na co\n"
            "protestant ma Swiadectwo Czterech ludzi wiary go\n"
            "dnych Marcina Cwiekę Starego Jana Cwiekę Błazeia\n"
            "Zduncarza y młocka ktory młocił u Jana Cwieki\n"
            "Cisz wszyscy pomienieni szlad zważyli gdyz y na płocie\n"
            "Jego tegosz Bartosza zdybali y po drodze zbierali znosic\n"
            "wsiy od Stodoły protestanta aż do Jego Stodoły"
        ),
    },
    {
        "nr_skanu": 677,
        "pagina": "fol. 331v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Augustyn Piotrowczyk / Augustyn Piotrowczyk], [Józef Latoszowicz / Jozef Latoszowicz], [Andrzej Sadowski / Andrzey Sadowski], [Bartosz Rzadkowski / Bartosz Rzadkowski], [Stanisław Kilianek / Stanisław Kilianek], [Krzysztof Czelepa / Krzysztof Czelepa?], [Paweł Jędrzej / Pawłowa Jędrzeiowa?]",
        "kategoria": "Wizja / Dekret",
        "opis_pozycji": "Wizja zdechłej świni (samicy) Augustyna Piotrowczyka z 1733 r., oglądanej przez deputowanych Józefa Latoszowicza, Andrzeja Sadowskiego i Bartosza Rzadkowskiego (brak śladów pogryzienia przez psa Stanisława Kilianka); poniżej początek sprawy Krzysztofa Czelepy przeciw Pawłowej Jędrzejowej o krowy pasane za 2 zł i bezprawne zajęcie krowy.",
        "kwoty": "2 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Advocatiali et Sca\n"
            "binali Jurato Crasnicensi Feria 6ta post Festum\n"
            "Sanctorum Simonis et Judae Apostolorum 1733\n"
            "Visia Samicy alias Swini zdechłey do ktorey Samicy wypro\n"
            "wadził Ucciwy Augustyn Piotrowczyk z Urzędu depu\n"
            "towanych Sław: Jozefa Latoszowicza Andrzeia Sadowskiego\n"
            "Ucciwego Bartosza Rzadkowskiego ktorzy z szedszy\n"
            "na Grunt pomienionego Augustyna widzieli Swinię ale\n"
            "ziakiey miey zdechłey na Wszystkie boki przewracali oglądali Uszy\n"
            "nogi y boki na ten czas oglądawszy ta Swinia niemiała\n"
            "żadnych razow pokąsanych tak na Uszach na bokach\n"
            "tudziesz y na Udach Co zadał U: Stanisław Kilianek\n"
            "U: Augustynowi Piotrowczykowi ze iakoby miał pies pokąsac\n"
            "ale żadnych razow niebyło pokąsanych\n\n"
            "Actum Crasnicy Coram Officio Advocatiali et Sca\n"
            "binali Jurato Crasnicensi Feria Quarta post Fe\n"
            "stum Omnium Sanctorum 1733 Anno\n"
            "W sprawie y Akcyi między U: Krzysztofem Czelepą [Czeleiem?] Aktorem\n"
            "a Pozwaną Pawłową Jędrzeiową ato ratione krow pasania 2\n"
            "od ktorych Aktor niezapłacił według Ugody ktory miał\n"
            "dac od tych krow Zło: dwa pozwana zas nieupominaiąc\n"
            "się o zapłatę Aktorowi, krowę prawie kradzionym sposo\n"
            "bem pozwana wzięła o ktorą krowę był frasobliwy m Aktor\n"
            "y szukał iako swoiey zguby a w Sąsiedztwie będąc niepo\n"
            "wiedziała pozwana ze iest umnie za pasanie zaięta"
        ),
    },
    {
        "nr_skanu": 678,
        "pagina": "fol. 332r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Wawrzyniec Jarząbek / Wawrzyniec Jarzębek], [Jan Cwieka / Jan Cwieka], [Wojciech Żbikowski / Woyciech Zbikowski], [Bartosz Zdyb / Bartosz Zdyb], [Maciej Pasierb / Maciey Pasierb Wilczyński], [Tomasz Szymański / Thomasz Szymanski Młynarz], [Grzegorz Rycerz / Grzegorz Rycerz], [Jan Malec / Jan Malec], [Wawrzyniec Bartoszek / Wawrzyniec Bartoszek]",
        "kategoria": "Dekret / Dylacja / Protestacja",
        "opis_pozycji": "Powrót do września 1736 r.: dokończenie dekretu między Tokarczykową a Młynarką Grzebienną z #675 (po 1 grzywnie i 1 dzień i noc więzienia); dylacja w sprawie Wawrzyńca Jarząbka przeciw Janowi Cwiece i Wojciechowi Żbikowskiemu o wytratowane proso (świadkowie Bartosz Zdyb i Maciej Pasierb Wilczyński); protestacja Tomasza Szymańskiego młynarza podmiejskiego przeciw Grzegorzowi Rycerzowi o nocne najście młyna i ciężkie pobicie czeladnika Jana Malca oraz pracowitego Wawrzyńca Bartoszka ze wsi Stróży.",
        "kwoty": "1 grzywna stronie, 1 grzywna sądowi, 6 grzywien (zakład)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "mi Sprawy wyrozumiawszy nakazuie pozwany lubo po [zaczętej?]\n"
            "w złała y szkalowała przed ludzmi y publice przy Swiadectwie w Oczy\n"
            "beształa iako z swiadectwa pokazało się na Aktorkę ktorym swia\n"
            "dectwem powinna była pozwana oswiadczyc anie bic się między\n"
            "sobą za co ma dac Aktorce Grzywnę iedną y koszta prawne wrucic\n"
            "Sądowi Grzywnę iedną y więzienia dzien y noc siedziec po wysciu\n"
            "z więzienia aby się publice przy ludziach przeprosiły a napotym\n"
            "Ktora by Strona przeciwko sobie co miała mowic albo besztac lub\n"
            "łaiać za słusznym dowiedzeniem się ma dac Grzywien Szesc poło\n"
            "wę Stronie drugą połowę Sądowi y Więzienia za kłotkę Tydzień\n"
            "siedziec\n\n"
            "Actum Crasnicy Coram Officio Consulari Die Sabbathi post\n"
            "Festum Exaltationis Sanctae Crucis Proxima 1736 Anno\n"
            "W sprawie y Akcyi między Ucciwym Wawrzyncem Jarzębkiem Aktorem\n"
            "a Pozwanym Ucciwym Janem Cwieką y Woyciechem Zbikowskim ato ratione Prosa pościkanego\n"
            "y potretowanego Sąd między Stronami daie dyllacyi do Poniedziałku blisko\n"
            "przyszłego aby bez pozwow pozwani Stawali pod temi terminami Aktor\n"
            "zas ma Swiadkow Stawic to iest Ucciwych Bartosza Zdybia y Macie\n"
            "ia Pasierba Wilczynskiego\n\n"
            "Actum Crasnicy Coram Officio Consulari Feria\n"
            "Secunda ante Festum Sancti Mathaei Aposto:\n"
            "1736 Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Ucciwy Thomasz Szy\n"
            "manski Młynarz Podmieyski Solennie protestował się przeciw Ucci\n"
            "wemu Grzegorzowi Rycerzowi iż On zapomniawszy boiazni Bozey y\n"
            "miłosci blizniego bez dania Okazyi nocnym sposobem naszedłszy\n"
            "do Młyna Czeladnika Imieniem Jana Malca zbili pomieniony\n"
            "Rycerz y z pracowitym Wawrzyncem Bartoszkie[m] ze wsi Struży kto\n"
            "remu to Obductantowi Janowi Malcowi takowe razy pozadawali\n"
            "naprzod brew prawa pod kulakę przecięta rany na członeku Oko le\n"
            "we sinie podbite y Krwią zaszłe, Jagoda lewa do Krwi z Skury\n"
            "zbita ranka na paznogcie y policzek także z Skury zbity"
        ),
    },
    {
        "nr_skanu": 679,
        "pagina": "fol. 332v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Grzegorz Rycerz / Grzegorz Rycerz], [Wawrzyniec Jarząbek / Wawrzyniec Jarzębek], [Maryasz Wilczek / Maryasz Wilczek], [Wojciech Cwieka / Woyciech Cwieki syn], [Bartosz Zdyb / Bartosz Zdyb], [Jan Cwieka / Jan Cwieka], [Wojciech Żbikowski / Woyciech Zbikowski], [Szymon Marszałek / Szymon Marszałek], [Andrzej Zdybiowicz / Andrzey Zdybiowicz], [Józef Latoszowicz / Jozef Latoszowic], [Franciszek Kosiołta / Franciszek Kosiolto], [Paweł Biegaj / Paweł Biegay], [Mikołaj Biegaj / Mikołay Biegay]",
        "kategoria": "Protestacja / Inkwizycja / Dekret / Wizja",
        "opis_pozycji": "Dokończenie protestacji o pobicie czeladnika i zwalenie czapki w popiół przez Grzegorza Rycerza; zeznanie Maryasza Wilczka przeciw synowi Wojciecha Cwieki o żęcie prosa; dekret w sprawie Wawrzyńca Jarząbka z Janem Cwieką i Wojciechem Żbikowskim o szkodę w prosie (po 3 części Cwieka i 4. część Żbikowski, po 2 grzywny); poniżej wizja szkody w owsie na Górach na Sławisku (oglądali Szymon Marszałek, Andrzej Zdybiowicz, Józef Latoszowicz, Franciszek Kosiołto — szacunek półtora korca, obwinieni Paweł i Mikołaj Biegajowie oraz Kowal).",
        "kwoty": "2 grzywny (Cwieka), 2 grzywny sądowi, 1 grzywna sądowi (Żbikowski)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "na Głowie ucho nie te lubo rany na[d]\n"
            "żgiw było rożne biię Obducenta ktory broniąc s[ię]\n"
            "pomieniony saluis auribus ... wziąwszy w...\n"
            "O co protest. iterum atq[ue] iterum protestował się przeciw Grzeg[orzowi]\n"
            "Rycerzowi ze Czapkę niedawno kupioną w niwecz w popiele zme[czał]\n"
            "zwałował\n\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Ucciwego Wawrzynca Jarzębka wysłuchana iest In[kwi]\n"
            "zycyia Ktorey Inkwizycyi iest tenor takowy\n"
            "Ucciwy Maryasz Wilczek zeznał ze Tatarkę swą siekąc widział[em]\n"
            "co Woyciecha Cwiekow Syn usieknął kilkanascie kistek prosa\n"
            "Grzywacza leśnego alem tylko raz ieden widział y tem Słowa\n"
            "wiedział przed Bartoszem Zdybiem ktory idąc na Miasto to\n"
            "na mnie wyczerpnął\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Ucciwym Wawrzyncem Jarzębkiem Aktore[m]\n"
            "a Pozwanym Ucciwym Janem Cwieką y Woyciechem Zbikowsk[im]\n"
            "ato ratione Prosa Jerzy Kanego w ktorym prosie uznano szkody\n"
            "Cwiece lubo była znaczniejsza Szkoda w tym prosie ale uważając na to ze i[uż]\n"
            "to bydło poszarpało y podeptało Sąd między Stronami Sprawy wyro\n"
            "zumiawszy y Szkodę w tym prosie tudziesz z Inkwizycyi wyrozu\n"
            "miawszy nakazuie aby pozwany Jan Cwieka za Syna swego pr[zez]\n"
            "Trzy Czesci Cwierci to iest trzy Szanki a Czwartą Częsc Zbi[ko]\n"
            "wski Aktorowi aby dali za Koszta Prawne y Omieszkania ma\n"
            "dac Jan Cwieka Grzywien dwie Aktorowi y Więzienia dwa\n"
            "Dni siedziec Sądowi Grzywien dwie z Więzienia wynisc nie\n"
            "ma poko się niezgodzi albo uspokoi iako Aktora tudziesz\n"
            "y Sąd a po wysciu ma przeprosic Aktora y Zbikowski ma\n"
            "więzienia dzień siedziec y Sądowi Grzywnę iedną ma dac\n\n"
            "Sub Eodem Actu\n"
            "Visia Szkody w Owsie na Gorach na Sławisku Ktorzy szkody uz[na]\n"
            "li Sławetni Mężowie Szymon Marszałek Andrzey Zdybiowicz Bur[mi]\n"
            "strze Jozef Latoszowic Franciszek Kosiolto korcy półtora\n"
            "Ktorey szkodzie daie Winę Ucciwy Paweł Biegay, Gr[ze]\n"
            "gorzowi Kowalowi y Mikołaiowi Biegaiowi y innym\n"
            "ktorych Uszy będą za zieloną drogą Oglądali Cisz Sław: Mężowie"
        ),
    },
    {
        "nr_skanu": 680,
        "pagina": "fol. 333r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Marcin Koza / Marcina Syna Swego], [Wawrzyniec Koza / Wawrzyniec Koza], [Katarzyna Kozina / Katarzyna Kozina], [Wojciech Koza / Woyciech Koza], [Jan Borzęcki / Jan Borzęcki Administrator], [Antoni Latoszowicz / Antoniego Latoszowicza], [Jakub Wietrzycki / Jakuba Wietrzyckiego?], [Katarzyna Boroniówna / Katarzyna Boroniowna], [Jan Chudzik / Jana Chudzika], [Antoni Kamieński / Antoniemu Kamienskiemu]",
        "kategoria": "Poręczenie / Obdukcja / Intromisja",
        "opis_pozycji": "Kolejna wszyta karta z 1733 r.: poręczenie rodziców Wawrzyńca i Katarzyny Kozów oraz Wojciecha Kozy za syna Marcina wypuszczonego z więzienia (w obecności Jana Borzęckiego administratora klucza kraśnickiego); obdukcja syna Antoniego Latoszowicza zranionego kamieniem w rękę przez Jakuba Wietrzyckiego(?); początek intromisji chlewka i ogródka sprzedanego przez Katarzynę Boroniównę wdowę po Janie Chudziku małżonkom Antoniemu i Zofii Kamieńskim.",
        "kwoty": "brak (w części intromisji na kolejnej karcie)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "... przedawała ... Syna Swego Ma[r]\n"
            "cina Koza z Małżonką Swoią y z synem Woycieche[m]\n"
            "Osadzonego z Więzienia wyręczaią ... gdyby się [co]\n"
            "odezwał do tego Sutora do Sprawy tegosz Marcina Syna Swe[go]\n"
            "deklaruią y Według możności uspokoic Stronę żeby się Od\n"
            "zwał uspokoic Na co dla lepszey Wagi y wiary dania przy\n"
            "praesencyi JMci Pana Jana Borzęckiego Administratora\n"
            "Klucza Krasnickiego Tudziesz przy Obecnym przysię\n"
            "głym Krasnickim iako pisac nie umieiącemi Swemi rękami Wła\n"
            "snemi Znaki Krzyża Sw: położyli\n"
            "Wawrzyniec Koza (+)\n"
            "Katarzyna Kozina (+)\n"
            "Woyciech Koza (+)\n\n"
            "Sub Eodem Actu\n"
            "Obductio Syna Ucciwego Antoniego Latoszowicza w Gło\n"
            "wę kamieniem poranionego na lewey Stronie ktora rana była\n"
            "na paznogiecz mały Ktoremu poranieniu daie Winę Jakub[o]\n"
            "wi Wietrzyckiemu bez dania Okazyi y krwią był zbroczon[y]\n\n"
            "Actum Crasnicij Coram Officio Composito Jurato Cras\n"
            "nicensi Feria 4ta ante Festum Sancti Stanislai\n"
            "Episcopi 1733 Anno\n"
            "Intromissya Chlewka przedanego ku[p]nego Chliwek iest to ku sz[a]\n"
            "Ktory to Chliwek przedała Ucciwa Katarzyna Boroniowna\n"
            "quondam Ucciwego Jana Chudzika Małżonka ktory Chliwek\n"
            "przedała Ucciwemu Antoniemu Kamienskiemu y Zofii"
        ),
    },
    {
        "nr_skanu": 681,
        "pagina": "fol. 333v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Antoni Kamieński / Kamienski], [Katarzyna Boroniówna / Boroniowna], [Szymon Szankiewicz / Szymon Szankiewicz], [Adam Wilczyński / Adam Wilczynski], [Wojciech Tokarz / Woyciech Tokarz], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Gawlik / Andrzey Gawlik], [Łukaszewicz / Łukaszewiczowa?]",
        "kategoria": "Intromisja / Taksa",
        "opis_pozycji": "Dokończenie intromisji chlewka i ogródka (22 łokcie wzdłuż, 10 wszerz pod Górą Lipską) za 20 zł (obecni: Szymon Szankiewicz, Adam Wilczyński burmistrzowie, Wojciech Tokarz ławnik, Andrzej Sadowski pisarz, Andrzej Gawlik sługa miejski); taksa żupana soledynowego (10 zł 15 gr), kożucha białego u wdowy Łukaszewiczowej (8 zł), półgarncówki cynowej (2 zł 15 gr) i spódnicy zielonej (3 zł) z maja 1733 r.",
        "kwoty": "20 zł (chliwek), 10 zł 15 gr (żupan), 8 zł (kożuch), 2 zł 15 gr (cyna), 3 zł (spódnica)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Kamienskiey przedała pomieniona Boroniowna ...\n"
            "ktorych y z kossztami za Złotych Nro 20, Ktorego Chliwka y\n"
            "tego co Urząd przypuscił Ogrodka wzdłuż łokci\n"
            "Nro 22 wszerz pod Gorę Lipską iako miedza Swiadczy ło\n"
            "kci Nro 10 a inquantum by się mieli budowac pomienio\n"
            "ni Małżonkowie maią dac znac Urzędowi aby prz[y]\n"
            "cieci założone były według palow przy Urzędzie zab[i]\n"
            "tych Na ktorey Intromissyi byli Sławetni Mężowie Szy\n"
            "mon Szankiewicz Adam Wilczynski B: K: Woyciech\n"
            "Tokarz Ławnik, Andrzey Sadowski Pisarz ktorzy\n"
            "według Prawa Maydeburskiego pod Zieloną ruzgą przez\n"
            "Opatrznego Andrzeia Gawlika Sługę Mieyskiego po tr[zy]\n"
            "kroc Obwoławszy Oddali\n\n"
            "Sub Eodem Actu\n"
            "Taxa Żupana Soledynowego mało przechodzonego z sznur\n"
            "kiem Czerwonym płutnem nowym Konopnym podszytym Ktory\n"
            "Żupan Otaxowany Ten Żupan Stefaniakow z ... Staro\n"
            "Zło: Nro 10/15 Kożuch Biały u w\n"
            "dowy Łukaszewicowey y spodnice Zł: Zieloną tudziesz ...\n"
            "półgarncową Cynową Cyny podług Kozucha taxa\n"
            "zło: Osm Flaszy Cyno zło: 2/15 Spodnicy Zielo[ney]\n"
            "bardzo zdezelowaney y Sukna podłego taxa tey Zło: Nro 3\n\n"
            "Actum Crasnicy Coram Officio Composito Jurato\n"
            "Crasnicensi Die Sabbathi in Crastino post\n"
            "Festum Sancti Stanislai Proxima 1733 Ano"
        ),
    },
    {
        "nr_skanu": 682,
        "pagina": "fol. 334r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Jakub Bielecki / Jakub Bielecki], [Mikołaj Biegajczyk / Mikołay Biegayczyk], [Stanisław Wilczek / Stanisław Wilczek Młynarz], [Marcin Latoszowicz / Marcin Latoszowicz Winiarz]",
        "kategoria": "Dekret / Obdukcja",
        "opis_pozycji": "Wyrok w sprawie Jakuba Bieleckiego z żoną przeciw Mikołajowi Biegajczykowi o pasierbicę daną na służbę (24 gr za częstowanie żony, 24 gr sądowi, więzienie za obdzieranie z kożuchów, wydanie chust i zakład 10 grzywien); poniżej obdukcja młynarza podmiejskiego Stanisława Wilczka i jego żony po bójce z Marcinem Latoszowiczem winiarzem (spuchnięty nos, podbite oczy, wybite zęby/znaki).",
        "kwoty": "24 gr, 24 gr, 10 grzywien (zakład)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "W sprawie y Akcyi między Ucciwym Jakubem Bieleckim y Ma[ł]\n"
            "żonką Jego Aktorami a Pozwanym Ucciwym Mikołaiem\n"
            "Biegayczykiem ato ratione Pasierbicy Aktorowey ktorą\n"
            "do pozwanego dali na Służbę od God przez Niedziel pię[c]\n"
            "służyła u pozwanego a potym ią Odebrali nazad Za Sławo[m]\n"
            "Mikołaia Biegayczyka Sąd nakazuie aby dał Jakub Biele\n"
            "cki Mikołaiowi Biegayczykowi za Częstowanie Jego Mał\n"
            "żonki gr 24 Sądowi drugie 24 za to zas ze się Ważył\n"
            "bez Sądu obdzierac z kożuchow iako z Inkwizycyi poka\n"
            "zało będąc pijanym pomieniony Jakub Bielecki zato\n"
            "ma isc na Więzienie z ktorego wyszedłszy ma publiczną\n"
            "Deprekacyą uczynic przy Urzędzie Ucciwy zas Mikołay\n"
            "Biegayczyk aby te Chusty Wydał Jakubowi Bieleckiemu\n"
            "od tych Czas aby ieden do drugiego żadney Okazyi do\n"
            "złego Słowa niemieli pod Zakładem Grzywien 10 y Więzie\n"
            "nia tydzień siedziec ktoraby Strona Stronie Okazyą\n"
            "dac miała\n\n"
            "Actum Crasnicy Coram Officio Composito Ju\n"
            "rato Crasnicensi Feria 2da ante Festum\n"
            "Ascensionis Christi 1733\n"
            "Obductio Ucciwego Stanisława Wilczka Młynarza pod\n"
            "mieyskiego y Małżonki Jego ktorzy takowe pokazali razy\n"
            "naprzod Obducent pokazał ząb naprzodzie wpół złoma\n"
            "ny y Nos Spuchły y zkrwawiony y na plecy uskarżał\n"
            "ze był bity ale siniakow niepokazał ktorem pobiciu\n"
            "daie Winę U: Marcinowi Latoszowiczowi Winiarzowi\n"
            "Małżonka zas Obductanta nad prawym Okiem blisko\n"
            "Oka stłuczoną Głowę pokazała iakoby napuchłą s..."
        ),
    },
    {
        "nr_skanu": 683,
        "pagina": "fol. 334v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Piotrowa Poskowiczowa / Piotrowa Poskowiczowa], [Stanisław Wilczek / Stanisław Wilczek Młynarz], [Grzegorz Rycerz / Grzegorz Rycerz], [Marcin Latoszowicz / Marcin Latoszowic], [Wojciech Żakowski / Woyciech Zakowski], [Bartosz Rzadkowski / Bartosz Rzadkowski], [Wojciech Michoń / Woyciech Michon]",
        "kategoria": "Obdukcja / Inkwizycja",
        "opis_pozycji": "Dokończenie obdukcji żony Stanisława Wilczka pobitej przez Piotrową Poskowiczową w Bramie i na drodze publicznej; zeznania świadków z instancji Stanisława Wilczka: cechmistrza kowalskiego Grzegorza Rycerza, Wojciecha Żakowskiego (o uderzeniu przez Marcina Latoszowicza za oknem i rozwadzeniu przez Bartosza Rzadkowskiego) oraz Wojciecha Michonia (o wywabianiu na pojedynek pod Winiarnię).",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "nioną Oko prawe blisko Nosa sinie y krwią zaszłe tudziesz\n"
            "y lewe oko także sinie y krwią zaszłe y Nos napuchły od ktorego\n"
            "pobicia Głowy Oczow y Twarz zapuchła y plecy Uszknite\n"
            "zgiłę obite temu pobiciu daie Winę U: Piotrowey Poskowi\n"
            "czowey po dwa razy raz w Bramie a drugi raz na drodze\n"
            "publiczney zastąpiwszy biła\n\n"
            "Sub Eodem Actu\n"
            "Na instancyą Ucciwego Stanisława Wilczka Wysłuchana\n"
            "iest Inkwizycyia naprzod Sław. Grzegorz Rycerz Cechmistrz\n"
            "kowalski zeznał zem widział co Uderzył Marcin Lato\n"
            "szowic wgębę pomienionego Młynarza ale powiedział ze\n"
            "niewiem z kąd początek tey Okazyi Drugi zas U: Woyciech\n"
            "Zakowski to zeznał ze Bartosz Rzadkowski zawołał po[d]\n"
            "Okno co dał wgębę Młynarzowi Marcin Latoszowic zatem\n"
            "wybiegł y rozwadził ich\n\n"
            "Actum Crasnicy Coram Officio Composito Jurato\n"
            "Crasnicensi Feria 3tia ante Festum Ascensio\n"
            "nis Christi 1733 Anno\n"
            "Na instancyą Ucciwego Stanisława Wilczka Młynarza wysłu\n"
            "chana iest Inkwizycyia Ucciwy Woyciech Michon tacto pecto\n"
            "re recognovit Iż ia to słyszałem ze wywabiał Marcin Latoszo\n"
            "wic na poiedynek Młynarza bit wtedy krzyk y wołał puy[dz]\n"
            "do mnie na poiedynek Młynarz siedział pod Winiarnią z[a]\n"
            "ną a Latoszowicz pod Winiarnią gdzie Winiarzyn iest\n"
            "ale się ieden do drugiego nierwał ani nieposzedł y przy mo\n"
            "ich Oczach Młynarz poszedł do domu a Marcin także\n"
            "do Winiarni"
        ),
    },
    {
        "nr_skanu": 684,
        "pagina": "fol. 335r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Bartosz Rzadkowski / Bartosz Rzadkowski], [Marcin Latoszowicz / Marcin Latoszowic], [Stanisław Wilczek / Stanisław Wilczek Młynarz], [Maryasz Fruga / Maryasz Fruga], [Wojciech Żakowski / Woyciech Zakowski]",
        "kategoria": "Inkwizycja / Dekret",
        "opis_pozycji": "Dokończenie zeznań świadków w sprawie bójki w Bramie Kraśnickiej: Bartosz Rzadkowski (o bójce Maryasza i Marcina Latoszowiczów z Młynarką) oraz Maryasz Fruga (o wyprowadzeniu pijanego Latoszowicza ze Stróżskiego i trzymaniu go między nogami przez Wojciecha Żakowskiego, gdy Młynarz trzymał go za czuprynę); początek wyroku sądu między Stanisławem Wilczkiem a Marcinem Latoszowiczem.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Sub Eodem Actu\n"
            "U: Bartosz Rzadkowski tacto pectore zeznał zem widział co trasn[ął]\n"
            "wgębę Marcin Latoszowic Młynarza ale iescze nie był od tego\n"
            "Uderzenia zkrwawionym w tym Chałasie niewiem ktory go drugi\n"
            "raz uderzył y zkrwawił Młynarza ale y powtornie zeznaię ze nie\n"
            "wiem kto tylkom Młynarza widział zkrwawionego y tom wi\n"
            "dział ze Obodwa Maryasz y Marcin Latoszowicowie Młynark[ę]\n"
            "rozczepili y poniewirali ią co ia broniąc Maryasz mnie Latoszowic\n"
            "uderzył a Ja Jemu tez Oddał\n\n"
            "Sub Eodem Actu\n"
            "Ucciwy Maryasz Fruga tacto pectore recognovit Iż lubo będąc\n"
            "uderzonym wgębę od Marcina Latoszowicza ale widząc Jego pod\n"
            "pitym nie mscilem się mowiąc sam do siebie ze się upomnię Jemu\n"
            "nazaiutrz y wyprowadziłem Jego ze Stružskiego za kark wziąwszy\n"
            "y wyprowadziłem z Izby do Sieni Oco Młynarza nieprosił aby\n"
            "się upominał za mnie w Bramie tom widział ze Ucciwy Woy\n"
            "ciech Zakowski trzymał Marcina Latoszowicza między noga\n"
            "mi na ziemi leżącego a Młynarz trzymał go za Czuprynę\n"
            "za przysięgą ledwosmy z tymże Zakowskim Młynarzowi od\n"
            "Czupryny ręce oddarli y widziałem obudwu zkrwawionych\n"
            "tako Młynarza iako y Latoszowicza y tom Widział ze roz\n"
            "czepioną była Matka Latoszowiczowa a Młynarka miała\n"
            "podwikę na głowie\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Ucciwym Stanisławem Wilczkiem Mły\n"
            "narzem Aktorem a Pozwanym Ucciwym Marcinem Latoszo\n"
            "wicem ato ratione pobicia się między sobą w Bramie Kra\n"
            "snickiey iako się z Inkwizycyi pokazało ze się bili y poderwa\n"
            "wili Sąd Ninieyszy nakazuie aby pozwany Marcin Latoszo"
        ),
    },
    {
        "nr_skanu": 685,
        "pagina": "fol. 335v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Marcin Latoszowicz / Marcin Latoszowic], [Stanisław Wilczek / Stanisław Wilczek], [Maryasz Fruga / Maryasz Fruga], [Jan Morel / Jan Morel], [Michał Grymuza / Michał Grymuza], [Stanisław Kidacki / Stanisław Kidacki], [Józef Latoszowicz / Jozef Latoszowic], [Szymon Dudkowicz / Szymon Dudkowicz], [Jan Chodziejowski / Jan Chodziejowski]",
        "kategoria": "Dekret / Apelacja / Manifestacja",
        "opis_pozycji": "Dokończenie dekretu przeciw Marcinowi Latoszowiczowi (3 grzywny aktorowi za wybicie zęba, 3 grzywny sądowi, 3 dni więzienia, przeprosiny; apelacja aktora do ekonoma); poniżej adnotacja z sesji po św. Wojciechu 1733 r., że gdy Stanisław Wilczek przyszedł z sześcioma świadkami (Janem Morelem, Michałem Grymuzą, Stanisławem Kidackim, Józefem Latoszowiczem, Szymonem Dudkowiczem i Janem Chodziejowskim) po przeprosiny, pijany Latoszowicz odmówił i zagroził pozwem w Trybunale.",
        "kwoty": "3 grzywny aktorowi, 3 grzywny sądowi",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "wic dał Grzywien Trzy Aktorowi za Jego Wybicie Zębu y krwa[we]\n"
            "Ciekienia z gęby y z Nossa, ktoremu pobiciu y Chałasowi winien\n"
            "pozwany ze będąc pijanym Aktora naszedłszy na Gospodę lubo\n"
            "niedał Aktorowi Okazyi ale przy Oczach Aktorowych da[ł]\n"
            "wgębę Maryaszowi Frudze z czego się Okazya wszczęła\n"
            "nie tylko w Bramie ale y kto inszy dla tey Sprawy pokaleczon[y]\n"
            "Żonę Aktora Więc Sąd z powtore przykazuje aby Aktorowi\n"
            "te trzy Grzywny oddał Sądowi drugie y Więzienia 3 d[ni]\n"
            "siedziec z ktorego niewynidzie poko iak Sąd tak Stronę u[spo]\n"
            "koi albo się zaręczy iako Odda te Grzywny po Wysciu za[s]\n"
            "z Więzienia aby deprekacyą uczynił Aktorowi w domu Je[go]\n"
            "tym Dekretem Strona Aktorowa niekontentowała się ale sobie ap\n"
            "pellowała do Wielmoznego JMci Pana Ekonoma\n\n"
            "Sub Eodem Actu\n"
            "Według Dekretu naznaczonego Sub Actu Feria 6ta post Festum\n"
            "Sancti Adalberti Proxima 1733 Ano chciał uczynic depred[a]\n"
            "cyą godnemi ludzmi Szescią To iest Sław: Janem Morelem Ław[n.]\n"
            "Michał Grymuza, Stanisław Kidacki Jozef Latoszowic S[zy]\n"
            "mon Dudkowicz y Marcin Latoszowic ktory Gorzałkę pija[ąc]\n"
            "Jan Chodziejowski y przeprosic tym ludziom niedał ale od\n"
            "grażał ze Ja się będę pozywał z Urzędem w Trybunale"
        ),
    },
    {
        "nr_skanu": 686,
        "pagina": "fol. 336r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Wojciech Wilczyński / Woyciech Wilczynski], [Jan Jazdzyk / Jazdzyk], [Michał Grymuza / Michał Grymuza], [Mikołajowa Okuniowa / Mikołaiowa Okuniowa], [Andrzejowa Jankowiczowa / Jędrzeiowa Jankowiczowa], [Andrzej Jankowicz / Andrzey Jankowicz]",
        "kategoria": "Dekret / Inkwizycja",
        "opis_pozycji": "Wyrok w sprawie między Wojciechem Wilczyńskim a Janem Jazdzykiem i Głowacką o najem i zaoranie stajka na tatarkę oraz czynsz na św. Michał; inkwizycja z instancji Michała Grymuzy o kłótnię o 2 grosze między piekarką/psuiową a Mikołajową Okuniową i Jędrzejową Jankowiczową ('żebym ci lubom ręce za Jędrzejową Jankowiczową, gdybym ich miała to bym ci ich do wory'); początek sprawy Andrzeja Jankowicza przeciw Michałowi Grymuzie.",
        "kwoty": "2 grosze",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "na Miskę Kępinską, co Ona pusciła przed Kontraktem Ucciwemu\n"
            "Woyciechowi Wilczynskiemu Stayko Chłopom z chodzących ktore po\n"
            "kładał Wilczynski na tatarkę Sąd między Stronami zwazywszy\n"
            "Kontrowersyą nakazuie aby Wilczynski iako z Orał y popokła[dał]\n"
            "dał aby zasiał a inquantum iakiey pracy podiął Jazdzyk\n"
            "ma mu Wilczynski nagrodzic a ponieważ już dał Ja\n"
            "zdzyk Aktorowi trzy Głowackiey ma się tym Staykiem\n"
            "kontentowac co Obiecał dac Jazdzyk na Swięty Jan już Odda\n"
            "wac niema aż na Sw: Michał ponieważ Głowacka między\n"
            "niemi kłotni narobiła do Tatawryska Woyciecha Wilczy\n"
            "nski Interessowac się niema tylko Jazdzyk y to z takiey kon\n"
            "dycyą poko nie odda według umowy Głowackiey y Czynsz\n"
            "ma Oddac Wilczynski czynsz Jazdzykowi silę między\n"
            "niemi będzie uważać\n\n"
            "Actum Crasnicij Coram Officio Composito Jurato Cra\n"
            "snicensi Feria 6ta ante Pentecostes 1733 Anno\n"
            "Na instancyą Sławetnego Michała Grymuzy Wysłuchana iest In\n"
            "kwizycyia że niemaiąfszy grosza y iednego chciała kupic łata\n"
            "ruchu a potym psujowa iey zborgowała ale przyręczyła\n"
            "Mikołaiowa Okuniowa Co tych dwoch groszy niechciała\n"
            "oddac aż Mikołaiowa Okuniowa rzekła do psujowey na to\n"
            "ich Wołania żebym ci lubom ręce za Jędrzeiową Jan\n"
            "kowiczową gdybym Ich miała to bym ci Ich do wory w\n"
            "szła za Jey takowe znieważanie Z kąd się wsczeła Oka\n"
            "zya między Michałowq Grymuziną y Andrzeiową Jan\n"
            "kowiczową\n\n"
            "Sub Eodem Actu\n"
            "W tey Sprawie y Akcyi między Ucciwym Jędrzeiem Jan"
        ),
    },
    {
        "nr_skanu": 687,
        "pagina": "fol. 336v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Andrzej Jankowicz / Jędrzey Jankowicz], [Michał Grymuza / Michał Grymuza], [Marcinowa Okuniowa / Marcinowa Okuniowa], [Kazimierz Barankowicz / Kazimirz Barankowicz], [Jan Kępa / Jan Kępa], [Maryasz Fruga / Maryasz Fruga], [Marcin Panka / Marcin Panka], [Tomasz Zdyb / Thomasz Zdyb], [Adam Wilczyński / Adam Wilczynski], [Stanisław Wilczyński / Stanisław Wilczynski]",
        "kategoria": "Dylacja / Intromisja",
        "opis_pozycji": "Dylacja w sprawie Andrzeja Jankowicza przeciw Michałowi Grymuzie i żonie (świadek Marcinowa Okuniowa); dylacja w sprawie Kazimierza Barankowicza przeciw Janowi Kępie o żyto zebrane bez opowiedzenia; intromisja ogródka Maryaszowi Frudze (przy Marcinie Pance, zeznań Tomasza Zdybia i Adama Wilczyńskiego o starym pastwisku) oraz wymierzenie łokci ziemi od kotła zabitego dla Maryasza Frugi (19 i 20 łokci) i Stanisława Wilczyńskiego.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "kowiczem a Pozwanym Sławetnym Michałem Grymuzą y Małżonką\n"
            "Jego ato ratione poswarow między sobą w tey sprawie daie się dy\n"
            "llacyi do Piątku blisko przyszłego aby Marcinową Okuniową\n"
            "stawił na Swiadectwo pod temisz terminami aby bez pozwow\n"
            "Stawali a przez Swięta aby żadnych Chałasow niebyło\n\n"
            "Sub Eodem Actu\n"
            "Daie się dyllacya do Piątku blisko przyszłego aby U: Kazimirz\n"
            "Barankowicz y Ucciwy Jan Kępa Swiadectwo stawili Strony\n"
            "Żyta zebranego z pola iako się pokazało na Jana Kępę że\n"
            "zebrał bez opowiedzenia\n\n"
            "Sub Eodem Actu\n"
            "Intromissya Ucciwego Maryasza Frugi na Ogrodek Dzierła\n"
            "czykows... wedle drogi leżącego a między U: Marcina Panki a któ\n"
            "rym Ogrodka Sprzeczka Wielka była Ale zas dobrze pamię\n"
            "ię ze naprzod zaktem alias przy drodze publiczney Według\n"
            "przyznania Ucciwego Thomasza Zdybia ktory tam na tym pla\n"
            "cu mieszkał lat trzy y Sław Adama Wilczynskiego\n"
            "ktorzy zeznali na tym że samym Gruncie iako antiquitus\n"
            "bywało pastwisko. A teraz Urząd Widząc z powiesci Starych Ludzi ze\n"
            "bywało pastwisko. Urząd wymierzył łokci Urząd wymie\n"
            "rzył Maryaszowi Frudze od Kotła Zabitego w Mie\n"
            "dzy ktora się należy młynarzowi łokci Nro 19 aż pod\n"
            "gł[owę] Temusz Maryaszowi Frudze od tego pastwiska\n"
            "łokci Nro 20 wszerz, Stanisławowi Wilczynskiemu\n"
            "od Kotła zabitego wymierzono łokci iest pastwiska\n"
            "po stodołę excepto Chałupy tylko po stodołę łokci 24\n"
            "Na ktorey Intromissyi byli Sław: Mężowie Adam"
        ),
    },
    {
        "nr_skanu": 688,
        "pagina": "fol. 337r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Adam Wilczyński / Adam Wilczynski], [Szymon Marszałek / Szymon Marszałek], [Jan Morel / Jan Morel], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Gawlik / Andrzey Gawlik], [Kazimierz Barankowicz / Kazimirz Barankowicz], [Józef Godowski / Jozef Godowski], [Jan Kępa / Jan Kępa], [Paweł Postruchy / Paweł Postruchy], [Bartosz Rzadkowski / Bartosz Rzadkowski], [Herszek Kapnik / Herszek Kapnik], [Jan Jazdzyk / Jan Jazdzyk], [Stanisław Kilianek / Stanisław Kilianek]",
        "kategoria": "Intromisja / Inkwizycja / Obdukcja / Protestacja",
        "opis_pozycji": "Dokończenie intromisji z #687 (Adam Wilczyński i Szymon Marszałek burmistrzowie, Jan Morel ławnik, Andrzej Sadowski pisarz, Andrzej Gawlik sługa miejski); zeznanie Józefa Godowskiego w sprawie Kazimierza Barankowicza z Janem Kępą o 35 snopków żyta; obdukcja ciężko pobitego Pawła Postruchego (22 sińce na plecach i ramionach, krwawa gęba) oskarżającego Bartosza Rzadkowskiego o pobicie przy choinach koło żyta; protestacja Żyda Herszka Kapnika przeciw Janowi Jazdzykowi o publiczne wywoływanie złodziejstwa i pomawianie Stanisława Kilianka o kradzież kobiałki, opłatka i worka z obrokiem.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Wilczynski Szymon Marszałek Burmistrze Jan Morel\n"
            "Ławnik Andrzey Sadowski Pisarz ktorzy przez Opa\n"
            "trznego Andrzeia Gawlika po trzy kroc Obwoławszy\n"
            "pod Zieloną ruzgą Oddali\n\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi\n"
            "Feria 4ta post Pentecostes 1733 Ano\n"
            "Na instancyą U: Kazimirza Barankowicza Wysłuchana Inkwizycyia\n"
            "Jozef Godowski zeznał zem był proszony za przyiaciela do Jana\n"
            "Kępy ratione Żyta zebranego z pola ktorego miało byc snopkow\n"
            "Nro 35 ktoremu to Jozefowi Godowskiemu takową replikę uczynił\n"
            "ze lubom zebrał ale się w tym Życie pogodzemy\n\n"
            "Sub Eodem Actu\n"
            "Obductio Pawła Postruchy ktory takowe pokazał razy naprzod po\n"
            "barkach y rękach także ramionach nawet na łokciu u lewey ręki\n"
            "krupasowi ktorych siniakow było duzo krwią zaszłych Nro 22\n"
            "pięć między niemi długich na chromą piędz prawie na wszy\n"
            "stko Ciało utyskanie ze ten ziemi nogami bił Warfroty stano\n"
            "wiem kijem co Obducent krwią gębą y z Nossa Cedził od bicia\n"
            "bardzo Wielkiego Wymawiaiąc się ze niewinnie iest pobity\n"
            "gdyż y sam z bydłem niepostał w tych choinach blisko\n"
            "Jego Żyta ktoremu pobiciu daie Winę Ucciwemu Bartoszowi\n"
            "Rzadkowskiemu\n\n"
            "Actum Crasnicij Coram Officio Composito Jurato\n"
            "Crasnicensi Feria 6ta ante Festum Sanctissimae\n"
            "Trinitatis 1733 Ano\n"
            "Przed tymże personaliter Stanąwszy Niewierny Herszko\n"
            "wie Kapnik załował się ze Jan Jazdzyk niewinnie na niego\n"
            "cały dzien wywoływał Złodzieystwo naprzod ze mu lecarz [lub lewart?]\n"
            "ukradł Kobiałkę y Opłatkę y Worek z Obrokiem także y na\n"
            "Stanisława Kilianka Wołał publice na rynku zes ty\n"
            "bywszy podskarbim toś kradł a do Szkap nosił"
        ),
    },
    {
        "nr_skanu": 689,
        "pagina": "fol. 337v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Jan Jazdzyk / Jan Jazdzyk], [Stanisław Kilianek / Stanisław Kilianek], [Jan Małborski / Jan Małborski], [Jan Posoniak / Jan Possoniak], [Błażej Kopyto / Błazey Kopyto?], [Katarzyna Kopytowa / Katarzyna], [Jacek Kopyto / Jacek], [Wojciech Kłopotek / Woyciech Kłopotek], [Jan Kłopotek / Jan Kłopotek], [Michał Grymuza / Michał Grymuza], [Andrzej Jankowicz / Andrzey Jankowicz]",
        "kategoria": "Protestacja / Inkwizycja / Dekret",
        "opis_pozycji": "Dokończenie zeznań o wyzwiskach Jana Jazdzyka (świadek 2. Lizman o okrzykach na Kilianka o obdzieranie ołtarzy); zeznanie Jana Małborskiego (i Jana Posoniaka) o testamencie zmarłego Błażeja (z Katarzyną Kopytową) nakazującym braciom Kłopotkom Wojciechowi i Janowi oddać 10 zł z łąki dla sierot; wyrok w sprawie Michała Grymuzy z żoną przeciw Andrzejowi Jankowiczowi z żoną o obelgi publiczne na rynku (kobiety na kordegardę/siedzenie 3 dni i 1 funt wosku do cechu, zakaz zwad na Bramie Krakowskiej).",
        "kwoty": "10 zł (testament), 1 funt wosku",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "2dus Lisman to powiedział że Jan Jazdzyk Wołał na Kilian\n"
            "ka zes ty Ołtarze Obdzierał a do Szkap nosił y nogą ko\n"
            "pnął prawie Cały dzien Wołał ty płatku y cokolwiek mu\n"
            "mogła slina do gęby przyniesc\n\n"
            "Actum Crasnicij Coram Officio Composito Ju\n"
            "rato Crasnicensi Feria 6ta ante Festum Sanctissi\n"
            "mae Trinitatis 1733\n"
            "Na instancyą Wysłuchana iest Inkwizycyia Ucciwego Jana Małbor\n"
            "skiego y Jana Possoniaka ktory się Bracią z Wdową ktora była za Niebo: Błażej\n"
            "Kopyto ktory Błażey spłodził Jacka syna z Katarzyną Kopy\n"
            "tową Co przy Smierci swoiey będąc w ciężkiey słabosci\n"
            "iednak Zdrowym na umysle rozporządził dziatki ze Sio\n"
            "strze aby Synowie Kłopotkowic Woyciech y Jan Oddali z Łąki N[ro]\n"
            "wki złotych Nro 10 a inquantum by nie Oddali Złotych\n"
            "Nro 10 to im Stayko na Niwce żeby trzymali dotąd poko\n"
            "nie Oddadzą Złotych Nro 10\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sław: Michałem Grymuzą y Małżon\n"
            "ką Jego Aktorami a Pozwanym Ucciwym Andrzeiem Janko\n"
            "wiczem y Małżonką Jego ato ratione poswaru y zniewagi pu\n"
            "blice na rynku iako się z Inkwizycyi pokazało że publiko\n"
            "wała pozwana Aktorow co się tycze Obrazy Bozkiey\n"
            "że z Otrębami Chleb Aktorka do mowy piecze czego niepo\n"
            "winna wymawiac była na co kogo stac niech się Obraca\n"
            "Sąd Ninieyszy Sprawy między Stronami Wysłuchawszy\n"
            "nakazuie aby pozwana poszła na Skardewicę [kordegardę?] aby siedziała\n"
            "trzy dni y Cechu aby dał pozwany za swą Małżonkę do Ce\n"
            "chu Funt Wosku y Koszta Aktorowi aby Oddał Aktorka ma isc na bramę krakowską"
        ),
    },
    {
        "nr_skanu": 690,
        "pagina": "fol. 338r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Stanisław Kidacki / Stanisław Kidacki], [Marcin Latoszowicz / Marcin Latoszowic], [Grzegorz Rzepka / Grzegorz Rzepka], [Jan Małborski / Jan Malborski], [Kazimierz Barankowicz / Kazimirz Barankowicz], [Szymon Rzeczycki / Szymon Rzeczyto winiarz]",
        "kategoria": "Protestacja / Dekret / Rozporządzenie dworskie",
        "opis_pozycji": "Protestacja Stanisława Kidackiego przeciw Marcinowi Latoszowiczowi (dylacja do poniedziałku); wyrok w sprawie Grzegorza Rzepki przeciw Janowi Małborskiemu o połowę słoniny zastawionej w Trzydniku u garncarza/krawca (zasądzono 3 zł 15 gr od 8 zł 12 gr i odesłanie do Kazimierza Barankowicza); surowy dekret dworski przeciw winiarzowi Szymonowi Rzeczyckiemu za łowienie ryb w stawie dworskim (60 plag na rynku, młynarz i pasierbowie po 2 grzywny i 3 dni więzienia, Tomek Jan 2 grzywny i 3 dni więzienia).",
        "kwoty": "8 zł 12 gr, 3 zł 15 gr; 60 plag, po 2 grzywny",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Protestacya Ucciwego Stanisława Kidackiego przeciw U: Marci\n"
            "nowi Latoszowiczowi że mowił protestantowi Słowa nie\n"
            "słuszne do ktorych się protestant niezna pod tą protesta\n"
            "cyą daie się dyllacyi do Poniedziałku blisko przy\n"
            "szłego pod temi terminami aby Strony Obiedwie\n"
            "z swemi Inkwizycyiami bez pozwow Stawali\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między U: Grzegorzem\n"
            "Rzepką Aktorem Sprawy a Pozwanym U: Janem Mal\n"
            "borskim ato ratione połowca Słoniny ktory połe\n"
            "ciec zostawił w Trzydniku u Garncarza za ktory połeciek\n"
            "pozwany wziął Zło: 8 gr 12 Sąd Ninieyszy między Stro\n"
            "nami Sprawy wyrozumiawszy nakazuie aby pozwany oddał Akto\n"
            "rowi Zło: Nro 3/15 a Pozwany aby się upominał u Ka\n"
            "zimierza Barankowicza Kazimirz zas Barankowicz inquan\n"
            "tum ma iaką pretensyą do Oyca Aktorowego powinien\n"
            "się upominac Jemu o swoy dług\n\n"
            "Sub Eodem Actu\n"
            "Ponieważ będąca Stawisko pod Miastem dla Panskicy\n"
            "Wygody w ktorym Stawisku będąc napomnieni Winiarze\n"
            "aby tam ryb nie łowili tego napomnienia nie słuchaiąc ł\n"
            "owił Szymon Rzeczyto Winiarz Leybusiow za co ma\n"
            "publice na rynku wziąc plag Nro 60 Młynarz zas ma\n"
            "dac Grzywien dwie za to ze ryby iadł z tego stawiska\n"
            "y był przywudcą z pasierbami swemi ktory ma isc na\n"
            "Więzienie trzydniowe Trzeci Tomek Jan ma dac Grzy\n"
            "wien dwie y Więzienia także trzy dni siedziec"
        ),
    },
    {
        "nr_skanu": 691,
        "pagina": "fol. 338v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Maryaszowa Kępina / Maryaszowa Kępina], [Dominowa / Dominowa], [Adamowa Głowacka / Adamowa Głowacka], [Jan Jazdzyk / Jan Jazdzyk]",
        "kategoria": "Rozporządzenie dworskie / Dekret",
        "opis_pozycji": "Dokończenie rozporządzenia o zakazie połowu ryb w stawie dworskim i sadzawkach pod groźbą ciężkiego więzienia w Zamościu; wyrok w sprawie Maryaszowej Kępiny z Dominową o obelgi przeciw katolikom i Żydom (pozwana na dolne więzienie, aktorka na górne, zwrot kosztów, tygodniowy zakład i 2 grzywny); początek sprawy między Adamową Głowacką a Janem Jazdzykiem.",
        "kwoty": "2 grzywny",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Ktore Grzywny maią Oddac do Dwora iako Dworskie\n"
            "Stawisko napotym zas inquantum gdyby miano dowie\n"
            "dziec aby miał łowic ryby takowy ciężkim Więzieniem\n"
            "będzie Karany lub w Zamosciu lub gdzie indziey\n"
            "Co powinni Winiarze dawac znac do Dworu inquan\n"
            "tum by się kto ważył bez Panskiego pozwolenia Ryby\n"
            "łowic Inie powinni pomagaiac łowic Winiarze dotąd\n"
            "poko niebędzie rozkazu Dworskiego nie tylko w Sta\n"
            "wisku ale y po sadzawkach ktore mogą byc przy stawie\n"
            "ten na ktorego kolwiek Człowieka doswiadczywszy s\n"
            "Srogo będzie karany\n\n"
            "Actum Crasnicij Coram Officio Composito Jurato Cra\n"
            "snicensi Feria 4ta ante Pentecostes 1733 Ano\n"
            "W sprawie y Akcyi między Maryaszową Kępiną Aktorką a Pozwa\n"
            "ną Dominową ato ratione poswaru między Sobą iednak pozwana Wię\n"
            "cey beształa Aktorkę za ktore besztanie nie tylko Aktorkę ale y in\n"
            "nych iako się już na powiaday skarzono tak Katolicy tako Zydzi\n"
            "Za co ma pozwana isc na Więzienie dolne za kłotkę siedziec a\n"
            "Aktorka ma isc na Więzienie gurne, pozwana zas ma Koszta\n"
            "wrucic Aktorce po Wysciu z Więzienia aby się Obiedwie prze\n"
            "prosiły przy ludziach napotym zas Ktoraby miała Wołac\n"
            "iedna na 2gą zakłada się Więzienie tygodniowe y Grzywien\n"
            "dwie ma dac per medium parti et Judicio\n\n"
            "Sub Eodem Actu\n"
            "Ponieważ się tak stało ze o tym Sukcessorstwo niewiedziała Ucci\n"
            "wa Adamowa Głowacka aby miał się zgodzic Jan Jazdzyk"
        ),
    },
    {
        "nr_skanu": 692,
        "pagina": "fol. 339r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Adamowa Głowacka / Adamowa Głowacka], [Jan Jazdzyk / Jan Jazdzyk], [Marcin Ruchalski / Marcin Ruchalski], [Maryasz Kidacz / Maryasz Kidacz], [Stanisław Kidacz / Stanisław Kidacz], [Maryanka wdowa / Maryanka wdowa], [Michał Grymuza / Michał Grymuza], [Jan Małborski / Jan Malborski]",
        "kategoria": "Dekret / Dylacja / Inkwizycja",
        "opis_pozycji": "Dokończenie dekretu dla Adamowej Głowackiej przeciw Janowi Jazdzykowi; dylacja Marcinowi Ruchalskiemu na przysięgę żony o 10 zł i zeznanie Maryasza Kidacza o 20 zł ukrytych w szafie podczas przejścia wojsk moskiewskich; dylacja między Stanisławem Kidaczem a Maryanką wdową o 10 zł 18 gr (areszt w dworze u Michała Grymuzy); inkwizycja z poniedziałku po św. Trójcy 1733 r. w sprawie testamentu 10 zł dla żony Jana Małborskiego.",
        "kwoty": "10 zł, 20 zł, 16 zł, 10 zł 18 gr, 14 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "aby siedziała dzien po wysciu z Więzienia pozwana aby Godne\n"
            "mi ludzmi pozwany w Domu Aktorow uczynił przeprosiny\n"
            "z Więzienia zas pozwana niewynidzie poko iak funt W[o]\n"
            "sku nie Odda y koszta prawne Aktorowi\n\n"
            "Sub Eodem Actu\n"
            "Daie się dyllacyi Marcinowi Ruchalskiemu do Srody blisko\n"
            "przyszłey aby przysięgła Małżonka Jego iako dała Swey Ci[o]\n"
            "tce albo Matce Aktorowey Zło: Nro 10 y iako ich nieodbierała iako się\n"
            "z Inkwizycyi pokazało ze będąc młodą Dziewczyną Małżonka\n"
            "pomienionego Marcina Ruchalskiego schowała była pienię\n"
            "dzy Złotych Nro 20 w Szafie podczas Moskwy co zeznał Ma\n"
            "ryasz Kidacz żem ich wziął był alem te pieniądze Oddał\n"
            "Jey nazaiutrz tegom zas niewidział aby ich miała dac Swie\n"
            "krotce\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między U: Stanisławem Kidaczem y Maryan\n"
            "ką Wdową ato ratione aresztu w Dworze u Sław: Michała Grymuzy na\n"
            "Złotych Nro 16 co się Stanisław Kidacz nieprzyznaie tylko do\n"
            "Złotych Nro 10 y gro: 18 w tey Sprawie daie się dyllacyi do\n"
            "poniedziałku blisko przyszłego aby Maryanka Swiade\n"
            "ctwo stawiła iako Stanisław Kidacz przyznał Jey długu\n"
            "zło: Nro 14\n\n"
            "Actum Crasnicij Coram Officio Composito\n"
            "Jurato Crasnicensi Feria Secunda post Festum\n"
            "Sanctissimae Trinitatis 1733 Anno\n"
            "Jako iest Wysłuchana Inkwizycyia ante Festum Sanctissimae Tri\n"
            "nitatis 1733 Anno Ze lubo będąc w ciężkiey Słabosci iednak\n"
            "Zdrowym na Ciele y Umysle iako iest nakazano dac Złotych\n"
            "Nro 10 iako się w Inkwizycyi pokazało. Co się Ucciwego Jana Mał\n"
            "borskiego upominaiąc się lubo prawda ze nie było dekretu ale"
        ),
    },
    {
        "nr_skanu": 693,
        "pagina": "fol. 339v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Jan Małborski / Jan Malborski], [Błażej Kopyto / Błazey Kopyto], [Katarzyna Kopytowa / Katarzyna], [Jacek Kopyto / Jacek], [Jan Kłopotek / Jan Kłopotek], [Wojciech Kłopotek / Woyciech Kłopotek], [Marcin Ruchalski / Marcin Ruchalski], [Zofia Ruchalska / Zofia], [Marcinowa Ruchalska / Marcinowa Ruchalska]",
        "kategoria": "Protestacja / Dekret / Dylacja",
        "opis_pozycji": "Protestacja Jana Małborskiego o znieważenie jego żony przy upominaniu się o 10 zł; dekret w sprawie spadkowej po zmarłym Błażeju Kopycie i Katarzynie Kopytowej (nakaz pozostawienia stajka roli na niwce Kłopotowskiej w posiadaniu Jana Małborskiego i Maryanny jako zabezpieczenia 10 zł dla sierot, dopóki Marcin Ruchalski z Zofią oraz bracia Jan i Wojciech Kłopotkowie nie spłacą 10 zł); dylacja między Janową Małborską a Marcinową Ruchalską.",
        "kwoty": "10 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "przyznanie iako Małżonce Malborskiego należy Oddac Zło:\n"
            "Nro 10 o ktore się upominaiąc ciężko była z konfundo\n"
            "wana Słowami Na co tey Akcyi protestował się U: Jan\n"
            "Malborski ze w Zastaw Odebrania Złotych Nro 10 była\n"
            "Jego Małżonka ciężko skonfundowana. O co prote\n"
            "stant iterum atq[ue] iterum protestuie się\n\n"
            "Actum Crasnicij Coram Officio Composito Jurato Cra\n"
            "snicensi Feria 4ta ante Festum Corporis Christi\n"
            "1733 Anno\n"
            "Ponieważ się pokazało z Inkwizycyi ze się był Orzenił Nie\n"
            "boszczyk Błazey Kopyto ktorego Syna Spłodził Jacka dzie\n"
            "cka z Wdową Katarzyną Kłopotkową po ktorych zostało dwo\n"
            "ie dzieci Syn y Corka, Corka umarła a Syn Zyw został kto\n"
            "remu Synowi testamentem Ociec y Matka legowali Złotych\n"
            "Nro 10 a inquantum by nie Oddali Jan y Woyciech Kłopotko\n"
            "wie zło: Nro 10 to powinni będą trzymac Stayko roli w Niwce\n"
            "Kłopotowskiey. Sąd Ninieyszy Sprawy z Inkwizycyi wyrozumia\n"
            "wszy nakazuie aby Pozwany Marcin Ruchalski y Małżonka\n"
            "Zofią a Bracia Jey Wyżey wyrażeni nie bronili Stayka pola\n"
            "w niwce Kłopotowskiey zażywac Ucciwemu Janowi Malborskiemu y Ma\n"
            "ryannie Zagurskionce ktora była za nieboszczykiem Błazeiem Kopy\n"
            "tą dotąd poko Malborskiemu lub Sukcessorom po Nieboszczyku\n"
            "Błazeiu Synowi Złotych Nro 10 oddane nie będą\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Janową Malborską y Marcinową Ru\n"
            "chalską daie się dyllacyi aż po Oktawie Bożego Ciała aby Strony Obie\n"
            "dwie Swiadectwo Stawiły ktora ktorey Okazyą dała naypierwey"
        ),
    },
    {
        "nr_skanu": 694,
        "pagina": "fol. 340r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Antoni Petrykowski / Antoni Petrykowski młodzian], [Jan Jazdzyk / Jan Jazdzyk], [Wawrzyniec Pilaszkiewicz / Wawrzyniec Pilaszkiewicz], [Adam Wilczyński / Adam Wilczynski], [Andrzej Sadowski / Andrzey Sadowski]",
        "kategoria": "Dekret / Protestacja",
        "opis_pozycji": "Wyrok w sprawie obyczajowej młodziana Antoniego Petrykowskiego, który po ślubie z dziewką od trzech lat żyje z nią 'na wiarę' nie oddalając lub nie biorąc ślubu (2 grzywny do kaplicy Matki Bożej Różańcowej, 3 grzywny sądowi, nakaz odprawienia lub zawarcia ślubu); protestacja Stanisława Kilianka (?) z Przedmieścia przeciw Janowi Jazdzykowi o wyzwiska podczas jarmarku w Modliborzycach przed wójtem Wawrzyńcem Pilaszkiewiczem, Adamem Wilczyńskim i pisarzem Andrzejem Sadowskim.",
        "kwoty": "2 grzywny (kaplicy), 3 grzywny (sądowi)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Composito Jurato Cra\n"
            "snicensi Feria 6ta post Octauam Corporis Christi 1733\n"
            "W sprawie y Akcyi Antoniego Petrykowskiego młodziana ktory nie\n"
            "wziąwszy Slubu z Dziewką a na Wiarę z nią mieszkał do tych\n"
            "czas już od Lat trzech y był napomniony aby od siebie odegnał\n"
            "ktorą bił y popędkował iako Żonę swoią ślubną iako swiadectwo\n"
            "swiadczy tak Wielu ludzi, ktorego to Antoniego Petrykowskiego\n"
            "ze go ludzie namawiali y upominali nato niedbał y nie Odegnal\n"
            "lubo żadney posznaki nie swieckiey iednak Obraza Bozka\n"
            "y zgorszenie Innym nie tylko młodym ludziom ale Starym\n"
            "gdysz by się Im zachciało także na wiarę mieszkac gdyby\n"
            "Kary niebyło. Sąd Zate parę naznacza Jemu aby dał Grzy\n"
            "wien dwie do Kaplice Nayswiętszey Matki Rozancowey, Sądowi\n"
            "Grzywien trzy a tę dziewkę aby przy Sobie nietrzymał aby co instanci\n"
            "poszła albo na Wesele albo na koniec Przedmiescia drugiego na Kilianek\n\n"
            "Sub Eodem Actu\n"
            "Przed tenże Urząd personaliter Stanąwszy Solennie się protestował\n"
            "przeciw Janowi Jazdzykowi ktory zapomniawszy Boiazni Bo\n"
            "zey y miłosci blisniego przy tak Wielkim Kongressie ludzi w\n"
            "Miescie Modliborzycach podczas Jarmarku słowy\n"
            "nieucciwemi beształ złodzieystwo zadał Wołaiąc na prote\n"
            "stanta na rynku zes będąc Podskarbim Ołtarz Nayswiętszey\n"
            "Matki Obraz Okradał a do Szkap nosiłeś y innemi słowy\n"
            "nieucciwemi beształ przez co protestant Wielką szkodę miał\n"
            "y Omieszkanie w Gospodarstwie ze protestant przy wadze Jego\n"
            "z dwoma pozwami Stanąc niechciał iescze co prawda że za\n"
            "trzecim Stanął z swoią Żoną przy praesencyi Sław: Mężow\n"
            "Wawrzynca Pilaszkiewicza Woy: Kras: Adama Wilczynskiego"
        ),
    },
    {
        "nr_skanu": 695,
        "pagina": "fol. 340v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Jan Jazdzyk / Jan Jazdzyk], [Franciszek Wietrzycki / Franciszek Wietrzycki], [Michał Grymuza / Michał Grymuza], [Marcin Marczewicz / Marcin Marczewicz], [Antoni Petrykowski / Antoni Petrykowski], [Piotr Wolak / Piotr Wolak], [Majer Sendyk / Syn Majera Sendyka]",
        "kategoria": "Protestacja / Taksa / Poręczenie / Obdukcja",
        "opis_pozycji": "Dokończenie protestacji przeciw Janowi Jazdzykowi; taksa męskiego kożucha przedartego (5 zł); poręczenie Franciszka Wietrzyckiego, Michała Grymuzy i Marcina Marczewicza za uwięzionego Antoniego Petrykowskiego (termin ślubu po św. Kilianie 1733 r., znaki krzyża); obdukcja ciężko pobitego Piotra Wolaka z zakrwawionym nosem i piersiami, który oskarża syna Majera Sendyka o najście i pobicie w jego własnym sadzie pod oknem.",
        "kwoty": "5 zł (taksa kożucha)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "y Pisarzu Mieyskim że Stanąwszy przed też Osoby Wyrażone\n"
            "mowił ze nie stanę do Sądu Waszeciow ktory był po trzecie\n"
            "w ten czas napominany iak stanął co serio odpowiedział\n"
            "y takiemi słowy wymowił się czego by Ucho ludzkie niepowin\n"
            "no słyszec gdyz to słowo nie tylko Bogu ma byc przykre ale\n"
            "y ludziom obrzydliwe ktore słowa Obrzydliwe Opisac trudno\n\n"
            "Sub Eodem Actu\n"
            "Taxa Kożucha przechodzonego męskiego y podartego ktory Kożuch Otaxowano\n"
            "na Złotych pięc\n\n"
            "Actum Die Sabbathi post Festum Corporis Christi 1733\n"
            "Przed tenże Urząd personaliter Stanąwszy Sławetny Franciszek Wie\n"
            "trzycki, Michał Grymuza Cechmistrz Konsztu Szewskiego\n"
            "y Marcin Marczewicz wyręczyli z Więzienia Antoniego Petrykowskiego ktory był Osa\n"
            "dzony zato co mieszkał bez Slubnie na Wiarę lubo pozna\n"
            "ki niemasz po tey Matronie iednak dla Suspicyi tudziesz y z ludz\n"
            "kich powiesci y doniesienia Urzędowi Cisz pomienieni Sław Mę\n"
            "żowie wyręczyli iako się ma Żenic po Swięcie Swię: Kiliana to iest\n"
            "po Jarmarku Krasnickim na Co się swemi rękami podpisuią iako\n"
            "pisac nie Umieiący Michał Grymuza swoią ręką znak krzyża Sw:\n"
            "położyli\n"
            "Michał Grymuza (+)\n"
            "Marcin Marczewicz (+)\n\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasni\n"
            "censi Feria 2da ipso Festo Sanctorum Viti et Modesti\n"
            "1733 Ano\n"
            "Obductio Ucciwego Piotra Wolaka ktory przed Urząd przyszedł\n"
            "zkrwawionym z Nosa krwią parcianką piersi y przodki były zkrwa\n"
            "wione Chrzestek u Nossa opuchła Oczy Obiedwie popuchły sinie\n"
            "y po głowie piesciami bit Syn Majera Sendyka Żyd w Jego Wła\n"
            "snym Sadku pod Oknem bez dania Okazyi Ktoremu pobiciu Oka\n"
            "zya co w Sadku tegosz Piotra Wolaka Syn Majerow wprowadził\n"
            "y powtore zramowy tegosz Syna Majerowego na Jego Gruncie koł"
        ),
    },
    {
        "nr_skanu": 696,
        "pagina": "fol. 341r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Piotr Wolak / Piotr Wolak], [Jan Barankowicz / Jan Barankowicz], [Wojciech Koza / Woyciech Koza], [Maryanka wdowa / Maryanka Wdowa], [Józef Godowski / Jozef Godowski], [Maryasz Kostrzański / Maryasz Kostrzanski]",
        "kategoria": "Taksa / Dylacja / Inkwizycja",
        "opis_pozycji": "Dokończenie obdukcji Piotra Wolaka (potłuczony grabową zaporą w rękę); taksa zastawów z 1733 r.: spódnica papuzia Jana Barankowicza (13 zł), żupan granatowy Wojciecha Kozy (6 zł), jupka niebieska futrem podszyta Wojciecha Kozy (1 zł 15 gr? — oddał na taksę Maryance wdowie); dylacja między Józefem Godowskim a Maryanką o 9 zł; zeznanie 1. świadka Maryasza Kostrzańskiego w sprawie pobicia Piotra Wolaka przez Żyda.",
        "kwoty": "13 zł (spódnica), 6 zł (żupan), 1 zł (jupka), 9 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "cem Grabową zaporą rękę potłukł\n\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasni\n"
            "censi Feria 4ta post Festum Sancti Viti et Modesti 1733\n"
            "Taxa Spodnice papuzey Sław. Jana Barankowicza ktora spodnica\n"
            "iest Otaxowana Złotych Nro 13\n"
            "Item Zupan Granatowy nie bardzo ciemny Woyciecha Kozy ten Żu\n"
            "pan Otaxowany Zło: Szesc\n"
            "Item tegosz Woyciecha Kozy Jupka niebieska Otaxowana\n"
            "futrem podszyta Zło: Jedno te ciąże otaxować dała Maryanka\n"
            "Wdowa\n\n"
            "Sub Eodem Actu\n"
            "Lubo Dekret Stanął ze miał oddawac Złotych dziewięc U\n"
            "cciwy Jozef Godowski Maryance przy ktorym dekrecie praesen[s]\n"
            "nie był teraz się powrociwszy zapiera iżem ia tak silę niewinien\n"
            "Maryance w tey Sprawie daie się dyllacyi Obiema Stronom aby\n"
            "się należycie porachowali przy ludziach a w piątek blisko przy\n"
            "szły aby z porachunkiem Stawali pod temi terminami bez\n"
            "pozwow\n\n"
            "Actum Coram Officio Composito Jurato Crasnicensi Feria 5ta\n"
            "post Festum Sanctorum Viti et Modesti 1733 Ano\n"
            "Na instancyą Piotra Wolaka wysłuchana iest Inkwizycyia ktorey Inkwiz[y]\n"
            "cyi sequitur tenor talis\n"
            "1mus Testis Maryasz Kostrzanski Sub Juramento pectorali recognovit\n"
            "Iż ia to zeznaię com Widział tegom nie widział iakim sposobem był\n"
            "zkrwawiony gdyz na początku niebyłem alem słyszał od mey Żon[y]\n"
            "y od dzieci ze Zyd biie Piotra Wolaka po małey chwili wyszedłszy\n"
            "na Dwor w słyszany Chałas przyszedłszy ia widziałem ze się szarpali mię"
        ),
    },
    {
        "nr_skanu": 697,
        "pagina": "fol. 341v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Piotr Wolak / Piotr Wolak], [Majer Sendyk / Syn Majerow Sendyka], [Jan Borzęcki / Jan Borzęcki Administrator], [Paweł Wiatrek / Paweł Wiatrek], [Stanisław Kilianek / Stanisław Kilianek]",
        "kategoria": "Dekret / Spór sądowy",
        "opis_pozycji": "Wyrok w obecności Jana Borzęckiego administratora klucza kraśnickiego przeciw synowi Majera Sendyka za najście i krwawe pobicie katolika Piotra Wolaka na jego własnym gruncie (6 grzywien do kaplicy Matki Bożej Różańcowej, 10 grzywien stronie, 5 grzywien zamkowi, 5 grzywien sądowi, 3 dni więzienia, ofiarowanie 5 grzywien do kaplicy i własnoręczny podpis Jana Borzęckiego); poniżej początek sprawy konwentu kraśnickiego (księży kanoników regularnych) o wypasienie łąki za groblą grzebienną przez konie Pawła Wiatrka i Stanisława Kilianka.",
        "kwoty": "6 grzywien (kaplicy), 10 grzywien (stronie), 5 grzywien (zamkowi), 5 grzywien (sądowi), 5 grzywien (ofiara)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "dzy sobą y to zeznaię ze Obudwu Zydów tak prędko uchwycił to o ziemie u\n"
            "derzył\n\n"
            "Sub Eodem Actu\n"
            "Przy bytnosci JMci Pana Jana Borzęckiego Administratora Klucza\n"
            "Krasnickiego tudziesz Obecnym Urzędzie przysięgłym Krasnickim\n"
            "ponieważ się z Inkwizycyi pokazało ktora Inkwizycyia Sub Jura\n"
            "mento była ato ratione oderwania [?] y pobicia Oczow popodbicia\n"
            "y Nossa opuchłego Samey Chrzestki Piotra Wolaka nie będąc nic\n"
            "Winnym na swym Własnym Gruncie takie pobicie y pokrwawienie otrzymał\n"
            "od Syna Majerowego Sendyka Kras: Sąd Ninieyszy za taki Excess\n"
            "y rozlanie krwii Katolickiey niewinnie iescze na Swym Gruncie naka\n"
            "zuie Majerowemu Synowi aby dał Grzywien do Kaplice Matki Nay\n"
            "swiętszey Rozancowey Szesc, Stronie za Jego nascie alias konia\n"
            "wpędzenie czyli też złe pasienie y Jego pobicie krwie rozlanie cierpli\n"
            "wosc omieszkanie y koszta prawne powinien dac Grzywien Nro 10\n"
            "na Zamek Stružki Grzywien pięc, Sądowi pięc te Grzywny maią\n"
            "byc nieodpuszczone iako też y za kwitami wypłacone aby napory\n"
            "drugi raz niepłacił Więzienia ma siedziec trzy dni z ktorego nie\n"
            "wynidzie poko nie uspokoi po przeczytanym Dekrecie Strona Grzy\n"
            "wien pięc Offiaruie do Kaplice Nayswiętszey Matki Rozancowey\n"
            "Praesens będący przy tym dekrecie y Inkwi\n"
            "zycyi ręką Swoią Własną podpisuię się\n"
            "Jan Borzęcki Administrator\n\n"
            "Actum Crasnicij Coram Officio Composito Jurato\n"
            "Crasnicensi Feria 6ta Ipso Festo Ecclesiastico San\n"
            "ctorum Gerwasij et Protasij 1733 Ano\n"
            "W sprawie y Akcyi między Ich Mosciami Xięży Konwentu Krasnickiego\n"
            "ato ratione Łąki za groblą Grzebienną ktora łąka wypasiona\n"
            "według Zeznania dwoch przedmieszczan Pawła Wiatrka y Sta\n"
            "nisława Kilianka ktorych konie casualiter na tę łąkę wpadły"
        ),
    },
    {
        "nr_skanu": 698,
        "pagina": "fol. 342r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Stanisław Kilianek / Stanisław Kilianek], [Jan Jazdzyk / Jan Jazdzyk], [Dawid Michałowicz / Dawid Michałowicz], [Szymon Mularz / Szymon Mularz]",
        "kategoria": "Dylacja / Taksa / Dekret",
        "opis_pozycji": "Dokończenie dylacji o wypasienie łąki konwenckiej (wskazanie na parobka młynarza); dylacja między Stanisławem Kiliankiem a Janem Jazdzykiem o powadzenie na jarmarku w Modliborzycach (nakaz więzienia dla Jazdzyka za nieposłuszeństwo i znieważanie urzędu); taksa kożucha Dawida Michałowicza u Szymona Mularza (6 zł); początek wyroku w sprawie Stanisława Kilianka z Janem Jazdzykiem o zniesławienie (świadek szlachecki — Jan Franciszek Lubi? towarzysz chorągwi wojewody lubelskiego).",
        "kwoty": "6 zł (taksa kożucha)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "ktorzy się wymawiają ze tylko pierwszy raz podczas deszczu wpadły y teh[m]\n"
            "konie zaiętych do Klafztora w tey Sprawie daie się dyllacyi do dnia ju\n"
            "trzeyszego aby ta Łąka była Urzędnie obyczana czy wypasiona czyli\n"
            "nie y kto na niey pasał iako ci wyzey wyrażeni powiadaią na Młyna\n"
            "rza że On iako konie tako y Woły pasał\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Ucciwym Stanisławem Kiliankiem Akto\n"
            "rem a Pozwanym Janem Jazdzykiem ato ratione powadzenia się mię\n"
            "dzy Sobą na Jarmarku w Modliborzycach w tey Sprawie daie się\n"
            "dyllacyi do dnia iutrzeyszego aby Stanisław Kilianek Stawił na\n"
            "Swiadectwo Młynarza y bez pozwu aby pod temi terminami Stawił\n"
            "Jan zas Jazdzyk za nieposłuszeństwo Sądu ze będąc kilką pozwa\n"
            "mi przypozwany anie stawał y iescze Słowa nieucciwe mowił czego\n"
            "Ucho nie tylko Urzędne ale innych ludzi takich słow słyszec nie\n"
            "powinno za co ma isc na Więzienie za Kłotkę\n\n"
            "Sub Eodem Actu\n"
            "Taxa Kożucha duzo przechodzonego y na piersiach podartego Ktory Kozuch\n"
            "Otaxowano Złotych Szesc ten Kożuch dał otaxować Dawid Micha\n"
            "łowicz a iest u Szymona Mularza\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Ucciwym Stanisławem Kiliankiem\n"
            "Aktorem Sprawy a Pozwanym Janem Jazdzykiem ato\n"
            "ratione Zadania Złodzieystwa Aktorowi co się nie pokaza\n"
            "ło na Aktora z Inkwizycyi, tudziesz będąc Podskarbim Bra\n"
            "ctwa Rozanca Nayswiętszey Marii na Aktora nic się\n"
            "nie pokazało iako ma Aktor testimonium Sub Sigillo"
        ),
    },
    {
        "nr_skanu": 699,
        "pagina": "fol. 342v",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Jan Franciszek Lubi / Jan Franciszek Luby?], [Stanisław Kilianek / Stanisław Kilianek], [Jan Jazdzyk / Jan Jazdzyk]",
        "kategoria": "Dekret",
        "opis_pozycji": "Dokończenie dekretu w sprawie Stanisława Kilianka z Janem Jazdzykiem (zaświadczenie zeznania pod pieczęcią z Modliborzyc oraz atestacja szlachcica Jana Franciszka Lubego? towarzysza chorągwi wojewody lubelskiego): Jazdzyk skazany za bezpodstawne pomówienie o okradanie ołtarza na odwołanie słów pod ławą ('co mówił, w gębę swoją ma po ławą po trzy razy odwołać'), 5 grzywien do kaplicy Matki Bożej Różańcowej, 10 grzywien stronie, 5 grzywien zamkowi, 4 grzywny sądowi i tydzień więzienia za kłódką; Kilianek za pijaństwo i próbę bicia podczas sądu skazany na 3 dni więzienia.",
        "kwoty": "5 grzywien (kaplicy), 10 grzywien (stronie), 5 grzywien (zamkowi), 4 grzywny (sądowi)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Klasztorną ze nie tylko co by miał krasc albo Ołtarze łupac\n"
            "iako pozwany publice wywoływał na Jarmarku w Modlibo\n"
            "rzycach y inne Złodzieystwa zadawał Aktorowi pozwany\n"
            "tym się nie kontentuie ze w Innym Miescie publikował pom[io]\n"
            "ny Aktora. Ale y tu w Krasniku będąc Aktor przy naszym\n"
            "pozwany claudł Okazyą y bic chciał, na co iest Swiadectwo\n"
            "Szlacheckie y wydane Swoią ręką podpisane JMci Pana Fran\n"
            "ciszka Luby [Lubiego?] Towarzysza Cho: Pan: I: W: JMci Pana Wo\n"
            "iewody Lubelskiego. Sąd tedy zwazywszy między Strona\n"
            "mi Sprawę nakazuie dekretem Ninieyszym aby pozwany\n"
            "za taką publikę Aktora nie tylko w Krasniku ale y w In\n"
            "nym Miescie podczas Jarmarku przy Kongressie tak Wielu\n"
            "ludzi przez ktorą publikę Aktora do ciężkiey publiki y na\n"
            "fortunie przyprowadził pozwany, iako Aktor dokumentalnie\n"
            "Skryptem Modliborzyckim Sub Sigillo dokazał tego tedy\n"
            "ze żadnego dokumentu Złodzieystwa niedokazał, pozwany\n"
            "Aktorowi nie tylko w Modliborzycach ale y tu w Krasniku\n"
            "za to za ktorą publikę Aktora ma dac pozwany, ze podciwiemu\n"
            "od siebie Złodzieystwo zadawał y lubo wiedział Aktor ze\n"
            "tako wiele Złodzieystwa wykroczył pozwany anie wywoływa[ł]\n"
            "na niego, ma uczynic rewokacyą zemo ia tego niemowił y biorę\n"
            "te słowa w gębę Swoię ma po podławiu po trzy razy mow[ic]\n"
            "żem tego niemowił, Grzywien zas do Kaplice ma dac pięc\n"
            "zato ze Ołtarz łupał Aktor czego niedokazał Stronie\n"
            "ma nieodpustnych Grzywien Nro 10 Zamkowi Grzy: Nro 5\n"
            "Sądowi Grzywien 4 Więzienia za kłotką tydzień siedz[iec]\n"
            "Z ktorego niewynidzie poko Wszystkiego nieuspokoi. Stanisław"
        ),
    },
    {
        "nr_skanu": 700,
        "pagina": "fol. 343r",
        "data_rok": "1733",
        "osoby_i_podmioty": "[Stanisław Kilianek / Stanisław Kilianek], [Stanisław Mendalka / Stanisław parobek Mendalkowy], [Walenty Tokarczyk / Walenty Tokarczyk], [Szapsa Lewkowicz / Szapsa Lewkowicz], [Paweł Wiatrek / Paweł Wiatrek], [Józef Godowski / Jozef Godowski], [Maryanka wdowa / Maryanka Wdowa]",
        "kategoria": "Dekret / Zwrot pieniędzy / Protestacja",
        "opis_pozycji": "Dokończenie dekretu z #699 (Stanisław Kilianek 3 dni więzienia); przekazanie znalezionych/skradzionych przez parobka Mendalkowego Stanisława złotych monet (2 czerwone złote, 5 zł 15 gr w szelągach) Walentemu Tokarczykowi i 2 czerwonych złotych Żydowi Szapsie Lewkowiczowi (przyznanie znalezienia przed Rochlą); wyrok o wypasienie łąki księdza proboszcza za groblą grzebienną przez parobka młynarza (2 zł dla proboszcza, po 1 zł Stanisław Kilianek i Paweł Wiatrek); poniżej początek protestacji Józefa Godowskiego z żoną przeciw Maryance wdowie.",
        "kwoty": "2 czerwone zł, 5 zł 15 gr, 1 czerwony zł, 2 zł, 1 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "zas Kilianek ma siedziec trzy dni zato ze pijanemu nie umiał\n"
            "dyssymulowac po Wypłaceniu Grzywien tak Kosciołowi Dworowi\n"
            "Stronie y Sądowi maią się przeprosic albo przy Urzędzie albo\n"
            "przy godnych ludziach\n\n"
            "Sub Eodem Actu\n"
            "Przy Urzędzie Oddał Stanisław Parobek Mendalkowy\n"
            "czyli znalezionych Czyli ukradzionych Czerwonych Złotych\n"
            "dwa Szelągami Złotych pięc gr Nro 15 fl 1 Walentemu Tokarczy\n"
            "kowi porcyą ten Czerwony Złoty ieden ktory Czerwonych\n"
            "Złotych dwa Urząd Oddał Szapsy Lewkowiczowi\n"
            "powtornie y po trzecie będąc bity przed Rochlą y w Samym topowie\n"
            "dział żem znalazł przed Rochlą\n\n"
            "Sub Eodem Actu\n"
            "Za łąkę Spasioną JMci Xiędza Proboszcza za Groblą Grzebien\n"
            "ną lubo nie cała wypasiona nie iest wypasiona tylko po pod\n"
            "Groblą a ponieważ się pokazało na Młynarza ktoremu\n"
            "publice wymawiali Stanisław Kilianek y Paweł Wiatrek\n"
            "ze nayczęsciey Jego parobek konie pasa woły y cielęta często\n"
            "gęsto wpadaią Sąd nakazuie aby dał Młynarz złotych\n"
            "dwa JMci Xiędzu Proboszczowi ieżeli wie o kim kto tam\n"
            "pasał niechay Ich pociąga Stanisław Kilianek y Paweł\n"
            "Wiatrek aby dali Złoty ieden\n\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasni\n"
            "censi Feria 2da ante Festum Sancti Joannis Baptistae\n"
            "1733 Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Ucciwy Jozef Godowski y\n"
            "z Małżonką Swoią Zwielkim Zalem protestowali się przeciw Mary\n"
            "ance Wdowie ktora lubo dekret otrzymała przeciw protestantom\n"
            "w niebytnosci protestanta ale Salua w Dekrecie aby iak się powro[ci]"
        ),
    },
]

main_data.extend(part28_scans)
with open("main_data_j26_part28.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j26_part28.json: łącznie {len(main_data)} skanów (dodano {len(part28_scans)} nowych).")
