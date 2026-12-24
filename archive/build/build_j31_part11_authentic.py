#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 11 Jednostki 31 (skany 251-275 z 497, pag. 123-135, rok 1742, wzm. 1731, 1735, 1737).
Łączy rekordy Partii 1-10 (#1-#250) z nowymi rekordami (#251-#275) do main_data_j31_part11.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part10.json", "r", encoding="utf-8") as f:
    part10 = json.load(f)

records_part11 = [
    {
        "nr_skanu": "251",
        "pagina": "pag. 123",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Samson Majerowicz (Starozakonny, aktor); Franciszek Barankowicz (Uczciwy, młodzian, pozwany); "
            "Franciszek Potokowicz (Sławetny, poręczyciel); Reyza [Rejza] (Żydówka, wierzycielka); Matka Franciszka Barankowicza; "
            "Marcin Ćwieka (Uczciwy, aktor z małżonką); Ojciec Franciszka Barankowicza (nieboszczyk); "
            "Stanisław Kidacz (Sławetny, cechmistrz starszy kunsztu szewskiego, manifestant); Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, pozwany)"
        ),
        "kategoria": "Dekret o dług / Dylacja / Manifestacja cechmistrza szewskiego",
        "opis_sprawy": (
            "Trzy wpisy z czerwca 1742 r.: 1) dokończenie dekretu w sprawie Samsona Majerowicza przeciw Franciszkowi Barankowiczowi o 10 zł (od lat 17 nieoddane, poręczyciel Franciszek Potokowicz spłaci po 5 zł w dwóch ratach na św. Jana i po św. Annie); "
            "2) dylacja w sprawie Marcina Ćwieki i jego żony przeciw Franciszkowi Barankowiczowi o 5 zł za słoninę po ojcu nieboszczyku; "
            "3) początek manifestacji Sławetnego Stanisława Kidacza cechmistrza starszego kunsztu szewskiego przeciw Adamowi Pefsoniakowi (dokończenie na pag. 123v)."
        ),
        "kwoty_i_podatki": "10 zł (dług F. Barankowicza: 5 zł + 5 zł); 5 zł (za słoninę)",
        "transkrypcja": (
            "123.\n"
            "...których dziesięć nie oddane są od lat siedemnastu y z prowizyą. Sąd między stronami sprawę wyrozumiawszy y stronę pozwaną przesłuchawszy że dla tey racyi nie oddał tych złotych 10 iż miał pretensyą do aktora ociec nieboszczyk pozwanego na co świadectwo stawił y z inkwizycyi przesłuchaney pokazało się że aktor wziął był krów dwie które się u niego wniwecz obróciły y iedną z nich bydło przebodło było aż ią dorżnąć musieli, a do tego pozwany powiada że na ten dług matka iego u Reyzy Żydówki zaciągnęła była pieniędzy. Więc Sąd nie maiąc słuszney wiadomości czy oddała czy nie nakazuie tedy pozwanemu bez obrazy Pana Boga aby strony nie przysięgały ażeby oddał pozwany złotych 10 dziesięć aktorowi a prowizyą wszytkę Sąd umarza dla tego że czemu się rodzicom nieboszczykom nie upominał y z niemi się nie rozsądził przez tak długi czas. A że zaś Sąd widząc pozwany nie maiąc inszego sposobu do oddania tych złotych 10 aktorowi uprosił sobie Sławetnego Franciszka Potokowicza ażeby aktora za niego uspokoił który się przy sądzie asekurował iako te złotych 10 odda na dwie raty po złotych pięć iednę ratę po święcie ś. Jana nazajutrz a drugą ratę po świętej Annie także nazajutrz.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Uczciwym Marcinem Ćwieką y małżonką iego aktorami a pozwanym Uczciwym Franciszkiem Barankowiczem młodzianem ato ratione winnych złotych pięciu za słoninę którą wziął był ociec nieboszczyk u aktorów o czym pozwany nie może wiedzieć czy oddał ociec nieboszczyk czy nie Sąd między stronami sprawy wyrozumiawszy daie dylacyi do środy blisko przyszłey aby aktorowie stawili świadectwo przy kim dawali albo iako im te złotych pięć nieoddane są y sami aby bez pozwu pod tymże terminem stawali.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Stanisław Kidacz Cechmistrz Starszy Kunsztu Szewskiego solennie się z wielkim żalem manifestował przeciw Sławetnemu Adamowi Pefsoniakowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "252",
        "pagina": "pag. 123v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Stanisław Kidacz (Sławetny, cechmistrz starszy kunsztu szewskiego, manifestant); "
            "Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, przeszły cechmistrz, pozwany); Czeladnik z Warszawy; "
            "Michał Grymuza (Sławetny, cechmistrz kunsztu szewskiego, manifestant); "
            "Wawrzyniec Pefsoniak [Wawrzyniec Pepsoniak?] (pozwany); Michał Pefsoniak [Michał Pepsoniak?] (brat Wawrzyńca, świadek)"
        ),
        "kategoria": "Manifestacje cechmistrzów szewskich / Manifestacja o pobicie",
        "opis_sprawy": (
            "Dwa wpisy z czerwca 1742 r.: 1) dokończenie manifestacji Stanisława Kidacza przeciw Adamowi Pefsoniakowi o bezprawne grabienie egzekucją dworską (zabrano dwa żupany, rzemień, trzewiki na kopytach i czeladnika z Warszawy w samej koszuli z warsztatu); "
            "2) manifestacja z poniedziałku po 3. niedzieli po Zesłaniu Ducha Św. 1742 r. Sławetnych Stanisława Kidacza i Michała Grymuzy cechmistrzów szewskich przeciw Adamowi Pefsoniakowi o brak kalkulacji z dochodów cechowych przez trzy lata oraz powtórna manifestacja Kidacza przeciw Wawrzyńcowi Pefsoniakowi o pobicie na drodze przy bracie Michale Pefsoniaku."
        ),
        "kwoty_i_podatki": "Brak (koszt utrzymania czeladnika przez 14 niedziel)",
        "transkrypcja": (
            "123v\n"
            "...iż on nie maiący żadnego ani długu ani pretensyi do manifestanta kazał po dwa razy grabić egzekucyi dworskiey którzy wzięli manifestantowi dwa żupany tym się nie kontentuie, kazał teyże egzekucyi ażeby wzięli rzemień y trzewiki które miał na kopytach, ledwo manifestant uprosił ażeby rzemienia y trzewików nie brali, powtóry raz przyszedłszy wzięli mu czeladnika tylko w koszuli z warsztatu. Ciż egzekutorowie powiedzieli że my nie winni kiedy nam Pan Adam Pefsoniak kazał y z iego rozkazu to czyniemy o co powtóre tenże manifestant manifestuie się że ledwo tego czeladnika utrzymał ażeby z Krasnika nie powędrował który chciał y swego zarobku odszkodać za niedziel 14 który ma upomnieć tego Adama Pefsoniaka a chciał iść na wędrówkę.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda post Dominicam Tertiam post Pentecostes pxa Anno Dni 1742\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetni Stanisław Kidacz y Michał Grymuza Cechmistrze Kunsztu Szewskiego solennie się z wielkim żalem manifestowali przeciw Sławetnemu Adamowi Pefsoniakowi przeszłemu cechmistrzowi tegoż kunsztu iż on będąc cechmistrzem blisko lat trzy nie uczynił w cechu przy wszystkich braci przez ten czas z dochodów cechowych teraz tedy za pomienionych manifestantów cechmistrzostwa y zjechawszy się wszyscy bracia w dom pana cechmistrza starszego pomienionego manifestanci po trzy razy bracią posyłali po pomienionego Adama Pefsoniaka ażeby uczynił kalkulacyą z dochodów za cechmistrzostwa swego a przyjść do cechu nie chciał takową odpowiedź braci daiąc że do cechu nie póydę y rachować się przed niemi nie będę chyba gdzie indziey y przed kim inszym dam rachunek. Powtórnie pomieniony Stanisław Kidacz manifestuie się przeciw Wawrzyńcowi Pefsoniakowi który idącemu manifestantowi drogą publiczną do domu swego zastąpił na drodze y dał kilka razy w policzek manifestantowi przy bracie swoim Michale Pefsoniaku który na świadectwo ma.\n"
            "Sub Eodem Actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "253",
        "pagina": "pag. 124",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Wawrzyniec Pefsoniak [Wawrzyniec Pepsoniak?] (Uczciwy, remanifestant); Stanisław Kidacz (Sławetny, pozwany); "
            "Michał Grymuza (Sławetny, pozwany); Piotr Potokowicz (Sławetny, obrońca); "
            "Bartłomiej Rzadkowski (Uczciwy, aktor); Wojciech Jazdzyk (Uczciwy, pozwany); Michał Banaszek (z Budzynia); Syn Michała Banaszka; "
            "Jan Ćwieka (Uczciwy, instygator z małżonką); Jakub Troyczak (świadek); Janowa Ćwiekowa (Uczciwa); Bartosz Zdyb; "
            "Marcinowa Ćwiekowa (Uczciwa, aktorka); Franciszek Barankowicz (Uczciwy, młodzian, pozwany)"
        ),
        "kategoria": "Remanifestacja / Dylacja o ruszniczkę / Inkwizycja młyńska / Dekret",
        "opis_sprawy": (
            "Cztery wpisy z czerwca 1742 r.: 1) remanifestacja Wawrzyńca Pefsoniaka przeciw Stanisławowi Kidaczowi i Michałowi Grymuzie o pobicie w gospodzie na piwie (obronił go Piotr Potokowicz); "
            "2) dylacja z środy po 3. niedzieli po Zesłaniu Ducha Św. 1742 r. w sprawie Bartłomieja Rzadkowskiego przeciw Wojciechowi Jazdzykowi o ruszniczkę schowaną w pustej kamienicy przez syna Michała Banaszka z Budzynia; "
            "3) inkwizycja na instancję Jana Ćwieki i małżonki jego: 1. świadek Jakub Troyczak zeznaje o sporze o miarę wymiaru we młynie podmiejskim z udziałem Janowej Ćwiekowej i Bartosza Zdyba; "
            "4) początek dekretu Marcinowej Ćwiekowej przeciw Franciszkowi Barankowiczowi (dokończenie na pag. 124v)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "124.\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Wawrzyniec Pefsoniak solennie się remanifestował przeciw Sławetnemu Stanisławowi Kidaczowi iż zapomniawszy boiaźni Bożey y miłości bliźniego zaprosiwzy remanifestanta na piwo na gospodę y dał w policzek, potym skoczywszy Sławetny Michał Grymuza do remanifestanta pięścią mu dał w twarz aż go krew oblała potym uderzeniu za czuprynę pochwycili za ręce obadwa y na ziemię powalili y na ziemi kolanami bili y nogami tratowali aż go ledwo obronił Sławetny Piotr Potokowicz którego bicia remanifestant na wszystkie członki ustękuie na co ma świadectwo iako był bity a niewinnie o to remanifestant oświadcza się.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta post Dominicam Tertiam post Pentecostes proxima Anno Dni 1742\n"
            "W sprawie y Akcyi między Uczciwym Bartłomiejem Rzadkowskim Aktorem a Pozwanym Uczciwym Woyciechem Jazdzykiem ato ratione ruszniczki którą schował syn Michała Banaszka z Budzynia w kamienicy pustey w tey sprawie daie Sąd dylacyi do piątku blisko przyszłego ażeby aktor do sprawy stawił Michała Banaszka, pomieniony zaś Woyciech Jazdzyk ażeby stanął bez pozwu na wyżey naznaczony termin.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Jana Ćwieki y małżonki iego wysłuchana iest inkwizycya którey inkwizycyi iest tenor takowy:\n"
            "1mus Testis Jakub Troyczak tacto pectore recognovit iż ia mielący we młynie podmieyskim swoje zboże zastałem Janową Ćwiekową która podawała wymiar z przykadka na płachtę a Bartosz Zdyb nasuł miarkę wymiaru który się nie chciał mleć y musiał go wybrać na zad a Janowa Ćwiekowa swój nasuła y zmełła, iam po niey swoje zboże nasuł, ten wymiar oglądałem na swych rękach nie widziałem żadnego ziarnka pszenice w tym wymiarze tylko żyto, jęczmień, tatarkę y świerzchę którego większa połowa była.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Marcinową Ćwiekową Aktorką a Pozwanym Uczciwym Franciszkiem Barankowiczem młodzianem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "254",
        "pagina": "pag. 124v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Marcinowa Ćwiekowa (Uczciwa, aktorka); Franciszek Barankowicz (Uczciwy, młodzian, pozwany); Ojciec Franciszka Barankowicza (nieboszczyk); "
            "Augustyn Piasecki (Uczciwy, obdukujący / ojciec); Chłopczyk Augustyna Piaseckiego (pobity); Maciej Fruga (Uczciwy, obwiniony / reprotestant); "
            "Janowa Ćwiekowa (Uczciwa, aktorka); Tomasz Szymański (Uczciwy, pozwany); Bartoszowa Zdybiowa; "
            "Stanisław Kidacz (Sławetny, cechmistrz); Michał Grymuza (Sławetny, cechmistrz); Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, pozwany)"
        ),
        "kategoria": "Dekret / Obdukcja / Remanifestacja / Dylacja / Dekret cechowy",
        "opis_sprawy": (
            "Pięć wpisów z czerwca 1742 r.: 1) dokończenie dekretu Marcinowej Ćwiekowej vs Franciszek Barankowicz o 4 zł za słoninę; "
            "2) obdukcja z piątku po 3. niedzieli po Zesłaniu Ducha Św. 1742 r. chłopczyka Augustyna Piaseckiego pobitego biczem przez Macieja Frugę; "
            "3) reprotestacja Macieja Frugi przeciw Augustynowi Piaseckiemu o szkodę w życie przez bydło i chłopczyka; "
            "4) dylacja w sprawie Janowej Ćwiekowej przeciw Tomaszowi Szymańskiemu o pomówienie o ćwiartek pszenicy żydowskiej we młynie; "
            "5) początek dekretu cechmistrzów Stanisława Kidacza i Michała Grymuzy przeciw Adamowi Pefsoniakowi (dokończenie na pag. 125)."
        ),
        "kwoty_i_podatki": "4 zł (zasądzone Marcinowej Ćwiekowej)",
        "transkrypcja": (
            "124v\n"
            "...ato ratione złotych pięciu winnych za słoninę którą zaciągnął nieboszczyk ociec pozwanego winien aktorce o które się upominała a aktorka ma świadków nie ma aby oddane były, Sąd między stronami sprawy wyrozumiawszy nakazuie unikaiąc obrazy Pana Boga aby oddał pozwany aktorce złotych cztery po święcie Franciszka świętego nazajutrz.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta post Dominicam Tertiam post Pentecostes pxa Anno Dni 1742\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Augustyn Piasecki z swoim chłopczykiem który pokazał razów kilkanaście biczem poczętych po nogach y po starey panicy do krwi poprzecinanych y na ręce raz siny y do krwi poprzecinany któremu pobiciu daie winę Uczciwemu Macieiowi Frudze.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciey Fruga protestował się przeciw Uczciwemu Augustynowi Piaseckiemu iż on posyła chłopczyka swego z bydłem który szkodę czynił w życie protestantowem którego zastawszy w szkodzie y biczem przerżnąwszy go dwoie uderzył razów trzy czyli więcey alem kijem nie bił ani kopał albo roztrącał iako się tym publice wymawiał na co świadectwo protestant ma iako w szkodzie bydło zastał.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Janową Ćwiekową Aktorką a Pozwanym Uczciwym Tomaszem Szymańskim ato ratione zadania aktorce że iakoby miała pszenicę usypać z worka żydowskiego co aktorka powiada że to wyszło z ust pomienionego Tomasza Szymańskiego który się wymawia przed sędziami mówił anim był w ten czas kiedy aktorka mełła wymiar, iako się y z inkwizycyi pokazało że od miernika słyszała Bartoszowa Zdybiowa a nie od pozwanego, za czym w tey sprawie daie się dylacyi do poniedziałku blisko przyszłego aby aktorka stawiła świadków iak mówił pozwany żeby pszenicę usypowała y przed kim iey zadawał.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnymi Stanisławem Kidaczem y Michałem Grymuzą Cechmistrzami Kunsztu Szewskiego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "255",
        "pagina": "pag. 125",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Stanisław Kidacz (Sławetny, cechmistrz); Michał Grymuza (Sławetny, cechmistrz); Bracia Cechu Szewskiego; "
            "Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, przeszły cechmistrz, pozwany); "
            "Franciszek Potokowicz (Sławetny, aktor z małżonką); Grzegorz Pilaszkiewicz (Sławetny, pozwany z małżonką); "
            "Bartłomiej Rzadkowski (Uczciwy, aktor); Wojciech Jazdzyk (Uczciwy, pozwany); Syn Michała Banaszka"
        ),
        "kategoria": "Dekret rozliczeniowy Cechu Szewskiego / Dylacje",
        "opis_sprawy": (
            "Trzy wpisy z czerwca 1742 r.: 1) dokończenie dekretu w sprawie rozliczeń Cechu Kunsztu Szewskiego (Stanisław Kidacz, Michał Grymuza) przeciw przeszłemu cechmistrzowi Adamowi Pefsoniakowi: z kwoty 100 zł 18 gr regestru uznano 10 zł 15 gr za siedem Mszy Św. i 47 zł 7 gr ekspensy potocznej, natomiast w sprawie spornych 39 zł 18 gr i reszty 3 zł 18 gr nakazano pozwanemu spłatę po 9 zł w dwóch ratach oraz 3 zł 18 gr od razu (pozwany nie kontentował się dekretem); "
            "2) dylacja w sprawie Franciszka Potokowicza z żoną przeciw Grzegorzowi Pilaszkiewiczowi z żoną o obelgi; "
            "3) początek dekretu Bartłomieja Rzadkowskiego przeciw Wojciechowi Jazdzykowi o zaginioną ruszniczkę (dokończenie na pag. 125v)."
        ),
        "kwoty_i_podatki": "100 zł 18 gr (regestr), 10 zł 15 gr (Msze Św.), 47 zł 7 gr (ekspensa), 39 zł 18 gr (sporne), 3 zł 18 gr (reszta)",
        "transkrypcja": (
            "125.\n"
            "...tudzież wszystką kongregacyą tegoż kunsztu aktorami a pozwanym Sławetnym Adamem Pefsoniakiem cechmistrzem przeszłym iż pomienieni aktorowie maiąc pretensyą do pozwanego że im kalkulacyi nie uczynił z dochodów cechowych za cechmistrzostwa swego których pretensyi pokazali z regestrów produkowanych y od pozwanego przyznanych złotych sto gr 18. Na te zaś złotych sto gr 18 pokazał pozwany takową ekspensę od aktorów y braci cechowych przyznaną: naprzód za siedm Mszy świętych złotych 10 gr 15, ekspensy potoczney przyznaney złotych 47 y groszy siedm, sprzeczney ekspensy y nieprzyznaney od aktorów złotych 39 gr 18, zostaie się przy pozwanym złotych trzy gr 18. Sąd między stronami kontrowersyi przesłuchawszy y one strutynowawszy że z złotych sprzecznych 39 gr 18 ażeby nie miał pozwany wyekspensować kilkudziesiąt złotych lubo mu ich aktorowie nie przyznaią na które pozwany chce juramentem poprawić iako złotych 39 gr 18 wyekspensował, Sąd tedy unikaiąc obrazy Pana Boga między stronami takowy nakazuie pozwanemu ażeby na te sprzeczne dał aktorom na dwie raty po złotych dziewięć na ratę iednę pierwsza rata ma w Wniebowzięcie Nayświętszey Matki druga rata na święty Marcin, złotych zaś 3 gr 18 po przeczytanym dekrecie ażeby oddał pozwany aktorom tym dekretem strona pozwana nie kontentowała się.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnymi Franciszkiem Potokowiczem y małżonką iego aktorami a pozwanymi Sławetnymi Grzegorzem Pilaszkiewiczem y małżonką iego ato ratione wywoływania na siebie tak małżonka aktorowa na małżonkę pozwanego iako y pozwanego małżonka na małżonkę aktorową w tey sprawie daie się dylacyi do poniedziałku blisko przyszłego aby strony obiedwie stawiły świadectwo na swoie publiki pozwana strona ażeby bez pozwu na termin wyżey wyrażony stawała.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Bartłomiejem Rzadkowskim aktorem a pozwanym Uczciwym Woyciechem Jazdzykiem ato ratione ruszniczki zginioney którą schował syn Michała..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "256",
        "pagina": "pag. 125v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Bartłomiej Rzadkowski (Uczciwy); Wojciech Jazdzyk (Uczciwy); Michał Banaszek (z Budzynia); Syn Michała Banaszka; "
            "Mikołaj Nowaczek (Uczciwy, obdukujący); Jakub Bielecki (Uczciwy, młynarz grzebienny, obwiniony); "
            "Augustyn Piasecki (Uczciwy, aktor); Syn Augustyna Piaseckiego; Maciej Fruga (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret o ruszniczkę / Obdukcja / Dekret o pobicie chłopca w szkodzie",
        "opis_sprawy": (
            "Trzy wpisy z czerwca 1742 r.: 1) dokończenie dekretu w sprawie ruszniczki (Michał Banaszek ma zapłacić za syna 2 tynfy); "
            "2) obdukcja z poniedziałku przed św. Antonim Padewskim 1742 r. Uczciwego Mikołaja Nowaczka (rany pod prawym okiem i na policzku) pobitego i kopanego podkówkami przez Jakuba Bieleckiego młynarza grzebiennego; "
            "3) dekret w sprawie Augustyna Piaseckiego przeciw Maciejowi Frudze o pobicie biczem syna aktorowego w szkodzie w zbożu (zwrot kosztów prawnych i przeprosiny)."
        ),
        "kwoty_i_podatki": "2 tynfy (kara dla M. Banaszka, wobec 4 tynfów wartości)",
        "transkrypcja": (
            "125v\n"
            "...Banaszka w kamienicy pustey na którą ruszniczkę z inkwizycyi pokazało się y w oczy mu wymawiało że iakoby ią miał wziąć syn pozwanego który się wymawiał przed sądem że iey nie wziął. Sąd między stronami sprawę wyrozumiawszy nakazuie pozwanemu ażeby dał Banaszkowi tynfów dwa, a swoiey niewinności y konfuzyi ma rekirować na tym inquantum by się ta ruszniczka u kogo inszego swego czasu pokazała, a lubo zaś Michał Banaszek powiada że mu dawano tynfów cztery ale y choć by y więcey dawano nie powinien schować na tym że syn iego w mieście iako w lesie strzelał z czego się ledwo chałas większy nie stanął, także y Bartosz Rzadkowski lubo ma koszt y mieć ieszcze będzie także y turbacyą za to że synów powinien mieć w karności ażeby chałasów albo innych poswarów nie czynili po nocy.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda ante Festum Sancti Antonij Confessoris pxa Anno Dni 1742\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Mikołay Nowaczek który takowe pokazał razy pod okiem prawym raz do krwi przecięty na dwa członki długi, na policzku dwa razy do krwi ieden raz członki długi a drugi napuchły, tenże obdukant żalił się że mi przybiegłszy do mnie dał mi dwa razy w gębę sam się wywrócił ku ziemi mnie nogami kopał za czuprynę włóczył y podkuwkami te razy pozadawał któremu pobiciu daie winę Uczciwemu Jakubowi Bieleckiemu Młynarzowi Grzebiennemu na co świadectwo ma pomieniony obdukant.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Augustynem Piaseckim Aktorem a Pozwanym Uczciwym Macieiem Frugą ato ratione pobicia biczem na polu syna aktorowego którego pozwany zastał bydłem szkodę czyniącego w zbożu swoim. Sąd między stronami sprawy wyrozumiawszy nakazuie aby pozwany oddał aktorowi koszta prawne y sami aby się przeprosili przy Urzędzie. A że zaś nie samego było bydło w szkodzie a syn aktorów za tę szkodę odpowiedać będzie tychże szkod ma rekirować pozwany na Józefie Kozie.\n"
            "Sub Eodem Actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "257",
        "pagina": "pag. 126",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Janowa Ćwiekowa (Uczciwa, aktorka / pozwana); Tomasz Szymański (Uczciwy, młynarz podmiejski, pozwany / protestant); "
            "Miernik ze młyna; Franciszek Potokowicz (Sławetny, aktor z małżonką); Adamowa Tokarczykowa (pozwana); "
            "Marcinowa Ćwiekowa (Uczciwa, obdukująca)"
        ),
        "kategoria": "Dekrety w sprawach młyńskich i obyczajowych / Reprotestacja / Obdukcja",
        "opis_sprawy": (
            "Cztery wpisy z czerwca 1742 r.: 1) dekret w sprawie Janowej Ćwiekowej przeciw Tomaszowi Szymańskiemu młynarzowi podmiejskiemu o pomówienie o pszenicę żydowską (młynarz uniewinniony); "
            "2) dekret w sprawie Franciszka Potokowicza z żoną przeciw Adamowej Tokarczykowej (skazana na dzień więzienia i przeprosiny); "
            "3) reprotestacja Tomasza Szymańskiego przeciw Janowej Ćwiekowej o bezprawne pozywanie po dwa razy; "
            "4) początek obdukcji z poniedziałku przed św. Janem Chrzcicielem 1742 r. Uczciwej Marcinowej Ćwiekowej (dokończenie na pag. 126v)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "126.\n"
            "W sprawie y Akcyi między Uczciwą Janową Ćwiekową Aktorką a Pozwanym Uczciwym Tomaszem Szymańskim Młynarzem Podmieyskim ato ratione zadania aktorce że iakoby miała usypać ćwiartek pszenicy żydowskiey we młynie mielący wymiar co aktorka powiada że to powiedział pozwany y z niego dali z miernikiem o tę pszenicę których słów pozwany zapiera się y wymawia się że ia w ten czas nie był w domu kiedy wymiar mełła Ćwiekowa anim ią obwiniał w tym aby miała iaką pszenicę brać każdemu nie wadział. Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby aktorka do starszych prawa przyzwała miernika ponieważ się pokazało z inkwizycyi że on powiadał przed młynarzem że pszenice usypała a młynarz tylko słowa mówił że się to nie godzi ale nie winił nikogo.\n"
            "Sub Eodem Actu\n"
            "W sprawie z inkwizycyi przesłuchaney na instancyą Sławetnych Franciszka Potokowicza y małżonki iego aktorów przeciw Adamowey Tokarczykowey że się z niey okazya do chałasu poczęła z aktorką Sąd tedy nakazuie Adamowey Tokarczykowey aby za więzienie poszła a po wyjściu z więzienia aby przeprosiła aktorów. Także y aktorom Sąd nakazuie ażeby tego słowa nie mieli we zwyczaiu mówić człowiekowi bestya gdyż się nie godzi.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Tomasz Szymański solennie się protestował przeciw Uczciwey Janowey Ćwiekowey iż ona nie maiący dokumentu słusznego powiedziała na protestanta że iey zadał iakoby ona miała mielący we młynie usypać ćwiartek pszenice co się pokazało z inkwizycyi że tego on nie mówił ile wyszło z miernika że miernik przed młynarzem powiedział o co iterum atque iterum protestant protestuie się że niewinnie był do sądu pozywany po dwa razy.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda ante Festum Sancti Joannis Baptistae pxa Anno Dni 1742\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwa Marcinowa Ćwiekowa która takowe pokazała razy w tyle głowy na prawey stronie rana do krwi przecięta na członek długa, na lewey brwi rana na paznogieć do krwi przecięta, prawa broda napuchła, palec główny..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "258",
        "pagina": "pag. 126v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Marcinowa Ćwiekowa (Uczciwa, obdukująca); Pawłowa Świetlińska (Uczciwa, obwiniona); "
            "Franciszkowa Potokowiczowa (Sławetna, obwiniona); "
            "Antoni Tokarczyk (Uczciwy, protestant); Matka Antoniego Tokarczyka; "
            "Franciszek Potokowicz (Sławetny, manifestant); Małżonka Franciszka Potokowicza [Franciszkowa]; "
            "Marcin Ćwieka (Uczciwy, instygator z małżonką); Wojciech Żakowski (Uczciwy, świadek); Syn Pawłowej Świetlińskiej"
        ),
        "kategoria": "Obdukcja (zakończenie) / Protestacje / Inkwizycja o bójkę kobiet",
        "opis_sprawy": (
            "Cztery wpisy z czerwca 1742 r.: 1) dokończenie obdukcji Marcinowej Ćwiekowej pobitej drewnem przez Pawłową Świetlińską i trzewikiem w twarz przez Franciszkową Potokowiczową; "
            "2) protestacja z środy przed św. Janem Chrzcicielem 1742 r. Antoniego Tokarczyka przeciw Marcinowej Ćwiekowej o rozgłaszanie, że się na wójtostwo wkupił; "
            "3) manifestacja Sławetnego Franciszka Potokowicza przeciw Marcinowej Ćwiekowej o pomówienia o długi i wyzwiska; "
            "4) początek inkwizycji na instancję Marcina Ćwieki i żony jego: 1. świadek Wojciech Żakowski zeznaje o bójce kobiet (Świetlińska uderzyła drewnem, Potokowiczowa trzewikiem — dalszy ciąg na pag. 127)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "126v\n"
            "...u lewey ręki wybity, od tego poranienia obdukantka pokazała skrwawioną chustkę koszulę y podwiki koszula rękaw podarty y oświadczona któremu pobiciu daie winę Uczciwey Pawłowey Świetlińskiey która powiada obdukantka że dwa razy drewnem uderzyła a Franciszkowa Potokowiczowa trzewikiem razów trzy wołaiąc na obdukantkę 'bestyio kurwo złodzieyko coś prosięta y wieprzki pokradła' na co ma obdukantka świadectwo.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Festum Sancti Joannis Baptistae pxa Anno Dni 1742\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Antoni Tokarczyk solennie się protestował przeciw Marcinowey Ćwiekowey iż ona protestantowi przed ludźmi publikuie żem się na wójtostwo wkupił a żem był prawie przymuszony na to wójtostwo anim nie przysięgał na nie gdy żem przysięgał z tego publikowania stał się chałas z matką moią.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem solennie się manifestował Sławetny Franciszek Potokowicz przeciw Uczciwey Marcinowey Ćwiekowey iż ona publikowała po gospodach przed ludźmi lubo nie będącego protestanta w domu ale małżonkę iego że pomieniona Marcinowa Ćwiekowa iakoby miała płacić długi protestant nie wie gdzie y nazywała protestantów małżonków złodziejami po granicach y obelży słowami na co protestant ma świadectwo.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Marcina Ćwieki y małżonki iego wysłuchana iest inkwizycya którey inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Woyciech Żakowski zeznał że z Marcinowey Ćwiekowey okazyi wszczęła się z syna Pawłowey Świetlińskiey publikować Antoniego Tokarczyka o co się sprzeciwiła Świetlińska y poczęły się wadzić z sobą wszystkie trzy Marcinowa Ćwiekowa, Pawłowa Świetlińska y Franciszkowa Potokowiczowa iedna na drugą 'ty ta ty taś taka tyś owaś' co było nawymówić 'kurwo złodzieyko' y innemi słowy publikowały w tey zwadzie uderzyła pierwey Świetlińska Ćwiekową a Franciszkowa Potokowiczowa zdjąwszy trzewik z nogi uderzyła ią ze trzy razy trzewikiem Świetlińska się do drewna ale nie widział aby ią uderzyła.\n"
            "Sub Eodem Actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "259",
        "pagina": "pag. 127",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Paweł Świetliński (Uczciwy, instygator / pozwany); Szymon Marszałek (Sławetny, świadek); "
            "Marcinowa Ćwiekowa (Uczciwa, aktorka); Pawłowa Świetlińska (Uczciwa, pozwana); Błażejowa Strzałkowska [Błażej Strzałkowski?]; "
            "Antoni Tokarczyk (Uczciwy); Stanisław Kilianek (Uczciwy, świadek); Franciszkowa Potokowiczowa (Sławetna, pozwana); "
            "Dzieciołowska Żołnierka (świadek); Marcin Ćwieka (Uczciwy, aktor); Franciszek Potokowicz (Sławetny, pozwany)"
        ),
        "kategoria": "Inkwizycja / Dekret o bójkę i zniewagi",
        "opis_sprawy": (
            "Dwa wpisy z czerwca 1742 r.: 1) dalszy ciąg inkwizycji w sprawie zwady kobiet: Szymon Marszałek i Stanisław Kilianek potwierdzają prowokację Marcinowej Ćwiekowej na gospodzie przy kupnie krowy od Strzałkowskiej, a Dzieciołowska Żołnierka opisuje bicie się kobiet i uderzenia trzewikiem przez Franciszkową Potokowiczową; "
            "2) dekret w sprawie Marcina Ćwieki z żoną przeciw Franciszkowi Potokowiczowi i Pawłowi Świetlińskiemu z żonami — sąd skazuje aktorkę na grzywnę, noc za kłodą i przeprosiny, a Pawła Świetlińskiego na po grzywnie aktorowi i sądowi (dokończenie na pag. 127v)."
        ),
        "kwoty_i_podatki": "1 grzywna (Marcinowa Ćwiekowa), 2 grzywny (Paweł Świetliński)",
        "transkrypcja": (
            "127.\n"
            "Na Instancyą Uczciwego Pawła Świetlińskiego wysłuchana iest inkwizycya:\n"
            "1mus Testis Sławetny Szymon Marszałek zeznał że w dzień niedzielny przyszła Marcinowa Ćwiekowa na gospodę do siedzących sobie przy kupnie Pawłowey Świetlińskiey krowy Strzałkowskiey bez dania okazyi poczęła wołać na Świetlińską 'czemu ty w drogę nie idziesz obieżdżamy y siedzimy za was a wy sobie po zagraniczu jeździcie biegunie chciał mój syn być Woytem a tyś syna wprawiła czyli wkupiła który nas w niwecz obraca' co tego wołania y złemi słowami karmienia było razy kilkadziesiąt a Świetlińska iey nic nie mówiła tylko oświadczyła.\n"
            "2dus Testis Uczciwy Stanisław Kilianek zeznał że przymówiła Świetlińskiey y Potokowiczowey Marcinowa Ćwiekowa y okazyą dawała alem ia maiąc pilną potrzebę do kowala poszedł nie byłem przy bitwie.\n"
            "3ti Świadek Na Instancyą Marcinowey Ćwiekowey zeznała Dzieciołowska Żołnierka że przyszła do nas do Pawłowey Świetlińskiey y Franciszkowey Potokowiczowey do stołu poczęła znieważać y pierwey Ćwiekowa uderzyła Świetlińską, poczęła rozwadzać Franciszkowa Potokowiczowa rozwadzać a Ćwiekowa iey rzuciła worek między oczy poczęła się iey upominać 'za co mnie bijesz' potym ią drugi raz pięścią w głowę uderzyła. Franciszkowa Potokowiczowa zdjąwszy trzewik z nogi y uderzyła razy trzy.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Marcinem Ćwieką y małżonką iego aktorami a pozwanymi Sławetnymi Franciszkiem Potokowiczem y Uczciwym Pawłem Świetlińskim y małżonkami ich ato ratione powadzenia się między sobą y wywoływania słów nieuczciwych na siebie do którey zwadki była motorką aktorowa małżonka tak w dzień niedzielny iak y w poniedziałek iako się z inkwizycyi pokazało w tey zwadce y chałasie oskarzona poranioną została trzewikiem od Franciszkowey Potokowiczowey aktorka. Sąd między stronami sprawy wyrozumiawszy y inkwizycją przesłuchawszy ponieważ się z inkwizycyi pokazało na aktorkę że z iey chałas stanął po oba dwa dni za to ma dać sądowi grzywnę iednę y więzienia dzień y noc za kłodą siedzieć y Pawła Świetlińskiego z małżonką iego y Antoniego Tokarczyka aby przeprosiła. Pozwana zaś strona że sobie sprawiedliwość uczyniła nie żaląc się w sądzie na nię za to ma dać Paweł Świetliński..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "260",
        "pagina": "pag. 127v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Paweł Świetliński (Uczciwy); Marcinowa Ćwiekowa (Uczciwa); Franciszek Potokowicz (Sławetny); Franciszkowa Potokowiczowa; "
            "Szymon Marszałek (Sławetny, deputat Najwyższych Sądów Trybunału Zamoyskiego, manifestant); Małgorzata Marszałkowa (małżonka Szymona, manifestantka); "
            "Dominik Frankiewicz (Sławetnie Urodzony, organista kraśnicki, szwagier Marszałka, pozwany); Żona Dominika Frankiewicza; "
            "Szmul Eliaszowicz (Niewierny, wierzyciel); Jan Boguta (właściciel zastawu); Wawrzyniec Pefsoniak [Wawrzyniec Pepsoniak?] (poręczyciel); "
            "Maciejowa Tokarzowa [Maciejowa Tokarszowa] (Uczciwa, instygatorka); Wojciech Tokarz (syn Maciejowej); Andrzej Zdyb (Uczciwy, świadek)"
        ),
        "kategoria": "Dekret (zakończenie) / Manifestacja na organistę / Taksa zastawu / Inkwizycja",
        "opis_sprawy": (
            "Cztery wpisy z czerwca 1742 r.: 1) dokończenie dekretu dla Potokowicza i Świetlińskiego (2 grzywny aktorowi i 1 grzywna sądowi za bicie trzewikiem przez Potokowiczową, vadium 10 grzywien); "
            "2) manifestacja Sławetnego Szymona Marszałka (deputata Trybunału Zamoyskiego) z żoną Małgorzatą przeciw szwagrowi Dominikowi Frankiewiczowi organiście kraśnickiemu i jego żonie o kradzież warzyw z ogrodu i wynoszenie do Żydów oraz złorzeczenia; "
            "3) taksa zastawnej spódniczki charasowej papużej i pierzynki Jana Boguty u Niewiernego Szmula Eliaszowicza (5 zł, z poręki Wawrzyńca Pefsoniaka); "
            "4) początek inkwizycji z poniedziałku po św. Janie Chrzcicielu 1742 r. na instancję Maciejowej Tokarzowej i syna Wojciecha (1. świadek Andrzej Zdyb — dokończenie na pag. 128)."
        ),
        "kwoty_i_podatki": "2 grzywny + 1 grzywna, vadium 10 grzywien (Potokowicz); 5 zł (taksa zastawu u Szmula Eliaszowicza)",
        "transkrypcja": (
            "127v\n"
            "...aktorowi grzywnę iednę y sądowi grzywnę iednę, więzienia dzień siedzieć. Franciszek Potokowicz ma dać aktorce ponieważ na iego małżonkę pokazało się że trzewikiem zdjąwszy z nogi biła y poraniła co iest niepiękna rzecz ma dać grzywien dwie y sądowi iednę y więzienia dwa dni siedzieć które strony nie wynidą aż uspokoią tak stronę tak sąd a po wyjściu maią się strony przeprosić, vadium na potym która by strona stronie okazyą dać miała ma dać grzywien 10 per medium stronie y sądowi y więzienia za kłodą tydzień siedzieć.\n"
            "Sub Eodem Actu\n"
            "Przyszedłszy do Urzędu Wójtowskiego y Akt przysięgłych krasnickich Sławetny Szymon Marszałek Deputat Naywyższych Sądów Trybunału Zamoyskiego y z Małgorzatą małżonką swoią solennie się z wielkim żalem manifestowali przeciw Sławetnie Urodzonemu Dominikowi Frankiewiczowi Organiście Krasnickiemu szwagrowi swemu y małżonce iego którzy zapomniawszy boiaźni Bożey y miłości bliźniego w rodzonej braterskiey tak wielką przykrość manifestantom czynią przez lat półtora, ośmioro kur kradzionym sposobem pomienionego Dominika Frankiewicza małżonka wzięła także y w ogrodzie podczas lata przeszłego warzywa różne wydobywała a do Żydów wynosiła. W domu mieszkaiąc pod iednym pożyciem wielkie przekleństwa czyniła y do tych czas czyni, nawet w domu chorą żonę niwczemu pokazać się nie da na manifestantów pomyśl y nazwiska nieuczciwe na manifestantkę czego wymówić nie można, a mąż iey za to nic nie mówi na to wszystko manifestanci świadectwo maią.\n"
            "Sub Eodem Actu\n"
            "Taxa zastawney spódniczki charasowey papużey y pierzynki u Niewiernego Szmula Eliaszowicza które są otaksowane po złotych pięć iako spódniczka gdyż iest podarta y ona ta spódniczka przechodzona dużo y poprzecierana także pierzynka poszła dziury w niey a masza zgrzebna iedno sitno które są rzeczy spódniczka Jana Boguty a pierzynka Wawrzyńca Pefsoniaka.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda post Festum Sancti Joannis Baptistae Apostoli proxima Anno Dni 1742\n"
            "Na Instancyą Uczciwey Maciejowey Tokarzowey y Woyciecha syna iey wysłuchana iest inkwizycya którey inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Andrzej Zdyb sub conscientia zeznał żem nie iest ani przenaięty ani skorumpowany tylko to co sam słyszał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "261",
        "pagina": "pag. 128",
        "data_rok": "1742 (wzm. 1735, 1737)",
        "osoby_i_podmioty": (
            "Andrzej Zdyb (Uczciwy, świadek); Mateusz Tokarz [Maciej Tokarz?] (nieboszczyk); Jan Tkaczyk (nieboszczyk); "
            "Córka Pawłowej Gorczyczyny; Horckowa Eliaszowiczowa [Horeckowa Eliaszowiczowa?] (Niewierna, obywatelka kraśnicka); "
            "Wojciechowa Żakowska (Uczciwa, obdukująca); Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, burmistrz teraz); "
            "Lachman Słomowicz (sendyk wierny synagogi kraśnickiej); Herszek Lewkowicz; Eliasz Moskowicz"
        ),
        "kategoria": "Inkwizycja (zakończenie) / Taksa zastawu / Obdukcja / Zaświadczenie sendyka",
        "opis_sprawy": (
            "Cztery wpisy z lipca 1742 r. (z wtrątem z 1737 r.): 1) dokończenie zeznania Andrzeja Zdyba o 30 zł danych na staje roli na górce Maćkowskiej przez zmarłego Mateusza Tokarza zmarłemu Janowi Tkaczykowi; "
            "2) taksa spódniczki szafirowej córki Pawłowej Gorczyczyny zastawionej przez 50 niedziel u Niewiernej Horckowej Eliaszowiczowej (8 zł); "
            "3) obdukcja z wtorku po Nawiedzeniu NMP 1742 r. Wojciechowey Żakowskiej pobitej przez burmistrza Adama Pefsoniaka przy zajęciu prosiąt w szkodzie w jęczmieniu (4 snopki); "
            "4) początek zaświadczenia z czwartku po Nawiedzeniu NMP 1742 r. (relacja z 1737 r.) Lachmana Słomowicza sendyka synagogi kraśnickiej o wywołaniu w szkole asekuracji na Herszka Lewkowicza (150 zł z 1 kwietnia 1735 r., zgłosił się Eliasz Moskowicz — dokończenie na pag. 128v)."
        ),
        "kwoty_i_podatki": "30 zł (zastaw roli Maćkowskiej); 8 zł (taksa spódniczki); 150 zł (asekuracja Herszka Lewkowicza z 1735 r.)",
        "transkrypcja": (
            "128.\n"
            "...szał od nieboszczyka Matyasza Tokarza że dał na staie roli na górce Maćkowskiey w granicach nieboszczykowi Janowi Tkaczykowi złotych trzydzieści tylko tego dowodnie nie wiem czyli na wytrzymanie czyli do oddania pieniędzy, ale to wiem dowodnie że tych pieniędzy nie odebrał od Jana Tkaczyka gdyż był zabrał y nie miał z kąd oddać y to staie roli Tokarz nieboszczyk zasiewał y po nim zasiewano.\n"
            "Sub Eodem Actu\n"
            "Taxa spódniczki szafirowey kramrasowey przechodzoney y na przodzie pod fartuchem zszaroganey starała pilścią poszły ta która pilść podarta była tę spódniczkę otaksowano złotych ośm, ta spódniczka iest córki Pawłowey Gorczyczyny a zastawna u Niewierney Horckowey [Horeckowey?] Eliaszowiczowey obywatelki krasnickiey według powieści wyżey Żydówki że już leży w zastawie niedziel Nro 50.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia post Festum Visitationis Beatissimae Mariae Virginis pxa Anno Dni 1742\n"
            "Obdukcyia Uczciwey Woyciechowey Żakowskiey na nodze prawey razów dwa sinych, na lewey nodze razów trzy sinych, na lewym biodrze raz siny duży, lewa ręka stłuczona y napuchła, u prawey ręki palec średni stłuczony przy tym biciu rozczepiona zeprana temu pobiciu daie winę Sławetnemu Adamowi Pefsoniakowi Burmistrzowi teraz który w szkodzie zastawszy prosięta pomienioney obdukantki zabił pobił tey szkody uznali snopków w jęczmieniu cztery.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta post Festum Visitationis Gloriosissimae Virginis Mariae pxa Anno Dni 1742\n"
            "Daię wiadomość komu o tym wiedzieć trzeba iżem wywołał w szkole trzy razy według zwyczaiu to iest iż kto ma iaką asekuracyą albo membran na Herszka Lewkowicza to żeby prezentował przed duchownemi a który nie przyidzie to iego asekuracya albo membran w co do tego czasu za nic nie będą y nikt nie przyszedł żaden tylko pokazywał się Janu asekuracyą na złotych sto pięćdziesiąt w którey termin był położony do wypłacenia tegoż długu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "262",
        "pagina": "pag. 128v",
        "data_rok": "1742 (wzm. 1735, 1737)",
        "osoby_i_podmioty": (
            "Lachman Słomowicz (sendyk wierny synagogi kraśnickiej); Herszek Lewkowicz; Eliasz Moskowicz; Stary Żyd Horckowy; "
            "Berek Markowicz; Jan Jazdzyk (Uczciwy, instygator); Antoni Szulciński (Uczciwy, świadek)"
        ),
        "kategoria": "Zaświadczenie sendyka z 1737 r. / Kopia zgodnego kwitału / Inkwizycja",
        "opis_sprawy": (
            "Trzy wpisy (1737/1742 r.): 1) dokończenie zaświadczenia z 19 czerwca 1737 r. podpisanego przez Lachmana Słomowicza sendyka wiernego synagogi kraśnickiej w sprawie asekuracji na Herszka Lewkowicza i sporu z Eliaszem Moskowiczem (apelacja do Sądów Kommissarskich Zamku Zamoyskiego); "
            "2) kopia zgodnego kwitału między Berkiem Markowiczem i Herszkiem Lewkowiczem po dekrecie (pod klątwą i przysięgą); "
            "3) początek inkwizycji z piątku po Nawiedzeniu NMP 1742 r. na instancję Jana Jazdzyka (1. świadek Antoni Szulciński — dokończenie na pag. 129)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "128v\n"
            "...prima Aprilis w Roku 1735mym co sam tenże Herszko Lewkowicz przyznał że winien ten dług. Także przyszedł Eliasz Moskowicz y pokazywał dekret na tegoż Herszka Lewkowicza, także tenże Eliasz powiedział że ma w domu ieszcze iakąś asekuracyą starego Żyda Horckowego, gdyż tenże Herszek obiecał tegoż Eliasza jeżeli ma iaką asekuracyą niechay ią teraz pokaże. Eliasz odpowiedział ponieważ że tenże Herszek ratione tego dekretu wyżey pomienionego appellował do Sądów Kommissarskich Zamku Zamoyskiego to y tę asekuracyą wolę tam pokazać na co się podpisuię. Datt. w Krasniku Dnia 19 Junij w Roku 1737mym.\n"
            "Lachman Słomowicz Sendyk Wierny Synagogi Krasnickiey\n"
            "Sub Eodem Actu\n"
            "Kopia Zgodnego Kwitału:\n"
            "Ratione sprawy y pretensyi które między Berkiem Markowiczem y między Herszkiem Lewkowiczem to po dekrecie zgodził się z sobą pod klątwą pod przysięgą iż od tego czasu ieden do drugiego żadney pretensyi nie ma bo iusz ieden drugiemu zadość uczynił aż do dnia dzisiejszego a gdy by się znalazła iaka asekuracya albo membran na którego z tych wyżey pomienionych a wyszło by z rąk iednego od tych stron albo by poddał któremu katolikowi lub szlachcicowi lub Żydowi lub któreykolwiek osobie to ta asekuracya lub membran nic nie ważna. To wszystko się stało dla dotrzymania tey zgody we wszystkiej rzeczy iako iest spisano y żadne manifesta nie pomagały w żadnym sądzie przeciwko tey zgody na co dla lepszey wagi y wiary rękami własnemi wyżey pomienione osoby rękami swemi podpisały się.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta post Festum Visitationis B. V. Mariae pxa Anno Dni 1742\n"
            "Na Instancyą Uczciwego Jana Jazdzyka wysłuchana iest inkwizycya którey inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Antoni Szulciński zeznał iż zaprosiłem Jana Jazdzyka na gorzałkę do Żydówki w tym piiąc tę gorzałkę przy-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "263",
        "pagina": "pag. 129",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Antoni Szulciński (Uczciwy, świadek); Jan Jazdzyk (Uczciwy, aktor); Grzegorz Kępka (Uczciwy, pozwany); "
            "Syn Tomasza Rachonia (obdukujący); Tomasz Rachoń (Uczciwy); Grzegorz Jazdzyk (syn Wojciecha Jazdzyka, obwiniony); "
            "Wojciech Jazdzyk (Uczciwy); Antoni Lesiecki (Sławetny, mieszczanin turbiński, aktor); Szymon Dudkowski (Uczciwy, pozwany)"
        ),
        "kategoria": "Inkwizycja (zakończenie) / Dylacja / Obdukcja / Dekret o zgubione pieniądze",
        "opis_sprawy": (
            "Cztery wpisy z lipca 1742 r.: 1) dokończenie zeznania Antoniego Szulcińskiego o bójce Jana Jazdzyka z Grzegorzem Kępką u Żydówki; "
            "2) dylacja w sprawie Jana Jazdzyka przeciw Grzegorzowi Kępce; "
            "3) obdukcja z wtorku przed św. Małgorzatą 1742 r. syna Uczciwego Tomasza Rachonia pobitego przez Grzegorza Jazdzyka syna Wojciecha Jazdzyka; "
            "4) początek dekretu w sprawie Sławetnego Antoniego Lesieckiego mieszczanina turbińskiego przeciw Szymonowi Dudkowskiemu o zaginione 12 zł w domu pozwanego, który wziął pijanego aktora pod opiekę (dokończenie na pag. 129v)."
        ),
        "kwoty_i_podatki": "12 zł (zaginione u Sz. Dudkowskiego)",
        "transkrypcja": (
            "129.\n"
            "...szedł podpiły Grzegorz Kępka y rzekł do Jazdzyka 'Janie czego to twoie woły mię szkodą urobią' na to mu Jazdzyk odpowiedział 'albo ia za pastucha nie biorę' w tym razie poczęli przymowiać y uderzył pierwey Grzegorz Kępka Jazdzyka w głowę, w tym razie skoczyli do siebie y uchwycili się za piersi y do sieni się wyprowadzili tam w sieni nie wiem co się działo iednakom słyszał od Jazdzyka że mówił na Grześka 'ty że jeżeliś nie wiedział to będziesz'.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Janem Jazdzykiem Aktorem a Pozwanym Uczciwym Grzegorzem Kępką ato ratione powadzenia się y pobicia na gospodzie z sobą w tey sprawie daie się dylacyi do środy blisko przyszłey obiema stronom aby więcey z obudwu stron świadectwa stawili pozwana też strona aby bez pozwu na termin wyżey wyrażony stawała.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia ante Festum Sanctae Margarithae V. et M. pxa Anno Dni 1742\n"
            "Obdukcyia syna Uczciwego Tomasza Rachonia który pokazał tako z nosa krew szła, na ręce lewey razów sinich y krwią zaszłych pięć dłuższe iak trzy członki na plecach y łopatkach sinich y krwią zaszłych sześć na dwie pięście długich na mosznkach raz z skóry obdarty y między nogami raz do krwi przecięty na dwa członki któremu pobiciu daie Grzegorzowi Jazdzykowi synowi Woyciecha Jazdzyka.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Antonim Lesieckim Mieszczaninem Turbińskim Aktorem sprawy a Pozwanym Uczciwym Szymonem Dudkowskim ato ratione zgubionych złotych dwunastu według przyznania aktorowego w domu pozwanego. Sąd między stronami sprawy wyrozumiawszy y one dobrze zważywszy ponieważ pozwany wziął aktora pijanego na opiekę swą do swego domu powinien był tego pilnie przestrzegać ażeby taka..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "264",
        "pagina": "pag. 129v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Antoni Lesiecki (Sławetny, mieszczanin turbiński, aktor); Szymon Dudkowski (Uczciwy, pozwany); "
            "Tomasz Rachoń (Uczciwy, aktor); Syn Tomasza Rachonia; Wojciech Jazdzyk (Uczciwy, pozwany); Grzegorz Jazdzyk (syn Wojciecha); "
            "Jan Jazdzyk (Uczciwy, instygator); Stanisław Kilianek (Uczciwy, świadek); Grzegorz Kępka (Uczciwy); "
            "Bartłomiej Rzadkowski [Bartosz Rzadkowski] (Uczciwy); Syn Bartosza Rzadkowskiego"
        ),
        "kategoria": "Dekret (zakończenie) / Dylacja / Inkwizycja",
        "opis_sprawy": (
            "Trzy wpisy z lipca 1742 r.: 1) dokończenie dekretu Antoniego Lesieckiego z Turbina przeciw Szymonowi Dudkowskiemu (nakaz przysięgi na 12 zł, zwrot 12 zł, przeprosiny i 1 grzywna za koszta); "
            "2) dylacja z środy przed św. Małgorzatą 1742 r. w sprawie Tomasza Rachonia przeciw Wojciechowi Jazdzykowi o pobicie syna (wzięcie sąsiadów na taksę szkody); "
            "3) inkwizycja na instancję Jana Jazdzyka: 2. świadek Stanisław Kilianek zeznaje o uderzeniu Jazdzyka w gębę przez Grzegorza Kępkę oraz o włączeniu się Bartosza Rzadkowskiego (uderzenie Kępki tyką w nos aż krew oblała) i jego syna."
        ),
        "kwoty_i_podatki": "12 zł + 1 grzywna (Szymon Dudkowski)",
        "transkrypcja": (
            "129v\n"
            "...zguba aktora nie spotkała. Więc Sąd nakazuie aktorowi ażeby jurament wykonał w tę rotę iako prawdziwie w domu pozwanego ta szkoda powstała a nie gdzie indziey po wykonanym juramencie ażeby co instanti oddał pozwany aktorowi złotych dwanaście y publice przy Urzędzie ażeby aktora przeprosił y za koszta y omieszkanie iego ażeby aktorowi dał grzywnę iednę.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Festum Sanctae Margarithae V. et M. pxa 1742\n"
            "W sprawie y Akcyi między Uczciwym Tomaszem Rachoniem Aktorem sprawy a Pozwanym Uczciwym Woyciechem Jazdzykiem ato ratione pobicia syna aktorowego w tey sprawie daie Sąd dylacyi do poniedziałku przyszłego a w tych dniach ażeby strony wzięły sobie po dwóch sąsiadów do szkody którą syn aktorów uczynił którzy sąsiedzi maią zeznać w Urzędzie siłę szkody uznaią. Pozwany też bez pozwu na termin wyżey wyrażony ażeby stawał z synem swoim Grzegorzem.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Jana Jazdzyka wysłuchana iest inkwizycya:\n"
            "2dus Testis Uczciwy Stanisław Kilianek tacto pectore zeznał że przyszedłszy Uczciwy Grzegorz Kępka na gospodę gdzieśmy się na rynku zabawiali iak prędko przyszedł tak zaraz rzekł do Jana Jazdzyka 'za coś ty moie woły zaiął' a w tym razie uderzył go w gębę za którym uderzeniem oświadczył co prawda począł do niego rwać ale my nie dopuścili bić się, potym Bartosz Rzadkowski iako za szwagrem ujął się y dał Grzegorzowi Kępce tyką w nos aż go krew oblała w sieni za któremi stronami była potęga co było bitwy dosyć alem rzekł do wszystkich daiąc pokój y dali pokój tylko był iednak syn Rzadkowskiego Grzegorza Kępkę porwał był za czuprynę ale go wprędce puścił iam zawoławszy na niego."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "265",
        "pagina": "pag. 130",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Jan Jazdzyk (Uczciwy, aktor); Grzegorz Kępka (Uczciwy, pozwany); Bartłomiej Rzadkowski [Bartosz Rzadkowski] (Uczciwy); Syn Bartosza Rzadkowskiego; "
            "Franciszek Potokowicz (Sławetny, protestant z małżonką); Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, pozwany z małżonką); "
            "Matka Adamowej Pefsoniakowej (z Budzynia); Antoni Potokowicz (syn Franciszka)"
        ),
        "kategoria": "Dekret o bójkę na gospodzie / Protestacja o pomówienie o tatarkę",
        "opis_sprawy": (
            "Dwa wpisy z lipca 1742 r.: 1) dekret w sprawie Jana Jazdzyka przeciw Grzegorzowi Kępce (kara po 1 grzywnie dla pozwanego oraz dla Bartłomieja Rzadkowskiego z synem i po dniu więzienia); "
            "2) początek protestacji Franciszka Potokowicza z małżonką przeciw Adamowi Pefsoniakowi i małżonce jego o pomówienie o rzekomą kradzież tatarki przywiezionej z Budzynia przez syna Antoniego (dokończenie na pag. 130v)."
        ),
        "kwoty_i_podatki": "1 grzywna (Grzegorz Kępka), 1 grzywna (Bartłomiej Rzadkowski)",
        "transkrypcja": (
            "130.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Janem Jazdzykiem Aktorem sprawy a Pozwanym Uczciwym Grzegorzem Kępką ato ratione pobicia się na gospodzie Sąd między stronami sprawy wyrozumiawszy y inkwizycyi przesłuchawszy ponieważ się pokazało na pozwanego że nadszedł na gospodzie aktora y był motorem do bitwy gdyź uderzył aktora lubo by pozwany zasłużył winy większey ona swe y uderzenie ma w tym Sąd wzgląd y racyą że aktor nie zagrodził był swego gruntu a do tego pozwany wymawia się że w iego szkodzie nie były woły tylko w bratnicy pszenicy iednak Sąd nakazuie pozwanemu ażeby dał grzywnę iednę y więzienia dzień aby siedział y iako swoi bliscy krewni aby się publice przy Urzędzie przeprosili. Uczciwemu zaś Bartłomiejowi Rzadkowskiemu Sąd nakazuie ażeby dał sądowi grzywnę iednę y więzienia dzień ieden że się ważył bić pozwanego że krwią oblewał się y za czuprynę był wodzony od syna chociaż pomieniony Bartosz Rzadkowski nie był o to proszony od aktora ażeby się przy nim ujmował.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Franciszek Potokowicz y z małżonką swoią solennie się protestowali a osobliwie małżonka protestanta z wielkim płaczem żaliła się przeciw Sławetnemu Adamowi Pefsoniakowi y małżonce iego iż małżonka pomienionego Adama Pefsoniaka będący na Budzyniu z małżonką protestantową tamże dała matka Adamowey Pefsoniakowey protestantce trochę tatarki dla kur potym powtórnie przymawiała się y przymówiła aby iey kazał dać tatarki dla y kazał w płachtę wsypać tatarki którą tatarkę protestantka wysypała w płachtę tamże z Budzynia także iść nie chciały na wozie y przyiechawszy do miasta Pefsoniakowey tatarki cwierć to zaniósł syn Antoni protestantów, kiedy przyszedł wieczór posłała Adamowa Pefsoniakowa do domu protestantów aby iey tatarkę oddała protestantka powiadaiąc że iey rady nie usypała w czym się bardzo żałuje z wielkim płaczem powtórnie przeżegnać się że niewinnie posądza iż o usypanie tatarki tym się nie kon-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "266",
        "pagina": "pag. 130v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Franciszek Potokowicz (Sławetny); Adam Pefsoniak [Adam Pepsoniak?] (Sławetny); "
            "Maciej Fruga (Uczciwy, obwiniony o szkodę); Jan Rodzonek (wizytator); Augustyn Piotrowczyk (wizytator); "
            "Bartosz Rzadkowski (wizytator); Bartosz Zdyb (wizytator); Tomasz Młynarczyk (Uczciwy, wizytator); "
            "Piotr Koruch (Sławetny, rajca urzędowski, instygator); Łukasz Goszał [Łukasz Goszak?] (Uczciwy, mieszczanin urzędowski, instygator); "
            "Łukasz Macał (Uczciwy, zeznający); Józef Macał (niegdy zmarły, ojciec Łukasza); Matka Łukasza Macała (nieboszczka); "
            "Jakub Gurski (Pan, landwójt urzędowski)"
        ),
        "kategoria": "Protestacja (zakończenie) / Wizja szkody w życie / Zeznanie sukcesora urzędowskiego",
        "opis_sprawy": (
            "Trzy wpisy z lipca 1742 r.: 1) dokończenie protestacji Franciszka Potokowicza przeciw Adamowi Pefsoniakowi i żonie; "
            "2) wizja z soboty po św. Małgorzacie 1742 r. szkody w życie (10 snopów) przypisanej Maciejowi Frudze (świadkowie: Jan Rodzonek, Augustyn Piotrowczyk, Bartosz Rzadkowski, Bartosz Zdyb, Tomasz Młynarczyk); "
            "3) początek zeznania na instancję Piotra Korucha rajcy i Łukasza Goszała mieszczan urzędowskich: Uczciwy Łukasz Macał syn zmarłego Józefa Macała mieszczanina kraśnickiego zeznaje o dochodzeniu sukcesji po ojcu w Urzędowie przed landwójtem Jakubem Gurskim (dokończenie na pag. 131)."
        ),
        "kwoty_i_podatki": "10 snopów żyta (szkoda)",
        "transkrypcja": (
            "130v\n"
            "...tentuie ale y po gospodach publikuie że iey tatarkę ukradła na co protestant ma świadectwo.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Die Sabbathi post Festum Sanctae Margarithae Virginis et Martiris pxa Anno Dni 1742\n"
            "Wizya szkody w życie w którem życie uznali szkody dziesięć snopów 10 którey szkodzie daią winę Uczciwemu Macieiowi Frudze Uczciwemu Tom. Młynarczykowi y innym na tey uwadze byli Jan Rodzonek, Augustyn Piotrowczyk, Bartosz Rzadkowski, Bartosz Zdyb.\n"
            "Eodem Die\n"
            "Na Instancyą Sławetnego Pana Piotra Korucha Radcy y Uczciwego Łukasza Goszała [Goszaka?] Mieszczan Urzędowskich I. K. Mci wysłuchana iest inkwizycya którey inkwizycyi tenor talis:\n"
            "Uczciwy Łukasz Macał niegdy zmarłego Józefa Macała Mieszczanina Krasnickiego syn sub conscientia zeznał będąc na ten czas w młodym wieku poszedłem na odpust na Świątki z matką moią nieboszczką do Urzędowa na tysiące odrucie dowiedziała się że pułtanek Macałowski Urząd Urzędowski kazał obwołać inquantum by się sukcesor miał znaydować aby się odzywał w tym matka moia dowiedziawszy się od ludzi tamteyszych poszła ze mną do Pana Jakuba Gurskiego Lent Wójta Urzędowskiego y do nóg iemu upadłszy pokazała mnie mówiąc do niego 'atoż to ten sukcesor po mężu moim Józefie Macale' tedy się panowie radni do Pana Lent Wójta y naradziwszy się powiedzieli że dziś z tego nie można wyidź nic, ale macie kazać przyjść że mog tego dowodnie nie pamiętam czyli w tydzień czyli we niedzielę y przyszliśmy na termin iak nam kazano y kazał Pan Lent Wójt pozwy wydać ale nie pamiętam którym mieszczanom za któremi pozwami stanęli na którą sprawę Urząd cały zasiadł przed którym Urzędem matka moia opowiadała bliskość pokrewieństwa y sukcesyi do tego gruntu Macałowskiego gdyż nie było bliższego sukcesora iako syn mój który przy mnie stoi y w ten czas przypatrowali się mi także papiery prezentowała. Na te słowa matce moiey Urząd odpowiedział że ty do tego pułtanka iuż mało masz gdyż w podatkach iusz prze-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "267",
        "pagina": "pag. 131",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Łukasz Macał (Uczciwy); Matka Łukasza Macała (nieboszczka); Ksiądz Scholastyk; Piotr Koruch (Pan, plenipotent); "
            "Maciej Wilczyński (Uczciwy, instygator / aktor z małżonką); Stanisław Koza (Pracowity, świadek); "
            "Córka Wilczkowa; Marcinowa Morelikowa (Uczciwa); Marcin Morel (Uczciwy, pozwany); "
            "Tomasz Rachoń (Uczciwy, aktor); Syn Tomasza Rachonia; Wojciech Jazdzyk (Uczciwy, pozwany)"
        ),
        "kategoria": "Zeznanie (zakończenie) / Inkwizycja / Dylacja / Dekret o pobicie",
        "opis_sprawy": (
            "Cztery wpisy z lipca 1742 r.: 1) dokończenie zeznania Łukasza Macała o sprawie spadkowej w Urzędowie (obietnica 25 zł, potrącenie 12 zł na podatek, oddanie papierów Księdzu Scholastykowi przy plenipotencie Piotrze Koruchu); "
            "2) inkwizycja z poniedziałku przed św. Marią Magdaleną 1742 r. na instancję Macieja Wilczyńskiego (świadek Pracowity Stanisław Koza o kłótni córki Wilczkowej i Marcinowej Morelikowej we młynie); "
            "3) dylacja w sprawie Macieja Wilczyńskiego i żony przeciw Marcinowi Morelowi o kłótnię we młynie i zniewagi w mieście; "
            "4) dekret w sprawie Tomasza Rachonia przeciw Wojciechowi Jazdzykowi o pobicie syna (2 zł za koszta i cierpliwość dla syna oraz dzień siedzenia w sądzie zamiast grzywny)."
        ),
        "kwoty_i_podatki": "25 zł / 12 zł (spadek Macała); 2 zł (dla syna T. Rachonia)",
        "transkrypcja": (
            "131.\n"
            "...padł a ieżeliby co przypadało z tego pułtanka to się należy za duszę zmarłych dać. Potym naradziwszy się rzekli do matki moiey że ten pułtanek zarosły y łąkę y ogród woda podrywa czyli zalewa iednak w ten czas przyobiecali matce dać złotych Nro 25 y tych pieniędzy nie przydzie ci tylko złotych 12 bo na podatek y od dekretu wytrącą potym y nie dali nic gdyż powiedzieli że się kupiec nie trafił. Gdzie widząc że nic nie daią ieszcze do utraty przywodzą matka też moia poszła do JMci Xiędza Scholastyka y oddała to papiery po którym oddaniu papierów więcey my się już nie upominali y nie wiem iakie się tam koniec stanął o czym wszystkim wie P. Piotr Koruch gdyż od nas był na ten czas plenipotentem.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sanctae Mariae Magdalenae pxa Anno Dni 1742\n"
            "Na Instancyą Uczciwego Macieia Wilczyńskiego wysłuchana iest inkwizycya którey inkwizycyi iest tenor takowy:\n"
            "1mus Testis Pracowity Stanisław Koza mielący we młynie zeznał iż obiedwie tak córka Wilczkowa iako y Marcinowa Morelikowa beształy się.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Macieiem Wilczyńskim y małżonką iego aktorami a pozwanym Uczciwym Marcinem Morelem ato ratione powadzenia się we młynie z którego powadzenia się wtórnie w mieście wywoływały na siebie słowa nieuczciwe w tey sprawie daie Sąd dylacyi do poniedziałku blisko przyszłego ażeby obiedwie strony świadectwo stawiły pozwany też ma na termin wyżey wyrażony bez pozwu ażeby stanął.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Tomaszem Rachoniem Aktorem sprawy a Pozwanym Uczciwym Woyciechem Jazdzykiem ato ratione pobicia syna aktorowego iako są razy w obdukcyi opisane Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby pozwany za syna swego dał aktorowemu synowi za koszta y cierpliwość złotych dwa y z sądowej izby zamiast grzywny aby dzień siedział, o słowa zaś publiczne które wywoływał aktor na pozwanego ma pozwany wolne prawo kiedy zechce."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "268",
        "pagina": "pag. 131v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Tomasz Poniatowski [Tomasz Poniszowski?] (kwitujący); Majer Eliaszowicz (Starozakonny, obywatel kraśnicki, kwitowany); "
            "Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, świadek); Antoni Petrykowski (świadek); "
            "Adamowa Wilczyńska (Sławetna, aktorka); Matyaszowa Tokarzowa (Uczciwa, pozwana)"
        ),
        "kategoria": "Kwitacja na 2 czerwone złote / Dylacja o schowane zboże",
        "opis_sprawy": (
            "Dwa wpisy z wtorku przed św. Marią Magdaleną 1742 r.: 1) kwitacja Tomasza Poniatowskiego [Poniszowskiego?] dla Starozakonnego Majera Eliaszowicza obywatela kraśnickiego i jego żony z odbioru dwóch czerwonych złotych oddanych w depozyt (po sporze w Dworze ugoda przez komplanację przy Adamie Pefsoniaku i Antonim Petrykowskim na 20 zł); "
            "2) dylacja w sprawie Sławetnej Adamowej Wilczyńskiej przeciw Uczciwej Matyaszowej Tokarzowej o 4 korce zboża schowane w ziemi w domu pozwanej podczas zamieszkania komorą."
        ),
        "kwoty_i_podatki": "2 czerwone złote / 20 zł (ugoda z Majerem Eliaszowiczem)",
        "transkrypcja": (
            "131v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia ante Festum Sanctae Mariae Magdalenae pxa Anno Dni 1742\n"
            "Ja niżej na podpisie wyrażony zeznaię tym skryptem moim że ia maiąc pretensyą do Starozakonnego Majera Eliaszowicza Obywatela Krasnickiego o dwa czerwone złote odemnie do schowania danych których mi pomieniony Majer Eliaszowicz nie zapierał z małżonką swoią żem dał onych, ale powiedzieli że pomienieni małżonkowie oddali mnie. O które to kontrowersya między nami stała się która się wytoczyła do Dworu więc tedy Dwór nakazał mnie jurament wykonać in hanc juramenti rotham iakowo ia tych dwóch czerwonych złotych nie odbierał anim nikomu na te czerwone złote nikomu nic brać od pomienionych małżonków majerów. Y tak te dwa czerwone złote bez juramentu przez komplanacyą zgodziliśmy się przy ludziach wiary godnych iako to Sław: Adamie Pefsoniaku, Antonim Petrykowskim na złotych dwadzieścia z których odebrania za dwa czerwone złote kwituię y iusz nie mam ani mieć nie powinienem żadney pretensyi do pomienionych majerów małżonków teraz y napotym ani się upominać o nym dla lepszey wagi y wiary dania własną ręką moią podpisuię się:\n"
            "Tomasz Poniatowski [Poniszowski?] mp.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetną Adamową Wilczyńską Aktorką a Pozwaną Uczciwą Matyaszową Tokarzową ato ratione czterech korcy zboża które w ziemi schowane było w domu pozwaney a na ten czas aktorka siedziała z mężem swym komorą w domu pozwaney o którym zbożu wiedziała pozwana a teraz tego zboża zapiera Sąd między stronami daie dylacyi ażeby strony obiedwie były gotowe do juramentu gotowe w poniedziałek przyszły gdyż się teraz nie determinuie która strona przysięgać będzie ale w poniedziałek będzie wiedzieć kiedy Sąd nakaże."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "269",
        "pagina": "pag. 132",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Jan Morel (instygator); Jadwiga Strażniczonka (Wstydliwa, świadek); Matyaszowa Wilczyńska; Marcinowa Morelikowa; "
            "Maciej Wilczyński (instygator); Tomasz Szymański (Uczciwy, świadek); Tomaszowa Kępa; Marcin Morel; Żona Marcina Morela; "
            "Adamowa Wilczyńska (Sławetna, aktorka); Matyaszowa Tokarzowa (Uczciwa, pozwana)"
        ),
        "kategoria": "Inkwizycje o kłótnię i pobicie / Dekret o schowane zboże",
        "opis_sprawy": (
            "Trzy wpisy z poniedziałku przed św. Jakubem Apostołem 1742 r.: 1) inkwizycja na instancję Jana Morela: Wstydliwa Jadwiga Strażniczonka zeznaje o kłótni na rynku między Matyaszową Wilczyńską a Marcinową Morelikową ('ty kurwo sasko, a ty purubo garduśnico'); "
            "2) inkwizycja na instancję Macieja Wilczyńskiego: Uczciwy Tomasz Szymański zeznaje o napaści Marcina Morela z żoną na Matyaszową Wilczyńską (rzucanie kamieniem i uderzenie w głowę aż czepiec spadł); "
            "3) początek dekretu w sprawie Adamowej Wilczyńskiej przeciw Matyaszowej Tokarzowej o 4 korce zboża w dole (dokończenie na pag. 132v)."
        ),
        "kwoty_i_podatki": "Brak (1 korzec żyta w dokończeniu na pag. 132v)",
        "transkrypcja": (
            "132.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sancti Jacobi Apostoli pxa Anno Dni 1742\n"
            "Na Instancyą Jana Morela wysłuchana iest inkwizycya którey inkwizycyi tenor takowy:\n"
            "Wstydliwa Jadwiga Strażniczonka zeznała że na rynku siedziała Matyaszowa Wilczyńska a potym przyszła Marcinowa Morelikowa y rzekła do niey 'Matyaszowa ciebie mi teraz potrzeba o coś mi znieważyła dziewczynę we młynie bom ia pierwey przyniosła a tyś pierwey zmełła choćieś po tym przyniosła a czemużeś nie czekała iako moia dziewczyna' potym się poczęły wadzić rzekła Matyaszowa do Morelikowey 'ty kurwo sasko a ty purubo garduśnico tyś sama bestya' mówiąc to szły po płocieniu wadzący się a iam siedziała z mięsem nie słyszałam co sobie tam więcey mówiły co prawda to była porwała miotłysko Matyaszowa na Morelikową ale iey nie uderzyła.\n"
            "Item na Instancyą Macieia Wilczyńskiego wysłuchana iest inkwizycya:\n"
            "Uczciwy Tomasz Szymański idący do miasta z Tomaszową Kępą y Matyaszowa Wilczyńska zdało mi się obelżyć aż biegnie Marcin Morel a żona iego hamuie go potym się wydarł y porwał cegłę iam go uchwycił y wydarłem go on tym kamieniem alias cegłą ciskał za babą ale iey nie trafił iam tego puścił rozumieiąc że da pokój, on skoczył za nią za Wilczyńską y dogonił ią przed Smuszką tam iey w głowę uderzył nie wiem czyli raz czyli dwa razy aż iey czepiec z głowy spadł.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetną Adamową Wilczyńską Aktorką a Pozwaną Uczciwą Matyaszową Tokarzową ato ratione czterech korcy zboża w dół schowanego w domu pozwaney gdy siedziała komorą aktorka komorą u pozwaney o którym zbożu wiedziała pozwana ale tego nie pamięta czyli go mąż aktorki nie odebrał a do tego że przez tak długi czas nieboszczyk..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "270",
        "pagina": "pag. 132v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Adamowa Wilczyńska (Sławetna, aktorka); Matyaszowa Tokarzowa (Uczciwa, pozwana); "
            "Maciej Wilczyński (Uczciwy, aktor z małżonką); Marcin Morel (Uczciwy, pozwany z małżonką); "
            "Córka Macieja Wilczyńskiego"
        ),
        "kategoria": "Dekrety o zboże oraz o bójkę na rynku",
        "opis_sprawy": (
            "Dwa dekrety z lipca 1742 r.: 1) dokończenie dekretu Adamowej Wilczyńskiej vs Matyaszowa Tokarzowa o 4 korce zboża w dole — nakaz oddania aktorce 1 korca żyta za 5 niedziel oraz przeproszenia się; "
            "2) dekret w sprawie Macieja Wilczyńskiego i jego żony przeciw Marcinowi Morelowi i jego żonie o kłótnię we młynie, zniewagi na rynku i uderzenie w głowę cegłą/kamieniem — aktorka ma dać po grzywnie sobie i sądowi oraz siedzieć dzień, a pozwany ma dać aktorowi 2 grzywny, sądowi 1 grzywnę i siedzieć dzień."
        ),
        "kwoty_i_podatki": "1 korzec żyta (Tokarzowa); 2 grzywny (Wilczyńska) i 3 grzywny (Morel)",
        "transkrypcja": (
            "132v\n"
            "...mąż aktorki nie upominał się pozwaney ani przedtem wspominał aby iemu była winna. Także pozwaney dzieci powiadaią że nieboszczyk mąż aktorki wziął kulbakę y naczynia miast wzięcia na wysypanie którego naczynia aktorka neguie. Sąd między stronami sprawy wyrozumiawszy unikaiąc obrazy Pana Boga między stronami więc bez przysięgi nakazuie ażeby dała pozwana aktorce korzec żyta z nowego naydaley od Aktu dzisieyszego za niedziel pięć które żyto ażeby bez żadney odwłoki oddane było a teraz po przeczytanym dekrecie ażeby się aktorka z pozwaną przy sądzie przeprosiły y iusz na potym nie miały do siebie pretensyi żadney ani dzieci ich.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Macieiem Wilczyńskim y małżonką iego aktorami a pozwanym Uczciwym Marcinem Morelem y małżonką iego ato ratione po swaru we młynie pozwanego małżonki z córką aktorów z którego po swaru w piątek publice kłóciły się z pozwanego małżonką aktorka słowa nieuczciwe miotała iako z inkwizycyi pokazało się 'ty kurwo sasko y darniły się na nię porywała', na które słowa odpowiadała pozwana 'ty garduśnico' y skore słowa nieuczciwe na aktorkę wywoływała, lubo na sobie tak aktorka iako y pozwana równo wołały iednak aktorka do większego chałasu była okazyą że pierwey zaczęła publice na rynku wołać którey publiki y zniewagi doniosła mężowi swemu który publiki nie czekaiąc sądu ani się oskarżywszy upomniał się że dogoniwszy aktorkę uderzył w głowę aż rozczepiona została. Sąd między stronami zważywszy sprawy nakazuie aktorowi ażeby za publikę pozwaney dał grzywnę iednę y sądowi iednę y więzienia aby dzień siedział. Pozwany zaś za rozczepienie aktorki y do cegły się porywanie y rzucania za aktorką lubo nie uderzył cegłą za to że sprawiedliwość sobie czynił ma dać aktorowi grzywien dwie y sądowi grzywnę iednę y więzienia aby dzień siedział a po wyjściu z więzienia maią aktorowie przeprosić tak Morelów tak Rachoniów małżonków."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "271",
        "pagina": "pag. 133",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Jakub Kowalczyk (Pracowity ze wsi Wilkołaza, poddany, obdukujący); Parobek dworski ze wsi Kłodnicy [Słodnicy]; "
            "Bartłomiej Rzadkowski (Uczciwy, instygator / manifestant); Jędrzej Rymarczyk (Uczciwy, wizytator); "
            "Szymon Kotłonek (Uczciwy, pozwany); Syn Bartłomieja Rzadkowskiego; "
            "Michał Popławski (Uczciwy, manifestant); Zofia Popławska (małżonka Michała, 1. v. Bartłomiejowa Deydowa); "
            "Paweł Wiatr [Paweł Wiątek?] (Uczciwy, pozwany); Małżonka Pawła Wiatra"
        ),
        "kategoria": "Obdukcja chłopa z Wilkołaza / Wizja szkody / Manifestacje",
        "opis_sprawy": (
            "Cztery wpisy z lipca 1742 r.: 1) obdukcja z soboty po Nawiedzeniu NMP 1742 r. Pracowitego Jakuba Kowalczyka ze wsi Wilkołaza pobitego kijem w głowę i rękę przez parobka dworskiego ze wsi Kłodnicy; "
            "2) relacja z wizji Jędrzeja Rymarczyka na instancję Bartłomieja Rzadkowskiego (szkoda w życie Szymona Kotłonka oszacowana na 1 snopek); "
            "3) manifestacja z poniedziałku przed św. Ignacym 1742 r. Bartłomieja Rzadkowskiego przeciw Szymonowi Kotłonkowi o porwanie syna od radła; "
            "4) manifestacja Michała Popławskiego z żoną Zofią (1. v. Bartłomiejową Deydową) przeciw Pawłowi Wiatrowi i jego żonie o uchylanie się od komplanacji."
        ),
        "kwoty_i_podatki": "1 snopek żyta (szkoda u Sz. Kotłonka)",
        "transkrypcja": (
            "133.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Die Sabbathi post Festum Visitationis B.M.V. Anno Dni 1742\n"
            "Przed tymże Urzędem y Aktami ninieyszemi Wójtowskiemi y Ławniczemi przysięgłemi krasnickiemi osobiście stanąwszy Pracowity Jakub Kowalczyk poddany ze wsi Wilkołaza który takowe razy pokazał na lewey stronie głowy nad skronią raz do kości kijem przecięty na prawey ręce aż do krwi z skóry kijem zergnięty od którego uderzenia ręka dużo napuchła któremu pobiciu daie winę Parobkowi Dworskiemu ze wsi Kłodnicy [Słodnicy?].\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Uczciwego Bartłomieia Rzadkowskiego wychodził na oglądanie szkody Uczciwy Jędrzey Rymarczyk który szkody uznał w życie Szymona Kotłonka na snopek ieden, pomieniony Bartłomiey Rzadkowski tey szkody którey uznano na snopek przyimuie y za innych gdyż nie iego syn tylko tę szkodę choć niewielką zrobił.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sancti Ignatij proxima Anno Dni 1742\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Bartłomiey Rzadkowski solennie się z wielkim żalem manifestował przeciw Uczciwemu Szymonowi Kotłonkowi oto że tenże syn manifestantów potym przyszedł pomieniony Szymon Kotłonek y wziął syna manifestantowego od radła y wodził go około szkody do którey szkody obawiał się iść ażeby go nie bił y prosił się mu, manifestant głos usłyszawszy syna swego począł mówić do Szymona Kotłonka 'za co mi syna poniewierasz ieżeli masz szkodę toś powinien o nię mnie się upominać a nie syna poniewierać' o co się iterum atque iterum manifestant manifestuie się.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Michał Popławski z Zofią małżonką swoią a pierwszego małżeństwa Bartłomiejową Deydową solennie się z wielkim żalem manifestowali przeciw Uczciwemu Pawłowi Wiatrowi [Wiątkowi?] y małżonce iego iż on według sądu wójtowskiego ludzi na komplanacyą wziąć nie chciał a manifestanci ludzi wzięli y chcieli ażeby ta sprawa iako nayprędzey uspokoiona była których manifestantów do kosztów przyprowadza o co się z wielkim żalem manifestuie."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "272",
        "pagina": "pag. 133v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Tomasz Antoni Zamoyski (Ordynat na Zamościu, starosta, pułkownik); Świderski (Imć Pan, podskarbi); "
            "Berek Markowicz (Niewierny, obywatel kraśnicki, aktor); Herszek Lewkowicz (Niewierny, obywatel szczebrzeski, pozwany)"
        ),
        "kategoria": "Uniwersał ordynata o naprawę parkanów zwierzynieckich / Nota o pozwie",
        "opis_sprawy": (
            "Dwa wpisy z 1742 r.: 1) oblata uniwersału ordynata Tomasza Antoniego Zamoyskiego z 2 stycznia 1742 r. z Zamku Zamoyskiego do dzierżawców, podstarościch i gromad z rozkazem wychodzenia (z siekierami) do naprawy nadrujnowanych parkanów zwierzynieckich pod rygorem kar pieniężnych i egzekucji; "
            "2) nota o wydaniu pozwu autentycznego do Najwyższych Sądów Kommissarskich Zamku Zamoyskiego (z czwartku po św. Antonim 1742 r.) na instancję Niewiernego Berka Markowicza obywatela kraśnickiego przeciw Niewiernemu Herszkowi Lewkowiczowi obywatelowi szczebrzeskiemu o 600 zł bez prowizji."
        ),
        "kwoty_i_podatki": "600 zł (dług Herszka Lewkowicza wobec Berka Markowicza)",
        "transkrypcja": (
            "133v\n"
            "Tomasz Antoni na Zamościu Ordynat Zamoyski Hłostowki Tarnawacki etc. Starosta Pułkownik Woysk J.K.M. y Rzptey\n"
            "Wiadomo czynię komu o tym wiedzieć będzie należało osobliwie iednak IchM. Panom Dzierżawcom Dobra moie Ordynacyey Zamoyskiey trzymaiącym MM Panom y Braci tych upraszam tudzież PP. Podstarościm którym serio zalecam y przykazuię ponieważ parkany zwierzynieckie dużo są nadrujnowane y powywylane więc według dawnego zwyczaiu postanowionego y punktu w kontrakcie aby nakazali gromadom wszystkim do reparacyi parkanów zwierzynieckich wychodzić z siekierami y które gromady y rawnicy przeszłemi czasy do parkanów do reparacyi wychodzili y teraz aby wychodzili serio przykazuię które gromady zwykli pieniędzmi płacić y teraz według dawnieyszych kwitów do rąk IM Pana Świderskiego Podskarbiego mego wypłacali y oddawali nie czekaiąc egzekucyi którą na sprzecznych ordynować rozkażę co aby do skutku przyszło y dla lepszey wagi przy zwykłey pieczęci moiey ręką podpisuię własną. Dan w Zamku Zamoy. 2da Januarii 1742.\n"
            "Pozew Autentyczny iest wydany do Naywyższych Sądów Kommissarskich Zamku Zamoyskiego sub Actu Feria Quinta post Festum Sancti Antonij Confessoris pxa Anno Dni 1742 Na Instancyą Niewiernego Berka Markowicza Obywatela Krasnickiego Niewiernemu Herszkowi Lewkowiczowi Obywatelowi Szczebrzeskiemu o Złotych Sześćset okrom prowizyi które winien Aktorowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "273",
        "pagina": "pag. 134",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Pawłowa Rymarzowa (Uczciwa, aktorka); Bartoszowa Wójcikowa [Bartłomiejowa Antonikowa] (Uczciwa, pozwana); "
            "Bartłomiej Rzadkowski (Uczciwy, aktor); Syn Bartłomieja Rzadkowskiego; Szymon Kotłonek (Uczciwy, pozwany); JMć Pan Administrator"
        ),
        "kategoria": "Dylacja / Dekret o szkodę w życie i porwanie chłopca",
        "opis_sprawy": (
            "Dwa wpisy z przełomu lipca i sierpnia 1742 r.: 1) dylacja w sprawie Uczciwej Pawłowej Rymarzowej przeciw Uczciwej Bartoszowej Wójcikowej [Antonikowej] o 20 zł z kwatery na starej Piaskach i 15 zł za chleb (na odnalezienie zapisu w aktach wójtowskich); "
            "2) dekret z środy w dzień św. Piotra w Okowach 1742 r. w sprawie Bartłomieja Rzadkowskiego przeciw Szymonowi Kotłonkowi o szkodę w życie (1 snopek) i porwanie syna od radła (oraz odwołanie się pozwanego do Pana Administratora mimo jurysdykcji wójtowskiej) — sąd nakazuje stronom po grzywnie sądowi, pół dnia więzienia dla aktora i dzień cały dla pozwanego oraz przeprosiny."
        ),
        "kwoty_i_podatki": "20 zł + 15 zł (Rymarzowa vs Wójcikowa); 1 grzywna + 1 grzywna (Rzadkowski i Kotłonek)",
        "transkrypcja": (
            "134.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Pawłową Rymarzową Aktorką a Pozwaną Uczciwą Bartoszową Woycikową ato ratione kwatery na starey Piaskach położoney aktorce od pozwaney według iey powieści złotych 20 a córek iey przyznaje że lubo wzięła złotych 20 to nie na kwaterę pola tylko wzięłam za chleb złotych 15, a że zaś strony obiedwie powiadaią że iakoby miały być w Urzędzie Wójtowskim na ten czas kiedy te pieniądze wzięte były y maią być zapisane y takim pretekstem więc Sąd daie dylacyi stronom obiema ażeby do piątku blisko przyszłego do wynalezienia tego zapisu ponieważ per extractum nie maią wyiętego, pozwana też strona ażeby bez pozwu stanęła.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ipsa Die Sancti Petri in Vinculis proxima Anno Dni 1742\n"
            "W sprawie y Akcyi między Uczciwym Bartłomiejem Rzadkowskim Aktorem a Pozwanym Uczciwym Szymonem Kotłonkiem ato ratione powadzenia się między sobą na polu strony szkody w życie którey szkody uznano na snopek ieden do którey szkody wziął pozwany syna aktorowego od radła y pokazywał mu tę szkodę. Usłyszawszy aktor głos syna swego przyszedł z affektem rozumieiąc że syna poniewiera co prawda że choć sam do tego przyznał się się zamierzył siekierą na pozwanego ale nie uderzył. Sąd między stronami sprawy wyrozumiawszy ponieważ są między stronami vadia zapisane grzywny y więzienie przeciw któremu vadiom Sąd uznaie że wykroczył pozwany gdyż lubo szkodę miał w życie powinien był sąsiadów szkodę obwieść a syna aktorowego do tey szkody na oglądanie y pokazywanie nie brać z którego brania syna aktorowego ledwo co bitwa nie stała się, a do tego że pozwany nie skarżywszy na aktora w sądzie wójtowskim ino szukał sprawiedliwości na aktora od IM Pana Administratora udał się że słuchać nie chce sądu aktor o to się nie pokazuie więc Sąd do przeszłego vadii lubo by się wrócił y one choć by nakazał dać, ale uważaiąc na czasy teraźniejsze iednak nakazuie ażeby dał grzywnę iednę sądowi, pozwany sądowi także iednę y więzienia aktorowi pół dnia siedzieć a pozwanemu dzień cały z więzienia zszedłszy aby się przeprosili y więcey między sobą zwadek nie czynili będąc bliscy pokrewni."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "274",
        "pagina": "pag. 134v",
        "data_rok": "1742 (wzm. 1731, 1741)",
        "osoby_i_podmioty": (
            "Pawłowa Rymarzowa (Uczciwa, aktorka); Bartłomiejowa Antonikowa [Bartoszowa Wójcikowa] (Uczciwa, pozwana); "
            "Nieboszczyk Antonik (mąż pozwanej); Jan Czołej (Uczciwy)"
        ),
        "kategoria": "Dekret o kwaterę Wójcikowską i chlew na Piasku",
        "opis_sprawy": (
            "Dekret z piątku przed św. Dominikiem 1742 r. w sprawie Uczciwej Pawłowej Rymarzowej przeciw Uczciwej Bartłomiejowej Antonikowej o kwaterę pola Wójcikowską na Przedmieściu Piasku i chlew (taksa z komplanacji z 1731 r. na 24 zł i chlew 10 zł, rozliczenie kosztów pogrzebu ojca i matki) — sąd nakazuje pozwanej oddać aktorce 13 zł 10 gr po Wniebowzięciu NMP nazajutrz, a Janowi Czołejowi oddać 10 zł według komplanacji z 1741 r. oraz 3 zł za uprawę trzech kwater."
        ),
        "kwoty_i_podatki": "24 zł + 10 zł (taksa), 4 zł (pogrzeb), 13 zł 10 gr (dla Rymarzowej), 10 zł + 3 zł (dla J. Czołeja)",
        "transkrypcja": (
            "134v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta ante Festum Sancti Dominici Confessoris pxa Anno Dni 1742\n"
            "W sprawie y Akcyi między Uczciwą Pawłową Rymarzową Aktorką a Pozwaną Uczciwą Bartłomiejową Antonikową ato ratione kwatery pola nazwaney Woycikowska leżącey na Przedmieściu Piasku którey kwaterę pola testamentem zapisał aktorce y chlew za który wziął mąż nieboszczyk pozwaney złotych dziesięć, zaś aktorka zostawszy wdową z małemi dziećmi nie maiąc się czym sustentować podczas głodnych czasów wzięła pomieniona aktorka od pozwaney męża nieboszczyka na tę kwaterę złotych dwadzieścia a za chlew złotych dziesięć, tę zaś kwaterę otaksowali sławetni y uczciwi mężowie w komplanacyi wyrażeni sub Actu in Vigilia Sancti Mathiae Apostoli Anno Dni 1731 złotych dwadzieścia cztery a chlew otaksowali ciż mężowie złotych dziesięć co by się należało aktorce zło 34, zaś aktorka dała na pogrzeb oyca swego zło 4 które uznane są przez tychże komplanatorów ażeby z trzech części z części othargowaczyney wytrącone groszy czterdzieści. Należy się aktorce do kwatery pola y do chlewa dodać złotych dwanaście y złoty ieden y groszy 10 które wydała na pogrzeb swoich pieniędzy. Sąd między stronami sprawy wyrozumiawszy stosuiąc się do dawney komplanacyi nakazuie pozwaney ażeby aktorce oddali złotych trzynaście y groszy 10 po święcie Nayświętszey Matki Wniebowzięcia nazajutrz po którym oddaniu ażeby się iusz aktorka nie interesowała do kwatery pola ani sukcesorowie iey. Do teyże pozwaney ma pretensyą Uczciwy Jan Czołej na złotych 10 które są przyznane y przysądzone przez komplanatorów sub Actu in Vigilia Sancti Jacobi Apostoli pxa Anno Dni 1741 więc y te Sąd nakazuie ażeby złotych 10 Janowi Czołejowi oddane były w ten dzień iako y aktorce, także też pozwana ażeby oddała temuż Janowi Czołejowi za uprawę trzech kwater złotych trzy."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "275",
        "pagina": "pag. 135",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Maciej Fruga (Uczciwy, manifestant); Jakub Troyczak (Uczciwy, pozwany); "
            "Ksiądz Proboszcz kraśnicki; Maciej Kamiński (JMć Pan, administrator); "
            "Maryanna Antonikowa (Uczciwa, wdowa, płacąca); Pawłowa Rymarzowa (Uczciwa, kwitująca); "
            "Zofia Stosiówczanka [Zofia Rymarzówna?] (córka Pawłowej, kwitująca); Maryanna Stosiówczanka (córka Pawłowej, kwitująca); "
            "Jan Czołej (Uczciwy, kwitujący)"
        ),
        "kategoria": "Manifestacja o zniewagę / Kwitacja z dekretu (Antonikowa)",
        "opis_sprawy": (
            "Trzy wpisy z sierpnia 1742 r.: 1) manifestacja z czwartku po Wniebowzięciu NMP 1742 r. Uczciwego Macieja Frugi przeciw Jakubowi Troyczakowi o zapowiedzenie zbiorów i pomówienie ('ty pracą JMci Księdza Proboszcza wykarmiasz świnie JM Pana Kamińskiego'); "
            "2) kwitacja wykonania dekretu z 1742 r.: Uczciwa Maryanna Antonikowa wdowa wypłaciła Pawłowej Rymarzowej 12 zł 20 gr (z 13 zł 10 gr) oraz Janowi Czołejowi 13 zł 10 gr (łącznie Pawłowa Rymarzowa wzięła 34 zł 20 gr i z córkami Zofią oraz Maryanną Stosiówczankami wraz z Janem Czołejem kwituje Antonikową na zawsze); "
            "3) nagłówek z soboty po Wniebowzięciu NMP 1742 r."
        ),
        "kwoty_i_podatki": "12 zł 20 gr (dla P. Rymarzowej, łącznie 34 zł 20 gr), 13 zł 10 gr (dla J. Czołeja)",
        "transkrypcja": (
            "135.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta post Festum Assumptionis Beatissimae Mariae Virginis pxa Anno Dni 1742\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Maciey Fruga solennie się manifestował przeciw Uczciwemu Jakubowi Troyczakowi który manifestantowi mówił że 'ty nie masz między nami krowy a żebyś znał one żonie działkowskiej y na to się usadzamy że choć siałeś ale zbierać nie będziesz'. Powtórnie tenże manifestant manifestuie się przeciw temuż Jakubowi Troyczakowi że mu zadał 'iako ty pracą JMci Xiędza Proboszcza wykarmiasz świnie JM Pana Kamińskiego' na co ma manifestant świadectwo.\n"
            "Sub Eodem Actu\n"
            "Według dekretu nakazanego sub Actu Feria Sexta ante Festum Sancti Dominici Confessoris pxa Anno Dni 1742 Uczciwa Maryanna Antonikowa wdowa uspokoiła Pawłową Rymarzową oddała złotych dwanaście y gr 20 a dwudziestą groszy ię pomieniona Antonikowa wdowa darowała gdyż miała na lepszey do oddania złotych 13 gr 10. Także y Janowi Czołejowi oddała złotych trzynaście gr 10 z których odebrania pomieniona Pawłowa Rymarzowa tudzież y Jan Czołej pomienioną Maryannę Antonikową kwituią wiecznemi czasy, zaś Pawłowa Rymarzowa za siebie y imieniem Zofii y Maryanny Stosiówczanek [Stosiewiczówien?] córek swoich iako się iusz nie maią interesować do kwatery pola którą teraz też pomieniona Maryanna Antonikowa dopłaciła pomienioney Pawłowey Rymarzowey oraz y za chlew którey summy wzięła złotych trzydzieści y cztery y groszy dwadzieścia. Także y pomieniony Jan Czołej z swoich pretensyi z komplanacyi uznanych też pomienioną Maryannę Antonikową kwituie na co iako pisać nieumiejący swemi rękami kładą znaki krzyża świętego:\n"
            "Pawłowa Rymarzowa +\n"
            "Jan Czołej +\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Die Sabbathi post Festum Assumptionis in Coelum Gloriosissimae Mariae Virginis pxa Anno Dni 1742"
        ),
        "link_swa": LINK_SWA,
    },
]

merged = part10 + records_part11
out_path = "/home/ubuntu/workspace/Gen/main_data_j31_part11.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(merged, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(merged)} rekordów (skany 1-{len(merged)}).")
