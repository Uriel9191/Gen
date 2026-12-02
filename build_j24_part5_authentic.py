import json

with open("main_data_j24_part4.json", "r", encoding="utf-8") as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990159"

new_scans = [
    {
        "nr_skanu": 101,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 48v",
        "data_rok": "1758",
        "data_szczegolowa": "ok. 19 XII 1758 (Feria 3tia post octavam B. V. M. Conceptionis)",
        "kategoria": "Zastaw niwki na Podlesiu Adama Posuniaka na rzecz Szymona Krzeszowskiego za 32 złp",
        "osoby_i_podmioty": "Adam Posuniak; Szymon Krzeszowski (ławnik)",
        "kwoty_podatki": "32 złp (zastaw niwki)",
        "opis_pozycji": "1) Zapis zastawny uczciwego Adama Posuniaka mieszczanina kraśnickiego, który zastawia własną niwkę na Podlesiu sławetnemu Szymonowi Krzeszowskiemu za sumę 32 złp na warunkach wolnego zbierania siana bez czynszu; podpis krzyżykiem. 2) Krótki początek wpisu z 1758 r. (Feria 3tia post octavam B. V. Mariae Conceptionis) o sprawie ogniowej na górze.",
        "transkrypcja": (
            "Przed urzędem y aktami niniejszemi... stanąwszy personaliter uciwy Adam Posuniak miesz. kras: zeznał jako prawdziwie na niwce swoiey własney "
            "na podlesiu leżącey nikomu nie zawiedzioney zastawił Sławet. Szymonowi Krzeszowskiemu Ł[awnikowi] K[raśnickiemu] w sumie złot. 32 dzieścia dwie, "
            "którą to sumę obiecuie odać za rok, za rok od aktu dzisieyszego, a gdyby Adam Posuniak nie odał na termin naznaczony cały kredytor trzymać powinien "
            "puki suma nie oddana będzie... kredytor siano zbierać z tey niwki żadnego czynszu ani składki dawać nie powinien, dla lepszey wiary jako nie umieiący "
            "pisać znakiem krzyża s[więtego] stwierdza y podpisuie się:\n"
            "Adam Posuniak (+).\n"
            "Actum Coram officio Advocatiali et scabinali jurato Cras: Feria 3tia post octavam B. V. Mariae Concept[ionis] 1758 [19 XII 1758?].\n"
            "...niegodziwa rzecz jako u miewa... w domostwie zaciął się komin ogniowy na gurze..."
        ),
        "uwagi": "Zastaw rolny na Podlesiu z podpisem krzyżykiem Adama Posuniaka oraz urywany wpis z grudnia 1758 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 102,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 49r (pag. 49)",
        "data_rok": "1758",
        "data_szczegolowa": "1758",
        "kategoria": "Donacja z ogrodem dla Sebastyana Zdybła od Antoniego Boguty i brata oraz początek intromisji",
        "osoby_i_podmioty": "Sebastyan Zdybł (młodzian); Antoni Tokarz (opiekun); Antoni Boguta; brat Antoniego Boguty [Jan]; Michał Ignacy Krzywicki (wójt); Szymon Szankiewicz [Kańkiewicz?] (burmistrz); Grzegorz Pilinski (prezydent); Łukasz Krzeszowski; Jan Szubartowski (ławnik); Antoni Pilinski (ławnik); Franciszek Barankiewicz (ławnik); Adam Zadet [Zadka?] (ławnik)",
        "kwoty_podatki": "50 złp (donacja)",
        "opis_pozycji": "1) Dokończenie zapisu donacji z ogrodem dla uczciwego Sebastyana Zdybła młodziana na sumę 50 złp przy obecności opiekuna Antoniego Tokarza oraz Antoniego Boguty w imieniu własnym i brata, w obecności pełnego składu urzędu z wójtem Michałem Ignacym Krzywickim. 2) Początek intromisji Sebastyana Zdybła w domek z ogrodem na Podlesiu kupiony od młodzianów Bogutów.",
        "transkrypcja": (
            "...y z ogrodtkiem donacyą uczynili uciwemu Sebestyanowi Zdybłowi młodzianowi w zastępienie pięćdziesiąt złotych którą oddaiemy przy Sławet. "
            "Antoniego Tokarza dawnego raycy którego obieramy sobie za opiekuna żeby nam tę sumę dotrzymał do czasu wzrostu dalszego... "
            "Antoni Tokarz (+), Antoni Boguta y w imieniu swoim y Brata swego podpisuie się (+)(+).\n"
            "Przy tey Donacyi byli Zacnie Sławetni Woyt miasta Kraśnika Michał Ignacy Krzywicki, Szymon Szankiewicz [Kańkiewicz?] Burm., "
            "Grzegorz Pilinski Prezyd., Łukasz Krzeszowski, Jan Szubartowski Ław. Kras., Antoni Pilinski Ław., Franc. Barankiewicz Ław., Adam Zadet [Zadka?] Ław. Kras.\n"
            "Sub eodem actu. Intromissya wyprowadzona przez uciwego Sebestyana Zdybła młodziana ktory kupił domek na podlesiu leżący z ogrodem "
            "od młodzianow Antoniego [ciąg dalszy na fol. 49v]."
        ),
        "uwagi": "Paginacja 49; skany #102 i #103 stanowią dublet mikrofilmowy karty fol. 49r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 103,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 49r (pag. 49, dublet mikrofilmowy)",
        "data_rok": "1758",
        "data_szczegolowa": "1758",
        "kategoria": "Dublet mikrofilmowy karty fol. 49r (donacja i intromisja Sebastyana Zdybła)",
        "osoby_i_podmioty": "Sebastyan Zdybł; Antoni Tokarz; Antoni Boguta; Michał Ignacy Krzywicki; Szymon Szankiewicz [Kańkiewicz?]; Grzegorz Pilinski; Łukasz Krzeszowski; Jan Szubartowski; Antoni Pilinski; Franciszek Barankiewicz; Adam Zadet [Zadka?]",
        "kwoty_podatki": "50 złp (donacja)",
        "opis_pozycji": "Dublet mikrofilmowy karty fol. 49r (identyczny z klatką #102): dokończenie donacji 50 złp z ogrodem dla Sebastyana Zdybła od Antoniego Boguty z opiekunem Antonim Tokarzem oraz początek intromisji w domek na Podlesiu.",
        "transkrypcja": (
            "[Dublet mikrofilmowy karty fol. 49r – zob. #102:] ...y z ogrodtkiem donacyą uczynili uciwemu Sebestyanowi Zdybłowi młodzianowi w zastępienie "
            "pięćdziesiąt złotych... Antoni Tokarz (+), Antoni Boguta (+)(+). Przy tey Donacyi byli: Michał Ignacy Krzywicki Woyt, Szymon Szankiewicz [Kańkiewicz?] Burm., "
            "Grzegorz Pilinski Prezyd., Łukasz Krzeszowski, Jan Szubartowski, Antoni Pilinski, Franc. Barankiewicz, Adam Zadet [Zadka?].\n"
            "Sub eodem actu. Intromissya wyprowadzona przez uciwego Sebestyana Zdybła młodziana ktory kupił domek na podlesiu leżący z ogrodem od młodzianow Antoniego..."
        ),
        "uwagi": "Powtórna ekspozycja mikrofilmowa karty fol. 49r (dublet skanu #102).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 104,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 49v",
        "data_rok": "1759",
        "data_szczegolowa": "15 I 1759 (Feria 2da ante S. Agnetis)",
        "kategoria": "Dokończenie intromisji Sebastyana Zdybła; reces apelacji Marcina Morela; nagłówek z I 1759 r.",
        "osoby_i_podmioty": "Sebastyan Zdybł; Antoni Boguta; Jan Boguta (brat); Łukasz Macalski (sąsiad); Antoni Zdybł (sąsiad); Wojciech Potokowicz; Michał Ignacy Krzywicki; Łukasz Krzeszowski (burmistrz); Grzegorz Pilinski (prezydent); Jan Szubartowski (ławnik); Antoni Pilinski (ławnik); Franciszek Barankiewicz; Adam Zadet [Zadka?]; Marcin Morel (deputat); Kazimierz Młynarski (cech szewski)",
        "kwoty_podatki": "130 złp (cena domku z ogrodem)",
        "opis_pozycji": "1) Dokończenie intromisji Sebastyana Zdybła w domek na Podlesiu kupiony za 130 złp od braci Antoniego i Jana Bogutów (między miedzami Łukasza Macalskiego i Antoniego Zdybła). 2) Zrzeczenie się apelacji (reces) przez deputata Marcina Morela w sprawie z Kazimierzem Młynarskim z cechu szewskiego. 3) Nagłówek roków z 15 I 1759 r.",
        "transkrypcja": (
            "[Dokończenie z fol. 49r:] ...Antoniego Boguty y Brata Jana za sumę złotych sto trzydzieści z kosztami, ta chałupa leży między miedzami z jednej "
            "uciwego Łukasza Macalskiego, z drugiej strony uciwego Antoniego Zdybła, ten domek z brymasem [?] od drogi publiczney ciągnie się aż do rzeki, "
            "przy którey intromissyi byli Sławet. M[ichał] I[gnacy] Krzywicki, Łukasz Krzeszowski Burm., Grzegorz Pilinski Prezyd., Jan Szubartowski Ław., "
            "Antoni Pilinski Ław., Franc. Barankiewicz, Adam Zadet [Zadka?] Ław. Kras. (wspomniany Wojciech Potokowicz).\n"
            "Sub eodem actu. Przed urzędem y aktami W. L. stanowszy Personaliter Sławet. Marcin Morel Deput. Kras. maiąc prawo z Kazimierzem Młynarskim "
            "Cech. kunsztu szewskiego, stanął Dekret finalny... jeżeli przysięże według dekretu... od nakazu Sądow Tryb. Zamoys. apelacyi reces uczynił.\n"
            "Actum Coram officio advocatiali et scabinali jurato Cras: Feria 2da ante Festum S. Agnetis Virginis et martiris proxima 1759 anno [15 I 1759]."
        ),
        "uwagi": "Kontynuacja skanu #102/#103; przejście do akt z 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 105,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 50r (pag. 50)",
        "data_rok": "1759",
        "data_szczegolowa": "30 I 1759 (Feria 3tia ante Purificationis)",
        "kategoria": "Manifestacja Józefa Sekurczyńskiego przeciw Mikołajowi Kauce; asekuracja dla Józefa Suchodolskiego",
        "osoby_i_podmioty": "Józef Sekurczyński [Sekuczyński?]; Mikołaj Kauka [Kanka?]; Andrzej (służący/towarzysz); Franciszek Frankiewicz; Józef Suchodolski (podstoli owrucki); Łukasz Husarz [?]",
        "kwoty_podatki": "brak (reparacja strzelby)",
        "opis_pozycji": "1) Manifestacja z 30 I 1759 r. Józefa Sekurczyńskiego [Sekuczyńskiego?] przeciw Mikołajowi Kauce [Kance?], jego żonie i Andrzejowi o napaść w domu Frankiewicza i porwanie za czuprynę. 2) Początek pisemnej asekuracji dla W. Józefa Suchodolskiego podstolego owruckiego za Łukasza Husarza [?] w sprawie oddanej do naprawy strzelby i aresztu.",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria 3tia Ante Festum B. V. Mariae Purificationis anno 1759 [30 I 1759].\n"
            "Przed Urzędem y aktami niniejszemi W. L. stanowszy Personaliter Jozef Sekurczyński [lub Sekuczyński?] miesz. kras: y jak najsol[enniej] "
            "manifestował y protestował przeciw Mikołajowi Kauce [lub Kance?] mieszkancowi y żony jego y Andrzeiowi... ktory manifestanta bez daney racyi "
            "napastowali na gospodzie u uciwego Fran[ciszka] Frankiewicza w domostwie mowiąc te słowa gnojku... szarpali za czuprynę, ale się wyrwał manifestant "
            "y uszedł z domostwa... iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu. My niżej na podpisie wyrażeni daiemy te na piśmie asekuracyą W. Jmci Panu Jozefowi Suchodolskiemu Podstolemu Owruckiemu [?] "
            "za Łukasza Husarza [?] któremu jako wziął do reparacyi strzelby to jest... a teraz z upustem listow y siedzeniem w areszcie [ciąg dalszy na fol. 50v]."
        ),
        "uwagi": "Paginacja 50; asekuracja Suchodolskiego kończy się na skanie #106.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 106,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 50v",
        "data_rok": "1758",
        "data_szczegolowa": "24 XI 1758 i 3 II 1759",
        "kategoria": "Dokończenie asekuracji dla Józefa Suchodolskiego (100 złp wadium); początek manifestacji Andrzeja Flisa ze Stróży",
        "osoby_i_podmioty": "Józef Suchodolski; Łukasz Husarz [?]; Michał Ignacy Krzywicki (wójt); Stanisław Bryszkiewicz (burmistrz); Andrzej Flis (ze wsi Stróża)",
        "kwoty_podatki": "100 złp (wadium asekuracyjne)",
        "opis_pozycji": "1) Dokończenie asekuracji z 24 XI 1758 r. dla Józefa Suchodolskiego za Łukasza więzionego w łańcuchu (wadium 100 złp), z autografami wójta Michała Ignacego Krzywickiego i burmistrza Stanisława Bryszkiewicza. 2) Początek manifestacji z 3 II 1759 r. (Sabbato post Purificationis) pracowitego Andrzeja Flisa ze wsi Stróży.",
        "transkrypcja": (
            "[Dokończenie z fol. 50r:] ...jako za niego zaręczył y bydey miał... za 4 niedziele... lub w Zamościu oddać w tak trudnym terminie jakoby był wbity "
            "do łańcucha do detencyi uprosilismy tegoż y wzięliśmy na swoią porękę... za co dajemy wadium złotych sto 100 jeżeli strona nie dotrzyma, "
            "na co dla lepszey wiary y uwagi rękoma naszemi podpisuiemy się. Dnia 24 Listopada 1758.\n"
            "Michael Ignacy Krzywicki Woyt Miasta Kras. mpp.\n"
            "Stanisław Bryszkiewicz Bur. mpp.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabatho Post Festum Purificationis B. V. Mariae [3 II 1759].\n"
            "Przed urzędem y aktami niniejszemi P. K. stanowszy Personaliter Pracowity Andrzyiasz [Andrzej] Flis ze wsi Struży [Stróży] y jak najsolenniey "
            "manifestował się y protestował przeciwko uciwego [ciąg dalszy na fol. 51r]."
        ),
        "uwagi": "Autografy wójta Michała Ignacego Krzywickiego i burmistrza Stanisława Bryszkiewicza pod datą 24 XI 1758 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 107,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 51r (pag. 51)",
        "data_rok": "1759",
        "data_szczegolowa": "3 II 1759",
        "kategoria": "Manifestacja Andrzeja Flisa ze Stróży przeciw Matyaszowi Frudze o pobicie rodziny i zaciągnięcie do dworu",
        "osoby_i_podmioty": "Andrzej Flis (ze Stróży); Matyasz Fruga [Frudze?]; Antoni Okoń; Marcin Kurdkowski [Krutkowski?]",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Ciąg dalszy manifestacji Andrzeja Flisa ze Stróży przeciw mieszczaninowi Matyaszowi Frudze o bezprawne pobicie córki i synowej, wezwanie ludzi dworskich z Antonim Okoniem, pobicie Marcina Kurdkowskiego [Krutkowskiego?] prawie na śmierć oraz wyrzucenie z domu niepełnoletniej wdowy.",
        "transkrypcja": (
            "[Dokończenie z fol. 50v:] ...uciwego Matyasza Frugi [Frudze?] miesz. kras. oto jako bez żadney racyi dania manifestanta Córkę pobił, "
            "a swoią synową z tey racyi że na manifestanta z łoskocie dworskiego... Sławet. Antoni Okoń z ludźmi dworskiemi do matki zaprowadził, "
            "za pobicie uciwego Marcina Kurdkowskiego [lub Krutkowskiego?] miesz. kraśnickiego którego prawie na śmierć zabijał y ledwie nie zabił... "
            "ugryzł szarpiący Matyasz Fruga z tey racyi na manifestanta chciał się dobrać y niegodziwemi słowy targał... żydowką zwał... "
            "powtornie z domu niewinney wdowy... Andrzej Flis manifestant ma wielką krzywdę że swoie własne dziecię dawszy za jego syna... "
            "a teraz wypędził z domostwa... [ciąg dalszy na fol. 51v]."
        ),
        "uwagi": "Paginacja 51; bogaty opis konfliktu rodzinnego między chłopem ze Stróży a mieszczaninem Matyaszem Frugą.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 108,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 51v",
        "data_rok": "1759",
        "data_szczegolowa": "3 II 1759",
        "kategoria": "Dokończenie manifestacji Flisa; manifestacja deputata Marcina Morela przeciw rajcy Wojciechowi Potokowiczowi",
        "osoby_i_podmioty": "Andrzej Flis; Matyasz Fruga; Marcin Morel (deputat); Wojciech Potokowicz (dawny rajca); Mikołaj Białogłowski [Białogorski?]",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie manifestacji Andrzeja Flisa przeciw Matyaszowi Frudze o ugodę małżeńską i prawa synowej. 2) Manifestacja deputata kraśnickiego Marcina Morela przeciw dawnemu rajcy Wojciechowi Potokowiczowi o awanturę w gospodzie przy ludziach i znieważenie Mikołaja Białogłowskiego [Białogorskiego?].",
        "transkrypcja": (
            "[Dokończenie z fol. 51r:] ...manifestant ile możności synowi tegoż dziecięciu swemu wiele pomagał... tylko Matyasz Fruga wielką przeszkodę czyni "
            "między małżeństwem... czego będzie dowodzić w inkwizycyi... iterum manifestuie y protestuie powtornie.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszemi W. L. stanowszy Personaliter Sławet. Marcin Morel Deput. Krasnic. solennie y jak najsolenniey "
            "manifestował się y protestował się przeciwko Woyciecha Potokowicza Dawnego Raycy ktory zapomniawszy boiazni Pana Boga y miłości bliźniego "
            "tudziesz sprawie którey jesteśmy w ochronie, karaniami będąc urzędnikiem śmiał na wesele... w gospodzie w niecney szarpaninie... szalonym bez rozsądku "
            "przy ludziach zgromadzonych, zatorgnąwszy nogi... zgorszenie dawał... y uciwego Mikołaja Białogłowskiego [lub Białogorskiego?] rzucił nogami..."
        ),
        "uwagi": "Ostra manifestacja deputata miejskiego przeciw dawnemu rajcy.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 109,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 52r (pag. 52)",
        "data_rok": "1759",
        "data_szczegolowa": "3 II 1759",
        "kategoria": "Wyrok w sprawie ławnika Szymona Krzeszowskiego przeciw Stanisławowi Węgrzynowi; sprawa Marcina Skowrońskiego przeciw Antoniemu Okoniowi",
        "osoby_i_podmioty": "Szymon Krzeszowski (ławnik); Stanisław Węgrzyn [Weryk? / Wężyk?] (przedmieszczanin); Marcin Skowroński [Makowski? / Markowski?]; Antoni Okoń",
        "kwoty_podatki": "7 grzywien sądowi; 14 grzywien wadium",
        "opis_pozycji": "1) Wyrok w sprawie ławnika Szymona Krzeszowskiego przeciw przedmieszczaninowi Stanisławowi Węgrzynowi [Werykowi?] o uderzenie ręką w gębę i oszczerstwa: skazany na 7 grzywien sądowi, 3 dni wieży, przeprosiny oraz 14 grzywien wadium. 2) Sprawa Marcina Skowrońskiego [Makowskiego?] przeciw sławetnemu Antoniemu Okoniowi o ciężkie pobicie prawie na śmierć.",
        "transkrypcja": (
            "Sub eodem actu. W sprawie przez Sławet. Szymona Krzeszowskiego Ławnika Kraśnic: aktora sprawy z jednej a pozwanego uciwego Stanisława "
            "Węgrzyna [lub Weryki / Wężyka?] Przed. Krasnicki z drugiey racyi za uderzenie ręką w gębę nad aktem od pozwanego, tudziesz gadanie y mowienie "
            "przed ludźmi jakoby miał aktor takie szkatuły od myta... Sąd nasz obopólny zważywszy... skazuje pozwanego na 7 grzywien sądowi per mediam... "
            "trzy dni w wieży siedzieć będzie y solenną deprekacyą uczynić powinien, pod wadium grzywien 14, po przeczytanym Dekrecie pozwany ma pójść "
            "na więzienie za kłódkę.\n"
            "Sub eodem actu. W sprawie przez uciwego Marcina Skowrońskiego [lub Makowskiego / Markowskiego?] miesz. krasnic. aktora z jednej a pozwanego "
            "Sławet. Antoniego Okonia miesz. krasnic. z drugiey racyi o pobicie aktora tak że prawie na śmierć, obdukcyą opisaną... [ciąg dalszy na fol. 52v]."
        ),
        "uwagi": "Paginacja 52; kara zamknięcia 'na więzienie za kłódkę'.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 110,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 52v",
        "data_rok": "1759",
        "data_szczegolowa": "3 II 1759",
        "kategoria": "Dekret przeciw Antoniemu Okoniowi; sprawa Matyasza Frugi przeciw synowi Pawłowi Frudze o pobicie ojca i macochy",
        "osoby_i_podmioty": "Antoni Okoń; Marcin Skowroński [Makowski?]; Matyasz Fruga [Frudze?]; Paweł Fruga [Fruński?] (syn)",
        "kwoty_podatki": "7 grzywien sądowi; 14 grzywien wadium; żupan",
        "opis_pozycji": "1) Dokończenie dekretu przeciw Antoniemu Okoniowi za pobicie Marcina Skowrońskiego [Makowskiego?]: 7 grzywien sądowi, 2 dni wieży, przeproszenie w cechu, 14 grzywien wadium oraz sprawienie żupana. 2) Sprawa Matyasza Frugi przeciw własnemu synowi Pawłowi Frudze [Fruńskiemu?] o pobicie ojca i macochy (dylacja na poniedziałek).",
        "transkrypcja": (
            "[Dokończenie z fol. 52r:] ...Sąd nasz skłoniwszy się do sprawiedliwości nakazuie ażeby pozwany za pobicie tak wielkie aktora ma dać grzywien 7 "
            "sądowi per mediam, w wieży dni dwa siedzieć powinien y solenną przed Bracią Cechową uczynić deprekacyą... pod wadium grzywien 14... "
            "pozwany zaś żupan pozwanemu [aktorowi] sporządzić powinien, po przeczytanym Dekrecie pozwany powinien pójść na więzienie za kłódkę... "
            "aktor kontentował się Dekretem a pozwany nie kontentował się.\n"
            "Sub eodem actu. W sprawie przez uciwego Matyasza Frugę [Frudze?] miesz. krasn. aktora z jednej a pozwanego uciwego Pawła Fruńskiego [Frugi] "
            "syna aktorowego z drugiey racyi o pobicie ojca y macochy tudziesz gniewu... Sąd nasz dylacyą na poniedziałek następujący daie, "
            "na który to termin obie strony stanąć powinny."
        ),
        "uwagi": "Rzadki nakaz naprawczy w wyroku miejskim: sprawienie poszkodowanemu żupana.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 111,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 53r (pag. 53)",
        "data_rok": "1759",
        "data_szczegolowa": "3 II 1759",
        "kategoria": "Dylacja w sprawie przeciw Marcinowi Morelowi; interrogatoria Łukasza Krzeszowskiego przeciw Piotrowej Potokowiczowej",
        "osoby_i_podmioty": "Marcin Morel (deputat); Łukasz Krzeszowski (rajca); Wojciech Potokowicz; Piotrowa Potokowiczowa; Grzegorz Piliński (rajca i świadek); Zofia [Zoska?] (nieboszczka)",
        "kwoty_podatki": "40 złp vs 50 złp (cena niwki)",
        "opis_pozycji": "1) Dokończenie sprawy przeciw deputatowi Marcinowi Morelowi (dylacja na piątek z nakazem dostarczenia inkwizycji). 2) Interrogatoria rajcy Łukasza Krzeszowskiego przeciw Wojciechowi i Piotrowej Potokowiczowej o kupno niwki od nieboszczki Zofii [Zoski?]: zeznaje pierwszy świadek rajca Grzegorz Piliński (o targowaniu za 40–50 złp).",
        "transkrypcja": (
            "...a pozwanego Sławet. Marcina Morela Deput. Krasnic. z drugiey, a to o rzucenie... Sąd nasz obopólny zważywszy między stronami kontrowersyą "
            "daie Dylacyą na piątek następujący... na który to termin obie strony bez pozwu stawać powinny.\n"
            "Sub eodem actu. Interrogatorya ex Parte Famati Lucae Krzeszowski Cons. Cras. Contra Honestos Adalbertum et Sus[annam] Piotrową Potokowiczową.\n"
            "Testis Honoratus Gregorius Piliński Cons. Cras. Proreg. sub juramento officii sui zeznał jako będąc u nieboszczki Zofii [Zoski?]... "
            "że Sławet. Łukasz Krzeszowski mowił że ja mam wolą kupić niwkę u nieboszczki, ale nieboszczka mówiła że ja mam wolą... za tym targował się... "
            "złot. 40... czy 45 czy 50... do skutku żadnego nie uczynił Łukasz Krzeszowski y tym czasem pieniądze nie były dane."
        ),
        "uwagi": "Paginacja 53; dokończenie zeznań (Jan Szubartowski) na skanie #112.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 112,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 53v",
        "data_rok": "1759",
        "data_szczegolowa": "3 II 1759",
        "kategoria": "Zeznanie ławnika Jana Szubartowskiego w sprawie niwki między Łukaszem Krzeszowskim a Potokowiczową",
        "osoby_i_podmioty": "Jan Szubartowski (ławnik, świadek); Łukasz Krzeszowski; Piotrowa Potokowiczowa; Zofia [Zoska?] (nieboszczka)",
        "kwoty_podatki": "2 tynfy (litkup); 40 złp vs 50 złp (niwka)",
        "opis_pozycji": "Zeznanie drugiego świadka, ławnika kraśnickiego Jana Szubartowskiego, w sprawie między Łukaszem Krzeszowskim a Piotrową Potokowiczową (siostrą nieboszczki Zofii/Zoski) o targ na niwkę: Krzeszowski obiecał 2 tynfy za pośrednictwo, dawał 40 złp zamiast żądanych 50 złp, lecz do ostatecznej zgody nie doszło.",
        "transkrypcja": (
            "Testis 2dus Joannes Szubartowski Scabinus Cras. zeznał sub juramento officii sui jako świadka wziąwszy Łukasz Krzeszowski obiecał dać "
            "Tynfów 2 ażeby świadectwo nie sprzeczał w targu niwki, y przyszedłszy z Łukaszem Krzeszowskim do nieboszczki Zofii [Zoski?]... "
            "y w tym w targ wchodził Krzeszowski, a Piotrowa Potokowiczowa siostra jey odezwała się co ludzie dadzą to y waszeci daj, "
            "a Łukasz Krzeszowski odpowiedział nie dam tylko złot. 40 dam... a Zofia mówiła ma dać złot. 50, a Krzeszowski złot. 50 dać nie chciał "
            "tylko złot. 40... a po tym Krzeszowski odszedł y Piotrowa pomagała do tey deklaracyi."
        ),
        "uwagi": "Szczegółowy opis XVIII-wiecznego targowania nieruchomości z udziałem litkupników.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 113,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 54r (pag. 54)",
        "data_rok": "1689",
        "data_szczegolowa": "1 III 1689 (Feria 3tia post Invocavit)",
        "kategoria": "Proces kryminalny o podpalenie wsi Budzyń (Gajowczyk i Bartoszek przeciw Marynie Mazurowej / Tokarczykowej)",
        "osoby_i_podmioty": "Jakub Michał Łebowski (administrator dóbr kraśnickich); Maciej Janaszkowic (wójt i sędzia ordynaryjny); Szymon Kosiński (rajca); Franciszek Opalski (pisarz przysięgły); Wojciech Gajowczyk (poddany z Budzynia); Szymon Bartoszek (poddany z Budzynia); Maryna Mazurowa / Tokarczykowa (żona Stanisława Mazura, potem Wojciecha Tokarczyka); Stanisław Mazur (zmarły pierwszy mąż); Wojciech Tokarczyk (drugi mąż)",
        "kwoty_podatki": "brak (szkody pożarowe)",
        "opis_pozycji": "Rozprawa przed sądem zamkowym i miejskim z 1 III 1689 r. pod przewodnictwem administratora Jakuba Michała Łebowskiego i wójta Macieja Janaszkowica. Poddani z Budzynia Wojciech Gajowczyk i Szymon Bartoszek oskarżają Marynę Mazurową (secundo voto żonę Wojciecha Tokarczyka) o podłożenie ognia w poniedziałek zapustny i spalenie zabudowań.",
        "transkrypcja": (
            "Actum Crasnicij coram Generoso Jacobo Michaele Łebowski Bonorum Crasnicen. Administratore praesentibus Spectabili Matia Janaszkowic "
            "Advocato et Judice Ordinario Crasnicen., Simone Kosiński Consule et Francisco Opalski Notario Jurato Crasnicen. Feria Tertia post Dominicam "
            "Invocavit Quadragesimalem proxima Anno Domini Millesimo Sexcentesimo Octuagesimo Nono [1 III 1689].\n"
            "W sprawie y Akcyey niżey opisaney przed Sądem niniejszym Zamkowym Krasnickim agituiącey się y odprawuiącey Proponowali Skargę swoią "
            "Pracowici Woyciech Gaiowczyk y Szymon Bartoszek Poddani z Budzynia przeciwko Pracowitey Marynie pierwszego małżeństwa niegdyś Stanisława Mazura "
            "a teraźniejszego Woyciecha Tokarczyka żonie obwinioney o podłożenie ognia y spalenie tychże Aktorów na terminie dzisieyszym inkarcerowaney.\n"
            "Naprzód Woyciech Gaiowczyk taką propozycyą podał: Ja Bogiem spalony y wniwecz obrócony nikomu inszemu winy nie daię tylko Mazurowey "
            "alias Tokarczykowey która... męża swego Mazura którego był wydał w pewney kradzieży... w Poniedziałek Zapustny tak mała rzecz... "
            "zgoreło mi wszystko...\n"
            "Szymon Bartoszek żałobliwie także się skarżył że ja nie przez kogo został spalony y wniwecz obrócony tylko przez Mazurową... [ciąg dalszy na fol. 54v]."
        ),
        "uwagi": "Paginacja 54; początek niezwykle cennej warstwy kryminalnej z 1689 r. (sąd zamkowy + miejski).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 114,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 54v",
        "data_rok": "1689",
        "data_szczegolowa": "1 III 1689",
        "kategoria": "Dokończenie skargi o podpalenie Budzynia i wyznaczenie terminu na 8 III 1689 r.",
        "osoby_i_podmioty": "Wojciech Gajowczyk; Szymon Bartoszek; Maryna Mazurowa / Tokarczykowa; Jakub Michał Łebowski (administrator); Franciszek Maran Opalski (pisarz przysięgły)",
        "kwoty_podatki": "szkody w bydle, zbożu, płótnie i pieniądzach",
        "opis_pozycji": "Dokończenie skargi Bartoszka i Gajowczyka (wyliczenie spalonych dóbr: zboże, płótno gotowe, sprzęty, piwo) oraz decyzja sądu zamkowego z 1 III 1689 r. o odłożeniu sprawy kryminalnej do dnia 8 marca na Budzyniu przy pozostawieniu obwinionej w więzieniu. Własnoręczne podpisy administratora Jakuba Michała Łebowskiego i pisarza Franciszka Marana Opalskiego.",
        "transkrypcja": (
            "[Dokończenie z fol. 54r:] ...nieuchowała gdy mówiono Mazurowa podobno kładzie ogień... w Gajowczyka chlewek się spalił aż ludzie z nowu zawołali "
            "że karczma gore, przybiegli ale nie mogli uratować... przez ten ogień moie szkody na złotych sto... zboża tak wiele mienego, przędziwa, "
            "płótna gotowego y innych rzeczy y statków domowych pogorzało, także piwa y gorzałki Pańskiey... Obwiniona zaś pomieniona Mazurowa oblicznie "
            "stanąwszy... odpowiedziała że nie jest tego uczynku winna...\n"
            "Sąd niniejszy Zamkowy Krasnicki w tey sprawie tak kryminalney... wyznacza dzień ósmy Miesiąca Marca Roku niniejszego... obwinioną do więzienia "
            "skazuie do decyzyi sprawy.\n"
            "Jakub Michał Łebowski mpp.\n"
            "Franciszek Maran Op[alski] Pisarz Przysięgły Kras."
        ),
        "uwagi": "Autografy Jakuba Michała Łebowskiego oraz Franciszka Marana Opalskiego z 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 115,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 55r (pag. 55)",
        "data_rok": "1689",
        "data_szczegolowa": "17 III 1689 (Feria 5ta post Oculi)",
        "kategoria": "Wznowienie procesu kryminalnego o podpalenie Budzynia i analiza poszlak przeciw Marynie Mazurowej",
        "osoby_i_podmioty": "Jakub Michał Łebowski (administrator); Maciej Janaszkowic (wójt); Stanisław Szymański (prokonsul); Szymon Kosiński (rajca); Franciszek Opalski (pisarz); Wojciech Gajowczyk; Szymon Bartoszek; Maryna Mazurowa / Tokarczykowa; Stanisław Mazur",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Protokół z 17 III 1689 r. w sprawie kryminalnej o podpalenie Budzynia: poddani Wojciech Gajowczyk i Szymon Bartoszek podtrzymują oskarżenie i są gotowi do przysięgi, podczas gdy Maryna Mazurowa odmawia przyznania się. Sąd analizuje brak naocznego świadka nocnego pożaru oraz dawną nienawiść oskarżonej wynikłą ze skazania jej pierwszego męża Stanisława Mazura.",
        "transkrypcja": (
            "Actum Crasnicij coram Generoso Jacobo Michaele Łebowski Bonorum Crasnicen. Administratore praesentibus Spectabili Matia Janaszkowic "
            "Advocato et Judice Ordinario Crasnicen., Famatis Stanislao Szymański Proconsule, Simone Kosiński Consule et Francisco Opalski Notario Jurato "
            "Crasnicen. Feria Quinta post Dominicam Oculi Quadragesimalem proxima Anno Domini Millesimo Sexcentesimo Octuagesimo Nono [17 III 1689].\n"
            "Na Terminie dzisieyszym z reiekty Sądu Zamkowego Krasnickiego po wysłuchaniu Inkwizycyey na czas tenże personaliter stanąwszy strony obiedwie "
            "to jest Woyciech Gaiowczyk y Szymon Bartoszek Poddani z Budzynia powodowa strona a Pracowita Maryna przedtym Mazurowa a teraz Tokarczykowa "
            "obwiniona strona... Powodowie oświadczaią się iż gotowi poprzysiądz... Obwiniona zaś jako sama przez się tak y przez męża swego... że nie jest "
            "tego uczynku winna...\n"
            "Sąd niniejszy Zamkowy Krasnicki przybrawszy do siebie Urząd Mieyski Krasnicki... dobrze wyrozumiawszy... że ten zapał stał się nie z żadney "
            "okazyey domowey y przypadkowego ognia ale właśnie z zapału złego człowieka... [ciąg dalszy na fol. 55v]."
        ),
        "uwagi": "Paginacja 55; dekret końcowy ('Dekret o Spalenie') na skanie #116.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 116,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 55v",
        "data_rok": "1689",
        "data_szczegolowa": "17 III 1689",
        "kategoria": "Dekret o Spalenie — skazanie Maryny Mazurowej na tortury (ad extraordinarias quaestiones)",
        "osoby_i_podmioty": "Maryna Mazurowa / Tokarczykowa; Wojciech Gajowczyk; Jakub Michał Łebowski (administrator); Franciszek Maran Opalski (pisarz); Jasnie Wielmożna Pani Dobrodziejka",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Konkluzja wyroku sądu zamkowego i miejskiego z 17 III 1689 r. (tytuł u dołu: 'Dekret o Spalenie'): wobec braku pełnego dowodu (semi-plena probatio) sąd skazuje obwinioną Marynę Mazurową alias Tokarczykową na tortury ('ad extraordinarias quaestiones') w celu wydobycia prawdy o podpaleniu Budzynia, z odesłaniem decyzji o łasce do Jaśnie Wielmożnej Pani Dobrodziejki. Autografy Łebowskiego i Opalskiego.",
        "transkrypcja": (
            "[Dokończenie z fol. 55r:] ...obwiniona w wieczor przed północą do karczmy przyszła y mimo chlewek Gaiowczyka szła y prędko po jey przyjściu "
            "zapał y ogień się pokazał... in defectu et difficultate evidentis probationis semi-plena tantum probatione... ma być pomieniona obwiniona "
            "przez Executorem ad extraordinarias quaestiones wzięta dla dalszego dowodu prawdy y uczynku tego... odsyła się obwiniona zaś Mazurowa "
            "alias Tokarczykowa ma zostać w detencyi do dalszey deklaracyi Jasnie Wielmożney Pani Dobrodzieyki.\n"
            "Jakub Michał Łebowski mpp.\n"
            "Franciszek Maran Opalski Pisarz Przysięgły Krasnicki.\n"
            "[Tytuł na dole:] Dekret o Spalenie."
        ),
        "uwagi": "Wyjątkowo rzadki w księgach miejskich XVII-wieczny 'Dekret o Spalenie' nakazujący tortury sądowe (1689).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 117,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 56r (pag. 56)",
        "data_rok": "1755",
        "data_szczegolowa": "25 VIII 1755",
        "kategoria": "Inkwizycja z powództwa malarza Józefa przeciw Stanisławowej Bryszkiewiczowej",
        "osoby_i_podmioty": "Józef (urodzony, mistrz malarski); Stanisławowa Bryszkiewiczowa (żona Stanisława Bryszkiewicza); Jan Szubartowski (świadek); Michałowa Mazurkowa; Jan Jardzik (parobek Jana Szubartowskiego)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Inkwizycja z 25 VIII 1755 r. z powództwa urodzonego Józefa mistrza malarskiego przeciw żonie Stanisława Bryszkiewicza: zeznania sławetnego Jana Szubartowskiego i jego parobka Jana Jardzika o gwałtownej kłótni między Michałową Mazurkową a Stanisławową Bryszkiewiczową na tle posądzeń o 'Niemca' i gotowanie w izbie.",
        "transkrypcja": (
            "Die 25 Augusti anno 1755. Inqwisitiones ex Parte Generosi Josephi magistri malarza Contra Famatam Stanislai Bryszkiewicz uxorem.\n"
            "Famatus Joannes Szubartowski recognovit sub consciencyja ante Imaginem Crucifixi: Jadąc z pola z parobkiem swoim słyszałem to co Bryszkiewicza "
            "żona mówiła Michałowej Mazurkowey ty Bestyio... co cię winiarni bito... a Michałowa mówiła na Bryszkiewiczową do kareczmi... Bryszkiewiczowa "
            "odpowiedziała szalona z nami... jadąc ja z parobkiem ku swoiey stodole... mnie Michałowa zaskarżyła mówiąc świadczcie wami Panie Janie...\n"
            "Sub eodem actu et Eadem Parte. Testis Jan Jardzik Parobek Jana Szubartowskiego młodzian recognovit sub consciencia ante Imaginem Crucifixi: "
            "Hoc ipsum recognovit że jadąc z gospodarzem z pola słyszałem to że Bryszkiewiczowa mówiła że przez iedne drzwi Niemca domem wypuszczasz "
            "y do tego mówiła ty bestyio byłaś rozciągana [ciąg dalszy na fol. 56v]."
        ),
        "uwagi": "Paginacja 56; początek warstwy aktowej z sierpnia 1755 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 118,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 56v",
        "data_rok": "1755",
        "data_szczegolowa": "27 VIII 1755",
        "kategoria": "Zeznanie winiarza Tomasza Łukasika o bójce w winiarni i wyzwiskach Bryszkiewiczowej",
        "osoby_i_podmioty": "Tomasz Łukasik (winiarz, świadek); Michałowa Mazurkowa; Krzysztofowa Pawłowska; Krzysztof Pawłowski; Stanisławowa Bryszkiewiczowa",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Inkwizycja z 27 VIII 1755 r. (kontynuacja sprawy przeciw Stanisławowej Bryszkiewiczowej): zeznanie trzeciego świadka, winiarza Tomasza Łukasika, o bójce Michałowej Mazurkowej z Krzysztofową Pawłowską w winiarni, interwencji Krzysztofa Pawłowskiego z dachu oraz wyzwiskach Stanisławowej Bryszkiewiczowej.",
        "transkrypcja": (
            "[Dokończenie z fol. 56r:] ...rozciągana raz... więcej nie pamiętam bom nie uważał bom sobie konie pilnował.\n"
            "Die 27 Augusti anno Domini 1755. Ex Eadem Parte. Testis 3tius Tomasz Łukasik winiarz recognovit sub consciencyja ante Imaginem Crucifixi: "
            "Byiąc się w winiarni Michałowa Mazurkowa y z Krzysztofową Pawłowską, ja przy progu tey winiarni stojąc... a Michałowa z Krzysztofową obie się "
            "targały za włosy, w tym matka przyszedłszy broniła Michałowej, a Krzysztof Pawłowski... w ten czas na dachu siedział y poszedłszy do tey winiarni "
            "y rozwadzał te kobiety... a Krzysztof Pawłowski... zawołał... powtornie zaś słyszałem w kilka dni że Stanisławowa Bryszkiewiczowa wyszedłszy "
            "z izby swoiey na Michałową Mazurkową... ty kurwo... [ciąg dalszy na fol. 57r]."
        ),
        "uwagi": "Ciekawy obraz codzienności kraśnickiej winiarni w 1755 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 119,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 57r (pag. 57)",
        "data_rok": "1756",
        "data_szczegolowa": "27 VIII 1755 i 28 VII 1756",
        "kategoria": "Dokończenie zeznania Łukasika; inkwizycja Marcina Morela przeciw wójtowi Szymonowi Marszałkowskiemu (zeznaje Antoni Petrykowski)",
        "osoby_i_podmioty": "Tomasz Łukasik; Stanisławowa Bryszkiewiczowa; Michałowa Mazurkowa; Marcin Morel; Szymon Marszałkowski (wójt kraśnicki); Antoni Petrykowski (rajca i świadek); Zawadzki [Sawicki?] (szewc)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie zeznania Tomasza Łukasika o wyzwiskach Stanisławowej Bryszkiewiczowej na Michałową Mazurkową. 2) Inkwizycja z 28 VII 1756 r. z powództwa Marcina Morela przeciw wójtowi Szymonowi Marszałkowskiemu: zeznaje rajca Antoni Petrykowski o kłótni w domu wójta w sprawie szewca Zawadzkiego [Sawickiego?] i o próbie uderzenia Morela w twarz przez wójta.",
        "transkrypcja": (
            "[Dokończenie z fol. 56v:] ...razy wołała Stanisławowa Bryszkiewiczowa na Michałową Mazurkową ty kurwo kurwo... więcej nie słyszałem ani pamiętam.\n"
            "Inqwisitio ex parte Famati Martini Morel contra Famatum Simonem Marszałkowski Advoc. Cras. d. 28 Julij 1756 Anno.\n"
            "Testis 1mus Famatus Antonius Petrykowski Cons. Cras. sub Juramento recognovit Jako przyszedłszy w dom Sław. Szymona Marszałkowskiego gdzie też "
            "był przyszedł Sław. Marcin Morel... z Sław. Szymonem Marszałkowskim o szewca Zawadzkiego [lub Sawickiego?]... Sław. Marszałkowski porwał się "
            "y chciał uderzyć w gębę tegoż... [ciąg dalszy na fol. 57v]."
        ),
        "uwagi": "Paginacja 57; inkwizycja przeciw urzędującemu wójtowi Szymonowi Marszałkowskiemu z lipca 1756 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 120,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 57v",
        "data_rok": "1756",
        "data_szczegolowa": "28 VII 1756",
        "kategoria": "Zeznania Kazimierza Ćwieka i Jana Lubartowskiego w sprawie Marcina Morela przeciw wójtowi Marszałkowskiemu",
        "osoby_i_podmioty": "Antoni Petrykowski; Marcin Morel; Szymon Marszałkowski (wójt); Kazimierz Ćwiek (świadek); Sawicki [Pawlicki?]; Jan Lubartowski (świadek); Michał Krzywicki",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Dokończenie inkwizycji Marcina Morela przeciw wójtowi Szymonowi Marszałkowskiemu: zeznają drugi świadek uczciwy Kazimierz Ćwiek (o kłótni w sieni przed domem i płaczącej żonie wójta) oraz trzeci świadek sławetny Jan Lubartowski (o powrocie z drogi z Michałem Krzywickim i rozmowie z Morelem).",
        "transkrypcja": (
            "[Dokończenie z fol. 57r:] ...uderzył, gdy o ten przypadek Sław. Marcin Morel został... w domu Szymona Marszałkowskiego... perswadował Sław. Marcinowi Morelowi.\n"
            "2dus Testis Honestus Casimirus Ćwiek sub consciencia recognovit jako czasu pewnego słyszał że Sław. Marcin Morel mówił Sław. Marszałkowskiemu "
            "jesteś Wasze... jak Sawicki [lub Pawlicki?]... a Sław. Szymon Marszałkowski prosił... mówiąc P. Marcinie... żona zaś Sław. Marszałkowskiego płakała "
            "chodząc na sieni przed domem... więcej świadek nie słyszał.\n"
            "3tius Testis Honoratus Joannes Lubartowski sub consciencia recognovit jako słyszał w pewnym miejscu... od Marcina Morela ktory był powrócił z drogi "
            "z Michałem Krzywickim... że byłem u Woyta... więcej świadek nie słyszał."
        ),
        "uwagi": "Kontynuacja skanu #119; pojawia się także przyszły wójt Michał Krzywicki.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 121,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 58r (pag. 58)",
        "data_rok": "1756",
        "data_szczegolowa": "24 III 1756 (in Vigilia Annuntiationis)",
        "kategoria": "Inkwizycja Marcina Morela przeciw Michałowi Małyszewiczowi o spadek po Kazimierzu Chmarowiczu",
        "osoby_i_podmioty": "Marcin Morel; Michał Małyszewicz [Matyszewicz?]; Wawrzyniec Jardzyk (świadek); Kazimierz Chmarowicz (nieboszczyk); Chmarowiczowa (nieboszczka); Kłapkowiczowa [?] (siostra); Kępa (uczciwy, świadek)",
        "kwoty_podatki": "brak (sad i chałupa)",
        "opis_pozycji": "Inkwizycja z 24 III 1756 r. z powództwa Marcina Morela przeciw Michałowi Małyszewiczowi [Matyszewiczowi?] o sad i chałupę po zmarłym Kazimierzu Chmarowiczu i jego żonie. Zeznają Wawrzyniec Jardzyk (o dożywociu Chmarowiczowej, opiece i roszczeniach siostry) oraz uczciwy Kępa.",
        "transkrypcja": (
            "Inqwisitiones ex parte Famati Martini Morel contra Honestum Michaelem Małyszewicz [lub Matyszewicz?] in Vigilia Annuntiationis B. V. Mariae 1756 [24 III 1756].\n"
            "1mus Testis Wawrzyniec Jardzyk sub Juramento recognovit His Verbis: Pamiętam bardzo dobrze że Ojciec Nieboszczyka Kazimierza Chmarowicza mieszkał "
            "na tym miejscu gdzie teraz sad... kupił Sław. Marcin Morel ktory to sad y z pobudynkiem dostał się nieboszczykowi Kazimierzowi Chmarowiczowi po oycu, "
            "a po śmierci zaś jego za Kazimierza Chmarowicza odebrała się siostra... y ten sad z chałupą chcieli odebrać... miała dożywocie na tym gruncie...\n"
            "2dus Testis Honestus Kępa sub Juramento recognovit jako wie że nieboszczka Chmarowiczowa była wdową... y ten grunt y sad z pobudynkami... "
            "to pamiętam że wszystkie dobra Chmarowiczowe zapisane na sadzie."
        ),
        "uwagi": "Paginacja 58; ciąg dalszy zeznań (Mikołaj Bączyk i Grzegorz Pilaszkiewicz) na skanie #122.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 122,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 58v",
        "data_rok": "1756",
        "data_szczegolowa": "24 III 1756",
        "kategoria": "Zeznania Mikołaja Bączyka i Grzegorza Pilaszkiewicza o woli przedśmiertnej Chmarowiczowej dla Marcina Morela",
        "osoby_i_podmioty": "Mikołaj Bączyk (świadek); Chmarowiczowa (nieboszczka); Kazimierz Chmarowicz; Marcin Morel; Grzegorz Pilaszkiewicz (świadek)",
        "kwoty_podatki": "pieniądze ze sprzedaży sadu na pogrzeb chrześcijański i msze",
        "opis_pozycji": "Zeznania świadków Mikołaja Bączyka i Grzegorza Pilaszkiewicza o ostatniej woli zmarłej Chmarowiczowej: prosiła o sprzedaż sadu po śmierci na chrześcijański pogrzeb i msze święte oraz przekazała posesję Marcinowi Morelowi jako najbliższemu z powodu opieki w chorobie.",
        "transkrypcja": (
            "3tius Testis Famatus Nicolaus Bączyk sub Juramento recognovit jako nieboszczka Chmarowiczowa... mówiła kilka razy P. Mikołaju... "
            "kupił ieden sukcessor męża mego... na kilka dni przed śmiercią posłała po mnie, do którey przyszedłszy w tym mię obligowała prosząc: "
            "P. Mikołaju nie wiem dnia ani godziny... aby ten sad był oszacowany y przedany według taxy, za które pieniądze pogrzebione było ciało moie "
            "po chrześcijańsku y co zbywa zostanie od pogrzebu to oddać na msze święte... a zaś P. Marcin Morel... najbliższy czyni sukcesorem tey posesyi "
            "ponieważ od niego łaski w chorobach doznawałam...\n"
            "4tus Testis Famatus Gregorius Pilaszkiewicz sub Juramento recognovit jako nieboszczka Chmarowiczowa będąc przy zdrowiu była u niego y mówiła mi: "
            "jesteś bliższym sukcesorym... na które posesyi mam ja dożywocie od męża mego."
        ),
        "uwagi": "Kontynuacja sprawy spadkowej ze skanu #121; dokończenie na skanie #125.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 123,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 59r (pag. 59)",
        "data_rok": "1755",
        "data_szczegolowa": "1755/1756",
        "kategoria": "Inkwizycja w sprawie bójki w karczmie i oparzenia ukropem Żyda Dawida (zeznania młynarza Jakuba Siedleckiego i Wojciecha Wojtaka)",
        "osoby_i_podmioty": "Jakub Siedlecki (młynarz grobelny, świadek); Wojciech Wojtak [Woycik?] (świadek); Jan Rak; Dawid [Majerowicz] (karczmarz żydowski)",
        "kwoty_podatki": "6 groszy (pożyczka na piwo)",
        "opis_pozycji": "Zeznania drugiego i trzeciego świadka — młynarza grobelnego Jakuba Siedleckiego oraz Wojciecha Wojtaka [Woycika?] — w sprawie awantury przy kominie w karczmie żydowskiej: Siedlecki pożyczył 6 groszy na piwo, a kłócący się Jan Rak przewrócił garnek z wrzącym ukropem, parząc Dawida.",
        "transkrypcja": (
            "[Dokończenie z poprzedniej karty:] ...żeby a przy kominie stał Młynarz z Wojtakiem... Jan Rak ktory jest oskarżony o oparzenie tego Dawida, "
            "więcej nie widział ani słyszał.\n"
            "2dus Testis Jakub Siedlecki Młynarz Grobelny sub consciencia recognovit jako prosił Woyciecha Wojtaka [lub Woycika?] aby mu pożyczył na piwo "
            "groszy sześci... na komorze młynarz resztę chował do worka gdzie upadło sześć złotych czy groszy, w tym Rak chciał uchwycić owe szelągi mówiąc "
            "do Wojtaka day mi na kwaterkę gorzałki bom winien... w tym miał wywrócić z garnkiem ukrop... a Jan Rak przy tym stał... został oparzony.\n"
            "3tius Testis Woyciech Woytak [lub Woycik?] sub consciencia recognovit jako prosił go młynarz o pożyczenie groszy sześci na piwo... "
            "co się wywrócił z ukropem ktory ukrop tegoż Dawida sparzył."
        ),
        "uwagi": "Paginacja 59; powiązane z inkwizycją Dawida Majerowicza na skanie #124.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 124,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 59v",
        "data_rok": "1755",
        "data_szczegolowa": "po 4 XII 1755",
        "kategoria": "Sprawa Łukasza Macala przeciw Żydom; sprawa Franciszka Czubrowskiego; inkwizycja Dawida Majerowicza",
        "osoby_i_podmioty": "Łukasz Macal; Tomasz Mazur (pracowity, świadek); Franciszek Czubrowski; Jakub Noszło [Noszto?]; Wawrzyniec Ożar [Ożóg?]; Wróbel [?]; Jan Brzesławski [Piestawski?]; Kazimierz Młynarski; Dawid Majerowicz (Żyd); Wojciech Piecha (świadek); Jakub Siedlecki (młynarz grobelny); Wojciech Wojtak [Sobieski?]; Jan Rak; Młody Nowak",
        "kwoty_podatki": "6 groszy (na piwo)",
        "opis_pozycji": "1) Inkwizycja Łukasza Macala przeciw Żydom (zeznaje Tomasz Mazur o wypchnięciu Macala do sieni). 2) Sprawa z 1755 r. (po św. Barbarze) Franciszka Czubrowskiego przeciw Jakubowi Noszło [Noszto?] (zeznaje Wawrzyniec Ożar [Ożóg?] o zabraniu rzeczy). 3) Nagłówek inkwizycji Kazimierza Młynarskiego przeciw Janowi Brzesławskiemu [Piestawskiemu?]. 4) Inkwizycja Dawida Majerowicza (zeznaje Wojciech Piecha o wywróceniu garnka z wrzątkiem przez Jana Raka).",
        "transkrypcja": (
            "Inqwisitio ex parte Honesti Lucae Macal contra Judaeos.\n"
            "Testis Laboriosus Tomasz Mazur sub Juramento recognovit że widział jako Łukasza Macala wypychali Żydzi do sieni ktory upadł na znak...\n"
            "Ex parte Francisci Czubrowski Contra Jacobum Noszło [Noszto?] post die S. Barbarae 1755 anno [po 4 XII 1755].\n"
            "Testis Wawrzyniec Ożar [lub Ożóg?] sub consciencia recognovit jako na gwałt ktory słyszał przyszedł... zabrali Francuszkowe rzeczy...\n"
            "Inqwisitiones contra Joannem Brzesławski [lub Piestawski?] ex parte Casimiri Młynarski.\n"
            "Inqwisitiones ex parte Infidelis Dawid Majerowicz. Testis Honestus Adalbertus Piecha sub Juramento recognovit jako Jakub Młynarz Grobelny "
            "chciał u Dawida... piwa na borg... prosił Wojciecha Wojtaka [Sobieskiego?] aby mu pożyczył na piwo pieniędzy groszy sześci... Jan Rak z Budzynia... "
            "uderzył w garnek ktory się wywrócił z gorącą wodą... y tak oparzyła owa woda czyli ukrop Dawida Majerowicza, w ten czas Młody Nowak nie był winien "
            "tylko stał na środku."
        ),
        "uwagi": "Cztery odrębne wpisy inkwizycyjne na jednej karcie z końca 1755 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 125,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 60r (pag. 60)",
        "data_rok": "1756",
        "data_szczegolowa": "24 III 1756",
        "kategoria": "Dokończenie inkwizycji o spadek Chmarowiczowej na rzecz Marcina Morela (zeznanie Jakuba Rozmarynowskiego)",
        "osoby_i_podmioty": "Grzegorz Pilaszkiewicz; Chmarowiczowa (Marianna); Marcin Morel; Jakub Rozmarynowski (świadek); Stanisław [Chmarowicz?]",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Dokończenie zeznań w sprawie spadkowej po zmarłej Mariannie Chmarowiczowej (kontynuacja z fol. 58v): zakończenie zeznania Grzegorza Pilaszkiewicza oraz zeznanie świadka Jakuba Rozmarynowskiego potwierdzającego opiekę Marcina Morela i przekazanie mu posesji przed śmiercią Chmarowiczowej.",
        "transkrypcja": (
            "[Dokończenie z fol. 58v:] ...Sław. Grzegorz Pilaszkiewicz zeznał iż... w bliskiej śmierci pomieniona Chmarowiczowa dobrowolnie zeznała mówiąc "
            "te słowa do ludzi: Panie Boże spraw to żeby ciało moie po chrześcijańsku pochowane było... na pogrzeb sprawić... y przekazuję Sław. Marcinowi Morelowi "
            "jako najbliższemu sukcesorowi...\n"
            "Testis Jakub Rozmarynowski sub Juramento recognovit iż po śmierci Marianny Chmarowiczowej... brat Stanisław [z Dobrocinia?] przybywszy upominał się "
            "o spadek po nieboszczce Chmarowiczowej... a na koniec potwierdzono posesyą Marcinowi Morelowi.\n"
            "Testis Jakub Rozmarynowski sub Juramento recognovit że będąc posłany od Sław. Marcina do miasta Urzędowa... w sprawie Chmarowiczowej."
        ),
        "uwagi": "Paginacja 60; zamyka sprawę spadkową Chmarowiczowej z marca 1756 r.",
        "link_swa": SWA,
    },
]

assert len(new_scans) == 25
data.extend(new_scans)
assert len(data) == 125

with open("main_data_j24_part5.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j24_part5.json, liczba rekordów:", len(data))
