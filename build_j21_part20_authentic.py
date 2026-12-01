import json

with open('/home/ubuntu/workspace/Gen/main_data_j21_part19.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

data = [r for r in data if r['nr_skanu'] <= 475]

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"

new_records = [
    {
        "nr_skanu": 476,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 240r",
        "data_rok": "1684",
        "data_szczegolowa": "17 III 1684",
        "kategoria": "Asekuracja / Wizja Szkody Wodnej",
        "osoby_i_podmioty": "Jan Grymuza (ławnik przysięgły), Herszko Wigdor (Żyd kraśnicki), Paweł Konkowski (podwójci), Jakub Wardęga, Wojciech Wardęga, Tomasz Jajczyk",
        "kwoty_podatki": "7 złp (asekuracja)",
        "opis_pozycji": "1) Koniec asekuracji Jana Grymuzy dla Herszka Wigdora Żyda na 7 złp do Kwietnej Niedzieli; 2) Wizja szkód wodnych na polach (17 III 1684) dokonana przez Pawła Konkowskiego i Jana Grymuzę z instancji Jakuba i Wojciecha Wardęgów oraz Tomasza Jajczyka.",
        "transkrypcja": """240

Żydowi Kraśnickiemu że mu odda Summy Złotych Siedm na blisko przyszłą Kwietną Niedzielę.
Która Assecuratia iest do Akt ninieyszych przyjęta y zapisana.

Actum Feria Sexta ante Dominicam Passionis Quadragesimalem proxima Die Decima Septima Martii 1684.
[Na marginesie: Visio damni in Agris ad Instantiam Wardęgow Edita.]
Na Instantią Uczciwych Jakuba y Woyciecha Wardęgow, także Thomasza Jajczyka Przedmieszczan Kraśnickich, będąc Sławetni Paweł Konkowski Podwóyci y Jan Grymuza Ławnik Przysięgli Kraśniccy od Urzędu ninieyszego deputowani na obaczenie Pola y szkód wodnych przez Wodę iakoby z okazyey pomienionego Jajczyka Wardęgowom poczynionych: takową Nizney Relatią uczynili Wyshoma za naznaczenia Urzędu ninieyszego widzieć Szkody którą sobie Jakub y Woyciech Wardęgowie w Polach z okazyey Jajczyka przez Wodę poczynioną pretenduią. Widzieliśmy tedy że Wody zebrawszy z dworu y z Gościńca nie mało sobie uczyniły przez Pole Jajczykowe, aż to mu miedza nie popsuwały; które Wody że się przedarły na drogę ku Polu Wardęgow, którzy niechcąc mieć Szkody przez nie w Polach swoich, zatamowali ie na drodze; y widzieliśmy to zatamowanie przekopane którym się puściła na Pola pomienionych Wardęgow. Jednak ta woda nie z okazyey Jajczyka przepłynęła ale na Pola Wardęgowe, ale sama przez się; gdyż iey trudno miał kto utrzymać.

W Sprawie y Akciey do Urzędu ninieyszego Woytowskiego y Ławniczego...""",
        "uwagi": "Kontynuacja z #475; początek sprawy na dole dokończony na #477.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 477,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 240v",
        "data_rok": "1684",
        "data_szczegolowa": "17 III 1684",
        "kategoria": "Sprawy Rzemieślnicze / Dług za Źrebca",
        "osoby_i_podmioty": "Błażej Stachowicz (towarzysz szewski), Wojciech Nogaj (szewc), Stanisław Pochwata [Pochwała?], Jakub Lis",
        "kwoty_podatki": "15 złp (za źrebca), grzywny i nawiązka",
        "opis_pozycji": "1) Dekret między Błażejem Stachowiczem (towarzyszem rzemiosła szewskiego) a Wojciechem Nogajem (szewcem) o pobicie, zniewagi, myto zarobne i dług; 2) Pozew Stanisława Pochwaty [Pochwały?] przeciw Jakubowi Lisowi o 15 złp za źrebca (dylacja).",
        "transkrypcja": """240v

Ławniczego Kraśnickiego przez Pozwanego Błażeia Stachowica Towarzysza Rzemiosła Szewskiego przeciwko Woyciechowi Nogaiowi Szewcowi Mieszczaninowi Kraśnickiemu o słowne Zniewagi Myto zarobne y Dług intentowaney przed Urząd ninieyszy. Ponieważ się to z Obdukciey przez Aktora uczynioney pokazuie że Pozwany pobił. Za czym loco Mulcta Urzędowi grzywien dwie, Emenda zaś Aktorowi w siedm tylko y Litis expensas odłożyć. Dług pożyczany według porachowania się w siedm za niedziel dwie oddać. w siedm za wzaiemnie przeprosić: O myto zaś albo raczej parę zarobne że się Pozwany w Akta pretenduie ma bydź porachowane w siedm w blisko przyszły Poniedziałek y co się stanie ma Pozwany in Instanti Actora uspokoić nakazuie władzą ninieyszego Dekretu.
[Na marginesie: Decretum inr Stachowicz et Nogay fatum.]
Który Dekret strony obiedwie za rzecz osądzoną przyjęły.

[Na marginesie: Pochwata Lis.]
Na dzisieyszym Terminie z przypozwania przypadaiącym Uczciwy Stanisław Pochwata [Pochwała?] Przedmieszczanin Kraśnicki przełożył Skargę na Uczciwego Jakuba Lisa Przedmieszczanina Kraśnickiego o Złotych Piętnaście za źrebca które mu Pozwany miał oddać ieszcze na S. Marcin a do tych czas nie oddał y oddać nie chce Prosząc z niego Sprawiedliwości.
Pozwany z przeciwney Strony stanąwszy żądał sobie o pozwolenie Dylatiey na dowód że me rzetelnie powiedaiąc że ten koń potemem w ręku szwankował, za czym tedy ninieyszy takowey mu Dylatiey do przyszłych Sądów pozwolił sub eodem Juris Vigore.
[Kustosz: Na dzi-]""",
        "uwagi": "Kontynuacja sprawy Pochwata vs Lis na #484–#486.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 478,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 241r",
        "data_rok": "1684",
        "data_szczegolowa": "17 III 1684",
        "kategoria": "Spadek po Córce / Świadkowie w Sporze Rajców",
        "osoby_i_podmioty": "Marina Grotowa, Sebastian Korecki (szewc), Maciej Pilaszkowic (burmistrz), Stanisław Nawrocki (rajca dawny), Felix Juda (Żyd obywatel kraśnicki)",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Sprawa Mariny Grotowej przeciw zięciowi Sebastianowi Koreckiemu (szewcowi) o wydanie rzeczy po zm. córce (bawełnica, skrzynia, spódnica); 2) Przesłuchanie pierwszego świadka (Felixa Judy Żyda) w sporze burmistrza Macieja Pilaszkowica ze Stanisławem Nawrockim.",
        "transkrypcja": """241

Na dzisieyszym Terminie z przypozwania przypadaiącym Uczciwa Marina Grotowa przełożyła Skargę na Uczciwego Sebastiana Koreckiego Szewca Mieszczanina Kraśnickiego Pozwanego A to, aby Pozwany Aktorce Sierotę po śmierci Córki iey a Małżonki swoiey to iest Bawełnicę Skrzynię pustą y Spódnicę powrócił.
Z przeciwney Strony Pozwany oczywiście stanąwszy wniósł. Iż bawełnicę Nieboszczka na swą potrzebę zastawiła, którą wolno Aktorce wykupić Spódnicę zaś na pogrzeb przedał. Skrzynię gotówem wydać petens libertatem.
Urząd tedy ninieyszy ponieważ Pozwany twierdzi że Bawełnicę Nieboszczka na swą potrzebę zastawiła, aby ią Aktorka swoimi Pieniędzmi wykupiła. Co się tycze Spódnice którą Pozwany na pogrzeb przedał: w tym Jure kę wolnym Sąd Pozwanego czyni. A Skrzynię aby Aktorce powrócił nakazuie. Władzą ninieyszego Dekretu.
Którym się obiedwie Stronie contentowały.

[Na marginesie: Pilaszkowicz con Nawrocki.]
W Sprawie Sławetnego Pana Macieia Pilaszkowica Burmistrza Kraśnickiego Aktora przeciwko Sławetnemu Stanisławowi Nawrockiemu Dawnemu Raycy Pozwanemu o zniewagi y inne zarzuty w Impotitiey wyżey opisane do Urzędu ninieyszego intentowaney Świadkowie niżey opisani na Instantią Aktora będąc pozwani formam et Juramentum iuxta dictionem sobie quoad hunc tantummodo Actum attinet przysięgą pod przysięgą cielesną którą w Bóżnicy wykonać maią zeznali.
Pierwszy Świadek Niewierny Felix Juda Żyd Obywatel Kraśnicki zeznał Niedawnego czasu pomnieć nie mogę którego Dnia stał Pan Pilaszkowicz we Wrotach Domu swego a w tym szedł Pan Nawrocki y zawołał go... [kustosz: go Pan]""",
        "uwagi": "Zeznania żydowskich obywateli w sporze chrześcijańskich rajców (przysięga w bóżnicy); ciąg dalszy na #479.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 479,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 241v",
        "data_rok": "1684",
        "data_szczegolowa": "17 III 1684",
        "kategoria": "Spór Burmistrza z Rajcą / Świadkowie i Protestacja",
        "osoby_i_podmioty": "Felix Juda (Żyd), Icyk [Ileyzyk / Leyzyk?] (Żyd), Maciej Pilaszkowic (burmistrz), Stanisław Nawrocki (rajca dawny), Tomasz Jajczyk",
        "kwoty_podatki": "1200 złp (wzmianka w zarzucie)",
        "opis_pozycji": "1) Dokończenie zeznania Felixa Judy oraz zeznanie drugiego świadka Icyka [Ileyzyka?] Żyda o kłótni Pilaszkowica z Nawrockim; 2) Protestacja Stanisława Nawrockiego o kalumnię (zarzut zabrania 1200 złp miejskich) potwierdzona pod przysięgą przez Tomasza Jajczyka.",
        "transkrypcja": """241v

go Pan Pilaszkowicz do siebie, y rzekł mu Panie Stanisławie widzicie że Nas z Chmielowa grabią y biorą a wy na to nic z inną Rękomią nie dbacie. Na co odpowiedział Pan Nawrocki: kiedy waszych biorą to y my ich brać będziemy. Na co znowu rzekł Pan Pilaszkowicz albo to tak brać iakoś zabrał Mieyskich Dwanaście set Złotych Pieniędzy y Siedesz na Ulicy. Na to mu znowu rzekł P. Nawrocki kiedy mnie ty dowiedziesz że ia zabrał takie pieniądze to y ty mnie Drzewo zabrawszy Domeś sobie z niego zbudował. Et tantum deposuit.

Drugi Świadek Niewierny Icyk [Ileyzyk / Leyzyk?] także Żyd Obywatel Kraśnicki z pierwszym Świadkiem się we wszystkim zgadzaiąc zeznał które świadectwo iest do Ksiąg przyjęte.

Et hic Subinde coram Officio et Actis praesentibus Advocatialibus et Scabinalibus personaliter existens Famatus Stanislaus Nawrocki Consul antiquus graviter solennissime eodem officio me contra dictum Famatum Pilaszkowicz Proconsulem protestatus est in eum modum Iż Pan Pilaszkowicz nie contentuiąc się pierwszą calumnią ważył się Inquisitię ponowić co mu był pierwsze zadał, będąc na Ustępie.

In cuius Protestationis Verificationem Statuit idem Protestans pro Testimonio Honestum Thomam Jajczyk tacito Termino statum qui sub Juramento corporali per elevationem duorum digitorum manus dextrae recognovit. Mówił Pan Pilaszkowicz na Pana Nawrockiego że ty Nawrocki szkodowawszy Miasto Żydów y całe Pospólstwo y zabrawszy pieniędzy na Dwanaście set Złotych z Miasta siedzisz. O co się Pan Nawrocki przedemną oświadczył... [kustosz: Panem]""",
        "uwagi": "Ciąg dalszy na #480.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 480,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 242r",
        "data_rok": "1684",
        "data_szczegolowa": "17 III 1684",
        "kategoria": "Spór Burmistrza z Rajcą / Sprawa o Szkody Wodne",
        "osoby_i_podmioty": "Maciej Pilaszkowic, Stanisław Nawrocki, Tomasz Jajczyk, Jakub Wardęga, Wojciech Wardęga, Marcin Stadnicki, Wawrzyniec Kilianek, Bartłomiej Rodzonek",
        "kwoty_podatki": "1200 złp (wzmianka)",
        "opis_pozycji": "1) Powtórna protestacja Stanisława Nawrockiego i dylacja na 2 tygodnie w sporze z Maciejem Pilaszkowicem; 2) Sprawa Tomasza Jajczyka przeciw Jakubowi i Wojciechowi Wardęgom (z udziałem M. Stadnickiego, W. Kilianka i B. Rodzonka) o zatamowanie wody na drodze.",
        "transkrypcja": """242

Tandem in facie officii praesentis idem Famatus Pilaszkowicz Proconsul obiecit eidem Famato Nawrocki his formalibus: Żeś Zdrayca Miastów na Dwanaście set Złotych szkodował Żydów y całe Pospólstwo.
De quo iterum atque iterum ibidem Famatus Nawrocki contra eundem Famatum Pilaszkowicz protestatus est.
Urząd tedy ninieyszy Świadectwo przez Actora wywiedzione y Protestatią przez Pozwanego zaniesioną przyiąwszy Ponieważ obie Strony takie rzeczy poradawały Tedy stosuiąc się do pierwszego Dekretu, aby sobie tego dowodziły na co się obiema Stronom Dylatiey do tygodnia pozwala nakazuie A potem decydować będzie co sprawiedliwość y słuszność pokaże.

[Na marginesie: Jajczyk with Wardęgowie.]
Na Terminie ninieyszym z Pozwu przypadaiącym Uczciwy Thomasz Jajczyk Przedmieszczanin Kraśnicki przełożył Skargę na Pozwanych Jakuba Wardęgę y Woyciecha Brata iego Przedmieszczan Kraśnickich o to Pozwanych Iż pomienieni Pozwani zatamowawszy Wodę na drodze która z Dunegow [?] ze brata przepusciła ią na Pole Aktora przez co Aktor ma szkodę w Polach Prosząc aby mu te szkody nagrodzili y o to karani byli.
Z przeciwney Strony pomienieni Pozwani tudzież Marcin Stadnicki, Wawrzyniec Kilianek y Bartłomiey Rodzonek wnieśli iż kto chce bydź bez szkody w gruntach od takowey wody powinien sobie bronić że zaś Aktor nie broni wody też trudno z góry spływaiącey utrzymać tedy nikt temu niewinien ieśli ma iaką szkodę. Petentes Libertatem.
Urząd tedy ninieyszy zrozumiawszy z Wizyey expedioney że ta Woda która się z pospolitych Pól schodzi bez przyczyny Pozwanych Aktorowi Szkodę w rolach poczyniła tedy ich wolnych od Impeticiey... [kustosz: Actora]""",
        "uwagi": "Dokończenie dekretu w sprawie wodnej na #481.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 481,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 242v",
        "data_rok": "1684",
        "data_szczegolowa": "17 III 1684",
        "kategoria": "Deputacja Wodna / Wizja w Domu Burmistrza",
        "osoby_i_podmioty": "Paweł Konkowski (podwójci), Sebastian Batykowicz [Małachowicz?] (ławnik), Jan Grymuza (ławnik), Wojciech Banachowic [Łanaszkowic?] (ławnik), Jan Łogakowski (pisarz), Krzysztof Sala [Sała?] (wójt przedm.), Paweł Maciej [?] (wójt przedm.), Stanisław Nawrocki, Maciej Pilaszkowic, Stanisław Grymuza (rajca), Moszkowicz (Żyd lokator)",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Powołanie deputacji urzędowej do wyznaczenia miedzów spływu wody na przedmieściu; 2) Wizja w domu burmistrza Macieja Pilaszkowica na żądanie Stanisława Nawrockiego w sprawie wbudowanego drzewa sosnowego i dębowego (w izdebce zamieszkałej przez Moszkowicza).",
        "transkrypcja": """242v

Actora czyni. Jednak chcąc zabieżeć dalszey Szkodzie którey się obawiają tameczni Przedmieszczanie na naznaczenie Meatów którędy by spływała bez Szkody sąsiadów, Sławetnych Pawła Konkowskiego Podwóyciego Sebastiana Batykowicza [Małachowicza?] Jana Grymuzy Woyciecha Banachowica [Łanaszkowica?] Ławników y Jana Łogakowskiego Pisarza także Krzysztofa Salę [Sałę?] y Pawła Macieia [?] Woytów Przysięgłych Przedmieyskich Kraśnickich deputuie.
Który Dekret od obodwoch Stron akceptowany y do Akt ninieyszych zapisany.

[Na marginesie: Visio ad Instantiam D. Nawrockiego.]
Na Instantią Sławetnego Stanisława Nawrockiego w Sprawie przez Sławetnego Macieia Pilaszkowica Burmistrza Kraśnickiego iemuż intentowaney będący Sławetni Pan Stanisław Grymuza Rayca Paweł Konkowski Podwóyci Sebastian Batykowicz [Małachowicz?] Woyciech Łanaszkowic [Banachowic?] y Jan Grymuza Ławnicy także Jan Łogakowski Pisarz Przysięgli Kraśniccy Deputowani zaszli do Domu pomienionego Sławetnego Pana Macieia Pilaszkowica na widzenie y uznanie Drzewa Pana Nawrockiego w Budynku P. Pilaszkowica. Przed którymi opowiedział Pan Nawrocki że w ścianie Izdebki kędy dopot Moszkowicz mieszka iest iego troie Drzewa Sosnowego. Co chcąc widzieć PP Deputowani wszedłszy do Izby widzieli w zapieczney ścianie Drzewa troie od spodku sosnowego a troie we środku dębowego, ostatek zaś widzieli kilkoro drzewa z wierzchu, ale trudno rozeznać mieli czyie by było. I to też referował Pan Nawrocki że tu miał Pan Pilaszkowicz Drzewa swe... [kustosz: go wiele]""",
        "uwagi": "Dokończenie wizji na #482.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 482,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 243r",
        "data_rok": "1684",
        "data_szczegolowa": "17 III 1684",
        "kategoria": "Wizja w Domu / Wyznaczenie Miedzów na Piasku",
        "osoby_i_podmioty": "Pilaszkowicowa (żona Macieja), Stanisław Nawrocki, Herszko (Żyd lokator), Maciej Pilaszkowic, Paweł Konkowski, Sebastian Batykowicz [Małachowicz?], Jan Grymuza, Wojciech Łanaszkowic [Banachowic?], Jan Łogakowski, Krzysztof Sala [Sała?], Paweł Maciej [?], Tomasz Jajczyk, Bartłomiej Rodzonek, Jan Kilian, Marcin Stadnicki, Grzegorz Siadzik",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Koniec wizji w domu Pilaszkowica (oświadczenie Pani Pilaszkowicowej oraz spór o szafę w izbie u Herszka); 2) Wyznaczenie pierwszych 3 miedzów odpływu wody na przedmieściu Piasek (Jajczyk/Rodzonek, Kilian/Rodzonek, Stadnicki/Siadzik).",
        "transkrypcja": """243

go wiele y tam na górze złożonego. Co y sama P. Pilaszkowicowa przyznała że było, ale ie P. Nawrocki iakiegoś wedziurał [?] poodbierać powiedała także że y gonty odebrał. W Izbie zaś u Herszka pokazał także tenże P. Nawrocki Szafę nade drzwiami swoie bydź własną twierdząc czego y Pan Pilaszkowicz nie negował, ale że ią Herszko Panu Nawrockiemu zastawił referował.
Quod quidem Relatio Visionis Actis praesentibus est connotata.

[Na marginesie: Assignatio meatuum Aquae de Agris destituti.]
Z Dekretu w Sprawie przez Thomasza Jajczyka Przedmieszczanina Kraśnickiego Aktora Jakubowi y Woyciechowi Wardęgom Bratom Rodzonym Przedmieszczanom Kraśnickim względem Szkód w Polach przez wodę iakoby z okazyey Wardęgow poczynionych do Urzędu Woytowskiego y Ławniczego Kraśnickiego intentowaney ferowanego dnia dzisieyszego między stronami będąc Deputowani Sławetni Paweł Konkowski Podwóyci Sebastian Batykowicz [Małachowicz?] Jan Grymuza Woyciech Łanaszkowic [Banachowic?] Ławnicy Jan Łogakowski Pisarz Krzysztof Sala [Sała?] y Paweł Maciey Woytowie Przedmieyscy Przysięgli Kraśniccy zeszli na Przedmieście Piasek nazwane; y takowe aby Woda tamecznym Mieszkańcom Szkody nie czyniła meaty iey naznaczyli y poczynić nakazali.
Pierwszy Meat iako z dawności bywał ma bydź Miedzą pośrodku dwóch Gruntów iednego Thomasza Jajczyka drugiego Bartłomieia Rodzonka przezwany.
Drugi między Gruntami Jana Kiliana a Bartłomieia Rodzonka także spólną miedzą.
Trzeci między Gruntami Marcina Stadnickiego y Grzegorza Siadzika także wspólną miedzą.
[Kustosz: Czwarty.]""",
        "uwagi": "Ciąg dalszy miedzów (4–9) na #483.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 483,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 243v",
        "data_rok": "1684",
        "data_szczegolowa": "17 III 1684",
        "kategoria": "Wyznaczenie Miedzów na Piasku (cd.)",
        "osoby_i_podmioty": "Wojciech Kośka [Kostka?], Wojciech Wardęga, Józef Madejczyk, Wojciech Chyłka [Chyta?], Stanisław Łazarski [Łafański?], Sebastian Jajczyk, Kasper Świetec, Marcin Rymarczyk, Stanisław Pałyk [Pacyk?], Marcin Starybrat",
        "kwoty_podatki": "10 grzywien (kara za tamowanie wody)",
        "opis_pozycji": "Wyznaczenie miedzów 4–9 na przedmieściu Piasek (Kośka/Wardęga, Madejczyk/Chyłka, Łazarski/Jajczyk, Świetec/Rymarczyk, Pałyk/Starybrat, Łazarzyński/Wawrzyński) oraz ustanowienie kary 10 grzywien za tamowanie spływu wody.",
        "transkrypcja": """243v

Czwarty między Woyciecha Kośki [Kostki?] y Woyciecha Wardęgi gruntami także spólną miedzą.
Piąty między Józefa Madeyczyka y Woyciecha Chyłki [Chyty?] gruntami także spólną miedzą.
Szósty między gruntami Stanisława Łazarskiego [Łafańskiego?] y Sebastiana Jajczyka spólną miedzą.
Siódmy między Kaspra Świetca y Marcina Rymarczyka gruntami spólną miedzą.
Ósmy między Stanisława Pałyka [Pacyka?] y Marcina Staregobrata gruntami spólną miedzą.
Dziewiąty między Łazarzyńskiem [Łafarzyńskim?] y Wawrzyńskim [Wardężyńskim?] gruntami spólną miedzą.
Których Meatów wzwyż pomienieni wszyscy Sąsiedzi Wodno na opisanych swoich Gruntów spływać miedzą bronić nie maią; y owszem ie aby Woda inszym Sąsiadom w Polach Szkody nie czyniła iako się wyżey opisało przebierać powinni będą. Ktoby zaś takowemu postanowieniu sprzeciwić się miał y na miedzach gruntów swoich takowych meatów przebierać niechciał tedy takowi ieśliby tego ktokolwiek z Sąsiadów miał Szkodę one nagrodzić powinni będą y Winy dziesięć grzywien toties quoties Urzędowi popadać maią. Na co ci wszyscy pomienieni Sąsiedzi którzy przy takowym naznaczeniu mięsc Meatów y uczynieniu takowego porządku byli dobrowolnie pozwolili y aby od Urzędu potwierdzony był żądali.
Na których żądanie Urząd ninieyszy takowe postanowienie y rozporządzenie approbował co do Ksiąg ninieyszych zapisano.
[Kustosz: Actum]""",
        "uwagi": "Ważny dokument regulujący stosunki wodno-gruntowe na przedmieściu Piasek w 1684 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 484,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 244r",
        "data_rok": "1684",
        "data_szczegolowa": "20 III 1684",
        "kategoria": "Świadkowie / Spór o Źrebca",
        "osoby_i_podmioty": "Stanisław Pochwata [Pochwała?], Jakub Lis, Stanisław Kaczorkowicz (ślusarz)",
        "kwoty_podatki": "15 złp (za konia)",
        "opis_pozycji": "Sesja z 20 III 1684 r.: przesłuchanie pierwszego świadka (ślusarza Stanisława Kaczorkowicza) w sprawie Stanisława Pochwaty przeciw Jakubowi Lisowi o 15 złp za kupionego konia.",
        "transkrypcja": """244

Actum Feria Secunda postridie Dominicae Passionis Quadragesimalis Die Vigesima Martii Anno Domini Millesimo Sexcentesimo Octuagesimo Quarto.

[Na marginesie: Testes pro Pochwata con Jacobum Lis.]
Na Terminie dzisieyszym z Dylatiey do odpowiedzenia, rzetelnego wziętey przypadaiącym Uczciwy Stanisław Pochwata [Pochwała?] Przedmieszczanin Kraśnicki Sprawy ninieyszey Aktor stawił na świadectwo niżey mianowanych Świadków w sprawie o zapłacenie źrebca Urodzonemu [Uczciwemu] Jakubowi Lisowi także Przedmieszczaninowi Kraśnickiemu intentowaney Którzy Świadkowie pod cielesną przysięgą będą examinowani y osobno pytani zeznali w ten sposób.

Pierwszy Świadek Uczciwy Stanisław Kaczorkowicz Ślusarz Mieszczanin Kraśnicki zeznał Byłem u Stanisława Pochwaty z Jakubem Lisem którzy mię prosili abym im był dopomógł konia u niego targować, zgodzili się tedy za Złotych Piętnaście przy mnie Lis konia odebrałszy wsiadł na niego y do Domu pojechał; a pieniądze bez żadney trudności w Terminie pewnym na S. Marcin oddać Pochwale obiecał. Działo się to iakoś około S. Bartłomieia w Roku przeszłym. Potym w kilka Niedziel iakoś przed S. Marcinem spotkałem się z Lisem y pytałem go iako mu się ten od Pochwaty nadał Który go schwalił że mi się dobrze nadał Nie wiem tedy co za króle [?] teraz Lis do niego upatrzył. Et tantum deposuit.
[Kustosz: Secundus.]""",
        "uwagi": "Kontynuacja sprawy z #477; świadek 2 i dekret na #485.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 485,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 244v",
        "data_rok": "1684",
        "data_szczegolowa": "20 III 1684",
        "kategoria": "Świadkowie / Dekret o 15 złp",
        "osoby_i_podmioty": "Wawrzyniec Gudel [Cudel / Pądel?], Stanisław Pochwata [Pochwała?], Jakub Lis",
        "kwoty_podatki": "15 złp",
        "opis_pozycji": "Zeznanie drugiego świadka (Wawrzyńca Gudla [Cudla?]) oraz dekret w sprawie Stanisława Pochwaty przeciw Jakubowi Lisowi o 15 złp za konia.",
        "transkrypcja": """244v

Secundus Testis Honestus Laurentius Gudel [Cudel / Pądel?] his formalibus recognovit Prosił mię iakoś blisko przed Święty Bożego Narodzenia Pochwata abym był od niego doszedł do Jakuba Lisa żeby mu oddał Piętnaście Złotych za Konia którego u niego kupił a przy mnie mu obiecał oddać na S. Marcin zleciwszy mi powiedzieć mu to czyli się da o to do Prawa pociągnąć czyli dobrowolnie ten Dług odda. Poszedłem ia tedy do niego y powiedziałem mu to. On bezemnie prosił Pochwaty aby mu do Czwartku poczekał (nie pomnię w którym Dzień do niego chodził) obiecuiąc że mu miał ten dług oddać. Poszedłem ia tedy y powiedziałem to Pochwacie. Ale Lis żadney wzmianki nie czynił o Wadzie tego Konia.

Aktor tedy stosuiąc się do Świadectwa przez się wywiedzionego żądał aby Urząd ninieyszy takowey Summy w Propozyciey opisaney nakazał Pozwanemu zapłacić.

Pozwany zaś rzetelnie odpowiadaiąc wniósł to że nie mogę tego Konia tak płacić iakom go stargował bo mi szwankować począł.

Urząd tedy ninieyszy zrozumiawszy świadectwa że Pozwany od Aktora za Summę 15 Złotych Konia wyżey specyfikowanego kupił y odebrał y bez świadków Aktorowi obiecał, o żadnym Szwanku przedtem ani naymnieyszey wzmianki nie czyniąc, y owszem go przed iednym Świadkiem chwalił. Za czym lubo by się teraz iaki szwank w tym koniu pokazał lubo nie, onegoż Pozwany według Umowy zapłacić y Summę...

[Na marginesie: Decretum inr Pochwata et Lis.]""",
        "uwagi": "Dokończenie dekretu na #486.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 486,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 245r",
        "data_rok": "1684",
        "data_szczegolowa": "22 III 1684",
        "kategoria": "Świadkowie Nawrockiego vs Pilaszkowic",
        "osoby_i_podmioty": "Stanisław Pochwata [Pochwała?], Jakub Lis, Stanisław Nawrocki (rajca dawny), Maciej Pilaszkowic (burmistrz), Wojciech Kominkowicz [Komunikowicz?] (szewc), Jakub (sługa)",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Koniec dekretu Pochwata vs Lis (nakaz zapłaty w przyszłą niedzielę); 2) Sesja z 22 III 1684 r.: przesłuchanie pierwszego świadka Stanisława Nawrockiego przeciw Maciejowi Pilaszkowicowi — szewca Wojciecha Kominkowicza o zabieraniu drzewa i tarcic z domu Nawrockiego.",
        "transkrypcja": """245

o którą iest pozwany sine ulteriori quaestionis obłoku przyszłą niedzielę oddać y litis expensas powrócić nakazał Dekretem ninieyszym.
Który Dekret strony obiedwie przyjęły.

Actum Feria Quarta ante Dominicam Ramis Palmarum proxima d. 22 Martii Ao Dni 1684.

[Na marginesie: Testes Famati Nawrocki con. Fam. Pilaszkowicz.]
Ad Instantiam Famati Stanislai Nawrocki Antiqui Consulis Crasn. Causae citati Testes infrascripti ad Officium praesens Advocatiale et Scabinale Crasn. citati et presentes sub Juramento Corporali per elevationem duorum tertius [digitorum] solum Manus dextrae digitorum contextis Verbis praestito, seorsim ac diligenter examinati existentes in et contra Famatum Matthiam Pilaszkowicz Proconsulem Causae originalem Actorem deposuerunt his formalibus.

Primus Testis Honestus Albertus Kominkowicz [Komunikowicz?] Sutor Incola Crasn. recognovit Na ten czas kiedy Pan Nawrocki odszedł był z Kraśnika; nie pomnię iak to dawno było, szedłem pewnego czasu z kościoła y obaczyłem że z Domu Pana Nawrockiego sługa Jakub z chłopem nieśli do Domu Pana Pilaszkowica Drzewo y Tarcice. Ja idąc zbliżywszy się rzekłem Panu Pilaszkowicowi rozbieracie teraz Dom Nawrockiego; a zaś iak on powróci to będzie w Wmościnym mieszkał aż iego Wmość naprawisz Na co Pan Pilaszkowicz rzekł ia tego Opiekunem iestem... [kustosz: wolno]""",
        "uwagi": "Zeznanie Wojciecha Kominkowicza (ciąg dalszy świadków na #487).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 487,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 245v",
        "data_rok": "1684",
        "data_szczegolowa": "22 III 1684",
        "kategoria": "Świadkowie Nawrockiego vs Pilaszkowic (cd.)",
        "osoby_i_podmioty": "Wojciech Nogaj (szewc), Walenty Błotnicki, Tomasz Koczanowski (szewc), Jakub Sedellus [Szydłowski?], Stanisław Nawrocki, Maciej Pilaszkowic",
        "kwoty_podatki": "czynsz za ogród [5 złp 20 gr? / 10 złp 20 gr?], 5 złp 15 gr (stodoła)",
        "opis_pozycji": "Zeznania dalszych świadków Stanisława Nawrockiego przeciw Maciejowi Pilaszkowicowi: 2) szewc Wojciech Nogaj (o arendzie ogrodu na Podlesiu i sprzedaży stodoły Walentemu Błotnickiemu za 5 złp 15 gr); 3) szewc Tomasz Koczanowski (o zwożeniu gontów z domu Nawrockiego); 4) Jakub Sedellus (początek zeznania).",
        "transkrypcja": """245v

wolno mi to Wy sobie idźcie gdzie wam trzeba: y odszedłem Et tantum deposuit.

Secundus Testis Honestus Albertus Nogay Sutor Incola Crasn. recognovit Po odeyściu Pana Nawrockiego z Kraśnika Objąwszy Pan Pilaszkowicz z nakazania Urzędowego y Administrowania Dobra iego zaarendowałem był u tegoż Pana Pilaszkowica Ogród na Podlesiu leżący y trzymałem go dwie lecie dawałem z niego co rok po Złotych Pięć [Sześć?] y groszy Dziesięć [Dwadzieścia?] razem za dwie lecie Złotych Dziesięć [Trzynaście?] groszy dwadzieścia. Wiem też y to że tenże Pan Pilaszkowicz przedał Stodołę tegoż Pana Nawrockiego (która na był u niego napisana stargował) Walentemu Błotnickiemu za Złotych Pięć groszy Piętnaście Et tantum deposuit.

Tertius Testis Honestus Thomas Koczanowski etiam Sutor Incola Crasn. in hac etiam formata recognovit Gdy był Pan Nawrocki poszedł z Kraśnika y było go kilka czasów idąc z Łaźni mając sam na ten czas potrzeby spotkałem Pana Pilaszkowica co Gonty niósł z Domu Pana Nawrockiego do swego Domu w postronku z iakimś chłopem a indzy za chwilę gonty z Budynku iego obita; y dziwowałem się temu srodze na co ten Dom Pana Nawrockiego burzyć kazał Pan Pilaszkowicz, więcey nie wiem. Et tantum.

Quartus Testis Jacobus Sedellus [Szydłowski?] Senior officii Honor tam senectutis aetatis his formalibus recognovit Po odeyściu Pana Nawrockiego z Kraśnika zostawszy Pan Pilaszkowicz z takowego... [kustosz: zeznał]""",
        "uwagi": "Na kolejnej karcie #488 wpis przeskakuje do lipca 1684 r. (brak dokończenia zeznania 4. świadka).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 488,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 246r",
        "data_rok": "1684",
        "data_szczegolowa": "5 VII 1684",
        "kategoria": "Sprawy Sądowe / Spory Gruntowe i Opieka",
        "osoby_i_podmioty": "Wawrzyniec Piskorek [Piskorz?], Stanisław Myszka [Majka?], Jan Arwanek [Drewnik?], Władysław Soroń [Sroka?], Jan Butka, Wojciech Siadzik [Siedzik?], Katarzyna (córka)",
        "kwoty_podatki": "-",
        "opis_pozycji": "Sesja z 5 VII 1684 r. (karta częściowo zatarta na brzegach): 1) Wawrzyniec Piskorek [Piskorz?] z żoną przeciw Stanisławowi Myszce [Majce?] o ćwierć roli; 2) sprawa Jana Arwanka [Drewnika?]; 3) Władysław Soroń [Sroka?] o łąkę; 4) relacja Jana Butki po zgonie Wojciecha Siadzika i sprawa córki Katarzyny.",
        "transkrypcja": """246

Actum coram Judicio Advocatiali et Scabinali Crasnicen. Feria 4ta post Festum Visitationis B. V. Mariae Anno 1684 [5 VII 1684].

Inter Laurentium Piskorek [Piskorz?] Actorem et Consortem eius Actores et Stanislaum Myszka [Majka?].
W sprawie o ćwierć Roli przez Aktora pozywanej od lat dwudziestu po oycowiznie przedanej; Sąd ninieyszy odsyła tę sprawę do Poniedziałku blisko przyszłego Sąd na deliberatią za dowodem... [tekst zatarty na prawym brzegu].

Inter Joannem Arwanek [Drewnik?] Proconsulem... [zatarte]
... Actorowi o przyjęcie przywileiu... według którego... dylatia do poniedziałku...

Inter Ladislaum Soroń [Sroka?] Actorem et... [zatarte]
... o pozwanie na pokładanie Prawa... o łąkę... [zatarte]

Post Lectionem Taxa Johannem [?]...
Przed tego Jana Butkę zeznawającego Relatią... [zatarte] po śmierci Woyciecha Siadzika [Siedzika?] gdy był zachorował... y córce Katarzynie... opieka... [dolny prawy róg zatarty i postrzępiony].""",
        "uwagi": "Karta silnie uszkodzona na górnym, prawym i dolnym brzegu; zaznaczono fragmenty nieczytelne.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 489,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 246v",
        "data_rok": "1684",
        "data_szczegolowa": "5 VII 1684",
        "kategoria": "Sprawy Sądowe / Żyd Ablik vs Sitarski",
        "osoby_i_podmioty": "Grzegorz Siadzik [Sadzik?], Ablik [Eblik?] (Żyd), Marcin Sitarski (sławetny), Piotr Poniatowski, Tomasz Oparowski [Opacki?], Jadwiga Polakowa [Wolakowa?], Wojciech Butka",
        "kwoty_podatki": "40 złp",
        "opis_pozycji": "1) Sprawa zakrystiana przeciw Grzegorzowi Siadzikowi [Sadzikowi?]; 2) Spór Niewiernego Ablika [Eblika?] Żyda z Marcinem Sitarskim o 40 złp dla Pana Poniatowskiego (dylacja na świadków); 3) Sprawa Tomasza Oparowskiego [Opackiego?] i Jadwigi Polakowej [Wolakowej?] przeciw Wojciechowi Butce.",
        "transkrypcja": """246v

Inter Actorem... Sacristianum Actorem et Georgium Sadzik [Siadzik?] Citatum.
W sprawie... [zatarte] należącey do Kościoła Kraśnickiego od Zakrystiana złożoney według Dekretu... za roszczenie szkód...

Inter Perfidum Ablik [Eblik?] Judaeum Actorem et Famatum Martinum Sitarski.
Ponieważ pozwany Sławetny Marcin Sitarski nie zna aby miał R[eales] 40 zapłacić P. Poniatowskiemu na które od Aktora Żyda obligat; gdy Aktor zaś zabiera się na Świadki którzy przy zawarciu tego przydą Byli Sąd ninieyszy pozwala dylatiey na dwuniedzielne, do Landwójta blisko przyszłego naznaczaiąc Stronom Termin zawity. Suscepit ac connotatum.

Inter Thomam Oparowski [Opacki?] nomine actoris ac Hedvigis Polakowa [Wolakowa?] et Albertum Butka Citatum.
Zgodnie z deklaratiey na kompromis z obodwoch Stron pozwoloney na dzisieyszy Termin odłożoney przychylaiąc się... [reszta strony pusta].""",
        "uwagi": "Kontynuacja sprawy Ablik Żyd vs Sitarski na #490.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 490,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 247r",
        "data_rok": "1684",
        "data_szczegolowa": "12 VII 1684",
        "kategoria": "Przysięga Cielesna / Żyd Ablik vs Sitarski",
        "osoby_i_podmioty": "Ablik [Eblik?] (Żyd), Marcin Sitarski (sławetny), Piotr Poniatowski",
        "kwoty_podatki": "40 złp",
        "opis_pozycji": "Sesja z 12 VII 1684 r. (wigilia św. Małgorzaty): dekret nakazujący Marcinowi Sitarskiemu złożenie przysięgi cielesnej na to, iż 40 złp za woły oddał Szl. Piotrowi Poniatowskiemu w sprawie z Niewiernym Ablikiem [Eblikiem?] Żydem (notatka o apelacji na marginesie).",
        "transkrypcja": """247

[Górna połowa karty całkowicie wyblakła i nieczytelna.]

Actum Feria 4ta pridie Festi S. Margaretae Virginis et Martyris 1684 [12 VII 1684].

Inter Perfidum Ablik [Eblik?] Judaeum Actorem et F. Martinum Sitarski Citatum.
W Sprawie z Dylatiey na Świadki Aktorowi pozwoloney, na dziś przypadłey, a to względem pieniędzy R[eales] 40 które Niewierny Pan Piotr Poniatowski Landwójt [?]... Szl. Piotrowi Poniatowskiemu miał od Aktora Żyda darować, y reprezentuie iako asserit Aktor; iżby dług ten Sławetny Marcin Sitarski oddał. Sąd ninieyszy przesłuchawszy pilnie sententiey stron obodwoch w tej sprawie Ponieważ Aktor Żyd nie stawił Świadków na których się zabierał że oddał R 40 o które sprawa do niegoż zaszła a pozwany Marcin Sitarski protestuie neget de eodem pieniędzy nie ma w sobie od bliskiego tedy pozwanego ad Juramentum Corporale woytowie... za woły że P. Piotrowi Poniatowskiemu oddał... [notatka na lewym marginesie: Appellavit Dnus Judaeus ad Dnum Decanum...].""",
        "uwagi": "Górna część strony wypłowiała; na dole dekret w sprawie Sitarskiego i Żyda Ablika z apelacją na marginesie.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 491,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 247v",
        "data_rok": "1684",
        "data_szczegolowa": "VII 1684",
        "kategoria": "Oblata Kopii / Sprawa o Żyto",
        "osoby_i_podmioty": "Stanisław Nawrocki (rajca), Maciej Pilaszkowic (rajca), Wojciech Bieszkowski [Biernatowski?]",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Oblata kopii pisma przez Stanisława Nawrockiego przeciw Maciejowi Pilaszkowicowi (środek strony wyblakły); 2) Sprawa przeciw Wojciechowi Bieszkowskiemu [Biernatowskiemu?] o miarę żyta.",
        "transkrypcja": """247v

Famatus Stanislaus Nawrocki praesentat contra F. Matthiam Pilaszkowicz Consulem Crasn. ex parata Copia obla...
Ad Offa et Acta praesentia Advocat. et Scab. Crasn. p[ersona]l[ite]r veniens F. Stanislaus Nawrocki... eius gabrella... contra F. Matthiam Pilaszkowicz Consulem Crasn. quas praesentat oblatam parata copia scripta tenoris talis: Sławny P. Woyt et Collegia swymi Ratusza...

[Środek karty całkowicie wyblakły i nieczytelny.]

Inter Joannem [?] Actorem et Albertum Bieszkowski [Biernatowski?] Citatum.
Na terminie dzisieyszym z dylatiey przypadaiącym... o miarę żyta... Sąd ninieyszy pozwala narzeczenia do Landwójta... Albertus Bieszkowski [Biernatowski?] złożył oświadczenie o mierze żyta... przysięgę złożyć obiecał.""",
        "uwagi": "Duża część karty 247v silnie wypłowiała.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 492,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 248r",
        "data_rok": "1684",
        "data_szczegolowa": "VII 1684",
        "kategoria": "Spór Burmistrza z Rajcą / Spór o Łąkę Ojczystą",
        "osoby_i_podmioty": "Stanisław Nawrocki, Maciej Pilaszkowic, Katarzyna Pławnikowa, Agnieszka Łyskowa [Łyszkowa?], Grzegorz Siadzik [Sadzik?]",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Dylacja 2-niedzielna w sporze Stanisława Nawrockiego przeciw Maciejowi Pilaszkowicowi (ze wzmianką o Trybunale Lubelskim); 2) Początek procesu działowego sióstr Katarzyny Pławnikowej i Agnieszki Łyskowej [Łyszkowej?] przeciw bratu Grzegorzowi Siadzikowi [Sadzikowi?] o łąkę ojczystą.",
        "transkrypcja": """248

Inter Famatum Stanislaum Nawrocki Actorem et Fam. Matthiam Pilaszkowicz Citatum.
Sławetny Stanisław Nawrocki Stary Rayca przypozwawszy Sławetnego Macieia Pilaszkowica Raycę Kraś. proponował Skargę swoię takową Iż pozwany zadawszy mi pewną Obiekcyą y Sławę moią zeszpecił y Dekretem oraz ocena sprawiedliwego Sądu ich o tey Obiekciey zdał za teraźnieyszą nieuczciwą co za lat nie dowodzi, a co większa że Aktorowi Dom spustoszył y wiele szkód poczynił... Citatum Pilaszkowicz odpowiadaiąc wniósł że dla porządku Urzędu mieyskiego nie mógł tey sprawy pilnować y konotować... żądał dylatiey do Niedziel dwunastu Aktor zaś... że sprawa na Trybunale Lubelskim ma bydź sądzona... Sąd tedy uważaiąc Allegata Stron obudwu do Niedziel dwu Pozwanemu Pilaszkowicowi dylatiey pozwala.

Inter Catharinam Pławnikowa et Agnetem Łyskowa [Łyszkowa?] Sorores Germ. Actrices et Gregorium Sadzik [Siadzik?] Fra. Germanum Citatum.
W Sprawie między Stronami Bracią y Siostrami Rodzonemi toczącej się a to o Łąkę Oyczystą, do którey sobie Aktorki równego działu iak ią otrzymuią, one sobie bydź od Oyca swego Nieboszczyka... [kustosz: Sadzika]""",
        "uwagi": "Kontynuacja sprawy działowej o łąkę na #493.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 493,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 248v",
        "data_rok": "1684",
        "data_szczegolowa": "VII 1684",
        "kategoria": "Spór Rodzeństwa o Łąkę Ojczystą (cd.)",
        "osoby_i_podmioty": "Katarzyna Pławnikowa, Agnieszka Łyskowa [Łyszkowa?], Grzegorz Siadzik [Sadzik?], Wawrzyniec Siadzik [Sadzik?] (zm. ojciec)",
        "kwoty_podatki": "-",
        "opis_pozycji": "Kontynuacja sporu sióstr Pławnikowej i Łyskowej przeciw bratu Grzegorzowi Siadzikowi [Sadzikowi?] o łąkę po zm. ojcu Wawrzyńcu Siadziku (kwestia wcześniejszego zastawu i wykupu łąki z długów).",
        "transkrypcja": """248v

Sadzika naznaczonej y legowanej. Pozwany zaś Grzegorz Sadzik [Siadzik?] Brat Aktorek wniósł. Że nieboszczyk Sadzik Ociec ich tę Łąkę za żywota swego zastawił y w długu zostawił... a ia po śmierci iego zapłaciwszy w długach tę Łąkę wykupił... od czego dowiedziawszy się po śmierci braci bronił tey Łąki...
Sąd ninieyszy wysłuchawszy pełney Controwersiey Stron obudwu y wszystkie allegata dowody y okoliczności uważaiąc Ponieważ to w actach pokazuie Nieboszczyk Wawrzyniec Sadzik [Siadzik?] Ociec Stron obudwu będący sam za żywota swego tę Łąkę żonie swey zostawił y w długu oddał... a po tym Brat Aktorek z długów wykupił a Aktorki dziedzictwa nie dopominały się aż do tego czasu... iednak aby miłość y zgoda ich między Bracią rodzoną była... a Aktorkom z swego brata należy część z chaty Oyca... [kustosz: biorą]""",
        "uwagi": "Dokończenie na #494.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 494,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 249r",
        "data_rok": "1684",
        "data_szczegolowa": "VII 1684",
        "kategoria": "Sprawy Sądowe / Podatki, Rękojemcy i Szkody w Sadzie",
        "osoby_i_podmioty": "Grzegorz Siadzik [Sadzik?], Katarzyna Pławnikowa, Agnieszka Łyskowa [Łyszkowa?], Maciej Rzepka [Kępka?], Wojciech Dziączuk [Dworczek?], Maciej Pilaszkowic, Wawrzyniec Dudek, Sebastian Balcerowicz [Batykowicz?], Mendelowicz [Mendelowicz?]",
        "kwoty_podatki": "3 złp, 6 złp (podatki z roli)",
        "opis_pozycji": "1) Koniec sprawy o łąkę Pławnikowa & Łyskowa vs Grzegorz Siadzik; 2) Maciej Rzepka [Kępka?] vs Wojciech Dziączuk [Dworczek?] o 3 złp; 3) Maciej Pilaszkowic vs rękojemcy Grudniewicza (4 niedziele); 4) Maciej Rzepka vs Wawrzyniec Dudek o 6 złp podatku z roli; 5) Sebastian Balcerowicz [Batykowicz?] vs Mendelowicz o szkodę w sadzie.",
        "transkrypcja": """249

biorą maią; także zgodnie obiecał im dać... którą się zgodą z obadwu stron utwierdzić. Quod Decretum Actis praesentibus connotatum.

Inter Matthiam Rzepka [Kępka?] Actorem et Albertum Dziączuk [Dworczek?] Citatum.
Ex Contumacia Pozwanego Sąd ninieyszy uznawszy to lubo ze... zadył sumę... Aktor za żyto... R 3 przedtem dać nie mógł ani iego sprawdzał tedy na tym Citatum... zapisać.

Inter F. Matthiam Pilaszkowicz Actorem et Fideiussores Grudniewicovi.
Sąd nakazuie aby w tej Sprawie tak strony iako y rękojemcy na przyszłe cztery niedziele stawiły się z Aktorem.

Inter Matthiam Rzepka [Kępka?] Actorem et Laurentium Dudek Citatum.
Decretum Sądu ninieyszego na Citata Dudek w sprawie... Sąd nakazuie aby za dwie niedzieli przysiągł na to że na Podatki z roli 6 złp nie brał... w przeciwnym razie Aktorowi Rzepce zapłaci.

Inter F. Sebastianum Balcerowicz [Batykowicz?] Actorem et Mendelowicz [Mendalowicz?].
Na dowód Świadkami dowieść iako Córka pozwanego w Sadzie owoce szkodowała, pozwalaiąc Sąd dylatiey do Piątku blisko przyszłego.""",
        "uwagi": "Pięć zwięzłych dekretów i dylacji z lipca 1684 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 495,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 249v",
        "data_rok": "1684",
        "data_szczegolowa": "21 VII 1684",
        "kategoria": "Sprawy Sądowe / Szkody w Sadzie i Zbożu",
        "osoby_i_podmioty": "Tomasz Jajczyk, Jan Smoczek, Wawrzyniec Kiełbasa [Kiełbasz?], Stanisław Rożeński [Różyński?], Herszkowicz (Żyd), Grzegorz Psikit [Pszkit?], Agnieszka Rogalczonkowa, Marianna Kocierska [Koczerska?]",
        "kwoty_podatki": "-",
        "opis_pozycji": "Sesja z 21 VII 1684 r.: 1) Tomasz Jajczyk vs Jan Smoczek o ucięcie gruszy w sadzie; 2) Tomasz Jajczyk vs Wawrzyniec Kiełbasa [Kiełbasz?] o niezagrodzenie płotu; 3) Stanisław Rożeński [Różyński?] vs Herszkowicz Żyd o konia; 4) Grzegorz Psikit i Agnieszka Rogalczonkowa vs Marianna Kocierska [Koczerska?] o ogród.",
        "transkrypcja": """249v Actum Fria 6ta pridie Festi S. Mariae Magdalenae 1684 [21 VII 1684].

Inter Thomam Jajczyk Actorem et Joannem Smoczek Citatum.
W Sprawie o ucięcie gruszy w sadzie Aktora przez pozwanego Smoczka intentowaney. Sąd ninieyszy zważywszy że to iest o szkodę, skraca dylatią tylko do Poniedziałku blisko przyszłego naznaczaiąc z Urzędu z Ławnikami na grunt ziazd na wizyą.

Inter Thomam Jajczyk Actorem et Laurentium Kiełbasa [Kiełbasz?] Citatum.
W Sprawie o szkodę poczynioną w zbożu z okazyey niezagrodzenia płotu przez pozwanego... Pozwany Kiełbasa nie zna się do szkody... Sąd ninieyszy pozwala dylatiey do Poniedziałku na świadki i wizyą.

Inter Stanislaum Rożeński [Różyński?] Actorem et Herszkowicz Judaeum.
W Sprawie o Konia którego pozwany Żyd wziął w zastaw... Sąd pozwala dylatiey do Poniedziałku blisko przyszłego na grunt y uspokoienie Aktora.

Inter Gregorium Pszkit [Psikit?] et Agnetem Rogalczonkową Consortes Actores et Mariannam Kocierską [Koczerską?] Citatam.
W Sprawie o Ogród darowany Sąd pozwala dylatiey do S. Bartłomieia.""",
        "uwagi": "Sesja sądowa z 21 VII 1684 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 496,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 250r",
        "data_rok": "1684",
        "data_szczegolowa": "21 VII 1684",
        "kategoria": "Sprawy Sądowe / Kondemnaty i Dylacje",
        "osoby_i_podmioty": "Maciej Pilaszkowic, Jan Grudniewicz, Marcin Sitarski, Wojciech Dzierżanowski [Dziewanowski?], Felix (Żyd), Butkowic, Ablik (Żyd), Teofil alias Sędzik [Sądzik?], Wawrzyniec Piotrowski, Stanisław Nawrocki",
        "kwoty_podatki": "-",
        "opis_pozycji": "Kontynuacja sesji z 21 VII 1684 r.: 1) Maciej Pilaszkowic vs rękojemcy Grudniewicza; 2) Marcin Sitarski vs Wojciech Dzierżanowski [Dziewanowski?]; 3) Felix Żyd vs Butkowic; 4) kontumacja Ablika Żyda; 5) sprawa Teofila alias Sędzika [Sądzika?] i Wawrzyńca Piotrowskiego z instancji St. Nawrockiego.",
        "transkrypcja": """250 Sub Acta Fr. 6ta pridie Festi S. Magdalenae 1684 [21 VII 1684].

Inter Fam. Matthiam Pilaszkowic Cos. Actorem et Fideiussores Grudniewiczon. Citatos.
W sprawie przez Aktora F. Pilaszkowica o rękojemstwo Jana Grudniewicza intentowaney... Sąd ninieyszy dla informatiey lepszej nakazuie aby Aktor dekret pomieniony produkował za Tydzień.

Inter Fam. Martinum Sitarski et Consortes Actores et Albertum Dzierżanowski [Dziewanowski?] Consortem eius Citatos.
Sąd ninieyszy przesłuchawszy Propositiej pozwala dylatiey na odpowiedź oraz na świadki do Tygodnia.

Inter Felix Judaeum Actorem et Butkowic Consortes Citatos.
Że się nieznaią... Sąd aby Aktor dowodził pozwala mu dylatiey na świadki do Sądu Wielkiego.

Judaeus Ablik contumax ad Instantiam Sitarski.
Że nie stanął na dzisieyszym terminie...

Sequens Theophili alias Sędzik [Sądzik?] et Laurentii Piotrowski.
...Contumax ad Instantiam F. Stanislai Nawrocki...""",
        "uwagi": "Wpisy z 21 VII 1684 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 497,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 250v",
        "data_rok": "1684",
        "data_szczegolowa": "28 VII 1684",
        "kategoria": "Świadkowie / Sprawa o Poddaną",
        "osoby_i_podmioty": "Jan Barankowic [Barankowicz?] (rajca), Stanisław Nawrocki, Maciej Pilaszkowic, Michał Piotrowczyk alias Kubisz [Kubon?], Jan Tkaczyk",
        "kwoty_podatki": "12 grzywien (kara kontumacyjna)",
        "opis_pozycji": "Sesja z 28 VII 1684 r. (piątek po św. Annie): 1) Zeznanie rajcy Jana Barankowica [Barankowicza?] na rzecz Stanisława Nawrockiego o rozbieraniu domu przez Pilaszkowica; 2) Sprawa Nawrockiego przeciw Michałowi Piotrowczykowi alias Kubiszowi i zbiegłemu Janowi Tkaczykowi o poddaną (kara 12 grzywien i więzienie); 3) Odroczenie sprawy Nawrocki vs Pilaszkowic.",
        "transkrypcja": """250v Actum Fri. 6ta post Festum S. Annae pxa 1684 [28 VII 1684].

Testimonium ex p. Stanislai Nawrocki.
Testis: Joannes Barankowic [Barankowicz?] Consul Antiquus Crasn. ad Instantiam F. Stanislai Nawrocki... powiedział iż pamięta za słyszane że P. Pilaszkowicz wiózł z sobą drzewo u Nawrockiego y wozem wielkim zadał na to a Pilaszkowic rozkazywał, czego P. Nawrocki potem nie miał iako swoie ale przed ludźmi powiadał że drzewo z tych budynków wziął...

Inter Fam. Stan. Nawrocki Actorem et Michaelem Piotrowczyk alias Kubisz [Kubon?] et Joannem Tkaczyk.
W Sprawie o wzięcie Żony... pozwany Piotrowczyk broni się iż żona iego była zwiedziona od Tkaczyka... Sąd ninieyszy odkłada tę sprawę do Poniedziałku blisko przyszłego... A że Jan Tkaczyk przypozwany na dzisieyszy termin nie stawił się Contumax zostaje y na niego 12 grzywien kary y więzienie nakazuie.

Famatus Matthias Pilaszkowic ex Inst. F. Stanislai Nawrocki.
...pozwalaiąc dylatiey do Niedziel dwóch.""",
        "uwagi": "Sesja z 28 VII 1684 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 498,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 251r",
        "data_rok": "1684",
        "data_szczegolowa": "28 VII 1684",
        "kategoria": "Dekret o Grunt i Jabłonkę / Zastaw",
        "osoby_i_podmioty": "Tomasz Jajczyk, Jan Smoczek, Turmarkowa [Kaczmarkowa?] (wdowa), Stanisław Nawrocki, Wawrzyniec Piotrowski alias Kiełbasz",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Dekret Tomasz Jajczyk vs Jan Smoczek o zagarnięcie gruntu w ogrodzie i ucięcie jabłonki (zwrot gruntu i ustąpienie kary za zgodą aktora); 2) Sprawa wdowy Turmarkowej [Kaczmarkowej?] przeciw Stanisławowi Nawrockiemu o zastaw; 3) Tomasz Jajczyk vs Wawrzyniec Piotrowski alias Kiełbasz.",
        "transkrypcja": """251 1684

Inter Thomam Jajczyk Actorem et Joannem Smoczek Citatum.
W Sprawie o przywłaszczenie sobie gruntu Aktora Jajczyka przez pozwanego Smoczka toczącey się a na dzisieyszy termin z odłożenia przypadłey. Ponieważ to iuż niepokazuje z Wizyey Osób z Urzędu deputowanych że pozwany zajął gruntu w Ogrodzie y z drzewem Aktorowym na Łokci trzy; Sąd ninieyszy stosuiąc się do słuszności y sprawiedliwości samey nakazaie aby pozwany Smoczek grunt ten zwrócił na Łokci trzy... y do więzienia a teraz luboby zasłużył winy... Jednak że Aktor widząc krzywdę swoię ustąpił dobrowolnie tedy od więzienia wolny iest. Za to zaś że na pozwy nie stawał pozwany kilkakroć ma winy Urzędowi dwoie y nakłady wszystkie stronie wrócić.

Inter Turmarkowa [Kaczmarkowa?] Viduam Actricem et F. Nawrocki.
W Sprawie o zastawę... pozwany nie zna się aby miał co winien bydź Sąd ninieyszy nakazuie aby Aktorka dowiodła Skargi swoiey... pozwalaiąc dylatiey do Poniedziałku.

Inter Thomam Jajczyk Actorem et Piotrowski alias Kiełbasz.
Ponieważ pozwany nie zna się aby miał szkodę czynić Aktorowi we zbożu zabieraiąc się na Wizyą... Sąd ninieyszy pozwala dylatiey do Poniedziałku.""",
        "uwagi": "Kontynuacja z 28 VII 1684 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 499,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 251v",
        "data_rok": "1684",
        "data_szczegolowa": "4 VIII 1684",
        "kategoria": "Kondemnata Rękojemców / Spór Burmistrza z Rajcą",
        "osoby_i_podmioty": "Marcin Sitarski, Wojciech Dzierżanowski [Dziewanowski?], Maciej Pilaszkowic (burmistrz), Stanisław Nawrocki (rajca), Paweł Konkowski (podwójci), Jan Grudniewicz",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Odroczenie sprawy Marcin Sitarski vs Wojciech Dzierżanowski [Dziewanowski?]; 2) Manifestacja Macieja Pilaszkowica przeciw Stanisławowi Nawrockiemu; 3) Kondemnata uzyskana przez Pilaszkowica na nieobecnych rękojemców Jana Grudniewicza (z wyjątkiem Pawła Konkowskiego); 4) Początek posiedzenia z 4 VIII 1684 r. (Nawrocki vs Pilaszkowic).",
        "transkrypcja": """251v

Inter F. Martinum Sitarski Actorem et Dzierżanowski [Dziewanowski?] Consortes Citatos.
Że Aktor P. Sitarski wniósł do Sądu że sprawy zawartey z pozwanym nie ma dla ciężkiey choroby Małżonki iego wszystko wiadome a teraz czasu nie ma... proroguie się sprawa Stronom do Tygodnia sub terminis peremptoriis.

Fam. Matthias Pilaszkowicz manifestatur contra Nawrocki.
Fam. Matthias Pilaszkowicz Consul publicus manifestatus est contra F. Nawrocki iż on gotów iest w sprawie swoiey radzieckiey... w Sprawie zawartey... a zaś P. Nawrocki zbiegłszy do Sądu y w kontumacyą podał...

Famatus Matthias Pilaszkowicz Fideiussores Grudniewicovi condemat.
Comparens personaliter F. Pilaszkowicz solenniter in Judicio praesenti de Diligentia sui... stawał... a pozwani Fideiussores Grudniewicovi nie stanęli... przeto do podania w kontumacyą... excepto Slaw. Pawła Konkowskiego który rzetelnie diligentiam suam oświadczył.

Actum Feria 6ta ipso die Festi S. Dominici Confessoris Ao 1684 [4 VIII 1684].
Inter F. Nawrocki Actorem et Matthiam Pilaszkowicz.
Na terminie dzisieyszym po zniesioney Kontumacyey z powagi Sądu ninieyszego... że Strony pozwane stawiły się... [kustosz: aż]""",
        "uwagi": "Dokończenie sesji z 4 VIII 1684 r. na #500.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 500,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 252r",
        "data_rok": "1684",
        "data_szczegolowa": "4–7 VIII 1684",
        "kategoria": "Spór Burmistrza z Rajcą / Dylacje",
        "osoby_i_podmioty": "Stanisław Nawrocki, Maciej Pilaszkowic, Marcin Sitarski, Wojciech Dzierżanowski [Dziewanowski?]",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Kontynuacja sprawy Stanisław Nawrocki vs Maciej Pilaszkowic (4 VIII 1684): wyznaczenie terminu zawitego na poniedziałek i wzajemne protestacje; 2) Odroczenie sprawy Marcin Sitarski vs Wojciech Dzierżanowski [Dziewanowski?]; 3) Początek sesji z 7 VIII 1684 r. (Pilaszkowic vs Nawrocki).",
        "transkrypcja": """252

aż do dnia dzisieyszego na rzetelną odpowiedź nie stanął według prawa miało bydź... iednak w kontrowersyach powoli się zeszli... Sąd zważywszy kontrowersye stron... pozwala Stronom w tej sprawie do Poniedziałku blisko przyszłego wyznaczaiąc Stronom termin zawity na którym terminie albo stanać albo nie stanąć...
Et hic subinde F. Nawrocki illam protestationem contra F. Pilaszkowicz że on sam zadawszy mi rzecz niecnotliwą... do dalszych rozpraw...

Inter F. Sitarski Actorem et Dzierżanowski [Dziewanowski?] Cit.
Ex consensu partium y powagą ninieyszego Sądu odłożona iest Sprawa między tymi Stronami... do Niedziel dwu y termin zawity stronom naznaczony.

Actum Feria Secunda Ante Festum S. Laurentii Martyris Die 7 Augusti Ao 1684.
Inter Famatum Pilaszkowicz et Stan. Nawrocki.
Ponieważ Stanisław Nawrocki broni się iż nie... [dalszy ciąg w Partii 21].""",
        "uwagi": "Ostatni skan Partii 20 (7 VIII 1684 r.); kontynuacja od #501 w Partii 21.",
        "link_swa": SWA_LINK
    }
]

data.extend(new_records)
with open('/home/ubuntu/workspace/Gen/main_data_j21_part20.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part20.json: {len(data)} skanow.")
