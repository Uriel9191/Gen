# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part14.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 350, f"Oczekiwano 350 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (351, "fol. 176v (176v)", "1682",
     "Dokończenie sporu Sitarskich vs Pałki i Rabackiego; sesja 28 września 1682 r.: obdukcja ran szl. Jana Porębowskiego; Stanisław Kufarski vs Jakub Lisik o żyto; manifestacja Bartłomieja Grudniewica vs Marcin Sitarski",
     "Marcin Sitarski, Marianna Sitarska, Szymon Solecki, Maciej Pałka, Józef Rabacki, Mosiek (Żyd), Bartłomiej Grudniewic, Jan Porębowski (szlachetny), Stanisław Kufarski [Kucharski?], Jakub Lisik [Lisek?]",
     "-",
     "Cztery wpisy na fol. 176v: 1) dokończenie odpowiedzi Sitarskiej i Szymona Soleckiego w sprawie z Pałką i Rabackim; 2) sesja w poniedziałek przed św. Michałem 1682 r. (28 września): obdukcja ran szlachetnego Jana Porębowskiego (na policzku i lewej ręce); 3) sprawa szl. Stanisława Kufarskiego [Kucharskiego?] przeciw Jakubowi Lisikowi o żyto; 4) manifestacja Bartłomieja Grudniewica przeciwko Marcinowi Sitarskiemu o zniewagę i nazwanie go złodziejem.",
     """[fol. 176v]
[...] Sitarska odpowiada: zaprzecza którego kolwiek razu ani winna, albowiem się to zaśnie po habału [?] obwiniała, że z żoną swoją porwanych z obiedwiema męża był jednego, to wnosząc że P. Sitarski Aktorem będąc tej sprawy przyjechał do nas pytając się o żonę swoją, a gdy go odprawiono, powiadał prawdę przed nami że go zbili. Szymon Solecki na co P. Sitarski odpowiadał że jest tego dwa razy a nie raz, że przypłacił garncem y drogi, a teraz do ważnej rzeczy się czepia, która była przedtem. Soleckiemu w ten hałas mówiąc że za księdza frontem wiedział co czynić, gdyż mie pierwszy raz spał w domu moim a nie wiedziałem, o takowej zdradzie, wózku to jest świadomo y komu innemu, że jest zdybana izba Szymonem Soleckim. I tak też okazali na zdrowie nasze następując y przymawiając nam z potwarzą, gdyż nie ma z nikim słusznej sprawy tylko z łbami co w nocy z pałką, to kradną, a ten mój obwiniony Aktorem jest, prosząc się aby mu tego dowodził jako go zdybał tak z temi Moszko, Soleckim tak w sieni z Grudniewicami, aby mu tego dowiódł. A gdyby Rabacki nie wpadł stroną obcą, żona Sitarskiego nie zstąpiła by z ganku, śpiącą w izbie uderzła, o co się protestował.

Actum Feria Secunda ante Festum S. Michaelis Archangeli prox[ima] Anno Dni 1682.
Obductio Vulneris Nobilis Ioannis Porębowski [Ponębowski?].
Naprzód na lewym policzku drapanie krwawe na samej jagodzie opuchnięte, także na lewej ręce nad łokciem raz krwawy ciemny, o których razach zadanych powiadał od Rabackiego [Łabakowa?].

Inter Gen[erosum] Stanislaum Kufarski [Kucharski?] Actorem et Hnstum Iacobum Lisik [Lisek?] Citatum.
W sprawie o kwotę żyta i zbiór przez pozwanego zatrzymany, dylacya do przyszłej sesyi na okazanie dowodów.

Manifestatio Hnsti Bartholomaei Grudniewic Contra Fmtum Martinum Sitarski.
Przed sądem niniejszym stanąwszy Bartłomiej Grudniewic oświadczał się przeciwko Marcinowi Sitarskiemu, iż ten będąc pozwany na termin dzisiejszy od powiedzenia nakładu, nie tylko nie stanął, ale znieważając urząd i aktora, nazwał go złodziejem i zbójnikiem bez wszelkiego respektu."""),

    (352, "fol. 177r (177)", "1682",
     "Manifestacja Macieja Pałki vs Kazimierz Rzozowski; relacja Wawrzyńca Zyszkowica z inst. ławnika Pawła Klonowskiego; relacje W. Dudka i T. Kłopotka vs K. Rzozowski; obdukcja ran Walentego Wąsika z Wilkołaza",
     "Maciej Pałka, Kazimierz Rzozowski, Wawrzyniec Zyszkowic [Tyszkowic?], Paweł Klonowski [Kloniowski?] (ławnik), P. Rzeczycki, Wawrzyniec Dudek, Jan Porębowski, Tomasz Kłopotek, Walenty Wąsik (z Wilkołazu), Walenty Janaszkowic (wójt), Kułakowski [Kułakowic?] z Opola [Opata?]",
     "-",
     "Cztery wpisy na fol. 177r: 1) nagłówek manifestacji Macieja Pałki przeciw Kazimierzowi Rzozowskiemu; 2) relacja Wawrzyńca Zyszkowica z instancji ławnika Pawła Klonowskiego o rozmowie w domu P. Rzeczyckiego; 3) relacje Wawrzyńca Dudka i Tomasza Kłopotka przeciw Kazimierzowi Rzozowskiemu o namawianie Porębowskiego; 4) obdukcja ran pracowitego Walentego Wąsika ze wsi Wilkołaz zadanych przez Kułakowskiego z Opola [Opata?].",
     """[fol. 177r]
Manifestatio Mathiae Pałka Contra Casim[irum] Rzozowski. [brak dalszej treści pod nagłówkiem]

Relatio Hnsti Laurentii Zyszkowic [Tyszkowic?] ex Instantia Dni Pauli Klonowski [Kloniowski?].
Na instancyą P. Pawła Klonowskiego Ławnika Kraśnickiego zeznany uczciwy Wawrzyniec Zyszkowic mieszczanin kraśnicki pod sumieniem zeznał, iż w dzień sobotni przeszły był w domu P. Rzeczyckiego na robocie z bydłem, gdzie słyszał rozmowę strony sukiennika i sukna na rękę wziętego, że miał się przyznać do roboty, aby się odbyło bez szkody.

Relatio Hnsti Laurentii Dudek Contra Casimirum Rzozowski.
Uczciwy Wawrzyniec Dudek mieszczanin kraśnicki pod przysięgą zeznał, iż Kazimierz Rzozowski perswadował P. Porębowskiemu aby on się nie ważył z Rabackim y Grudniem chodzić, namawiając go żeby dał pokój.
2da Relatio: Uczciwy Tomasz Kłopotek temi słowy zeznał de verbo ad verbum jako i pierwszy świadek Dudek.

Obductio Vulneris Valentini Wąsik de Villa Wilkołaz.
Z ramienia sławetnego P. Walentego Janaszkowica Wójta Kraśnickiego była deputowana ława na instancyą pracowitego Walentego Wąsika z Wilkołazu. Widzieli naprzód po prawej stronie głowy w wierzchu ranę krwawą, pod okiem prawym raz siny, na ręce lewej znaki zbite, o które rany oskarżył Kułakowskiego [Kułakowica?] z Opola [Opata?]."""),

    (353, "fol. 177v (177v)", "1682",
     "Sesja 30 września 1682 r.: Krystyna i Wawrzyniec Mazurkowie vs Tomasz Chwiejek (spłata ojcowizny); Maciej Peonik vs Jan Kłopotek (8 złp); wizja szkody Jakuba Rogalika w tatarce",
     "Krystyna Mazurkowa, Wawrzyniec Mazurek, Tomasz Chwiejek [Chwurek?], Maciej Peonik [Pionik?], Jan Kłopotek, Jakub Rogalik [Kowalik?], Walenty Janaszkowic (wójt), Paweł Norkowski (ławnik), Marcin Rymarczyk",
     "10 złp, 8 złp",
     "Sesja w środę po św. Michale 1682 r. (30 września): 1) moderacja sprawy między Krystyną i Wawrzyńcem Mazurkami a Tomaszem Chwiejkiem [?] o spłatę siostry (10 złp z gruntu); 2) sprawa Macieja Peonika przeciw Janowi Kłopotkowi o wypasienie trawy (8 złp kosztów); 3) wizja szkody na gruncie Jakuba Rogalika w tatarce i życie od koni i świń Marcina Rymarczyka.",
     """[fol. 177v]
Actum Feria Quarta post Festum S. Michaelis Archangeli prox[ima] Anno Dni 1682.
Inter Christinam et Laurentium Mazurkowie Actores et Thomam Chwiejek [Chwurek?] Citatum.
Sąd niniejszy moderując tę sprawę między bracią i siostrą o ojcowiznę na gruncie podziałem majątki, bracia rodzeni Wawrzyniec y Tomasz mają Krystynie spłacić złotych dziesięć (zł 10) w terminie, a ona kwitować ich będzie ze wszystkiego.

Inter Mathiam Peonik [Pionik?] Actorem et Ioannem Kłopotek Citatum.
Że się to pokazało, iż pozwany Jan Kłopotek był zapisany o szkodę wypasienia trawy, ma tedy przyłożyć złotych ośm (zł 8) Aktorowi do kosztów które poniósł dla niego. D[ecretum] est conotat[um].

Visio Damni Iacobi Rogalik [Kowalik?].
Z ramienia sławetnego P. Walentego Janaszkowica byli deputowani P. Paweł Norkowski pospołu z pisarzem na instancyą uczciwego Jakuba Rogalika na obejrzenie szkody poczynionej w tatarce i życie. Widzieli szkodę znaczną przez konie i świnie w szkodzie zajęte, a ślad prowadził do Marcina Rymarczyka."""),

    (354, "fol. 178r (178)", "1682",
     "Sesja przed 1 października 1682 r.: zeznania z instancji Żyda Chaima (Maciej Ćwikiełka, Marcin Szulc); manifestacja szl. Jana Porębowskiego vs Marianna Sitarska o pieniądze z woreczka; relacja Żyda Mośka",
     "Chaim (Żyd), Maciej Ćwikiełka, Marcin Szulc [Sulej?], Korbanowski, Jan Porębowski (szlachetny), Marianna Sitarska, Mosiek (Żyd)",
     "-",
     "Sesja w piątek przed 1 października 1682 r.: 1) zeznania 1. Macieja Ćwikiełki i 2. Marcina Szulca [Suleja?] z instancji Żyda Chaima o kłótni i uderzeniu w gębę przez Korbanowskiego; 2) manifestacja szl. Jana Porębowskiego przeciw Mariannie Sitarskiej o wyjęcie pieniędzy z woreczka przy płaceniu za miód; 3) relacja Żyda Mośka potwierdzająca zajście przy płaceniu za dwa garnce miodu.",
     """[fol. 178r]
Actum Feria Sexta ante Diem Primam Octobris Anni 1682.
Testimonium ex parte Perfidi Iudaei Chaim.
1mus Testis: Uczciwy Mathiasz Ćwikiełka to zeznał, stało się to w niedzielę przeszłą przed chwilą, słyszałem że się przymówił z Chaimem Korbanowski, mówiąc mu żeby poszedł precz, i uderzył go ręką.
2dus Testis: Uczciwy Marcin Szulc [Sulej?] to zeznał, stało się to w poniedziałek, Żyd Chaim przyszedł do cechu i Korbanowski wydał Chaimowi Żydowi w gębę, chociaż go Żyd znieważał słowami.

Manifestatio Nobilis Ioannis Porębowski Contra Marinam Sitarska.
Gdy z domu mojego wziąłem pieniądze w woreczku i płaciłem za miód u Żyda Mośka, tych pieniędzy niedostało, o co podejrzewam Mariannę Sitarską, która przy mnie stała i do woreczka sięgała, manifestując się przed urzędem.

Relatio Perfidi Iudaei Moszko.
Na instancyą szlachetnego P. Jana Porębowskiego zeznał pod przysięgą na Talmud swój, iż w dzień poniedziałkowy był w domu moim P. Porębowski pospołu z P. Sitarską, gdzie gdy przyszło płacić za miód, wyjął worek z pieniędzmi, a tymczasem zginęły mu pieniądze gdy Sitarska była blisko niego i z ręki mu ubyło."""),

    (355, "fol. 178v (178v)", "1682",
     "Relacja Zofii Piotrowczykówny kucharki Żyda Mośka; sprawa szl. Jana Porębowskiego vs Marianny Sitarskiej (dylacja i dekret); kontumacja Marcina Sitarskiego; relacja Stanisława Pastuszki",
     "Zofia Piotrowczykówna [Piotrowczonka?] (kucharka), Mosiek (Żyd), Jan Porębowski (szlachetny), Marianna Sitarska, Marcin Sitarski, Bartłomiej Grudzień, Stanisław Pastuszka, Organista",
     "-",
     "Wpisy na fol. 178v: 1) relacja kucharki Żyda Mośka Zofii Piotrowczykówny [Piotrowczonki?], która widziała jak Sitarska schowała pieniądze Porębowskiego pod fartuch; 2) sprawa Jana Porębowskiego vs Marianny Sitarskiej (dylacja do poniedziałku, poniżej dekret); 3) kontumacja Marcina Sitarskiego z instancji Bartłomieja Grudnia; 4) relacja Stanisława Pastuszki na rzecz Sitarskiej o płaceniu za miód w obecności Organisty.",
     """[fol. 178v]
Secunda Relatio.
Uczciwa Zophia Piotrowczykówna [Piotrowczonka?] Kucharka Żyda Moszka to pod przysięgą zeznała jako P. Porębowskiemu żona Sitarskiego z woreczka pieniądze wzięła i schowała sobie pod fartuchem, a gdy przyszło płacić za miód, pieniędzy nie było, co też inni ludzie widzieli.

Inter Nobilem Ioannem Porębowski Actorem et Marinam Sitarska Citatam.
W tej sprawie o wzięcie pieniędzy Aktorowi dana dylacya na dzień poniedziałkowy pozwanej, aby z gotowością stanęła.

Decretum Inter Nobilem Slachetnego Jana Porębowskiego.
Sąd niniejszy przesłuchawszy strony i świadków nakazuje pozwanej Mariannie Sitarskiej oddać pieniądze Aktorowi według przysięgi lub zaprzysiąc niewinność.

Contumax Martinus Sitarski ex Instantia Bartholomaei Grudzień.
Ponieważ pozwany Marcin Sitarski na terminie nie stanął, sąd zapisuje niestawiennictwo (contumaciam) na żądanie Bartłomieja Grudnia.

Relatio ex parte Sitarska.
Uczciwy Pastuszka [Stanisław] zeznał, iż w dzień poniedziałkowy był w domu Mośka Żyda z Organistą i widział kiedy żona Sitarskiego płaciła za miód pieniędzmi swoimi."""),

    (356, "fol. 179r (179)", "1682",
     "Dokończenie relacji Pastuszki i zeznanie Macieja Raimaka; sprawa Porębowskiego vs Sitarskiej (9 złp [?]); kondemnata Marcina Sitarskiego (8 dni więzienia); zeznanie małoletniego Józefa Macala (1 października 1682 r.)",
     "Stanisław Pastuszka, Maciej Raimak, Jan Porębowski, Marianna Sitarska, Marcin Sitarski, Jan Srebrnicki (woźny), Bartłomiej Grudniewic, Józef Macal (małoletni)",
     "9 złp [?], 8 dni więzienia",
     "Pięć wpisów na fol. 179r: 1) dokończenie zeznania Pastuszki oraz zeznanie Macieja Raimaka na rzecz Sitarskiej; 2) dylacja dla Marianny Sitarskiej do poniedziałku w sprawie 9 złp [?] Jana Porębowskiego; 3) dekret kontumacyjny na Marcina Sitarskiego z instancji Bartłomieja Grudniewica (relacja woźnego Jana Srebrnickiego, skazanie na koszty, grzywny i 8 dni więzienia); 4) dobrowolne zeznanie (confessata) małoletniego Józefa syna Macalów z 1 października 1682 r. w sprawie nocnego wyjścia i kradzieży.",
     """[fol. 179r]
[...] widziałam że co kładła Sitarska, ale nie wiem czy pieniądze oddała czy też coś inszego.

2dus Testis: Mathiasz Raimak to zeznał: byliśmy w domu Moszkowym z P. Porębowskim i z żoną Sitarskiego, ale nie widziałem żeby Sitarska brała P. Porębowskiego pieniądze, co się stało pod sumieniem moim nie wiem.

Inter Nobilem Ioannem Porębowski Actorem et Marinam Sitarska Citatam.
Rzeczona pozwana uprosiła sobie u strony Aktorowej do poniedziałku, na który ma pogodzić albo przysięgą oczyścić się z tych pieniędzy złotych dziewięciu [?].

Contumax Martinus Sitarski ex Instantia Bartholomaei Grudniewic.
Opatrzny Jan Srebrnicki sługa P. Wójta na instancyą Bartłomieja Grudniewica zeznał pod przysięgą, iż pozwał Marcina Sitarskiego na termin dzisiejszy, który nie stanął; przeto Sąd skazuje go na wszystkie koszty Aktorowi, grzywny nieodpuszczone y więzienie ośmiodniowe dla nieposłuszeństwa i niestawienia do Sądu.

Actum in Diebus Prima Octobris [1682].
Dla informacyi lepszej sądowi, Joseph małoletni syn Macalów zeznał dobrowolnie bez przymusu, którędy wyszedł z sieni, przez płot w nocy i którędy szedł na egzamin dobrowolny."""),

    (357, "fol. 179v (179v)", "1682",
     "Sesja 5 października 1682 r.: protestacja i obdukcja ran Stanisława Siadzika vs Wojciech Chudzik; przysięga Jana Porębowskiego i zwrot 9 złp 3 gr [6 gr?] przez Sitarskich; Kufarski vs Lisek; Grudniewic vs Sitarski",
     "Stanisław Siadzik, Wojciech Chudzik, Jan Porębowski, Marianna Sitarska, Marcin Sitarski, Stanisław Kufarski, Jakub Lisek, Bartłomiej Grudniewic",
     "9 złp 3 gr [6 gr?]",
     "Sesja w poniedziałek po 1 października 1682 r. (5 października): 1) protestacja i obdukcja ran Stanisława Siadzika przeciwko Wojciechowi Chudzikowi (rany na policzku, nosie, brodzie i wardze); 2) przysięga szl. Jana Porębowskiego i publiczne oddanie mu 9 złp 3 gr [6 gr?] przez Mariannę i Marcina Sitarskich; 3) sprawa Stanisława Kufarskiego przeciw Jakubowi Liskowi (dylacja do środy oraz protestacja o zniewagę słowną w sądzie); 4) sprawa Bartłomieja Grudniewica vs Marcina Sitarskiego (odłożona do przybycia wójta).",
     """[fol. 179v]
Actum Feria Secunda post Diem Primam Octobris Anno Dni 1682.
Protestatur Hnstus Stanislaus Siadzik Contra Albertum Chudzik.
Żałobliwie protestował się Stanisław Siadzik przeciwko Wojciechowi Chudzikowi o pobicie i wielkie znieważenie; prezentował rany: na policzku lewym drapanie krwawe, na nosie na wierzchu dwa razy krwawe, na brodzie i wardze krwawą ranę zadaną przez Wojciecha Chudzika.

Iuramentum Nobilis Ioannis Porębowski fecit Contra Mariannam Sitarska Consortem Martini Sitarski.
Szlachetny Jan Porębowski wykonał przysięgę przeciwko Mariannie Sitarskiej, po której Sitarska z mężem swym oddali w ręce publicznie złotych dziewięć y groszy trzy [sześć?] i uwolnieni zostali.

Inter Hnstum Stanislaum Kufarski Actorem et Hnstum Iacobum Lisek Citatum.
Ponieważ z obu stron inkwizycyi nie wywiedziono, dana jest dylacya do środy na postawienie świadków. Eodem incontinenti Aktor protestował się o zniewagę słowną w sądzie.

Inter Hnstum Bartholomaeum Grudniewic Actorem et Fmtum Martinum Sitarski Citatum.
W sprawie o pobicie i najście gwałtowne (violencyą), pozwany prosi dylacyi do przybycia P. Wójta; sąd odkłada do środy pod terminem zawitym."""),

    (358, "fol. 180r (180)", "1682",
     "Sesja 7 października 1682 r.: zeznania w sprawie St. Kufarskiego i J. Liska (Zofia Kłopotowa, Krystyna Mularczykowa); zeznanie Wojciecha Pylki i wyrok skazujący Wojciecha Chudzika w sprawie ze Stanisławem Siadzikiem",
     "Stanisław Kufarski, Zofia Kłopotowa, Jakub Kłopotek, Jakub Lisek, Krystyna Mularczykowa [Muraszewicowa?], Paweł Mularczyk, Stanisław Siadzik, Wojciech Pylko [Pytko?], P. Kłociński [?], Wojciech Chudzik",
     "11 złp [?], 12 złp",
     "Sesja w środę po św. Franciszku 1682 r. (7 października): 1) zeznania Zofii po niegd. Jakubie Kłopotku żony oraz Krystyny córki Pawła Mularczyka o cenie żyta kupowanego u Stanisława Kufarskiego (11–12 złp); 2) zeznanie Wojciecha Pylki [Pytki?] o bójce na jarmarku świętomichalskim w Białej między Wojciechem Chudzikiem a Stanisławem Siadzikiem (parobkiem P. Kłocińskiego); 3) wyrok skazujący Wojciecha Chudzika na grzywny sądowi i stronie oraz koszty.",
     """[fol. 180r]
Actum Feria Quarta post Festum S. Francisci Confessoris prox[ima] Anno Dni 1682.
Testimonium ex parte Stanislai Kufarski.
Uczciwa Zophia niegdy Jakuba Kłopotowa żona to zeznała pod sumieniem, iż przed rokiem brała żyto u P. Stanisława Kufarskiego za pewnym targiem po złotych jedenaście [?], nie po trzynaście.

Testis ex parte Hnsti Iacobi Lisek.
Uczciwa Krystyna niegdy Pawła Mularczyka [Muraszewica?] małżonka zeznała, iż brała u P. Stanisława Kufarskiego zboże na teraźniejszy rok po złotych dwanaście.

Testimonium ex parte Stanislai Siadzik.
Uczciwy Wojciech Pylko [Pytko?] to pod sumieniem zeznał: stało się to w niedzielę podczas jarmarku świętomichalskiego w Białej, gdzie zabawiał się Stanisław Siadzik parobek P. Kłocińskiego [?], a gdy przyszedł Wojciech Chudzik, uderzył go i bił bez przyczyny.

Inter Stanislaum Siadzik Actorem et Albertum Chudzik Citatum.
Ponieważ się pokazało z pewnego świadectwa pobicie Aktora, Sąd skazuje pozwanego Chudzika na grzywny sądowi i stronie powodowej z zapłaceniem wszelkich ekspensów."""),

    (359, "fol. 180v (180v)", "1682",
     "Wyrok w sprawie St. Kufarski vs Jakub Lisek (przysięga o cenę żyta); Bartłomiej Grudniewic vs Marcin Sitarski (zniesienie kondemnaty, ekspensa i dylacja na odpowiedź)",
     "Stanisław Kufarski, Jakub Lisek, Bartłomiej Grudniewic, Marcin Sitarski",
     "4,5 złp, 12 złp",
     "Trzy wpisy na fol. 180v: 1) dekret w sprawie Stanisława Kufarskiego przeciw Jakubowi Liskowi — pozwany ma zaprzysiąc iż brał żyto po 12 złp, a nie po półpiętnasta złotego; 2) sprawa Bartłomieja Grudniewica vs Marcina Sitarskiego — nakaz zniesienia kondemnaty i zapłaty kosztów; 3) udzielenie Marcinowi Sitarskiemu dylacji do piątku na przygotowanie odpowiedzi.",
     """[fol. 180v]
Inter Hnstum Stanislaum Kufarski Actorem et Hnstum Iacobum Lisek Citatum.
Ponieważ pozwany firmiter negat aby miał brać żyto za półpiętnasta złotego [4 zł 15 gr], tylko za złotych dwanaście, ma tedy przysiądz iż tak jest, a potem należność Aktorowi oddać.

Inter Hnstum Bartholomaeum Grudniewic Actorem et Martinum Sitarski Citatum.
Na terminie dzisiejszym stanąwszy strona powodowa przedłożyła skargę na kondemnatę pozwanego; sąd nakazuje aby Sitarski zniósł kondemnatę i ekspensa Aktorowi oddał.

Inter Hnstum Bartholomaeum Grudniewic Actorem et Hnstum Martinum Sitarski Citatum.
Datur dilatio pozwanemu na przygotowanie odpowiedzi ad Feriam Sextam za tydzień, aby z gotowością stanął."""),

    (360, "fol. 181r (181)", "1682",
     "Proces Żyda Xendra [Sendera?] przeciwko obwinionemu Andrzejowi Macalowi o włamanie do komory i kradzież odzieży: wykaz skradzionych rzeczy i zeznanie (confessata) małoletniego syna Józefa Macala",
     "Xender [Kender / Sender?] (Żyd), Andrzej Macal, Józef Macal (syn), Mikołaj Macal",
     "-",
     "Początek wielkiego procesu kryminalnego na fol. 181r: Żyd Xender [Sender?] oskarża Andrzeja Macala o kradzież z komory bogatej garderoby (żupany, serdaki, jupki, czapka popielica, spódnice, fartuchy kramrasowe, płótna). Ponieważ Macal zaprzecza, sąd przesłuchuje jego małoletniego syna Józefa, który zeznaje, jak Mikołaj wsadził go przez parkan do komory Żyda i odbierał podawane przez okno ubrania (ciąg dalszy na fol. 181v).",
     """[fol. 181r]
Inter Perfidum Iudaeum Xender [Kender / Sender?] Actorem et Andream Macal Inculpatum.
Na terminie dzisiejszym przedłożył skargę niewierny Żyd Xender na obwinionego Andrzeja Macala o tak wiele rzeczy pokradzionych: żupan czarny kamelowy kirem żółtym podszyty, serdak sromotowy [koronowy?] kitajką trepowany, jupkę jedwabiem trepowaną, czapkę popielicę, spódnicę zielonego sukna, fartuch czerwony kramrasowy, drugi zielony rąbek kramrasowy, spódniczkę gazę czerwoną, sukienkę sznurówkową, chustki, obrusy i płótna. Obwiniony Andrzej Macal zaprzecza wszystkiemu, przeto wzięto na egzamin syna jego Józefa.

Confessata Chłopca tego Iosepha.
Naprzód: Że mi Mikołaj zakazał powiadać mówiąc choćby nie bić, nie powiadaj. Gdy spał Żyd w izbie, obudził go brat i kazał do izby do Xendra iść; przyszedłszy do parkanu, wsadził go przez parkan, otworzył okno do komory i podawał suknie, spódnice i fartuchy przez okno bratu i ojcu, a Xendrowa spała przy drzwiach na łóżku a bachorek w kołysce..."""),

    (361, "fol. 181v (181v)", "1682",
     "Dokończenie zeznań Józefa Macala; kontumacja Tomasza Korbanowskiego (inst. Żyda Chaima); Wojciech Rogalik vs Marcin Rymarczyk; Wielki Sąd Gajony po św. Franciszku (9 października 1682 r.)",
     "Józef Macal, Tomasz Korbanowski, Chaim (Żyd), Wojciech Rogalik [Wogalik?], Marcin Rymarczyk",
     "-",
     "Wpisy na fol. 181v: 1) dokończenie zeznania chłopca Józefa Macala; 2) kontumacja Tomasza Korbanowskiego z instancji Żyda Chaima; 3) sprawa Wojciecha Rogalika przeciw Marcinowi Rymarczykowi; 4) nagłówek sesji Wielkiego Sądu Gajonego w piątek po św. Franciszku 1682 r. (9 października).",
     """[fol. 181v]
[...] które to rzeczy podawszy poszedłem z obydwoma pospołu i którędy szedłem bez mogiłki ani drogą, bo mi brat kazał iść przez płoty; a o nic więcej nie wiem, ojciec tylko mówił aby się nie wydało. De est conotat[um].

Contumax Hnstus Thomas Korbanowski Ex Instantia Perfidi Iudaei Chaim.
Zapisano niestawiennictwo Tomasza Korbanowskiego z instancji niewiernego Żyda Chaima.

Inter Albertum Rogalik [Wogalik?] Actorem et Hnstum Martinum Rymarczyk Citatum.
Sąd niniejszy nie mogąc na ten czas uznać szkody bez świadków, odsyła sprawę do piątku bliskiego, aby Aktor stawił świadectwo.

Actum Feria Sexta in Iudicio Magno Bannito Necessario Advocatiali post Festum S. Francisci Confessoris prox[ima] Anno Dni 1682."""),

    (362, "fol. 182r (182)", "1682",
     "Relacja Ewy dziewczyny Jakuba Rogalika z inst. Jakuba Smochanowskiego vs Tomasz Starybrat; wyrok Jakuba Rogalika vs Rymarczyk, Dudek, Taraszek, Ragana i Kogay (2 kopy tatarki); kontumacja Grzegorza Siadzika; Korbanowski vs Pazikiewic; Skarbek vs Karasiewicz",
     "Ewa (dziewczyna Rogalika), Jakub Smochanowski, Tomasz Starobrat [Starybrat], Jakub Rogalik [Wogalik?], Marcin Rymarczyk, Wojciech Dudek, Taraszek [Pawłowa], Ragana, Wojciech Kogay [Zogay], Grzegorz Siadzik, Chaim (Żyd), Wojciech Korbanowski, Tomasz Pazikiewic, Jan Skarbek [Skalczyk?], Karasiewicz",
     "2 kopy tatarki (110 snopów)",
     "Pięć wpisów na fol. 182r: 1) zeznanie Ewy służącej Jakuba Rogalika na rzecz Jakuba Smochanowskiego przeciw Tomaszowi Starobratowi o pobicie cepami; 2) wyrok w sprawie Jakuba Rogalika o spasienie tatarki: Rymarczyk (20 snopów), Dudek (40), Taraszek/Pawłowa (10), Ragana (20), Kogay (20); 3) kontumacja Grzegorza Siadzika (inst. Żyda Chaima); 4) dylacja pełnomocnika Wojciecha Korbanowskiego vs Tomasza Pazikiewica; 5) Jan Skarbek vs Karasiewicz (nakaz przysięgi).",
     """[fol. 182r]
Relatio Ex Instantia Dni Iacobi Smochanowski Contra Thomam Starybrat [Starobrat].
Małżonka [sługa] Ewa dziewczyna Jakuba Rogalika to zeznała, iż przed św. Michałem widziała jak P. Smochanowski na wygonie bity był kilka razy cepami przez pozwanego.

Inter Iacobum Rogalik [Wogalik?] Actorem et Mart[inum] Rymarczyk, Wojc[iecha] Dudek, Taraszek, Ragana, Kogay [Zogay] Citatos.
W sprawie o spasienie tatarki przez świnie i konie, Sąd niniejszy moderuje tę sprawę: Rymarczyk ma dać snopów 20, Wojciech Dudek snopów 40, Pawłowa/Taraszek snopów 10, Ragana snopów 20, Kogay snopów 20, co czyni dwie kopy tatarki dobrej z nakładami prawnymi.

Contumax Hnstus Gregorius Siadzik Ex Instantia Perfidi Iudaei Chaim.
Zapisano niestawiennictwo Grzegorza Siadzika z instancji Żyda Chaima.

Inter Plenipotentem Alberti Korbanowski Actorem et Thomam Pazikiewic Citatum.
Sprawę Sąd niniejszy z deliberacyi odkłada do poniedziałku bliskiego dla pewnych przyczyn.

Inter Ioannem Skarbek [Skalczyk?] Actorem et Karasiewicz Citatum.
Ma ten Aktor przysiądz ad Imaginem Crucifixi w poniedziałek przyszły albo się przez przyjaciół rozsądnych zgodzić."""),

    (363, "fol. 182v (182v)", "1682",
     "Zeznania świadków z instancji Żyda Xendra przeciw Andrzejowi Macalowi (rajca Marcin Sitarski, Tomasz Korzanowski, Wojciech Łusa, Jakub Muza) oraz pisemna propozycja oskarżenia przeciw Macalowi",
     "Xender (Żyd), Andrzej Macal, Marcin Sitarski (rajca), Tomasz Korzanowski, Wojciech Łusa [Kusa?], Jakub Muza [Miga?]",
     "-",
     "Wpisy na fol. 182v: 1) cztery relacje świadków z instancji Żyda Xendra o dawnych kradzieżach Andrzeja Macala (rajca Marcin Sitarski, Tomasz Korzanowski o łopatce, garnkach i kapeluszu żydowskim, Wojciech Łusa ze wsi Szarc [?], Jakub Muza); 2) początek obszernej pisemnej propozycji oskarżenia Żyda Xendra przeciw Andrzejowi Macalowi (ciąg dalszy na fol. 183r–183v).",
     """[fol. 182v]
Relatio Fmti Martini Sitarski Ex Instantia Perfidi Xender.
Sławetny Marcin Sitarski zeznał, iż lat temu dawno złapano Macala na kradzieży w komorze u sąsiada i miał wiele rzeczy podejrzanych, ale się wykręcił.
2dus Testis: Uczciwy Thomasz Korzanowski to zeznał: lat temu dawno widziałem jak Macal przyniósł łopatkę, garnki i kapelusz żydowski do domu i potem to chował.
3tius Testis: Uczciwy Wojciech Łusa [Kusa?] to zeznał sprzed trzech lat we wsi Szarcz [?], iż Macal tam kradł i ludzie go ścigali.
4tus Testis: Opatrzny Jakub Muza [Miga?] to zeznał, iż słyszał dawniej że ten Macal pokradł rzeczy.

Inter Perfidum Iudaeum Xender Actorem et Andream Macal Inculpatum Propositio in Paratis.
Sławetny Panie Wójcie i Ławnicy! Stanąwszy tu przed sądem przeciw obwinionemu Andrzejowi Macalowi przekładam skargę swoją: iż w nocy z niedzieli na poniedziałek z synem swoim małoletnim wyszedłszy z domu, przez parkan i okno włamał się do komory mojej i pokradł wiele fantów, sukien, spódnic i płócien..."""),

    (364, "fol. 183r (183)", "1682",
     "Ciąg dalszy pisemnej propozycji oskarżenia Żyda Xendra przeciwko Andrzejowi Macalowi (ślady w błocie, porzucony zielony fartuch, zeznanie syna Józefa, dawne kradzieże Macala)",
     "Xender (Żyd), Andrzej Macal, Józef Macal",
     "-",
     "Dalszy ciąg propozycji oskarżenia Żyda Xendra przeciw Andrzejowi Macalowi na fol. 183r: szczegółowa analiza śladów stóp dużych i małych od komory do płotu, znalezienie zielonego fartucha porzuconego na grzędzie, zeznań małoletniego Józefa oraz przypomnienie dawnych kradzieży Macala.",
     """[fol. 183r]
[...] na których to rzeczach przyłapany, a gdy wstał rano, znaleziono ślady na ziemi tak stóp wielkich jako i małych aż do samego płotu i z drugiej strony. Po czym przyszedłszy na miejsce widzieliśmy zielony fartuch porzucony na grzędzie i inne ślady, które potwierdziły że Andrzej Macal z synem swoim w nocy kradzieży dokonali. Do tego dochodzi dobrowolne zeznanie chłopca Józefa, który wyznał bez bicia kto go przez okno wsadził i jakie rzeczy podawał ojcu. Nadto wiadomo o dawnych złościach Macalowych w domu Sitarskiego i u innych mieszczan, gdzie kradł i po nocach chodził, przeto żądam sprawiedliwego ukarania."""),

    (365, "fol. 183v (183v)", "1682",
     "Dokończenie propozycji Żyda Xendra (dylacja dla Macala); transakcja i wadium pokoju w małżeństwie Jakuba i Katarzyny Plewników; Jakub Smochanowski vs Tomasz Starybrat o pograbienie klaczy",
     "Xender (Żyd), Andrzej Macal, Jakub Plewnik, Katarzyna Plewnikowa, Jakub Smochanowski, Tomasz Starobrat [Starybrat]",
     "-",
     "Trzy wpisy na fol. 183v: 1) dokończenie sprawy Żyda Xendra przeciw Andrzejowi Macalowi (udzielenie dylacji obwinionemu na odpowiedź i patrona do poniedziałku); 2) Transactio Vadium Coniuges w sprawie małżeńskiej Jakuba Plewnika i żony jego Katarzyny (zakaz kłótni, pijaństwa i bicia pod surowym karaniem); 3) sprawa Jakuba Smochanowskiego przeciw Tomaszowi Starybratowi [Starobratowi] o pograbienie klaczy (nakaz przysięgi).",
     """[fol. 183v]
[...] Na którą propozycyą obwiniony staje i prosi dylacyi na odpowiedź i o patrona; Sąd niniejszy pozwala dylacyi obwinionemu do poniedziałku pod terminem zawitym.

Inter Iacobum Plewnik et Consortem Vadium Coniuges Transactio.
Ponieważ wielkie ustawiczne niezgody i różne alterkacye dzieją się między Plewnikiem a małżonką jego [Katarzyną], Sąd niniejszy nakłada na nich wadium pokoju i zakazuje pijaństwa, bicia i wszelkiej niezgody, nakazując im zgodnie mieszkać pod surowym karaniem więzieniem i plagami.

Inter Fmtum Iacobum Smochanowski Actorem et Thomam Starybrat [Starobrat] Citatum.
W sprawie o pograbienie klaczy, ponieważ Aktor gotów jest dowodzić, sąd nakazuje przysięgę Aktora na prawdziwość szkody."""),

    (366, "fol. 184r (184)", "1682",
     "Submisja Jakuba Liska w sprawie St. Kufarskiego; sesja 14 października 1682 r.: dalsza rozprawa Żyda Xendra vs Andrzeja Macala (prośba o patrona i dylacja w sprawie żony z Rachowa pod Zawichostem)",
     "Stanisław Kufarski, Jakub Lisek, Xender (Żyd), Andrzej Macal",
     "-",
     "Dwa wpisy na fol. 184r: 1) submisja Jakuba Liska w sprawie z Stanisławem Kufarskim; 2) sesja w środę przed św. Jadwigą 1682 r. (14 października): ponowienie skargi Żyda Xendra przeciw Andrzejowi Macalowi — obwiniony tłumaczy, że nie mógł dostać patrona w Lublinie, a żona przebywa w Rachowie pod Zawichostem; sąd odracza sprawę do poniedziałku.",
     """[fol. 184r]
Inter Hnstum Stanislaum Kufarski Actorem et Iacobum Lisek Citatum.
Wychodząc pozwany z juramentu submituje się w tej sprawie zapłacić Aktorowi w dwóch ratach według submisyi.

Actum Feria Quarta ante Festum S. Hedwigis prox[ima] Anno Dni 1682.
Inter Xender Iudaeum Actorem et Andream Macal Inculpatum.
Na terminie dzisiejszym ponowił skargę Aktor na obwinionego Andrzeja Macala o pokradzenie rzeczy z domu jego i komory. Obwiniony Andrzej Macal przedłożył iż w Lublinie nie mógł sobie dostać patrona, a żona jego w Rachowie [Rzeszowie?] pod Zawichostem przebywa i jeszcze nie powróciła. Sąd niniejszy przeto naznacza mu ostatni termin do poniedziałku bliskiego pod rygorem sekwestru i inkwizycyi."""),

    (367, "fol. 184v (184v)", "1682",
     "Manifestacja Żyda Xendra vs Andrzej Macal i synowie; sesja 19 października 1682 r.: Żydzi Mendel i Syszka [Erszko?] vs Wojciech Kogay (6 złp); sesja 23 października 1682 r.: Smochanowski vs Starybrat; Xender vs Macal",
     "Xender (Żyd), Andrzej Macal, Mendel (Żyd), Syszka [Erszko?] (Żyd), Wojciech Kogay [Zogay], Jakub Smochanowski, Tomasz Starobrat [Starybrat]",
     "6 złp",
     "Cztery wpisy na fol. 184v: 1) manifestacja Żyda Xendra przeciw Andrzejowi Macalowi i jego synom; 2) sesja w poniedziałek po św. Łukaszu 1682 r. (19 października): wyrok w sprawie Żydów Mendla i Syszki [Erszka?] przeciw Wojciechowi Kogayowi [Zogayowi] o 6 złp; 3) sesja w piątek 23 października 1682 r.: przysięga Jakuba Smochanowskiego przeciw Tomaszowi Starybratowi; 4) ponowienie oskarżenia Żyda Xendra przeciw Andrzejowi Macalowi (ciąg dalszy na fol. 185r).",
     """[fol. 184v]
Manifestatio Perfidi Xender Contra Andream Macal et Filios eius.
Protestuje się Aktor przeciwko Andrzejowi Macalowi i synom jego o zbiegłego chłopca i nieoddanie skradzionych rzeczy.

Actum Feria Secunda post Festum S. Lucae Evangelistae prox[ima] Anno Dni 1682.
Inter Perfidos Iudaeos Mendel et Syszkę [Erszkę?] Actores et Hnstum Albertum Kogay [Zogay] Citatum.
Ex Decreto Iudicii ma pozwany zapłacić sumę złotych sześciu (zł 6) i z nakładami prawnymi w terminie.

Actum Feria Sexta die 23tia Octobris Anno Dni 1682.
Inter Fmtum Iacobum Smochanowski Actorem et Thomam Starybrat [Starobrat] Citatum.
Na terminie dzisiejszym stanąwszy Aktor wykonał przysięgę według dekretu na szkodę w klaczy, a pozwany ma zapłacić szkodę i nakłady.

Inter Perfidum Xender Actorem et Andream Macal Inculpatum.
Na terminie dzisiejszym ponowił Aktor skargę na obwinionego Andrzeja Macala podawszy powtórną propozycyą o kradzież z domu przy pomocy syna..."""),

    (368, "fol. 185r (185)", "1682",
     "Dokończenie rozprawy Żyda Xendra vs Andrzeja Macala (ostatnia dylacja do poniedziałku); kontumacja szewca Tomasza Banaszka z instancji Żyda Szydło [Szai?] Mendla (zapieczętowanie komory)",
     "Xender (Żyd), Andrzej Macal, Tomasz Banaszek (szewc / Kowalczyk), Mendel (Żyd), Szydło [Szaja?] (Żyd), Wojciech Kogay [Zogay]",
     "-",
     "Dwa wpisy na fol. 185r: 1) dokończenie rozprawy Żyda Xendra przeciw Andrzejowi Macalowi — sąd daje obwinionemu ostatnią dylację na odpowiedź i patrona do poniedziałku pod rygorem utraty obrony i sekwestru; 2) kontumacja szewca Tomasza Banaszka z instancji Żyda Mendla (nakaz zapieczętowania komory).",
     """[fol. 185r]
[...] przez synów swoich z wielką szkodą uczynioną; obwiniony prosi jeszcze o dylacyą na odpowiedź i patrona do poniedziałku. Sąd niniejszy widząc, że niesłusznie obwiniony prosi dylacyi, pozwala mu jednak ostatniej dylacyi ad Feriam Secundam przyszłą, na której bez wszelkiej wymówki ma odpowiedzieć, inaczej termin zawity i sekwestr dóbr nastąpi.

Contumax Hnstus Thomas Banaszek Sutor Ex Instantia Perfidi Iudaei Szydło [Szaja?] Mendel.
Na terminie dzisiejszym podany w spadek uczciwy Tomasz Banaszek szewc, za którego Wojciech Kogay ręczył; ponieważ nie stanął, ma być komora jego zapieczętowana aż do zadośćuczynienia."""),

    (369, "fol. 185v (185v)", "1682",
     "Kontumacja Marcina Sitarskiego (inst. Bartłomieja Grudniewica); sesja 26 października 1682 r. przed połączonym sądem radziecko-wójtowskim: zeznania M. Pałki, M. Kowalczyk i W. Dudka oraz pisemna obrona Andrzeja Macala",
     "Marcin Sitarski, Bartłomiej Grudniewic, Xender (Żyd), Andrzej Macal, Maciej Pałka, Maryna Kowalczyk [Kowalczuk?], Wojciech Dudek",
     "-",
     "Wpisy na fol. 185v: 1) kontumacja Marcina Sitarskiego z instancji Bartłomieja Grudniewica; 2) sesja połączonego sądu radzieckiego i wójtowskiego w poniedziałek przed św. Szymonem i Judą 1682 r. (26 października): ponowienie oskarżenia Żyda Xendra przeciw Andrzejowi Macalowi, zeznania świadków (Maciej Pałka, Maryna Kowalczyk, Wojciech Dudek) oraz początek pisemnej obrony Macala przyprowadzonego z więzienia (ciąg dalszy na fol. 186r–186v).",
     """[fol. 185v]
Contumax Fmtus Martinus Sitarski ex Instantia Hnsti Bartholomaei Grudniewic.
Zapisano niestawiennictwo Marcina Sitarskiego z instancji Bartłomieja Grudniewica.

Actum Coram Composito tam Consulari quam Advocatiali Feria Secunda ante Festum SS. Apostolorum Simonis et Iudae prox[ima] Anno Dni 1682.
Inter Perfidum Xender Actorem et Andream Macal Inculpatum.
Na terminie dzisiejszym ponowił skargę Żyd Xender przeciw obwinionemu Andrzejowi Macalowi o kradzież rzeczy; przywołano też świadków: Mathiasza Pałkę (o kradzieży u niego i podkopaniu pod komorę), Marynę Kowalczyk [Kowalczuk?] (o kradzieży chleba trojga) i Wojciecha Dudka, którzy pod sumieniem zeznali przeciw Macalowi.
Jako Obwiniony przyprowadzony będąc z więzienia podał in paratis scriptis odpowiedź swoją: Sławetny Panie Wójcie, Burmistrzu i cały Sądzie! Niewinnym jest przed Bogiem i ludźmi tych zarzutów przez Żyda na mnie rzuconych..."""),

    (370, "fol. 186r (186)", "1682",
     "Ciąg dalszy pisemnej odpowiedzi i obrony Andrzeja Macala przed połączonym sądem radzieckim i wójtowskim (kwestionowanie zeznań syna Józefa i powoływanie się na uczciwe życie)",
     "Andrzej Macal, Józef Macal, Xender (Żyd)",
     "-",
     "Kontynuacja pisemnej obrony Andrzeja Macala na fol. 186r: oskarżony argumentuje, że zeznania małoletniego syna Józefa zostały wymuszone przez draganów i strach przed rózgami, zapewnia o swej uczciwości i utrzymywaniu rodziny z własnej pracy (dokończenie na fol. 186v).",
     """[fol. 186r]
[...] którego za pozwami przed Sąd niniejszy nie mając żadnego dowodu ani lica żadnego przy mnie znaleziono, tylko zeznań chłopca mojego, którego draganami i rózgami straszono aby mówił przeciw ojcu. Ja od młodości lat moich uczciwie żyłem z pracy rąk swoich, z żoną i synami na chleb pracując, nigdy kradzieżą się nie bawiłem ani u Żyda nie kradłem, a jeśli co złego syn uczynił, nie z mojej namowy ani woli, przeto proszę o sprawiedliwość..."""),

    (371, "fol. 186v (186v)", "1682",
     "Dokończenie obrony Andrzeja Macala; inkwizycja świadków przeciw obwinionemu (Wojciech Kogay, Jan Ryczelewski alias Kowal, Marcin Pietraszkowic ze wsi Wyżny, bakałarz Wawrzyniec Szafrański)",
     "Andrzej Macal, Wojciech Kogay [Zogay], Jan Ryczelewski [Rzeczycki?] alias Kowal, Marcin Pietraszkowic [Piotraszkowic?], Wawrzyniec Szafrański [Brzoza?] (bakałarz kraśnicki)",
     "-",
     "Wpisy na fol. 186v: 1) dokończenie obrony Andrzeja Macala z prośbą o litość; 2) Inquisitio contra Inculpatum — zeznania czterech świadków przeciw Macalowi: 1. Wojciech Kogay [Zogay], 2. Jan Ryczelewski [Rzeczycki?] alias Kowal mieszczanin kraśnicki, 3. Marcin Pietraszkowic ze wsi Wyżny [Wólki?], 4. bakałarz kraśnicki Wawrzyniec Szafrański (o podejrzanych rzeczach widzianych u Macala).",
     """[fol. 186v]
[...] prosząc Sądu o miłosierdzie i sprawiedliwość, gdyż w niczym nie jestem winien.

Inquisitio contra Inculpatum.
1mus Testis: Uczciwy Wojciech Kogay [Zogay] to pod przysięgą zeznał, iż ten towar jest prawdziwie z domu obwinionego Macala.
2dus Testis: Uczciwy Jan Ryczelewski [Rzeczycki?] alias Kowal mieszczanin kraśnicki zeznał, iż często i w szynkowych domach widział Macala z podejrzanymi rzeczami.
3tius Testis: Uczciwy Marcin Pietraszkowic [Piotraszkowic?] człowiek pracowity ze wsi Wyżny [Wólki?] zeznał, iż poznał u Macala rzeczy kradzione po gospodach.
4tus Testis: Uczciwy Wawrzyniec Szafrański [Brzoza?] Bakałarz Kraśnicki to pod sumieniem zeznał, iż kiedy przyszedł do Macala aby mu buty oprawił, widział w izbie rzeczy podejrzane i rozmawiał z jego żoną, co wszystko prawdziwie zeznał."""),

    (372, "fol. 187r (187)", "1682",
     "Wyrok połączonego sądu radziecko-wójtowskiego w sprawie Żyda Xendra vs Andrzeja Macala: skazanie obwinionego na przesłuchanie nadzwyczajne (tortury) przez egzekutora",
     "Xender (Żyd), Andrzej Macal, Józef Macal, Maciej Pałka",
     "-",
     "Obszerny dekret sądowy na fol. 187r: po rozpatrzeniu oskarżenia Żyda Xendra, zeznań chłopca Józefa, śladów stóp i zeznań świadków (w tym Macieja Pałki o podkopaniu pod jego komorę), połączony sąd wójtowsko-radziecki uznaje poszlaki za wystarczające (semi plenis probatis) i skazuje Andrzeja Macala na przesłuchanie nadzwyczajne (ad extraordinarias quaestiones / tortury) przez egzekutora (dok. na fol. 187v).",
     """[fol. 187r]
Sąd niniejszy zobopólny zważywszy pilnie tak skargi na kilku terminach proponowane od Aktora Żyda Xendra jako też przez Macieja Pałkę o podkopanie i kradzież pewnych rzeczy, jak również zeznania syna Józefa, ślady na ziemi i świadectwa czterech świadków, uznaje poszlaki przeciw obwinionemu Andrzejowi Macalowi za mocne i dostateczne (et semi plenis probatis)..."""),

    (373, "fol. 187v (187v)", "1682",
     "Dokończenie wyroku na Andrzeja Macala (tortury w obecności dwóch ławników i pisarza); sesja 30 października 1682 r.: Grudniewic vs Sitarski; kwitacja Marcina Kayduka i Krystyny dla Tomasza Mazurka z 15 złp",
     "Andrzej Macal, Bartłomiej Grudniewic, Marcin Sitarski, Marcin Kayduk [Hayduk?], Krystyna Kaydukowa, Maciej Pałka [Pazikiewic?] (opiekun), Tomasz Mazurek",
     "15 złp",
     "Wpisy na fol. 187v: 1) dokończenie dekretu skazującego Andrzeja Macala na tortury (dwie kwestie w obecności dwóch ławników i pisarza oraz spisanie confessata); 2) sesja w piątek po św. Szymonie i Judzie 1682 r. (30 października): sprawa Bartłomieja Grudniewica vs Marcina Sitarskiego (termin zawity na środę); 3) kwitacja Marcina Kayduka [Hayduka?] i jego żony Krystyny (w asystencji opiekuna Macieja Pałki [Pazikiewica?]) dla Tomasza Mazurka z 15 złp z sukcesji (dok. na fol. 188r).",
     """[fol. 187v]
[...] skazuje obwinionego Macala ad extraordinarias quaestiones przez egzekutora w ciągu dwóch dni w obecności dwóch PP. Ławników i pisarza według spisanych interrogatoriów, a zeznania jego (confessata) mają być pilnie zapisane.

Actum Feria Sexta post Festum SS. Apostolorum [Simonis et Iudae] prox[ima] Anno Dni 1682.
Datur dilatio na stawienie inkwizycyi z obu stron do środy.

Inter Hnstum Bartholomaeum Grudniewic Actorem et Martinum Sitarski Citatum.
Ponieważ pozwany nie stanął na terminie dzisiejszym, sąd naznacza termin zawity na środę przyszłą.

Quietantur Martinus Kayduk [Hayduk?] et Christina Coniuges Thomam Mazurek de Florenis 15 Polon[icalibus].
Przed sądem niniejszym Wójtowsko-Ławniczym Kraśnickim stanąwszy uczciwy Marcin Kayduk pospołu z uczciwą Krystyną małżonkowie w asystencyi opiekuna Macieja Pałki [Pazikiewica?], dobrowolnie się zeznali iż według dekretu w sprawie o sukcesyą na Podlesiu..."""),

    (374, "fol. 188r (188)", "1682",
     "Dokończenie kwitacji Marcina Kayduka i Krystyny (15 złp od brata Tomasza Mazurka z sukcesji na Podlesiu); sesja 2 listopada 1682 r.: protestacja Wojciecha Kogaya vs Żyda; protestacja i obdukcja ran Stanisława Rzackowskiego vs Łukasza i Tomasza Solojów",
     "Marcin Kayduk [Hayduk?], Krystyna Kaydukowa, Tomasz Mazurek, Wojciech Kogay [Zogay], Stanisław Rzackowski [Rządkowski?], Łukasz Soloy [Solej?], Tomasz Soloy [Solej?]",
     "15 złp",
     "Trzy wpisy na fol. 188r: 1) dokończenie kwitacji Marcina Kayduka i Krystyny dla jej brata Tomasza Mazurka z 15 złp z sukcesji na Przedmieściu Podlesie; 2) sesja w poniedziałek po Wszystkich Świętych 1682 r. (2 listopada): protestacja Wojciecha Kogaya [Zogaya] przeciw Żydowi; 3) protestacja i obdukcja ran Stanisława Rzackowskiego [Rządkowskiego?] przeciw Łukaszowi Solojowi [Solejowi?] i synowi jego Tomaszowi o pobicie pod borem.",
     """[fol. 188r]
[...] ferowanego dnia środy po św. Michale roku 1682 o pewną część na przedmieściu Podlesie po zmarłym Tomaszu Mazurku, od brata rodzonego Tomasza Mazurka odebrali złotych polskich piętnaście (15 złp) i kwitują go na wieczne czasy.

Actum Feria Secunda post Festum Omnium Sanctorum Anno 1682.
Protestatur Hnstus Albertus Kogay [Zogay] Contra Iudam [Iudaeum].
Uczciwy Wojciech Kogay protestował się przeciwko Żydowi o zatrzymanie towaru i szkody.

Protestatur Stanislaus Rzackowski [Rządkowski?] Contra Hnstum Lucam Soloy [Solej?] et Thomam Filium eius.
Stanąwszy przed urzędem Stanisław Rzackowski żałobliwie protestował się przeciwko Łukaszowi Solojowi i synowi jego Tomaszowi, iż w niedzielę wieczorem napadli na niego pod borem i pobili ciężko; obdukcya ran: na głowie rany krwawe, na twarzy i nosie drapanie krwawe oraz na ręce lewej nad łokciem raz krwawy.""") ,

    (375, "fol. 188v (188v)", "1682",
     "Sesja 28 października 1682 r. (przed Wszystkich Świętych): Żyd Mendel vs Wojciech Kogay; dekret Bartłomiej Grudniewic vs Marcin Sitarski; Jan Smoczek vs Marcin Zysk o szkodę w trawie (pół kopy żyta i 3 dni więzienia); kontumacja Grzegorza Polaka o czynsz wyderkafowy szpitala",
     "Mendel (Żyd), Wojciech Kogay [Zogay], Bartłomiej Grudniewic, Marcin Sitarski, Jan Smoczek [Smoszek?], Marcin Zysk [Zych?], Grzegorz Polak, prowizor szpitala",
     "pół kopy żyta, 3 dni więzienia",
     "Sesja w środę przed Wszystkich Świętych 1682 r. (28 października): 1) Żyd Mendel vs Wojciech Kogay [Zogay] (odesłanie do moderacji wójta); 2) nagłówek dekretu Bartłomieja Grudniewica vs Marcina Sitarskiego; 3) Jan Smoczek vs Marcin Zysk [Zych?] o szkodę w trawie (nakaz oddania pół kopy żyta oraz 3 dni więzienia za kalumnię); 4) kontumacja Grzegorza Polaka z instancji prowizora szpitala o czynsz wyderkafowy.",
     """[fol. 188v]
Actum Feria Quarta ante Festum SS. Omnium prox[ima] Anno Dni 1682.
Inter Perfidum Iudaeum Mendel Actorem et Albertum Kogay [Zogay] Citatum.
Ponieważ się pokazało z obu stron wiele nieporozumień o dług i towar, sąd odsyła strony do moderacyi P. Wójta.

Decretum Incontummatum Inter Bartholomaeum Grudniewic Actorem et Martinum Sitarski Citatum. [nagłówek dekretu]

Inter Ioannem Smoczek [Smoszek?] Actorem et Martinum Zysk [Zych?] Citatum.
W sprawie o szkodę w trawie i kalumnię, Sąd niniejszy nakazuje pozwanemu oddać pół kopy żyta Aktorowi do zachodu słońca, a za krzywdę i potwarz skazuje go na trzy dni więzienia oraz grzywny.

Contumax Gregorius Polak Ex Instantia Provisoris Hospitalis ratione Wyderkaffu.
Z powodu niestawienia się Grzegorza Polaka na termin w sprawie zaległego czynszu wyderkafowego dla szpitala, sąd nakazuje zapłatę pod rygorem egzekucyi.""")
]

cat_map = {
    351: "Obdukcja Ran / Manifestacja",
    352: "Relacje Świadków / Obdukcja",
    353: "Dekret / Wizja Szkody",
    354: "Zeznania / Manifestacja",
    355: "Zeznania / Kontumacja",
    356: "Zeznania / Dekret (Więzienie)",
    357: "Obdukcja Ran / Przysięga",
    358: "Zeznania / Dekret Sądowy",
    359: "Dekret / Dylacja",
    360: "Proces Kryminalny (Kradzież)",
    361: "Proces Kryminalny / Wielki Sąd",
    362: "Zeznania / Dekret (Szkoda)",
    363: "Zeznania / Propozycja Oskarżenia",
    364: "Propozycja Oskarżenia (Kradzież)",
    365: "Vadium Małżeńskie / Dekret",
    366: "Submisja / Proces Kryminalny",
    367: "Manifestacja / Dekret / Proces",
    368: "Dylacja / Kontumacja (Sekwestr)",
    369: "Połączony Sąd / Obrona Macala",
    370: "Obrona Obwinionego (Macal)",
    371: "Inkwizycja Świadków (Macal)",
    372: "Dekret Tortur (Macal)",
    373: "Dekret Tortur / Kwitacja (15 złp)",
    374: "Kwitacja / Protestacja / Obdukcja",
    375: "Dekret / Czynsz Szpitalny (Wyderkaf)"
}

for nr, pag, rok, opis, osoby, kwoty, uwagi, trans in raw_scans:
    main_data.append({
        "nr_skanu": nr,
        "strona_pagina": pag,
        "data_rok": rok,
        "kategoria": cat_map.get(nr, "Protokół Wójt.-Ławn."),
        "opis_pozycji": opis,
        "osoby_podmioty": osoby,
        "kwoty_miary": kwoty,
        "uwagi": uwagi,
        "transkrypcja": trans,
        "link_swa": LINK_SWA,
        "sygnatura": SYGN
    })

with open("main_data_j21_part15.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part15.json: {len(main_data)} skanow.")
