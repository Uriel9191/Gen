#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje main_data_j28_part10.json (skany #1-#237 Jednostki 28 — całość woluminu)."""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228"

with open("/home/ubuntu/workspace/Gen/main_data_j28_part9.json", "r", encoding="utf-8") as f:
    part9 = json.load(f)

assert len(part9) == 225

part10_records = [
    {
        "nr_skanu": 226,
        "pagina": "fol. 114r",
        "data_rok": "1757",
        "osoby_i_podmioty": "[Magistrat Kraśnicki] / [Pisarz Miejski]",
        "kategoria": "Bilans i krytyka Magistratu 9 V 1757",
        "opis_sprawy": "Zamknięcie rachunków za lata 1753–1757 (Rationis Summa 7189 zł 16 gr 2 szel., w tym remanent symplowy 224 zł 25 gr, pogłówniany 140 zł 21 gr, defalki dla ubóstwa 27 zł 3 gr; niedobór 146 zł 13 gr wyrównujący do Summa ut Percepty 7335 zł 29 gr 2 szel.) oraz ostra krytyka burmistrzów za brak egzaktora, nieczynienie kwartalnych rachunków i rujnowanie uczciwych gospodarzy.",
        "kwoty_i_podatki": "Transport: 6700 zł 26 gr 2 szel.; Remanent symplowy: 224 zł 25 gr; Remanent pogłówniany: 140 zł 21 gr; Defalki: 27 zł 3 gr; Rationis Summa: 7189 zł 16 gr 2 szel.; Niedobór: 146 zł 13 gr; Summa ut Percepty: 7335 zł 29 gr 2 szel.",
        "transkrypcja": """                                            Złote | Gr | Sz
                          Transport Lateris . 6700 | 26 | 2
Remanentu według regestrów z teraźnieyszych
  uchwał tak Symplowego iako y pogłownego
  [wyszczególnienie]:
  1. Zapis symplowy 12.29 + 2. sympla 23.17
  + 3. 69.12 + 4. 29.16 + 5. 13.13 + 6. 43.29 .  224 | 25 | -
  [Pogłówne 7br. 1753 – Mart. 1757: 8 rat] ...  140 | 21 | -
Na Uchwałach teraźnieyszych symplowych
  defalki dla ubóstwa .......................   27 |  3 | -
                            Rationis Summa .. 7189 | 16 | 2
Niestaie ad Complementum Percepty ...........  146 | 13 | -
                      Summa ut Percepty ..... 7335 | 29 | 2.

Po skończonych rachunkach ponieważ pokazało się
przez złą dyspozycyą Burmistrzów że Exaktora
żadnego nie mieli, tylko Pisarza mieyskiego do pra-
cy Exaktorskiey y pisania regestrów inwolwowali
przez co nie tylko mankamentów, ale też decesów
y remanentów barzo wiele nescitur czy sprawie-
dliwych pokazało się, z tey naybarziey racyi
że Panowie Burmistrze bonum ordinem nie
obserwowali, gdy ani rachunków kwartalnych
Percept y expens nie czynili, ani remanentów
od złośliwych ludzi nie słusznie zatrzymuiących
nie upominali się, ani o nie exekwowali, tylko
barziey nalania garła pilnowali, a z tey przy-
czyny poczciwych gospodarzów podatki publi-
czne punktualnie wypłacaiących do ruiny przy-
prowadzali...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 227,
        "pagina": "fol. 114v",
        "data_rok": "1757",
        "osoby_i_podmioty": "[Magistrat Kraśnicki]",
        "kategoria": "Dekret karny 9 V 1757",
        "opis_sprawy": "Wyrok Sądu Opiekuńczego na przeszły Magistrat z 9 maja 1757 r.: kara po 14 grzywien na potrzeby miejskie oraz po 14 grzywien na fabrykę Kościoła Farnego i tydzień wieży za wydawanie wyroków przeciwnych prawu, chodzenie po trzy razy na jedną wizję i lekceważenie powagi urzędu; groźba utraty prawa fundatorskiego i oddania miasta pod jurysdykcję dworską oraz nakaz zabiegania o wykształconego pisarza.",
        "kwoty_i_podatki": "Kary na przeszły Magistrat: po 14 grzywien na miasto i po 14 grzywien na Kościół Farny oraz 1 tydzień wieży",
        "transkrypcja": """...prowadzali, Dekreta barzo prawu przeciwne ferowali,
na iednę wizyą całe Ich Osobom y Powadze Burmi-
strzowskiey nie przyzwoite po trzy razy chodzi-
li y swoie własne zdania w każdey wizyi odmieniali,
Dekretów swoich do skutku nie przyprowadzali;
Zaczyn nie tylko dla ukarania Ich własnych o-
sób, ale też dla przestrogi teraźnieyszemu Magi-
stratowi Sąd Opiekuński Magistrat przeszły win-
nym uznaie nakazuiąc aby na publiczne po-
trzeby mieyskie in spatio dwóch Tygodni po czter-
naście grzywien każdy z osoby swoiey, tudzież
na Fabrykę Kościoła Farnego w tymże czasie
po drugie czternaście grzywien sub poena ba-
nitionis w niedosyćuczynienia zapłacił, y po
całym tygodniu wieżą wysiedział. Przyszły zaś
Magistrat do którego obrania przystępuię nay-
większą Boiaźń Boską per consequens spra-
wiedliwość mieć powinien animadwersyą
a nie według głowy swoiey lub zdania nikczemne-
go, ale według prawa dość rzetelnie napisanego
wszystkie sprawy sądzić. Czego ieżeli obser-
wować nie będą, to Funkcye swoie Burmistrzo-
skie, a nade wszystko złote prawo Fundatorskie
całemu miastu utracą, gdy do Jurysdykcyi
Dworskiey ze wszystkim oddani będą, albowiem
takiey niesprawiedliwości wykrętów y bezpra-
wia nikt cierpieć nie może y nie powinien.

O Pisarza mieyskiego doskonale tak w piśmie de-
kretów iako y prawie wyuczonego koniecznie
starać się przyszły Magistrat powinien, aby w
każdey sprawie przed wydaniem Sentencyami
oświecił niedoskonałość starszych, y Ich Summie-
nie zreflektował, a ieżeli wszyscy dobrym ser-
cem starać się będą, zapewne dostaną, choćby ta-
kiemu y drogo zapłacić żalu nie będzie, kiedy
bez szacunku droższe Sumienie uwolnią.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 228,
        "pagina": "fol. 115r",
        "data_rok": "1757",
        "osoby_i_podmioty": "[Michał Krzywiński] / [Szymon Szankiewicz] / [Łukasz Krzeszowski] / [Grzegorz Pilaszkiewicz] / [Stanisław Bryśkiewicz] / [Szymon Marszałkowski] / [Antoni Mazakiewicz?] / [Jan Szubartowski] / [Antoni Pilaszkiewicz] / [Antoni Suliczyński] / [Szymon Krzeszowski] / [Franciszek Barankiewicz] / [Adam Zandel]",
        "kategoria": "Elekcja Magistratu 9 V 1757",
        "opis_sprawy": "Elekcja Nowego Magistratu z 9 maja 1757 r.: wójt Michał Krzywiński, burmistrze Szymon Szankiewicz, Łukasz Krzeszowski, Grzegorz Pilaszkiewicz, Stanisław Bryśkiewicz, deputat Szymon Marszałkowski, egzaktor Antoni Mazakiewicz?, ławnicy Jan Szubartowski, Antoni Pilaszkiewicz, Antoni Suliczyński, Szymon Krzeszowski, Franciszek Barankiewicz, Adam Zandel; w braku pisarza pióro trzymają kwartalnie na przemian wójt Krzywiński i burmistrz Bryśkiewicz.",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": """Obrani tedy na Urzędy swoie ci są, a naprzód na Urząd
  Wóytowski: Sła. Michał Krzywiński.
  Burmistrze Sławetni:
    Szymon Szankiewicz
    Łukasz Krzeszowski
    Grzegorz Pilaszkiewicz
    Stanisław Bryszkiewicz.
  Deputatem: Sła. Szymon Marszałkowski.
  Exaktorem: Sła. Antoni [Mazakiewicz? / Mazurkiewicz?].
  Ławnikami Sławetni:
    Jan Szubartowski
    Antoni Pilaszkiewicz
    Antoni Suliczyński
    Szymon Krzeszowski
    Franciszek Barankiewicz
    Adam Zandel.

Pisarza Mieyskiego ponieważ ad praesens mieć nie mo-
że Magistrat więc P. Wóyt pióro trzymać bę-
dzie przez ćwierć roku, a przez drugie ćwierć ro-
ku P. Bryszkiewicz Burmistrz y tak consequen-
ter odmieniać się będą, póki doskonałego nie do-
staną Pisarza.

Wszyscy na Urzędy obrani in facie totius Com-
munitatis przysięgę według roty w Saxonie
wyrażoney wykonali, tylko Deputat z swoią
przysięgą na następuiący Trybunał remittitur.
A tak powinszowawszy Magistratowi nowo obra-
nemu zdrowia dobrego od P. Boga życzę reno-
wuiąc dawnieysze pod czas Elekcyi napomnienia,
aby swoie przysięgi codziennie roztrząsali, per
consequens Sumienie, ieżeli w którym pun-
kcie nie popełnili krzywoprzysięstwa, ponieważ
z przeszłego Magistratu oczywiście w wielu rze-
czach pokazało się, a to z tey przyczyny, że sam
nie wie na co przysięga, y przez to oślep swoię fun-
kcyą prowadzi. Zaczyn na miłość Boską zakli-
nam...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 229,
        "pagina": "fol. 115v",
        "data_rok": "1757",
        "osoby_i_podmioty": "[Jan Szubartowski] / [Morel] / [Stanisław Bryśkiewicz] / [Michał Stachowicz] / [Tomasz Rekas] / [Antoni Dudek] / [Grzegorz Rycerz] / [Mikołajowa Grzymkowa] / [Mikołaj Kawka] / [Jakub Wojciechowski (ślusarz)]",
        "kategoria": "Dekrety szczegółowe 9 V 1757",
        "opis_sprawy": "Pierwsza część dekretów szczegółowych z 9 V 1757 r.: polecenie ukończenia sprawy Jana Szubartowskiego z Morelem, zawieszenie burmistrza Stanisława Bryśkiewicza w sądzeniu do czasu zaspokojenia Michała Stachowicza i winiarza Tomasza Rekasa za pobicie, potwierdzenie posiadania kawałka gruntu przez Antoniego Dudka na mocy 30-letniej preskrypcji, oddalenie pretensji Grzegorza Rycerza o konia posłanego do Warszawy, ochrona wdowy Mikołajowej Grzymkowej przed Mikołajem Kawką oraz początek sprawy ślusarza Jakuba Wojciechowskiego.",
        "kwoty_i_podatki": "Brak (dekrety sądowe)",
        "transkrypcja": """...nam y obowiązuię ażeby teraźnieyszy Magistrat
większą miał swoiey przysięgi animadwersyą, wszy-
stkie sprawy nie według zdania swego, ale we-
dług prawa postanowionego sądził, z wielką de-
liberacyą bez skwapliwości naymnieyszey ten in-
teres rozstrzygał. Powagę Urzędu swego szanował
na lekkie rzeczy swoiey osoby nieprostytuował, a
rządząc się we wszystkim ostrożnie y sprawiedli-
wie Bóg wszystkie actus pobłogosławi.

Jana Szubartowskiego sprawa z Morelem prze-
szłym Deputatem aby przez Urząd teraźnieyszy
do skutku była przywiedziona.

Sł. Stanisław Bryskiewicz Burmistrz teraźniey-
szy póty nie może mieć activitatem w sądzeniu
spraw, póki Michała Stachowicza, czy to według
dekretu Mieyskiego czyli też zgodnym sposo-
bem nie uspokoi. Podobnie Tomaszowi Rekasowi
Winiarzowi za pobicie satysfakcyą uczyni.

Sprawa Antoniego Dudka przez nadanie urzę-
downe kawałka gruntu od trzydziestu lat pu-
sto leżącego aby w swoiey mocy zostawała, do któ-
rego żaden z Mieszczanów interessować się nie
może, choćby etiam do tego gruntu kto sobie ro-
ścił pretensyą, iż ieżeli y sam od dwudziestu
lat nie prozequował, tedy dla preskrypcyi pod
iednym siedząc dzwonem, a milcząc od teyże pre-
tensyi odpada.

Sprawa Grzegorza Rycerza który dla skarbu dał
konia do Warszawy za rozkazem urzędowym,
a ten koń na powrót mizerny przyszedł anni-
hilat, ponieważ w takowym razie potrzebnym
musiał Urząd słuchać Dworskiey Zwierzchności.

Mikołajowa Grzymkowa Wdowa y sierota aby nie
miała żadney impetycyi respektem gruntu po
mężu od Mikołaja Kawki serio teraźnieysze-
mu Magistratowi zaleca się.

Jakub Woyciechowski Ślusarz miał dwie urzę-
downe wizye respektem Ogroda kupionego od...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 230,
        "pagina": "fol. 116r",
        "data_rok": "1757",
        "osoby_i_podmioty": "[Szymon Bielecki] / [Jakub Wojciechowski (ślusarz)] / [Jan Dura] / [Antoni Panek] / [Nautyl Leyzorowicz] / [Icko] / [Wojciech Połokowicz] / [Łukasz Krzeszowski] / [Marcin Morel] / [Jakub Wróbel] / [Stanisław Bryśkiewicz]",
        "kategoria": "Dekrety szczegółowe 9 V 1757",
        "opis_sprawy": "Dalszy ciąg dekretów z 9 V 1757 r.: sprawa ślusarza Jakuba Wojciechowskiego przeciw cieśli Szymonowi Bieleckiemu o wycięcie płotu i kołków (częściowo z winy urzędników chodzących po 3 razy na wizję), oddalenie pretensji parobka Jana Dury przeciw Antoniemu Pankowi o grunt, nakaz spłaty długów Nautylowi Leyzorowiczowi (24 zł z prowizją) i Ickowi (18 zł), nakaz egzekucji 373 zł 17 gr remanentów, skasowanie kar nałożonych na Wojciecha Połokowicza (wobec Łukasza Krzeszowskiego i Marcina Morela) oraz początek sprawy Jakuba Wróbla przeciw Stanisławowi Bryśkiewiczowi.",
        "kwoty_i_podatki": "Długi: 24 zł z prowizją (N. Leyzorowicz), 18 zł (Icko); Remanenta do egzekucji: 373 zł 17 gr",
        "transkrypcja": """...lat dziesięciu, y w płotach zagrodzonych nie miał przez te
lata żadney przeszkody, gdy zaś w tym czasie Szymon
Bielecki Cieśla ważył się pomienionemu Ślusarzowi
płot porąbać y kołki powyjmować przez co do wiel-
kich kosztów Ślusarza przyprowadził. Zaczyn te-
raźnieyszy Urząd weyrzy mocno w tę sprawę, y
swoim dekretem szkody nadgrodzić każe, a ieżeli na
przeszły urząd iaka pokaże się wina, lub to że za
Ich wolą Szymon Bielecki podciął, z racyi iż trzy razy
na iednę wizyą chodzili bez potrzeby y strony pomatali
to wszystkich którzy wychodzili uczynić winnemi
aby dwie części z osób swoich, a trzecią Bielecki Cie-
śla zapłacił.

Pretensya Jana Dury Parobka Szubartowskiego w
Supplice podana o grunt, że mu go Antoni Panek
odebrał y poorał umarza się, ponieważ własny iest
grunt pomienionego Panka tylko za Jego pozwo-
leniem Parobek orał y zasiewał tę miewaiąc przeszko-
dę aby w dalszym czasie orać ani kopać nie ważył się.

Nautylowi Leyzorowiczowi według daney karty dług
z naypierwszych Symplów Złotych Dwadzieścia cztery
oddać powinni z prowizyą.

Podobnego długu dawnego Złotych Ośmnaście Icko-
wi serio oddać przykazuię.

A że tak wiele remanentu pokazało się na ludziach
per incuriam Burmistrzów że się mieli permissi-
ve y wybierać Ich nie kazali wynoszących fl 373
gr 17. Więc o te remanenta naypierwey tera-
źnieyszy Magistrat ześle exekucyą.

Woyciech Połokowicz że iest osądzony gravamino-
se od przeszłego Urzędu, bo się nie pokazało aby
Łukaszowi Krzeszowskiemu zadawał, tylko Mar-
cina Morela słowa powiadał, przeto kary na
niego w dekrecie włożone annihilantur.

Jakuba Wróbla sprawa przez Urząd z Sł. Bryskie-...""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 231,
        "pagina": "fol. 116v",
        "data_rok": "1757",
        "osoby_i_podmioty": "[Stanisław Bryśkiewicz] / [Szymon Szankiewicz] / [Szymon Marszałkowski] / [Franciszek Grzymała Dzierżanowski] / [Magistrat Kraśnicki]",
        "kategoria": "Ordynacja i podpis 9 V 1757",
        "opis_sprawy": "Zakończenie dekretów i ordynacji z 9 maja 1757 r.: zawieszenie S. Bryśkiewicza do czasu zaspokojenia Jakuba Wróbla, nakaz dla Szymona Szankiewicza pokrycia domu gontem w 2 miesiące pod groźbą oddania jego gruntów w arendę, przyznanie deputatowi Szymonowi Marszałkowskiemu gontów i gwoździ gontowych na pokrycie domu blisko kościoła zamiast pensji, ustanowienie stałego Egzaktora z pensją 60 zł rocznie oraz podpis: F. Dzierżanowski ŁZL BS m.p.",
        "kwoty_i_podatki": "Pensja roczna Egzaktora: 60 zł",
        "transkrypcja": """...wiczem pod d... sądzona aby do skutku była przypro-
wadzona, tenże Sł. Bryskiewicz praecustoditur, gdyż po-
ty carebit activitate póki wszystkich nie uspokoi.

Sławetny Szankiewicz ieżeli in spatio dwóch miesięcy
na budynku swoiem dachu gontowego nie da, y w
tym zaraz czasie starać się o niego nie będzie, to
Sł. Magistrat grunta Jego wszystkie puści za-
raz komu w arendę y za te pieniądze Dom Jego
oporządzać rozkaże.

Sławetny Marszałkowski Deputat teraźniey-
szy iż poże blizey Kościoła ma dom swoy słomą
poszyty, na pokrycie którego że żadnego nie ma
sposobu, więc za to solarium które brać powinien
za Funkcyą Deputacką Magistrat każe kupować
gonty y gwoździe gontowe.

Ponieważ dotychczas tak było nie porządne Miasto Kra-
śnik że Exaktora ustanowionego y według prawa
iednego przez elekcyą nie miało, tylko wielkim nie-
porządkiem ułożone Symple wybierali, remanenta
wielkie pokazywali, decesami expensę łatali, a przez
to ubogich Przedmieszczanów wniwecz obracali, y
coby na Exaktora expensowali, to w dziesięciornasób
niewinney szkody ponieśli. Zaczyn gdy teraz przez
elekcyą iest ustanowiony Exaktor, który od wszyst-
kich sam pieniądze odbierać będzie Symplowe y pogłó-
wniane, y tego przestrzegać aby wcale remanentów
nie było, do tego sam na potrzeby wszystkie expensować y
regestrować y u siebie wszystkie pieniądze konserwować obli-
gowany, a przez to ani gospodarstwa, ani żadnego handlu
dla sustentacyi życia swego przez usługę całemu Mia-
stu prowadzić nie potrafi; Przeto za tę usługę z tych
że Symplowych pieniędzy corocznie sobie odbierać będzie
po złotych sześćdziesiąt.

Jako zaś według prawa do wszelkich rządów Miey-
skich w Saxonie dość rzetelnie opisanych sami Bur-
mistrze alias Kwartalny Prezydent interessować się
powinien, tak Pan Wóyt wzaiemnie prawa swego
pilnować ma w niczym non excedendo metam, do ża-
dnych dyspozycyi mieyskich, ani do żadnych percept y ex-
pens pieniężnych interessować się nie może y nigdy nie powinien.

                    F. Dzierżanowski ŁZL BS m.p.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 232,
        "pagina": "fol. 117r",
        "data_rok": "1757",
        "osoby_i_podmioty": "[Tkaczykowa wdowa] / [Stanisław Wolak] / [Szymon Antonik] / [Wojciechowa Grządka] / [Antoni Pyzik] / [Piotr Kilianek] / [Łapczyna wdowa] / [Mateusz Rymarczyk] / [Jędrzej Jeś] / [Tomasz Nowak] / [Józef Jardzyk] / [Jędrzej Tokarczyk] / [Maciej Taraszkiewicz] / [Wojciech Tokarz] / [Jan Lagana] / [Franciszek Pełka] / [Jakub Jacniak] / [Marcin Zdyb] / [Jan Jajczyk] / [Maciej Czelej] / [Wojciech Ćwieka] / [Mikołaj Nowak] / [Pawłowa Tokarzowa] / [Wojciech Wiatrek] / [Maryanna Wiatrkówna] / [Wojciech Pałka] / [Wojciech Drąg] / [Łukasz Pałka] / [Młynarka Stara] / [Joachim Karabacz] / [Antoni Tokarz] / [Piotr Tokarczyk] / [Jan Tokarczyk] / [Wojciech Koszatka] / [Błażej Rępniak] / [Marcin Jajczyk] / [Jędrzej Jajczyk] / [Jakub Bielecki] / [Jan Garczyński] / [Jakub Pyzik] / [Wojciech Troyczak] / [Józef Troyczak] / [Jakub Jasiowicz] / [Kazimierz Czelej] / [Wojciech Grządka] / [Bartek Czelej] / [Maciej Decyk] / [Maciej Łysak] / [Bartłomiej Kilianek] / [Grzegorz Jardzyk] / [Jan Wiatrek] / [Wawrzyniec Starobrat] / [Maciej Rachoń] / [Kazimierz Ćwieka] / [Szymon Marzec]",
        "kategoria": "Sympla 1757",
        "opis_sprawy": "Pierwsza strona Taxy Sympli z maja 1757 r. ułożonej przy konwokacji całego pospólstwa przez 8 przysięgłych symplarzy: Kolumna 1 (Przedmieście Piasek — 28 pozycji, Latus 18 zł 14 gr) oraz Kolumna 2 (dokończenie Piasku i początek Przedmieścia Zarzecza — 27 pozycji, Latus 16 zł).",
        "kwoty_i_podatki": "Kolumna 1 Latus: 18 zł 14 gr; Kolumna 2 Latus: 16 zł",
        "transkrypcja": """Taxa Sympli przy Konwokacyi całego Pospólstwa
przez Ośmiu Symplarów przysięgłych ułożona 1757 A.
[KOLUMNA 1: Przedmieście Piasek]     Zł | Gr   [KOLUMNA 2: Piasek cd., Zarzecze]  Zł | Gr
Przedmieście Piasek                           Młynarka Stara ....................  - |  5
Tkaczykowa Wdowa ..................  - | 15   Joachim Karabacz ..................  - |  9
Stanisław Wolak ...................  1 |  3   Antoni Tokarz .....................  - | 23
Szymon Antonik ....................  - |  9   Piotr Tokarczyk ...................  - | 18
Woyciechowa Grządka ...............  - |  5   Jan Tokarczyk .....................  - |  5
Antoni Pyzik ......................  - | 12   Woyciech Koszatka .................  - | 18
Piotr Kilianek ....................  1 |  -   Błażey Rępniak ....................  - | 12
Łapczyna Wdowa ....................  - | 15   Marcin Jayczyk ....................  - | 23
Mateusz Rymarczyk .................  - | 23   Jędrzey Jayczyk ...................  - | 18
Jędrzey Jeś .......................  - | 18   Jakub Bielecki ....................  - | 18
Tomasz Nowak ......................  - |  9   Jan Garczyński ....................  - | 18
Józef Jardzyk .....................  - | 28   Jakub Pyzik .......................  - | 15
Jędrzey Tokarczyk .................  - | 23   Woyciech Troyczak .................  - | 24
Maciey Taraszkiewicz ..............  - |  7   Józef Troyczak ....................  - | 19
Woyciech Tokarz ...................  1 | 12   Jakub Jasiowicz ...................  - |  5
Jan Lagana ........................  - | 15   Kazimierz Czeley ..................  - | 28
Franciszek Pełka ..................  - | 10   Woyciech Grządka ..................  - |  5
Jakub Jacniak .....................  - | 15   Przedmieście Zarzycze
Marcin Zdyb .......................  1 |  3   Bartek Czeley .....................  - | 18
Jan Jayczyk .......................  - | 29   Maciey Decyk ......................  - | 14
Maciey Czeley .....................  - | 19   Maciey Łysak ......................  - | 23
Woyciech Ćwieka ...................  - | 29   Bartłomiey Kilianek ...............  - | 25
Mikołay Nowak .....................  1 | 18   Grzegorz Jardzyk ..................  1 |  -
Pawłowa Tokarzowa .................  - | 18   Jan Wiatrek .......................  - | 18
Woyciech Wiatrek ..................  - |  5   Wawrzyniec Starobrat ..............  1 |  2
Maryanna Wiatrkówna ...............  - |  9   Maciey Rachoń .....................  - | 18
Woyciech Pałka ....................  - | 12   Kazimierz Ćwieka ..................  - | 18
Woyciech Drąg .....................  - | 18   Szymon Marzec .....................  - |  9
Łukasz Pałka ......................  - | 23
                            Latus .. 18 | 14.                                Latus .. 16 |  -.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 233,
        "pagina": "fol. 117v",
        "data_rok": "1757",
        "osoby_i_podmioty": "[Stanisław Rodzenek] / [Piotr Rodzenek] / [Jędrzej Piotrowczyk] / [Wojciech Zięba] / [Antoni Panek] / [Maciej Piotrowczyk] / [Łukasz Rymarz] / [Sebastyan Kozak] / [Jędrzej Rymarz] / [Marcin Rymarz] / [Kołtonowa wdowa] / [Józef Laska] / [Bartłomiej Rzadkowski] / [Jędrzej Rzadkowski] / [Olichowska wdowa] / [Łysakowa wdowa] / [Józef Dubay] / [Sebastyan Dubay] / [Grzączyna wdowa] / [Maciej Rymarz] / [Grzegorz Kowal] / [Mikołaj Biegaj] / [Sebastyan Piotrowski] / [Wawrzyniec Biegaj] / [Stanisław Wójcik] / [Krzysztof Czelej] / [Jędrzej Janczorek] / [Maciej Kuśmierczyk] / [Wojciech Kępa] / [Wojciech Koza] / [Marcin Koza] / [Jan Orzust] / [Maciej Młynarczyk] / [Stanisław Piotrowczyk] / [Walenty Michot] / [Szymon Rzionek] / [Wojciech Kawka] / [Wojciech Gąska] / [Tomasz Młynarczyk] / [Jakub Rzadkowski] / [Maciej Kawka] / [Antoni Troyczak] / [Mikołajowa Grzymkowa] / [Maciej Strażnik] / [Piotr Gołębiowski] / [Antoni Tokarz] / [Jan Szubartowski] / [Szymon Krzeszowski] / [Wawrzyniec Tokarz] / [Antoni Wilk] / [Józef Gąska] / [Bartłomiej Zdyb] / [Jan Ćwieka] / [Maciej Wilk] / [Wardężonka] / [Jakub Zimniak] / [Jan Kępa] / [Grzegorz Wolak] / [Błażej Furman] / [Mikołaj Kawka] / [Józef Wilczek] / [Wojciech Bus] / [Marcinowa Ćwiekowa] / [Antoni Mazurkiewicz] / [Łukasz Macąb] / [Józef Koza] / [Skalina wdowa] / [Antoni Zdybik] / [Michał Maluśkiewicz?] / [Antoni Budalski]",
        "kategoria": "Sympla 1757",
        "opis_sprawy": "Druga strona Sympli z maja 1757 r. w układzie dwukolumnowym: Kolumna 1 (Zarzecze cd. i początek Gór i Podlesia — 35 pozycji, Latus 20 zł 24 gr) oraz Kolumna 2 (Góry i Podlesie cd. i początek Miasta — 35 pozycji, Latus 19 zł 24 gr).",
        "kwoty_i_podatki": "Kolumna 1 Latus: 20 zł 24 gr; Kolumna 2 Latus: 19 zł 24 gr",
        "transkrypcja": """[KOLUMNA 1: Zarzecze cd., Góry]       Zł | Gr   [KOLUMNA 2: Góry cd., Miasto]       Zł | Gr
Stanisław Rodzenek ................  - | 18   Szymon Rzionek ....................  - | 20
Piotr Rodzenek ....................  - | 18   Woyciech Kawka ....................  - |  9
Jędrzey Piotrowczyk ...............  - | 24   Woyciech Gąska ....................  - |  9
Woyciech Zięba ....................  - | 14   Tomasz Młynarczyk .................  - | 28
Antoni Panek ......................  - | 21   Jakub Rzadkowski ..................  - | 15
Maciey Piotrowczyk ................  - | 22   Maciey Kawka ......................  - | 28
Łukasz Rymarz .....................  - | 19   Antoni Troyczak ...................  - | 28
Sebestyan Kozak ...................  - | 18   Mikołaiowa Grzymkowa ..............  - | 20
Jędrzey Rymarz ....................  - | 19   Maciey Strażnik ...................  - | 23
Marcin Rymarz .....................  - | 14   Piotr Gołębiowski .................  - |  5
Kołtonowa Wdowa ...................  - | 23   Antoni Tokarz .....................  1 |  4
Józef Laska .......................  - | 18   Jan Szubartowski ..................  - | 13
Bartłomiey Rzadkowski .............  - | 18   Szymon Krzeszowski ................  - | 12
Jędrzey Rzadkowski ................  - | 28   Wawrzyniec Tokarz .................  - | 18
Olichowska Wdowa ..................  - | 18   Antoni Wilk .......................  - | 24
Łysakowa Wdowa ....................  - | 18   Józef Gąska .......................  1 |  -
Józef Dubay .......................  - | 18   Bartłomiey Zdyb ...................  - |  5
Sebestyan Dubay ...................  - |  9   Jan Ćwieka ........................  - | 28
Grzączyna Wdowa ...................  1 |  -   Maciey Wilk .......................  - | 25
Maciey Rymarz .....................  - | 23   Wardężonka ........................  - |  8
Grzegorz Kowal ....................  - | 18   Jakub Zimniak .....................  - | 20
Mikołay Biegay ....................  1 |  3   Jan Kępa ..........................  - | 13
Sebestyan Piotrowski ..............  - | 18   Grzegorz Wolak ....................  - | 10
Wawrzyniec Biegay .................  - | 18   Błażey Furman .....................  - | 10
Stanisław Wóycik ..................  - | 18   Mikołay Kawka .....................  - | 18
Krzysztof Czeley ..................  - | 15   Józef Wilczek .....................  - |  4
Jędrzey Janczorek .................  - | 15   Woyciech Bus ......................  1 | 12
Maciey Kuśmierczyk ................  - | 14   Marcinowa Ćwiekowa ................  - | 18
Woyciech Kępa .....................  - | 10   Antoni Mazurkiewicz Szafarz .......  - |  -
Woyciech Koza .....................  - | 18   Łukasz Macąb ......................  - |  6
Marcin Koza .......................  - | 18   Józef Koza ........................  - |  6
Jan Orzust ........................  - | 18   Skalina Wdowa .....................  - |  6
Maciey Młynarczyk .................  - | 18   Antoni Zdybik .....................  1 | 10
Stanisław Piotrowczyk .............  - | 18   Miasto
Góry y Podlesie                                Michał [Maluśkiewicz?] ............  - | 23
Walenty Michot ....................  - | 18   Antoni Budalski ...................  - |  3
                            Latus .. 20 | 24.                                Latus .. 19 | 24.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 234,
        "pagina": "fol. 118r",
        "data_rok": "1757",
        "osoby_i_podmioty": "[Mikołaj Kawka] / [Jędrzejowa Połokowiczowa] / [Sobek Zdybik] / [Jan Zdybicki] / [Antoni Zanieski] / [Grzegorz Zdyb] / [Szymon Bielecki] / [Jakub Wojciechowski (ślusarz)] / [Antoni Okoń] / [Jakub Wróbel] / [Antoni Dudek] / [Antoni Lantowski] / [Marcin Kwiatkowski] / [Wojciech Stachowicz] / [Jan Okoń] / [Wawrzyniec Łożoniak] / [Szymon Raiowski] / [Wojciech Bieniakowski] / [Jan Przecławski] / [Antoni Kawęcki] / [Stanisław Pilaszkiewicz] / [Antoni Latosiewicz] / [Jakub Grzymek] / [Franciszek Szubrowski] / [Adam Łożoniak] / [Michał Łożoniak] / [Antoni Petrykowski] / [Wdowa Słomkowska] / [Antoni Kołton] / [Antoni Suliczyński] / [Kazimierz Młynarski] / [Maciej Dryga] / [Franciszek Barankiewicz] / [Wojciech Połokowicz] / [Antoni Kępa] / [Krzysztof Kusak] / [Kazimierz Tokarski] / [Adam Zandel] / [Wojciech Wilk] / [Augustyn Piasecki] / [Maciej Łapa] / [Walenty Rachoń] / [Bogucina wdowa] / [Tomasz Krasowski] / [Balcer Kacimirski] / [Kazimierz Pilaszkiewicz] / [Maciej Walczyński] / [Jędrzej Kępa] / [Maciej Kępa] / [Walenty Jorgiel] / [Grzegorz Jardzyk] / [Adamowa Tokarzowa] / [Wojciech Frankiewicz] / [Marcin Morel] / [Antoni Pilaszkiewicz] / [Antoni Połokowicz] / [Wawrzyniec Jardzyk] / [Sobek Zdybik] / [Jędrzejowa Keykowa] / [Jędrzej Kędziora] / [Alexander Budalski] / [Szymon Marszałkowski] / [Jan Kołecki] / [Franciszek Grzymała Dzierżanowski]",
        "kategoria": "Sympla 1757",
        "opis_sprawy": "Zakończenie Sympli z maja 1757 r. (Miasto Kraśnik — 63 pozycje: Latus 12 zł 18 gr i Latus 7 zł 23 gr) oraz Compendium Laterum Sympli: 18.14 + 16 + 20.24 + 19.24 + 12.18 + 7.23 = Summa glis 95 zł 13 gr (słownie: dziewięćdziesiąt pięć y groszy trzynaście), podpis F. Dzierżanowski.",
        "kwoty_i_podatki": "Kolumna 1 Latus: 12 zł 18 gr; Kolumna 2 Latus: 7 zł 23 gr; Summa glis Sympli 1757 r.: 95 zł 13 gr",
        "transkrypcja": """[KOLUMNA 1: Miasto cd.]               Zł | Gr   [KOLUMNA 2: Miasto cd.]               Zł | Gr
Mikołay Kawka .....................  - |  9   Woyciech Wilk .....................  - |  8
Jędrzeiowa Połokowiczowa ..........  - |  3   Augustyn Piasecki .................  - | 12
Sobek Zdybik ......................  - |  8   Maciey Łapa .......................  - | 15
Jan Zdybicki ......................  - | 10   Walenty Rachoń ....................  - | 15
Antoni Zanieski ...................  - |  6   Bogucina Wdowa ....................  - |  8
Grzegorz Zdyb .....................  - |  3   Tomasz Krasowski ..................  - |  8
Szymon Bielecki ...................  - |  3   Balcer Kacimirski .................  - |  8
Jakub Woyciechowski ...............  - |  6   Kazimierz Pilaszkiewicz ...........  - | 15
Antoni Okoń .......................  - |  5   Maciey Walczyński .................  - |  6
Jakub Wróbel ......................  - | 12   Jędrzey Kępa ......................  - |  3
Antoni Dudek ......................  - |  5   Maciey Kępa .......................  - | 10
Antoni Lantowski ..................  - |  5   Walenty Jorgiel ...................  - |  8
Marcin Kwiatkowski ................  - |  6   Grzegorz Jardzyk ..................  - |  8
Woyciech Stachowicz ...............  - |  6   Adamowa Tokarzowa .................  - |  3
Jan Okoń ..........................  - |  6   Woyciech Frankiewicz ..............  - |  2
Wawrzyniec Łożoniak ...............  - |  3   Marcin Morel ......................  - | 20
Szymon Raiowski ...................  - |  6   Antoni Pilaszkiewicz ..............  - |  4
Woyciech Bieniakowski .............  - |  5   Antoni Połokowicz .................  - | 14
Jan Przecławski ...................  - | 28   Wawrzyniec Jardzyk ................  - |  7
Antoni Kawęcki ....................  - |  4   Sobek Zdybik ......................  - | 10
Stanisław Pilaszkiewicz ...........  - |  6   Jędrzeiowa Keykowa ................  - | 10
Antoni Latosiewicz ................  - |  2   Jędrzey Kędziora ..................  - |  5
Jakub Grzymek .....................  - |  6   Alexander Budalski ................  - |  8
Franciszek Szubrowski .............  - |  2   Szymon Marszałkowski ..............  - | 12
Adam Łożoniak .....................  - | 14   Jan Kołecki .......................  - | 16
Michał Łożoniak ...................  - |  3                                Latus ..  7 | 23.
Antoni Petrykowski ................  - |  3
Wdowa Słomkowska ..................  1 | 10   Compendium Laterum Sympli
Antoni Kołton .....................  - |  8     1mum Latus ...................... 18 | 14
Antoni Suliczyński ................  - |  6     2dum Latus ...................... 16 |  -
Kazimierz Młynarski ...............  - | 24     3tium Latus ..................... 20 | 24
Maciey Dryga ......................  - |  6     4tum Latus ...................... 19 | 24
Franciszek Barankiewicz ...........  - |  6     5tum Latus ...................... 12 | 18
Woyciech Połokowicz ...............  - | 10     6tum Latus ......................  7 | 23
Antoni Kępa .......................  1 | 10                            Summa glis 95 | 13.
Krzysztof Kusak ...................  - | 26
Kazimierz Tokarski ................  - | 20   Dico wynosi Sympla teraźnieysza dzie-
Adam Zandel .......................  - |  6   więćdziesiąt pięć y groszy Trzynaście
                           Latus .. 12 | 18.  którą podpisuię. Datt ut supra.
                                                               F. Dzierżanowski.""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 235,
        "pagina": "fol. 119r",
        "data_rok": "1763–1769",
        "osoby_i_podmioty": "[Bernard Skrzyszewski (Proboszcz Kraśnicki)] / [Ksiądz Proboszcz Kraśnicki] / [Konwent Kraśnicki Kanoników Regularnych] / [Konopacki (Pisarz Sądu)]",
        "kategoria": "Kwity wyderkafu kościelnego 1763–1769",
        "opis_sprawy": "Siedem kolejnych rocznych pokwitowań odbioru czynszu wyderkafowego od Miasta Kraśnika dla Kościoła i Konwentu Kanoników Regularnych Laterańskich w Kraśniku za lata 1763, 1764, 1765, 1766, 1767, 1768 i 1769 (po 71 zł 25 gr 1 szel. rocznie), podpisanych przez Proboszcza Kraśnickiego (w latach 1768–1769 imiennie przez X. Bernarda Skrzyszewskiego); na dole dopisek: 'Konopacki Pisarz Sądu'.",
        "kwoty_i_podatki": "Roczna rata wyderkafu: 71 zł 25 gr 1 szel. (łącznie za 7 lat: 502 zł 27 gr 1 szel.)",
        "transkrypcja": """Anno Dni 1763 d. 26 Janu. odebrałem od Miasta
Kraśnickiego Wyderkafu należącego Kościołowi y Konwentowi
Ichmościów Xięży Kanoników Regularnych Laterańskich coro-
cznie to iest pro Anno 1762 a kończącego się w tym Roku ut supra
na Świętych Trzech Królów złotych Polskich 71 groszy 25 szeląg 1
Dico siedmdziesiąt y ieden groszy dwadzieścia pięć szeląg ieden.
Z czego kwituię y Ręką się własną podpisuię. X. Proboszcz Kraśnicki.

Anno Dni 1764 d. 9 February odebrałem od Miasta
Kraśnickiego Wyderkafu należącego Kościołowi y Konwentowi
Ichmościów Xięży Kanoników Regularnych Laterańskich corocznie
to iest za Rok przeszły 1763 a kończący się w tym Roku ut supra
na Świętych Trzech Królów złotych Polskich siedmdziesiąt ieden
groszy dwadzieścia pięć szeląg ieden. Z czego kwituię y ręką
się własną podpisuię. X. Proboszcz Konwentu Kraśnickiego m.p.

Anno Dni 1765 d. 24 January odebrałem Wyderkafu
od Miasta Kraśnickiego Kościołowi y Konwentowi należącego
corocznie złotych Polskich currenti moneta 71 dico siedmdzie-
siąt ieden szelągami groszy 25 i szeląg ieden na co się dla lepszey
wiary podpisuię Anno et die ut supra. X. Proboszcz Kraśnicki.

Anno Dni 1766 d. 11ma January odebrałem Wyderkaffu
od Miasta Kraśnickiego Kościołowi y Konwentowi należącego coro-
cznie złotych Polskich currenti moneta 71 dico siedmdziesiąt y
ieden szelągami groszy 25 dico dwadzieścia pięć y szeląg ieden na
co się podpisuię X. Bernard Skrzyszewski Proboszcz Kraśnicki m.p.

Anno Dni 1767mo d. 15 Jan. odebrałem Wyderkafu od
Miasta Kraśnickiego Kościołowi y Konwentowi należącego co-
rocznie na Trzy Króle złotych Polskich currenti moneta 71 dico
siedmdziesiąt ieden szelągami groszy 25 y szeląg ieden na co się
dla lepszey wiary y waloru podpisuię d. Anno ut supra X. Proboszcz m.p.

Anno Dni 1768 d. 15 January odebrałem od Miasta Wy-
derkafu należącego corocznie Kościołowi Konwentowi Kraśnickie-
mu na Trzy Króle złotych Polskich currenti moneta 71 dico
siedmdziesiąt i ieden groszy 25 i szeląg ieden na co się podpisuię
Anno d. ut supra. Xiądz Bernard Skrzyszewski Proboszcz Kraśnicki m.p.

Anno Dni 1769 d. 20a January odebrałem od Miasta
Wyderkafu należącego corocznie Kościołowi y Konwentowi
Kraśnickiemu na Trzy Króle złotych Polskich currenti mo-
neta 71 dico siedmdziesiąt ieden groszy 25 szeląg ieden
na co się podpisuię Anno ut supra d. Eodem X. Proboszcz Kraś. m.p.

                    Konopacki Pisarz Sądu""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 236,
        "pagina": "fol. 119v",
        "data_rok": "1827",
        "osoby_i_podmioty": "[Doliński (Sąd Pokoju Powiatu Kraśnickiego)]",
        "kategoria": "Nota lustracyjna 1827",
        "opis_sprawy": "Nota urzędowa Sądu Pokoju Powiatu Kraśnickiego z 14 lipca 1827 r. (na polecenie Trybunału Cywilnego Województwa Lubelskiego nr 3076) opisująca objętość i stan księgi nr 12 (karty 1–118 z aktami 1708–1757 oraz karta 119 z pokwitowaniami wyderkafu kościelnego, dobra oprawa w skórkę), podpisana przez Dolińskiego SPK.",
        "kwoty_i_podatki": "Brak (nota archiwalno-sądowa z 14 VII 1827 r.)",
        "transkrypcja": """Ninieysza Księga Nro 12 Miasta Kraśnika
Elekcye i Rachunki z Magistratem od Roku
1708 do 1757 Obeymuiąca, od Karty 1 do 118
liczbą włącznie oznaczona — Z tym nadmienieniem
iż na karcie ostatniey pokwitowania o Wyderkaf-
fow Kościołowi Kraśnickiemu należących znaydu-
ią się — i w końcu tey Księgi Kart kilka niepisa-
ne y niefoliowane — Oprawna w Skórkę dobra —
Co wskutek Polecenia Wysokiego Trybunału
Cywilnego Woiewództwa Lubelskiego z dnia 14
Lipca 1827 roku Nro 3076 przy podpisaniu y przy-
łożeniu Pieczęci Sądu Pokoiu Powiatu Kraśnic-
kiego dopełniono.

                    Doliński SPK [Sąd Pokoju Kraśnicki]""",
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 237,
        "pagina": "Metryka końcowa",
        "data_rok": "1959",
        "osoby_i_podmioty": "Brak podmiotów historycznych (karta metryki archiwalnej z 1959 r.)",
        "kategoria": "Metryka mikrofilmu 1959",
        "opis_sprawy": "Końcowa karta metryki mikrofilmowej Wojewódzkiego Archiwum Państwowego w Lublinie z 11 IX 1959 r. dla tomu nr 12 Akt Miasta Kraśnika (mikrofilm nr 110361, 'Koniec').",
        "kwoty_i_podatki": "Brak",
        "transkrypcja": """WOJEWÓDZKIE
ARCHIWUM PAŃSTWOWE
LUBLIN

AKTA MIASTA: KRAŚNIKA
NR TOMU 12
NR MIKROFILMU 110361

LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ
Koniec
DN. 11 M-C 9 ROK 1959 r.""",
        "link_swa": LINK_SWA,
    },
]

assert len(part10_records) == 12

all_records = part9 + part10_records
assert [int(r["nr_skanu"]) for r in all_records] == list(range(1, 238))

out_path = "/home/ubuntu/workspace/Gen/main_data_j28_part10.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(all_records)} rekordów do {out_path}")
