# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part16.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 400, f"Oczekiwano 400 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (401, "fol. 202r (202)", "1683",
     "Obdukcje ran Krzysztofa Przyłuby, Żyda Sklary Józefa (pobitego na drodze przez Jana Chudzika i Kowalewica) oraz Żyda Jakuba; sesja 5 lutego 1683 r.: submisja Sobestiana Maślarczyka",
     "Krzysztof Przyłuba, Walenty Janaszkowic (wójt), Sobestian Balcerowski (ławnik), Wojciech Janaszkowic (ławnik), Sklara Józef (Żyd), Jan Chudzik, Kowalewic, Jakub (Żyd), Sobestian Maślarczyk",
     "-",
     "Cztery wpisy na fol. 202r: 1) obdukcja ran Krzysztofa Przyłuby przez delegowanych ławników Sobestiana Balcerowskiego i Wojciecha Janaszkowica (rany na prawej ręce, pod łokciem, w boku i na głowie); 2) obdukcja ran Żyda Sklary Józefa pobitego na drodze do miasta (wskazani Jan Chudzik i Kowalewic); 3) obdukcja ran Żyda Jakuba; 4) sesja w święto św. Agaty 1683 r. (5 lutego): nagłówek submisji Sobestiana Maślarczyka.",
     """[fol. 202r]
Actum Feria Sexta. Obductio Vulneris Christophori Przyłuba.
Z ramienia sławetnego P. Walentego Janaszkowica Wójta Kraśnickiego byli deputowani ławnicy Sobestian Balcerowski y Wojciech Janaszkowic, którzy na okazaniu ran widzieli naprzód na prawej ręce krwawą ranę, pod łokciem, w lewym boku spuchnięte i na głowie raz krwawy.

Obductio Vulneris Perfidi Iudaei Sklara Ioseph.
Idąc do miasta po drodze pobity: naprzód na wierzchu głowy raz siny krwawy, pod okiem i na nosie drapanie krwawe, oraz na ręce lewej znaki zbite, o co oskarżył Kowalewica i Jana Chudzika.

Obductio Vulneris Perfidi Iudaei Iacobi.
Naprzód na prawym policzku drapanie krwawe i w lewej ręce raz siny.

Actum Feria Sexta in Festo S. Agathae Anno Dni 1683.
Submissio Hnsti Sobestiani Maślarczyk. [nagłówek wpisu]"""),

    (402, "fol. 202v (202v)", "1683",
     "Inkwizycja na rzecz Józefa Rabaka przeciw Krzysztofowi Przybyłowi [Przyłubie?]: zeznania rzeźnika Marcina Rymarczyka, Żyda Muchy, Tarkowej [?] i Piotrowej Żydówki; manifestacja Józefa Rabaka",
     "Józef Rabacki [Rabak?], Krzysztof Przyłuba [Przybył?], Marcin Rymarczyk (rzeźnik), Mucha (Żyd), Tarkowa [?], Piotrowa (Żydówka)",
     "-",
     "Wpisy na fol. 202v: 1) Inkwizycyia strony Józefa Rabaka [Rabackiego] — zeznania czterech świadków (Marcin Rymarczyk, Żyd Mucha, uczciwa Tarkowa [?], niewierna Piotrowa Żydówka) o bójce u Żyda Muchy między Józefem Rabakiem a Krzysztofem Przybyłem [Przyłubą?] i jego synem; 2) manifestacja Józefa Rabaka przeciw Krzysztofowi Przybyłowi [Przyłubie?].",
     """[fol. 202v]
Inkwizycyia Strony Iosepha Rabaka [Rabackiego].
1. Uczciwy Marcin Rymarczyk zeznał, iż byłem natenczas u Muchy Żyda z Przybyłem [Przyłubą?] y z synem jego, przyszedł tamże Rabaczek którego Przybył poforsował [?] i doszło do szarpaniny, gdzie nawołano ludzi i rozrywali ich.
2. Niewierny Żyd Mucha to zeznał: nie byłem natenczas w domu, ale mi żona dała znać że jest hałas między Przybyłem a Rabakiem.
3. Uczciwa Tarkowa [?] to zeznała: słysząc hałas przyszła Józefowa Rabakowa i wołała na ratunek.
4. Niewierna Piotrowa Żydówka to zeznała: byłam w sieni, gdzie się syn Przybyła z Rabakiem bili, ale ich Rymarczyk rozrywał.

Manifestatio Laboriosi Iosephi Rabak Contra Hnstum Christophorum Przybył [Przyłuba?]."""),

    (403, "fol. 203r (203)", "1683",
     "Inkwizycja w sprawie pobicia Krzysztofa Przyłuby [Przybyła?]: zeznania rzeźnika Marcina Rymarczyka, Żyda Muchy, Anny Bąkowej i Gąsiorowej Żydówki; reprotestacja Józefa Rabaka",
     "Krzysztof Przyłuba [Przybył?], Józef Rabacki [Rabak?], Marcin Rymarczyk (rzeźnik), Mucha (Żyd), Anna Bąkowa [Bejowa?], Gąsiorowa (Żydówka)",
     "-",
     "Wpisy na fol. 203r: 1) Inquisitia wywiedziona ze strony pobicia Krzysztofa Przybyła [Przyłuby?] — zeznania czterech świadków (rzeźnik Marcin Rymarczyk, Żyd Mucha, Anna Bąkowa [Bejowa?], Gąsiorowa Żydówka) o bójce w domu Żyda Muchy; 2) po inkwizycji protestacja Józefa Rabaka przeciw Przybyłowi i odroczenie sprawy do poniedziałku.",
     """[fol. 203r]
Inquisitia Wywiedziona z Strony Pobicia Przybyła [Przyłuby?].
1. Uczciwy Marcin Rymarczyk Rzeźnik Kraśnicki to pod sumieniem zeznał: byłem natenczas z Przybyłem u Żyda Muchy, przyszedł tamże Rabaczek, gdzie przyszło do zwady i bicia między synem Przybyła a Rabakiem, aż żona Rabakowa nadbiegła z krzykiem.
2dus Testis: Niewierny Żyd Mucha to zeznał: nie byłem w domu, ale mi żona dała znać że się hałasował Rabak z Przybyłem, a gdy przyszedłem, widziałem Rabaka zakrwawionego.
3tius Testis: Uczciwa Anna Bąkowa [Bejowa?] to zeznała: słyszałam hałas między Przybyłem a Rabakiem i widziałam jak go ludzie rozrywali.
4tus Testis: Niewierna Gąsiorowa Żydówka to zeznała: przyszłam w dom Muchy Żyda i widziałam jak Przybył chciał bić Rabaka, ale ludzie nie dopuścili.

Po której Inkwizycyi wywiedzionej protestował się Józef Rabak przeciwko Przybyłowi o zniewagę słowną; sąd pozwala dylacyi do poniedziałku."""),

    (404, "fol. 203v (203v)", "1683",
     "Rezygnacja ćwierci roli zwanej Bielska na Zarzeczu przez ławnika Jana Grymuzę na rzecz Sobestiana i Zuzanny Dubayów za 100 złp (wpis przekreślony)",
     "Jan Grymuza (ławnik), Sobestian Dubay, Zuzanna Dubayowa, Walenty Janaszkowic (wójt), Bogackowska, Marcin Rymarczyk",
     "100 złp, 60 złp",
     "Wpis rezygnacji gruntowej na fol. 203v (1683 r., przekreślony ukośną linią): w domu wójta Walentego Janaszkowica ławnik Jan Grymuza sprzedaje ćwierć roli zwanej Bielska (otrzymanej ze szpitala za 60 złp, leżącej na przedmieściu Zarzecze między rolami Bogackowskiej i Marcina Rymarczyka od Targowiska i Błonia aż do granic popowskich) uczciwemu Sobestianowi Dubayowi i żonie jego Zuzannie za 100 złp.",
     """[fol. 203v]
Actum Feria Secunda [...] Anno Dni 1683.
Resignatio Inter Fmtum Ioannem Grymuza Scab[inum] Crasn[icensem] et Hnstum Sobestianum Dubay Suburb[anum] Crasn[icensem]. [wpis przekreślony ukośną linią]
W domu sławetnego P. Walentego Janaszkowica Wójta Kraśnickiego w przytomności tegoż i ławników stał się pewny targ i kupno między sławetnym Janem Grymuzą ławnikiem kraśnickim a uczciwym Sobestianem Dubayem i Zuzanną małżonką jego. Jan Grymuza przedał ćwierć roli nazwanej Bielska, otrzymaną ze szpitala za złotych 60, leżącą na Przedmieściu zwanym Zarzecze między miedzami z jednej strony Bogackowskiej a z drugiej strony Marcina Rymarczyka od Targowiska i Błonia aż do granic popowskich, za sumę złotych polskich sto (100 złp)."""),

    (405, "fol. 204r (204)", "1683",
     "Sprzedaż placu w Rynku Kraśnickim przy ulicy Żydowskiej przez wdowę szl. Barbarę Piotrowską Żydowi Musze i zborowi żydowskiemu za 110 złp (wpis przekreślony)",
     "Barbara Piotrowska (szlachetna wdowa), Paweł Piotrowski (zmarły), Jan Grymuza (opiekun), Mucha (Żyd), Maciej Pielaszkiewicz (rajca), P. Barankowic",
     "110 złp, 60 złp, 20 złp, 30 złp",
     "Rezygnacja na fol. 204r (przekreślona ukośną linią): szlachetna Barbara Piotrowska wdowa po Pawle Piotrowskim, w asystencji przybranego opiekuna Jana Grymuzy i za konsensem zamkowym, sprzedaje swój własny plac w Rynku Kraśnickim (między domem rajcy Macieja Pielaszkiewicza a ulicą Żydowską) Żydowi Musze i zborowi żydowskiemu za 110 złp (60 złp dla sprzedawczyni, 20 złp do rąk P. Barankowica na dług miasta, 30 złp dla zboru).",
     """[fol. 204r]
Sub eodem Actu. Fmt[a] Barbara Piotrowska Vendit aream suam Perfido Iudaeo Mucha. [wpis przekreślony]
Do Urzędu i Akt niniejszych stanąwszy szlachetna P. Barbara Piotrowska wdowa pozostała po niegd. szlachetnym Pawle Piotrowskim małżonku swoim, w asystencyi P. Jana Grymuzy opiekuna przybranego, za konsensem zwierzchności zamkowej przedała swój własny plac w Rynku Kraśnickim leżący między placem P. Macieja Pielaszkiewicza rajcy a ulicą nazwaną Żydowską Żydowi Musze i wszystkiemu zborowi żydowskiemu za sumę złotych polskich sto dziesięć (110 złp): z której przedawczyni odebrała zł 60, do rąk P. Barankowica na dług miasta zł 20, a reszty zł 30 zborowi żydowskiemu oddać miano."""),

    (406, "fol. 204v (204v)", "1683",
     "Sesja 10 lutego 1683 r.: Wojciech Grzymała vs Jakub Lis o kozę; zeznania dla Jakuba Liska vs Wojciecha Piaseckiego (Marcin Dudkowski, Maciej Rzepka); sesja 12 lutego 1683 r.: submisja S. Maślarczyka (36 złp); Kasper Swietec vs Paweł Mądry; kontumacja T. Korbanowskiego (7 złp); zeznanie St. Pionika",
     "Wojciech Grzymała, Jakub Lisek [Lis], Marcin Dudkowski, Wojciech Piasecki [Prasecki?], Maciej Rzepka [Rzyga?], Sobestian Maślarczyk, Marek Chaim (Żyd), Kasper Swietec [Swietek?], Paweł Mądry [Mądrzyk?], Tomasz Korbanowski, Mosiek (Żyd), Stanisław Pionik [Peonik?]",
     "36 złp, 7 złp",
     "Wpisy na fol. 204v: 1) sesja 10 lutego 1683 r.: Wojciech Grzymała vs Jakub Lis o kozę; zeznania 1. Marcina Dudkowskiego i 2. Macieja Rzepki [Rzygi?] o zwadzie w Cegielni między Jakubem Liskiem a Wojciechem Piaseckim [Praseckim?]; 2) sesja 12 lutego 1683 r.: submisja Sobestiana Maślarczyka na 36 złp dla Żyda Marka Chaima; nakaz zapłaty dla Kaspra Swietca vs Pawła Mądrego; kontumacja Tomasza Korbanowskiego (7 złp Żydowi Mośkowi); zeznanie Stanisława Pionika na rzecz Liska (dok. na fol. 205r).",
     """[fol. 204v]
Actum Crasnicii Coram Off[icio] Advocati et Scab[inorum] Iurat[orum] Feria Quarta ante Dnicam Septuagesimam prox[ima] Anno Dni 1683.
Inter Albertum Grzymała Actorem et Iacobum Lis Citat[um].
W sprawie o kozę, strony skłaniają się do zgody i mają się stawić przed sądem.

Testimonium ex parte Iacobi Lisek Contra Albertum Piasecki [Prasecki?].
1. Uczciwy Marcin Dudkowski to zeznał: stało się to w niedzielę na wygonie do Cegielni, gdzie chodził po szkodzie w życie Jakub Lis, a Piasecki mówił mu aby nie narzekał.
2dus Testis: Uczciwy Mathiasz Rzepka [Rzyga?] mieszczanin kraśnicki zeznał o niedzieli w Cegielni, jak Piasecki wołał na Jakuba Liska: ty francuzowaty!

Actum Feria Sexta ante Septuagesimam [1683].
Submissio Hnsti Sobestiani Maślarczyk Perfido Iudaeo Marek Chaim ratione Debiti flor[enorum] 36.
Submitował się Sobestian Maślarczyk oddać Żydowi Markowi Chaimowi złotych 36 w dwóch ratach po zł 18.

Inter Hnstos Gaspar[um] Swietec [Swietek?] Actorem et Paulum Mądry [Mądrzyk?] Citatum.
Decretum est aby pozwany oddał Aktorowi złotych siedm [?] bez zwłoki.

Contumax Hnstus Thomas Korbanowski Ex Instantia Perfidi Iudaei Moszko ratione debiti flor[enorum] 7.

Testimonium ex parte Iacobi Lisek.
Uczciwy Stanisław Pionik [Peonik?] to zeznał o Jakubie Lisku i świniach Piaseckiego..."""),

    (407, "fol. 205r (205)", "1683",
     "Dokończenie zeznania St. Pionika; sesja 15 lutego 1683 r.: Żyd Skramiński vs T. Korbanowski (6 złp); W. Grzymała vs J. Lisek; J. Lisek vs W. Piasecki; M. Pełka vs M. Młynarczyk; Żyd Abusiek vs M. Pietraszki (6 złp); kontumacja St. Czerwoniaka",
     "Stanisław Pionik [Peonik?], Jakub Lisek, Maciej Wozganka [?], Skramiński [Kramiński?] (Żyd), Tomasz Korbanowski, Wojciech Grzymała, Wojciech Piasecki [Prasecki?], Maciej Pełka, Maciej Młynarczyk, Abusiek [Abus?] (Żyd), Marcin Pietraszki [Pietraski?], Stanisław Czerwoniak [Czerwonka?], Hirsch (Żyd)",
     "6 złp, 6 złp",
     "Wpisy na fol. 205r: 1) dokończenie zeznania Stanisława Pionika dla Jakuba Liska; 2) sesja w poniedziałek po Siedemdziesiątnicy 1683 r. (15 lutego): sprawa Żyda Skramińskiego vs Tomasza Korbanowskiego o kożuch i 6 złp; dylacja w sprawie Wojciecha Grzymały vs Jakuba Liska; odesłanie sprawy Lisek vs Piasecki na inkwizycję; Maciej Pełka vs Maciej Młynarczyk o komorne; Żyd Abusiek vs Marcin Pietraszki (6 złp); kontumacja Stanisława Czerwoniaka (inst. Żyda Hirscha).",
     """[fol. 205r]
[...] że Liska wyzywał od psów francuzowatych, o czym świadczył i Mathiasz Wozganka [?].

Actum Feria Secunda post Dnicam Septuagesimam Anno Dni 1683.
Inter Perfidum Iud[aeum] Skramiński [Kramiński?] Actorem et Hnstum Thomam Korbanowski Citatum.
W sprawie o wykupienie kożucha i skór dwóch, pozwany ma oddać złotych 6 albo złożyć przysięgę.

Inter Hnstos Albertum Grzymała Actorem et Hnstum Iacobum Lisek Citatum.
Sprawa o grunt i zboże odłożona do wiosny; grzywny gr 2-19.

Inter Hnstum Iacobum Lisek Actorem et Hnstum Albertum Piasecki [Prasecki?] Citatum.
Sprawa podana na inkwizycyą i świadków.

Inter Mathiam Pełka Actorem et Mathiam Młynarczyk Citatum.
W sprawie o komorne i wywóz zboża, sąd udziela dylacyi do ksiąg.

Inter Perfidum Abusiek [Abus?] Actorem et Martinum Pietraszki [Pietraski?] Citatum.
Ma pozwany oddać złotych sześć (zł 6) Aktorowi za wesele [?].

Contumax Stanislaus Czerwoniak [Czerwonka?] Ex Instantia Perfidi Iudaei Hirsch."""),

    (408, "fol. 205v (205v)", "1683",
     "Sesja 16 lutego 1683 r.: Maciej Luboniecki vs Tomasz Pazikiewic; sesja 17 lutego 1683 r.: Mojżesz Abrahamowic vs Stanisław Leszkowic (więzienie); inkwizycja W. Piaseckiego (Jakub Młynarczyk, Ewa Dąbkowa); T. Pazikiewic vs T. Korbanowski; M. Luboniecki vs T. Pazikiewic",
     "Maciej Luboniecki [Łubnicki?] (szewc z Lublina), Tomasz Pazikiewic, Mojżesz Abrahamowic (Żyd), Stanisław Leszkowic [?], Wojciech Piasecki [Prasecki?], Jakub Młynarczyk, Ewa Dąbkowa [Dąbska?], Tomasz Korbanowski, Piotr (zmarły), Monika Kościerzanka",
     "15 złp [?]",
     "Wpisy na fol. 205v: 1) sesja 16 lutego 1683 r.: Maciej Luboniecki vs Tomasz Pazikiewic o plac; 2) sesja 17 lutego 1683 r.: Mojżesz Abrahamowic vs Stanisław Leszkowic [?] (skazanie na więzienie za dług żydowski); 3) inkwizycja Wojciecha Piaseckiego przeciw Jakubowi Liskowi (zeznania Jakuba Młynarczyka i Ewy Dąbkowej); 4) sprawa Tomasza Pazikiewica vs Tomasza Korbanowskiego według dekretu cechu szewskiego; 5) początek sporu Macieja Lubonieckiego z Tomaszem Pazikiewicem o plac po zmarłym Piotrze (dok. na fol. 206r).",
     """[fol. 205v]
Actum Feria Tertia post Dnicam Septuagesimam [1683].
Inter Dnum Mathiam Luboniecki [Łubnicki?] Actorem et Thomam Pazikiewic Citatum.
W sprawie o plac pozostały po Aktorze, sąd udziela dylacyi do Lublina.

Actum Feria Quarta post Dnicam Septuagesimam [1683].
Inter Moysem Abrahamowic et Stan[islaum] Leszkowic [?] Citatum.
Z powodu nieoddania długu żydowskiego i niezachowania terminu, pozwany skazany ad carceres.

Inquisitio ex parte Alberti Piasecki [Prasecki?].
1. Uczciwy Jakub Młynarczyk to zeznał: w niedzielę rano żona Piaseckiego wołała i kłóciła się z Liskiem o szkodę.
2dus Testis: Ewa Córka Dąbkowa [Dąbska?] zeznała o kłótni i szarpaninie między Liskiem a Piaseckim.

Inter Fmtum Thomam Pazikiewic Actorem et Hnstum Thomam Korbanowski Citatum.
W sprawie według dekretu cechu szewskiego pozwany ma zadośćuczynić.

Inter Fmtum Dnum Mathiam Luboniecki Actorem et Dnum Thomam Pazikiewic Citatum.
Na terminie dzisiejszym o plac pozostały po niegd. Piotrze małżonku Moniki..."""),

    (409, "fol. 206r (206)", "1683",
     "Dokończenie sprawy M. Lubonieckiego vs T. Pazikiewica; manifestacja szewca Macieja Lubonieckiego z Lublina i jego żony Moniki Kościerzanki vs T. Pazikiewica; sesja 19 lutego 1683 r.: protestacja W. Piaseckiego i obdukcja ran Jakuba Liska",
     "Maciej Luboniecki (szewc z Lublina), Monika Kościerzanka (żona Lubonieckiego), Tomasz Pazikiewic, Ziętkowa [?], Wojciech Piasecki, Jakub Lisek, Walenty Janaszkowic (wójt), Sobestian Balcerowski (ławnik)",
     "-",
     "Wpisy na fol. 206r: 1) dokończenie kontrowersji między Maciejem Lubonieckim a Tomaszem Pazikiewicem o plac kupiony od Ziętkowej [?]; 2) manifestacja Macieja Lubonieckiego szewca z Lublina z żoną Moniką Kościerzanką przeciw Tomaszowi Pazikiewicowi o dziedzictwo placu; 3) sesja 19 lutego 1683 r.: protestacja Wojciecha Piaseckiego przeciw Jakubowi Liskowi oraz obdukcja ran Jakuba Liska zadanych kołem przez Piaseckiego (ławnik Sobestian Balcerowski).",
     """[fol. 206r]
[...] broniąc się pozwany że ten plac kupił od Ziętkowej [?] po nieboszczyku Piotrze; sąd przesłuchał kontrowersyi stron obydwu.

Manifestatio Hnsti Mathiae Luboniecki de Lublin Sutor Contra Thomam Pazikiewic Civem Crasnicensem.
Do Urzędu i Akt niniejszych stanąwszy uczciwy Maciej Luboniecki szewc z Lublina manifestował się przeciwko Tomaszowi Pazikiewicowi pospołu z małżonką swoją Moniką Kościerzanką o bezprawne posiadanie placu jej dziedzicznego.

Actum 19 Mensis Februarii [1683].
Protestatur Albertus Piasecki Contra Iacobum Lisek.
Protestował się przeciw Liskowi o najście na grunt, wyzwiska od złodziei francuzowatych i pobicie kijem w głowę.

Obductio Vulneris Iacobi Lisek.
Z ramienia sławetnego P. Walentego Janaszkowica Wójta Kraśnickiego delegowany ławnik Sobestian Balcerowski z pisarzem oglądali rany Jakuba Liska na głowie po lewej stronie krwawe i spuchnięte, zadane kołem przez Wojciecha Piaseckiego na drodze pospolitej."""),

    (410, "fol. 206v (206v)", "1683",
     "Sesja 22 lutego 1683 r.: Jakub Lisek vs Wojciech Piasecki; sesja 23 lutego 1683 r. (Wigilia św. Macieja): pierwszy wpis testamentu Anny Dubielowej wdowy po Michale Dubielu (zapis 100 złp dla Bractwa Różańca Św., adnotacja Nullitatis)",
     "Jakub Lisek, Wojciech Piasecki, Anna Dubielowa (wdowa), Michał Dubiel (zmarły), Walenty Janaszkowic (wójt), Paweł Norkowski (ławnik), Sobestian Balcerowski (ławnik), Wojciech Janaszkowic (ławnik), P. Sitarski (pisarz), Szmul (Żyd), Zelman (Żyd), Bielanka, Stanisław Grymuszka, Katarzyna (wnuczka / córka Mularza), Mikołaj Mularz, Andrzej Pilichowski, Anna Korbanowska, Zuzanna Lubiana [?]",
     "100 złp, 70 złp, 12 złp, 9 złp",
     "Dwa wpisy na fol. 206v: 1) sesja 22 lutego 1683 r. (omyłkowo napisano Septuagesimam zamiast Sexagesimam): dylacja w sprawie Jakuba Liska vs Wojciecha Piaseckiego; 2) sesja w Wigilię św. Macieja Apostoła (23 lutego 1683 r.): pierwsza redakcja testamentu Anny Dubielowej wdowy po Michale Dubielu (z notką na marginesie Nullitatis), z zapisem 100 złp dla Bractwa Różańca Świętego, chałupy na Zarzeczu wnuczce Katarzynie oraz spłat dla Mikołaja Mularza i Anny Korbanowskiej.",
     """[fol. 206v]
Actum Feria Secunda post Dnicam Septuagesimam [Sexagesimam] Anno Dni 1683.
Inter Hnstum Iacobum Lisek Actorem et Albertum Piasecki Citatum.
W sprawie o pobicie na dobrowolnej drodze sąd udziela dylacyi stronom na świadki pod terminem zawitym.

Actum Feria 3tia in Vigilia S. Mathiae Apostoli [1683].
Ultima Voluntas seu Testamentum Hnstae Annae Dubielowa Viduae et Olim Fmti Michaelis Dubiela Civis Crasn[icensis]. [na marginesie: Nullitatis]
Z ramienia P. Walentego Janaszkowica Wójta Kraśnickiego delegowani Paweł Norkowski, Sobestian Balcerowski, Wojciech Janaszkowic ławnicy pospołu z pisarzem P. Sitarskim wysłuchali ostatniej woli Anny Dubielowej wdowy po niegd. Michale Dubielu: ciało pochować przy kościele farnym, na msze św. zapisała oraz Żydowi Szmulowi zł 12, Zelmanowi zł 3, Bielance zł 3 gr 10, Korzeniowi zł 2, Pasieczkowi zł 2 gr 15, Prorokowi zł 2, Stanisławowi Grymuszce zł 4 gr 15; chałupę na Zarzeczu wnuczce swej Katarzynie córce Mikołaja Mularza; do Bractwa Różańca Świętego zł 100; P. Andrzejowi Pilichowskiemu zł 70; resztę między córki i Annę Korbanowską, ze Stadnickiego zł 9, sukienka zielona dla Zuzanny Lubianej [?], a pogrzeb ma sprawić zięć Mikołaj Mularz."""),

    (411, "fol. 207r (207)", "1683",
     "Sesja 24 lutego 1683 r. (św. Macieja Apostoła): oficjalny, obszerny testament Anny Dubielowej wdowy po Michale Dubielu (zapis 100 złp na Bractwo Różańca Św., egzekutor zięć Mikołaj Mularz)",
     "Anna Dubielowa (wdowa), Michał Dubiel (zmarły), Walenty Janaszkowic (wójt), Paweł Norkowski (ławnik), Wojciech Janaszkowic (ławnik), Sobestian Balcerowski (ławnik), Szmulek (Żyd), Zelman (Żyd), Korzeń (wójt z Rzeczycy), Stanisław Grymuszka, Katarzyna (wnuczka), Mikołaj Mularz (zięć / egzekutor), Anna Korbanowska (córka), Piotr [?] (zięć)",
     "100 złp, 18 złp, 12 złp",
     "Oficjalna, czysta redakcja testamentu Anny Dubielowej wdowy po Michale Dubielu z 24 lutego 1683 r. (fol. 207r), spisana przed wójtem Walentym Janaszkowicem i ławnikami: zapisy na kościół farny i msze św., spłaty drobnych długów (m.in. Żydzi Szmulek i Zelman, wójt Korzeń z Rzeczycy, Stanisław Grymuszka), legat chałupy z ogrodem wnuczce Katarzynie córce Mikołaja Mularza, 100 złp dla Bractwa Różańca Świętego oraz wyznaczenie zięcia Mikołaja Mularza egzekutorem testamentu.",
     """[fol. 207r]
Actum Feria 4ta in Festo S. Mathiae Apostoli prox[ima] Anno Dni 1683.
Testamentum seu Ultima Voluntas Hnstae Annae Dubielowa Viduae Consortis Dni Michaelis olim Dubiela.
Sławetny P. Walenty Janaszkowic Wójt Miasta Kraśnika z ławnikami Pawłem Norkowskim, Wojciechem Janaszkowicem, Sobestianem Balcerowskim y pisarzem miejskim przybyli na żądanie Anny Dubielowej, która chora na ciele ale na umyśle zdrowa czyni ostatnią wolę: duszę oddaje Bogu, ciało prosi pochować w grobie w kościele wielkim farnym kraśnickim; zapisuje długi: Szmulkowi Żydowi zł 12 na msze, Zelmanowi Żydowi zł 3 gr 10, Kucharkowi zł 3 gr 10, P. Korzeniowi wójtowi z Rzeczycy zł 2, Pasieczkowi zł 2 gr 20, Bierkowi zł 2 gr 10, Stanisławowi Grymuszce zł 1 gr 20; chałupę z ogrodem leguje wnuczce Katarzynie córce Mikołaja Mularza, krowę Cegulę i jałowicę; podział ćwierci roli między zięcia Mikołaja i córkę Annę Korbanowską, 100 złp na Bractwo Różańca Świętego; egzekutorem testamentu ustanawia zięcia Mikołaja Mularza, a zięciowi Piotrowi [?] zapisuje zł 18."""),

    (412, "fol. 207v (207v)", "1683",
     "Sesja 26 lutego 1683 r. (przed Popielcem): manifestacja kuśnierza z Goraja vs Żyd Jakub Józefowic o 55 złp z jarmarku w Modliborzycach; rezygnacja kwatery roli na Zarzeczu przez Macieja i Katarzynę Szafranków dla Stanisława i Agnieszki Siadzików za 36 złp",
     "Kuśnierz z Goraja, Jakub Józefowic (Żyd), Maciej Szafranek, Katarzyna Szafrankowa, Stanisław Siadzik, Agnieszka Siadzikowa, Barankowicowa",
     "55 złp, 36 złp",
     "Dwa wpisy na fol. 207v: 1) sesja 26 lutego 1683 r.: manifestacja kuśnierza (pellio) z Goraja przeciwko Żydowi kraśnickiemu Jakubowi Józefowicowi o dług 55 złp z jarmarku w Modliborzycach na św. Tomasza 1682 r. za dwie kopy skór baranich; 2) rezygnacja kwatery roli na przedmieściu Zarzecze między miedzami Barankowicowej i Kuczelowskiej przez Macieja Szafranka z żoną Katarzyną na rzecz Stanisława i Agnieszki Siadzików za 36 złp.",
     """[fol. 207v]
Actum Feria Sexta ante Diem Cinerum [1683].
Manifestatio Hnsti [Krzysztofa?] de Goray Pellionis Contra Perfidum Iudaeum Iacobum Iosephowic Incola[m] Crasn[icensem].
Przed urzędem manifestował się kuśnierz z Goraja przeciwko niewiernemu Żydowi Jakubowi Józefowicowi o dług z jarmarku w Modliborzycach na św. Tomasza w 1682 r. za dwie kopy skór baranich na złotych 55.

Resignatio Hnsti Mathiae Szafranek cum Catharina Consorte sua quartae Agri Hnsti Stanislai Siadzik et Agnetis Coniugibus.
Przed urzędem i aktami niniejszymi wójtowskimi stanąwszy uczciwy Mathiasz Szafranek z Katarzyną małżonką swoją zeznali, iż kwaterę swoją roli na Przedmieściu Zarzecze między miedzami z jednej strony Barankowicowej a z drugiej strony Kuczelowskiej przedali uczciwemu Stanisławowi Siadzikowi i Agnieszce małżonce jego za sumę złotych polskich trzydzieści sześć (36 złp)."""),

    (413, "fol. 208r (208)", "1683",
     "Sesja 5 marca 1683 r.: Wojciech Chrzanowski ze wsi Łany [Ławki?] vs Kazimierz Krochmal [?] o płótno (7 złp); zeznania w sprawie Jakuba Liska i Wojciecha Piaseckiego (Maciej Ćwikiełka, Stanisław Pionik, Ewa Dąbkowa)",
     "Wojciech Chrzanowski (z Łanów / Ławek?), Kazimierz Krochmal [?], Jakub Lisek, Wojciech Piasecki, Maciej Ćwikiełka [Mikiełka?], Krzysztof Przyłuba [Przybył?], Stanisław Pionik [Peonik], Ewa Dąbkowa",
     "7 złp, 2 złp",
     "Sesja w piątek po św. Kazimierzu 1683 r. (5 marca): 1) sprawa pracowitego Wojciecha Chrzanowskiego ze wsi Łany [Ławki?] przeciw Kazimierzowi Krochmalowi [?] o oddanie płótna wartości 7 złp i 2 złp kosztów; 2) zeznania świadków w sprawie pobicia między Jakubem Liskiem a Wojciechem Piaseckim (1. Maciej Ćwikiełka, 2. Stanisław Pionik oraz świadek Piaseckiego Ewa Dąbkowa); 3) odroczenie sprawy do poniedziałku.",
     """[fol. 208r]
Actum Feria Sexta post Festum S. Casimiri prox[ima] Anno Dni 1683.
Inter Labor[iosum] Albertum Chrzanowski de Villa Łany [Ławki?] Actorem et Labor[iosum] Casimirum Krochmal [?] Citatum.
W sprawie o nieoddanie płótna według umowy, Sąd skazuje pozwanego aby oddał płótno za złotych siedm (zł 7) i ekspensów złotych dwa (zł 2).

Testimonium ex parte Iacobi Lisek Contra Albertum Piasecki.
1. Uczciwy Mathiasz Ćwikiełka [Mikiełka?] zeznał o krzyku w domu Krzysztofa Przyłuby [Przybyła?], gdzie Liska pobito.
2dus Testis: Uczciwy Stanisław Pionik [Peonik] zeznał o zajściu na wygonie, gdzie Piasecki uderzył Liska kijem w głowę.
Testis ex parte Alberti Piasecki: Uczciwa Ewa Córka Dąbkowa zeznała o bójce Liska z Piaseckim i porwaniu kołka z płotu.

Inter Iacobum Lisek Actorem et Albertum Piasecki Citatum.
Sąd odkłada sprawę o pobicie do poniedziałku na dalsze świadki."""),

    (414, "fol. 208v (208v)", "1683",
     "Adam Złobek vs Krzysztof Przyłuba o sukcesję; sesja 8 marca 1683 r. (po Invocavit): sprawa ks. Jana Rogalowskiego sukcesora śp. archidiakona Sobestiana Wężykowskiego vs Grzegorza Sielskiego i Doroty; poręczenie Mikołaja Mularza za uwięzionego szewca Marcina Biernatka",
     "Adam Złobek [Żłobek?], Krzysztof Przyłuba [Przybył?], ks. Jan Rogalowski, ks. Sobestian Wężykowski (archidiakon kraśnicki, zmarły), Andrzej Srebrnicki, Grzegorz Sielski [?], Dorota, Mikołaj Mularz, Marcin Biernatek (szewc), Gąsiorek (Żyd)",
     "-",
     "Trzy wpisy na fol. 208v: 1) Adam Złobek [Żłobek?] vs Krzysztof Przyłuba [Przybył?] o sukcesję; 2) sesja w poniedziałek po Invocavit 1683 r. (8 marca): sprawa łacińska ks. Jana Rogalowskiego jako sukcesora śp. archidiakona kraśnickiego Sobestiana Wężykowskiego przeciwko Grzegorzowi Sielskiemu [?] i Dorocie małżonkom (dylacja do piątku); 3) Fideiussio ex Carcere Martinum Biernatek — Mikołaj Mularz ręczy za uwolnionego z więzienia szewca Marcina Biernatka w sprawie długu Żyda Gąsiorka.",
     """[fol. 208v]
Inter Adamum Złobek [Żłobek?] Actorem et Hnstum Christophorum Przybył [Przyłubę] et Alios Citat[os].
W sprawie o sukcesyą sąd daje dylacyą do tygodnia na okazanie świadków i poręczenie.

Actum Feria Secunda post Dnicam Invocavit prox[ima] Anno Dni 1683.
In termino hodierno [...] Rndus Ioannes Rogalowski Parr[ochus] Crasn[icensis] tanquam Successor olim Rndi Dni Sobestiani Wężykowski Archidiaconi Crasn[icensis] et Andrei Srebrnicki [...] et Dorothea Coniuges Contra Maritum [...] Ex adverso pars citata petit dilationem ad Feriam Sextam proxime venturam. Propositio P. Rogalowskiego ma być ingressowana.

Fideiussio ex Carcere Martinum Biernatek.
Przed urzędem i aktami wójtowskimi stanąwszy uczciwy Mikołaj Mularz ręczył za Marcina Biernatka alias Szewca, który był wsadzony do więzienia o dług niewiernego Żyda Gąsiorka, iż dług odda albo się do więzienia wróci."""),

    (415, "fol. 209r (209)", "1683",
     "Sesja 10 marca 1683 r.: Krzysztof Przyłuba vs bracia Czernikowie; Żyd Abus Gąsiorek vs Marcin Biernatek; wdowa Grzybowa vs Adam Złobek; ks. Bakałarz vs Tomasz Korbanowski (3 złp i więzienie); M. Sitarski vs W. Kogay (30 złp); sesja 12 marca 1683 r.: protestacja pełnomocnika W. Pużyńskiego przeciw testamentowi Anny Dubielowej",
     "Krzysztof Przyłuba [Przybył?], Andrzej Czernik, Maciej Czernik, Wojciech Czernik, Stanisław Czernik, Abus Gąsiorek (Żyd), Marcin Biernatek, Grzybowa [Gzibowa?] (wdowa), Adam Złobek, Bakałarz [Wawrzyniec Szafrański], Tomasz Korbanowski, Marcin Sitarski, Wojciech Kogay, Wojciech Pużyński [Płużyński?] (pełnomocnik), Jan Łubieniecki [Luboniecki?], Katarzyna Mularzowa, Mikołaj Mularz, Anna Dubielowa (zmarła)",
     "3 złp, 30 złp",
     "Sześć wpisów na fol. 209r: 1) sesja 10 marca 1683 r.: Krzysztof Przyłuba vs bracia Maciej, Wojciech i Stanisław Czernikowie; 2) Żyd Abus Gąsiorek vs Marcin Biernatek; 3) wdowa Grzybowa vs Adam Złobek o rozebraną chałupę; 4) ks. Bakałarz [Wawrzyniec Szafrański] vs Tomasz Korbanowski (nakaz oddania 3 złp i więzienie); 5) Marcin Sitarski vs Wojciech Kogay (30 złp); 6) sesja 12 marca 1683 r. (św. Grzegorza Papieża): Wojciech Pużyński jako pełnomocnik Jana Łubienieckiego i Katarzyny żony Mikołaja Mularza protestuje przeciw testamentowi Anny Dubielowej (dok. na fol. 209v).",
     """[fol. 209r]
Actum Feria Quarta post Dnicam Invocavit prox[ima] Anno Dni 1683.
Inter Christophorum Przybył [Przyłubę] Actorem Nomine et Mathiam, Albertum et Stan[islaum] Czernikowie Citat[os].
W sprawie o krowę i testament między Andrzejem Czernikiem a braćmi Maciejem, Wojciechem i Stanisławem sąd udziela dylacyi na zgodę.

Inter Perfidum Iudaeum Abus Gąsiorek Actorem et Hnstum Martinum Biernatek Citatum.
Nakaz oddania długu według dekretu bez zwłoki.

Inter Sobestiani Grzybowa [Gzibowa?] Viduam Actricem et Hnstum Adamum Złobek Citatum.
W sprawie o chałupę rozebraną sąd daje dylacyą do zgody przyjacielskiej.

Inter Rndum Dnum Bakalarz [Wawrzyńca Szafrańskiego] Actorem et Thomam Korbanowski Citatum.
Sąd nakazuje aby pozwany odsiedział w więzieniu i oddał złotych trzy (zł 3) Aktorowi.

Inter Martinum Sitarski Actorem et Albertum Kogay Citatum.
Datur dilatio pozwanemu na dług złotych trzydzieści (30 złp).

Actum Feria Sexta in Festo S. Gregorii Papae prox[ima] Anno Dni 1683.
Hnstus Albertus Pużyński [Płużyński?] Plenipotens ex parte Ioannis Łubieniecki [Luboniecki?] et Catharinae uxoris Nicolai Mularz protestatur contra testamentum olim Hnstae Annae Dubielowa..."""),

    (416, "fol. 209v (209v)", "1683",
     "Dokończenie protestacji W. Pużyńskiego przeciw testamentowi Anny Dubielowej; ks. Jan Rogalowski vs Grzegorz Sielski i Dorota; Adam Złobek vs sukcesorowie Kudreliki i Krzysztof Przyłuba; manifestacja Stanisława Pionika vs Maciej Młynarczyk; sprawa spadkowa po Biernackiej",
     "Wojciech Pużyński, Anna Dubielowa, Michał Dubiel, ks. Jan Rogalowski, Grzegorz Sielski [?], Dorota, Adam Złobek, Krzysztof Przyłuba [Przybył?], Stanisław Peonik [Pionik], Maciej Młynarczyk, Marcin Bednarczyk [?], Grażyna [?] Biernacka (zmarła)",
     "20 złp",
     "Pięć wpisów na fol. 209v: 1) dokończenie protestacji Wojciecha Pużyńskiego przeciw testamentowi Anny Dubielowej (mowa o 20 złp i rzeczach bez inwentarza); 2) łacińska dylacja w sprawie ks. Jana Rogalowskiego vs Grzegorza Sielskiego [?] i Doroty; 3) Adam Złobek vs sukcesorowie Kudreliki i Krzysztof Przyłuba; 4) manifestacja Stanisława Peonika [Pionika] w imieniu żony przeciw Maciejowi Młynarczykowi o kawałek roli; 5) sprawa spadkowa po zmarłej Biernackiej.",
     """[fol. 209v]
[...] także złotych dwadzieścia pozostałych po nieboszczyku Michale Dubielu i inne rzeczy bez inwentarza pozostałe, o co pełnomocnik wnosi protestacyą.

Inter Rndum Ioannem Rogalowski Actorem et Hnstos Gregorium Sielski [?] et Dorotheam Consort[em] Cit[atos].
In termino hodierno [...] datur dilatio ad replicandum pro Feria Secunda Sitientes.

Inter Hnstum Adamum Złobek Actorem et Successores olim Kudreliki et Christophorum Przybył [Przyłubę] Cit[atos].
Pozwolona jest dylacya stronie pozwanej do dwóch niedziel.

Manifestatio Hnsti Stanislai Peonik [Pionik] nomine Consortis suae Contra Hnstum Mathiam Młynarczyk.
Stanisław Peonik imieniem żony oświadczał się przeciw Maciejowi Młynarczykowi o zabranie kawałka roli z bliskości łąki.

Inter eosdem Actores et Martinum Bednarczyk [?] Cit[atum].
Dana dylacya na złożenie zgody przyjacielskiej po nieboszczce Biernackiej."""),

    (417, "fol. 210r (210)", "1683",
     "Dokończenie sprawy spadkowej po Biernackiej (50 złp); prowizor szpitala vs Cwieczkowie o wyderkaf; sesja 15 marca 1683 r. (po Reminiscere): Krzysztof Przyłuba vs Kazimierz Pąskowski (8 złp); ks. J. Rogalowski vs Siadkowski; Stanisław Pastuszka vs Wojciech Jardek o groch",
     "Biernacka (zmarła), prowizor szpitala, Cwieczkowie, Krzysztof Przyłuba [Przybył?], Kazimierz Pąskowski [Paskowski?], Mikołaj Mularz, ks. Jan Rogalowski, Siadkowski, Stanisław Pastuszka, Wojciech Jardek [Jardejko?]",
     "50 złp, 8 złp, 1,5 korca grochu",
     "Pięć wpisów na fol. 210r: 1) dokończenie sprawy spadkowej po Biernackiej (komplanacja i 50 złp); 2) prowizor szpitala przeciw Cwieczkom o czynsz wyderkafowy; 3) sesja 15 marca 1683 r.: wyrok dla Krzysztofa Przyłuby (opiekuna Kudrelów) przeciw Kazimierzowi Pąskowskiemu o 8 złp; 4) limitacja w sprawie ks. Jana Rogalowskiego; 5) Stanisław Pastuszka vs Wojciech Jardek o spasienie grochu przez świnie (nakaz oddania półtora korca grochu).",
     """[fol. 210r]
[...] według komplanacyi przyjacielskiej należy złotych pięćdziesiąt (50 złp) z tych wszystkich dóbr i inwentarza.

Inter Provisorem Hospitalis Actorem et Cwierczowie [Cwieczkowie] Citatos.
W sprawie o wyderkaf przez prowizora szpitalnego oskarżonej dylacya do sądu przyszłego.

Actum Feria Secunda post Dnicam Reminiscere prox[ima] Anno Dni 1683.
Inter Christophorum Przybył [Przyłubę] Tutorem Kudrelow et Casim[irum] Pąskowski [Paskowski?] Citat[um] Decretum.
W sprawie o nieoddanie złotych ośmiu za gruszki/grunty kupione od Mikołaja Mularza, Sąd nakazuje pozwanemu oddać złotych 8 opiekunowi.

In Causa Rndi Dni Ioannis Rogalowski Actori[s] et Contra Hnstos Siadkowski [...] facta est limitatio ad Dominum Advocatum.

Inter Hnstum Stanislaum Pastuszka Actorem et Albertum Jardek [Jardejko?] Citatum.
Ponieważ się pokazało z inkwizycyi, iż świnie pozwanego spasły groch Aktorowy, Sąd nakazuje oddać półtora korca grochu."""),

    (418, "fol. 210v (210v)", "1683",
     "Żyd Mendel vs Tomasz Pazikiewic (12 złp za skóry baranie); Stanisław Dębik vs Maciej Szafranek o kwaterę roli; Wojciech Tuszyński vs Mikołaj Mularz (100 złp i 50 złp); protestacja i obdukcja ran Wojciecha Kominkowica przeciw tkaczowi Stanisławowi Reszce",
     "Mendel (Żyd), Tomasz Pazikiewic, Stanisław Dębik, Maciej Szafranek, Wojciech Tuszyński, Mikołaj Mularz [Skulator], Wojciech Kominkowic, Stanisław Reszka (tkacz), Bar [?] (Żyd)",
     "12 złp, 100 złp, 50 złp, 3 złp",
     "Cztery wpisy na fol. 210v: 1) Żyd Mendel vs Tomasz Pazikiewic o 12 złp za skóry baranie; 2) Stanisław Dębik z żoną vs Maciej Szafranek o kwaterę roli sprzedaną Siadzikowi; 3) Wojciech Tuszyński vs Mikołaj Mularz o 100 złp na placu i 50 złp na domu; 4) protestacja i obdukcja ran Wojciecha Kominkowica przeciwko tkaczowi Stanisławowi Reszce o pobicie w sieni u Żyda Bara [?] (rany ucha, wargi i czoła oraz strata 3 złp z woreczka).",
     """[fol. 210v]
Inter Perfidum Iudaeum Mendel Actorem et Hnstum Thomam Pazikiewic Citatum.
Przełożył Aktor skargę na pozwanego o złotych dwanaście (zł 12) za skóry baranie; sąd daje dylacyą na obrachunek.

Inter Stanislaum Dębik et Consortem eius Actores et Hnstum Mathiam Szafranek Citatum.
Przełożyli Aktorowie skargę na pozwanego iż kwaterę roli sprzedał Siadzikowi należącą do nich; dylacya do tygodnia.

Inter Albertum Tuszyński Actorem et Hnstum Nicolaum Skulator [Mularz] Citatum.
W sprawie o złotych sto (100 złp) na placu i złotych pięćdziesiąt (50 złp) na domu.

Protestatur Hnstus Albertus Kominkowic Civis Crasn[icensis] Contra Hnstum Stanislaum Reszka Textor[em].
Uczciwy Wojciech Kominkowic protestował się przeciwko Stanisławowi Reszce tkaczowi, iż go u niewiernego Żyda Bara [?] napadł w sieni i pobił w głowę i piersi; obdukcya ran: na uchu lewym drapanie krwawe, warga spuchnięta, na czole siniec, a przy tym zginęły 3 złp z woreczkiem."""),

    (419, "fol. 211r (211)", "1683",
     "Sesja 17 marca 1683 r.: Maciej Pełka vs Maciej Młynarczyk; Szymon Solecki vs Stanisław Reszka (50 złp); Jan Kielianek vs Grzegorz Siadzik; wdowa Zaydowa vs Tomasz Złobik (28 złp); Żyd Mendel vs Tomasz Pazikiewic (12 złp); bracia Pionikowie o podział dóbr na Podlesiu",
     "Maciej Pełka, Maciej Młynarczyk, Szymon Solecki, Wojciech Solecki [?], Stanisław Reszka, Jan Kielianek, Grzegorz Siadzik, Zaydowa [Sadowa?] (wdowa), Stanisław Zayd [?] (zmarły), Tomasz Złobik [Złebik?], Mendel (Żyd), Tomasz Pazikiewic, Pionikowie (bracia rodzeni)",
     "50 złp, 28 złp, 12 złp",
     "Sesja w środę 17 marca 1683 r. na fol. 211r: 1) Maciej Pełka vs Maciej Młynarczyk (uwolnienie z mieszkania/komornego); 2) Szymon Solecki w imieniu ojca przeciw Stanisławowi Reszce o pobicie w gospodzie i utratę 50 złp z woreczka; 3) Jan Kielianek vs Grzegorz Siadzik; 4) wdowa Zaydowa vs Tomasz Złobik o 28 złp długu (nakaz przysięgi); 5) Żyd Mendel vs Tomasz Pazikiewic o 12 złp; 6) bracia Pionikowie z siostrą o podział dóbr na Podlesiu.",
     """[fol. 211r]
Actum Feria 4ta post Dnicam Reminiscere [Quadragesimae] Anno Dni 1683.
Inter Mathiam Pełka Actorem et Mathiam Młynarczyk Citatum.
Ponieważ się pokazało że Aktor nie chciał mieszkania i uwolnił pozwanego od domostwa, sąd zwalnia pozwanego.

Inter Simonem Solecki nomine Parentis sui Actorem et Stanislaum Reszka Citatum.
Przełożył skargę Szymon Solecki imieniem ojca swego Wojciecha [?] na Stanisława Reszkę o pobicie w gospodzie, gdzie zginął woreczek i złotych pięćdziesiąt (50 złp); dylacya na inkwizycyą do poniedziałku.

Inter Ioannem Kielianek Actorem et Gregorium Siadzik Citatum.
Dylacya do poniedziałku na okazanie dekretu.

Inter Viduam Zaydowa [Sadowa?] Actricem et Thomam Złebik [Złobik] Citatum.
W sprawie o dawny dług złotych 28 po niegd. Stanisławie Zaydowie [?], pozwany ma przysiądz iż niewinien.

Inter Perfidum Iudaeum Mendel Actorem et Thomam Pazikiewic Citatum.
W sprawie o złotych dwanaście (12 złp) sąd odsyła strony do poniedziałku.

Inter Pionikowie Fratres Germanos Actores et Consortes.
Bracia rodzeni Pionikowie i siostra Pionikówna o podział dóbr po rodzicach na Podlesiu mają złożyć inwentarz."""),

    (420, "fol. 211v (211v)", "1683",
     "Dekret działowy między Maciejem Biernatkiem a siostrą rodzoną Jadwigą Biernatkową (żoną Stanisława Dańka) po rodzicach Adamie Biernatku i Elżbiecie Szafrankowej (spłata 30 złp w dwóch ratach po 15 złp i krowa albo 18 złp)",
     "Maciej Biernatek, Jadwiga Biernatkowa [Dańkowa], Stanisław Danek [Danik?], Adam Biernatek (zmarły ojciec), Elżbieta Szafrankowa (zmarła matka)",
     "30 złp (2 raty po 15 złp), 18 złp",
     "Obszerny dekret działowy na fol. 211v między Maciejem Biernatkiem a jego siostrą rodzoną Jadwigą (małżonką Stanisława Dańka) po zmarłych rodzicach Adamie Biernatku i Elżbiecie Szafrankowej: sąd przyznaje ćwierć roli Maciejowi z obowiązkiem spłaty siostrze Jadwidze 30 złp w dwóch ratach po 15 złp oraz wydania krowy czarnej albo 18 złp (dok. na fol. 212r).",
     """[fol. 211v]
Inter Mathiam Biernatek et Hedvigim Sororem eius.
W sprawie o sukcesyą między Maciejem Biernatkiem a Jadwigą siostrą jego rodzoną, córką niegd. Adama Biernatka i Elżbiety Szafrankowej (małżonką Stanisława Dańka): Sąd niniejszy zważywszy pilnie propozycye stron obydwu o ćwierć roli na przedmieściu, przyznaje rolę Maciejowi Biernatkowi, nakazując aby spłacił siostrze swojej Jadwidze złotych trzydzieści (30 złp) w dwóch ratach po złotych 15, oraz wydał krowę albo za nią złotych 18..."""),

    (421, "fol. 212r (212)", "1683",
     "Dokończenie wyroku Biernatków (4 złp); Wojciech Tuszyński vs Marcin Stadnicki; Stanisław Kawrocki vs Jakub Wardęga; ks. Jan Rogalowski vs Grzegorz Sielski; sesja 20 marca 1683 r.: wizja szkody na gruncie Tomasza Jajczyka przez wodę od Jana Smoczka",
     "Maciej Biernatek, Jadwiga Biernatkowa, Wojciech Tuszyński, Marcin Stadnicki, Stanisław Kawrocki, Jakub Wardęga, Zygmunt Gromadzki [?], ks. Jan Rogalowski, Grzegorz Sielski, Tomasz Jajczyk, Paweł Norkowski (ławnik), Jan Smoczek",
     "4 złp, 10 złp [?]",
     "Pięć wpisów na fol. 212r: 1) dokończenie dekretu Biernatków (dodatkowe 4 złp); 2) Wojciech Tuszyński vs Marcin Stadnicki o zapis testamentowy matki (10 złp?); 3) Stanisław Kawrocki vs Jakub Wardęga o zabranie koni (dylacja do środy z Zygmuntem Gromadzkim); 4) łacińska dylacja w sprawie ks. Jana Rogalowskiego vs Grzegorza Sielskiego; 5) sesja sobotnia 20 marca 1683 r.: wizja szkody na gruncie Tomasza Jajczyka (ławnik Paweł Norkowski) z powodu puszczenia wody przez Jana Smoczka.",
     """[fol. 212r]
[...] oraz powinien oddać te złotych cztery (zł 4) do rąk Aktorki. Decretum ab utraque parte susceptum.

Inter Albertum Tuszyński Actorem et Martinum Stadnicki Citatum.
Ponieważ nieboszczka matka Aktorowa legowała testamentem aby po jej śmierci dać do bractwa św. Marcina złotych dziesięć [?], pozwany ma oddać należność Aktorowi.

Inter Stanislaum Kawrocki Actorem et Iacobum Wardęga Citatum.
W sprawie o zabranie koni bez żadnego prawa, sąd daje dylacyą do środy z Zygmuntem Gromadzkim [?].

Inter Rndum Ioannem Rogalowski Actorem et Hnstum Gregorium Sielski et Consortem Citatos.
In termino hodierno [...] decernit eiusmodi replicando Ioanni Rogalowski.

Actum die Sabbati ante Dnicam Oculi [Misericordia] Anno 1683.
Visio damni in fundo Thomae Jajczyk.
Na instancyą Tomasza Jajczyka delegowany Paweł Norkowski ławnik z pisarzem na grunt i ogród jego, gdzie przez Jana Smoczka woda z pól puszczona zalała ogród i zagonki."""),

    (422, "fol. 212v (212v)", "1683",
     "Sesja 20 marca 1683 r.: protestacja Tomasza Jajczyka vs Jan Smoczek; sesja 22 marca 1683 r. (po Oculi): Jan Kolarz vs Paweł Chudzik (20 złp); ks. Jan Rogalowski vs Grzegorz Sielski i Dorota; Elżbieta Szafrankowa żona Wojciecha Majowskiego vs Maciej Szafranek alias Mroczek",
     "Tomasz Jajczyk, Jan Smoczek, Paweł Norkowski (ławnik), Jan Kolarz [Kolas], Paweł Chudzik [Chudy], ks. Jan Rogalowski, Grzegorz Sielski, Dorota, Elżbieta Szafrankowa, Wojciech Majowski [?], Maciej Szafranek alias Mroczek, Tomasz Szafranek (zmarły), Stanisław Dębik (pełnomocnik)",
     "20 złp",
     "Wpisy na fol. 212v: 1) protestacja Tomasza Jajczyka (20 marca 1683 r.) przeciw Janowi Smoczkowi o wpuszczenie wody gościńcowej na ogród; 2) sesja 22 marca 1683 r. (poniedziałek po Oculi): sprawa Jana Kolarza vs Pawła Chudzika o 20 złp; 3) limitacja łacińska w sprawie ks. Jana Rogalowskiego; 4) skarga Elżbiety Szafrankowej żony Wojciecha Majowskiego [?] (córki niegd. Tomasza Szafranka) przeciw Maciejowi Szafrankowi alias Mroczkowi o bezprawną sprzedaż bydła i kwatery roli (pełnomocnik Stanisław Dębik).",
     """[fol. 212v]
Actum die Sabbati ante Dnicam Oculi prox[ima] Anno Dni 1683.
Protestatur Hnstus Thomas Jajczyk Contra Ioannem Smoczek.
O to, iż na grunt protestanta obrócił wodę gościńcową; delegowany Paweł Norkowski z pisarzem opisali szkodę w ogrodzie i zagonkach.

Actum Feria Secunda post Dnicam Oculi Quadragesimalem [1683].
Inter Labor[iosum] Ioannem Kolarz [Kolas] Actorem et Paulum Chudzik [Chudy] Citat[um].
W sprawie o oddanie pieniędzy złotych dwadzieścia (20 złp) sąd nakazuje zapłatę bez zwłoki.

Inter Rndum Ioannem Rogalowski Actorem et Hnstos Gregorium Sielski et Dorotheam Coniuges. [dylacja łacińska]

Inter Elisabeth Szafrankowa Alberti Consort[em] Maiowski [?].
Przytoczyła się skarga na Macieja Szafranka alias Mroczka od Elżbiety małżonki Wojciecha Majowskiego, córki niegd. Tomasza Szafranka, iż bezprawnie sprzedał bydło i kwaterę roli; prosi dylacyi na pełnomocnictwo Stanisława Dębika."""),

    (423, "fol. 213r (213)", "1683",
     "Sesja 24 marca 1683 r.: kontumacja Jakuba Wardęgi (inst. Stanisława Kawrockiego); Wojciech Tuszyński vs Mikołaj Mularz o 150 złp na kamienicy i 100 złp na placu (uznanie nieważności testamentu); Żyd Bakalarz [?] vs Mikołaj Mularz",
     "Jakub Wardęga, Stanisław Kawrocki, Wojciech Tuszyński, Mikołaj Mularz, Bakalarz [?] (Żyd)",
     "150 złp, 100 złp",
     "Sesja w środę przed Zwiastowaniem NMP 1683 r. (24 marca) na fol. 213r: 1) kontumacja Jakuba Wardęgi z instancji Stanisława Kawrockiego; 2) wyrok w sprawie Wojciecha Tuszyńskiego przeciw Mikołajowi Mularzowi o zapis testamentowy 150 złp na kamienicy i 100 złp na placu — sąd uznaje testament za nieważny i utrzymuje kupno; 3) nagłówek sprawy Żyda Bakalarza [?] przeciw Mikołajowi Mularzowi.",
     """[fol. 213r]
Actum Feria Quarta ante Festum Annuntiationis Gloriosissimae V. Mariae [1683].
Contumax Iacobus Wardęga Ex Instantia Dni Stanislai Kawrocki.
Zapisano niestawiennictwo Jakuba Wardęgi z instancji Stanisława Kawrockiego.

Inter Albertum Tuszyński Actorem et Nicolaum Mularz Citatum.
Na terminie dzisiejszym strona powodowa wniosła skargę o zapis testamentowy nieboszczki matki na złotych 150 na kamienicy i złotych 100 na placu; Sąd niniejszy zważywszy że ten testament jest nieważny, utrzymuje kupno w mocy.

Inter Perfidum Iudaeum Bakalarz [?] Actorem et Nicolaum [Mularza] Citatum. [nagłówek sprawy]"""),

    (424, "fol. 213v (213v)", "1683",
     "Krzysztof Przyłuba vs Kazimierz Pąskowski (8 złp); Stanisław Dębik i Jadwiga vs Maciej Mroczek Szafranek; Wawrzyniec Kielianek vs Grzegorz Siadzik; obszerny dekret działowy rodziny Peoników po zmarłym Andrzeju Peoniku",
     "Krzysztof Przyłuba [Przybył?], Kazimierz Pąskowski [Baszkowski?], Stanisław Dębik, Jadwiga Dębikowa, Maciej Szafranek alias Mroczek, Tomasz Szafranek (zmarły), Wawrzyniec Kielianek, Grzegorz Siadzik, Andrzej Peonik (zmarły), Anna Komiórna [?] (1. żona), Maciej Peonik (syn), Stanisław Peonik (syn), Wojciech Peonik (syn), Anna Peonikówna (córka)",
     "8 złp",
     "Cztery wpisy na fol. 213v: 1) nakaz oddania 8 złp Krzysztofowi Przyłubie przez Kazimierza Pąskowskiego [Baszkowskiego?]; 2) Stanisław Dębik z żoną Jadwigą vs Maciej Mroczek Szafranek o dwa zagony po niegd. Tomaszu Szafranku; 3) Wawrzyniec Kielianek vs Grzegorz Siadzik o szacunek ćwierci roli; 4) początek obszernego dekretu działowego między spadkobiercami zmarłego Andrzeja Peonika (syn Maciej z pierwszego małżeństwa z Anną Komiórną oraz dzieci z drugiego małżeństwa: Stanisław, Wojciech i Anna Peonikówna; dok. na fol. 214r).",
     """[fol. 213v]
Inter Christophorum Przybył [Przyłubę] Actorem et Casimirum Pąskowski [Baszkowski?] Citatum.
Decretum est ut in terminis aby oddał złotych osm (zł 8) z terminu przeszłego.

Inter Stanislaum Dębik et Hedvigim Consort[em] Actores et Mathiam Mroczek Szafranek Citat[um].
W sprawie o kwaterę roli po niegd. Tomaszu Szafranku, gdzie Dębik jako pełnomocnik występuje, sąd daje dylacyą do poniedziałku na dowiedzenie świadectwem.

Inter Laurentium Kielianek Actorem et Gregorium Siadzik Citatum.
W sprawie o niezapłacenie szacunku ćwierci roli, sąd nakazuje stawić świadków taksatorów.

Inter Successores Mathiae Peonik Primi Vori Consortes olim Andream Peonik et Stanislaum, Albertum et Annam Sororem eor[um] Secundi Vori Consortis Decretum.
W sprawie między sukcesorami nieboszczyka Jędrzeja [Andrzeja] Peonika mieszczanina kraśnickiego z pierwszej żony Anny Komiórnej [?] spłodzonego Macieja Peonika a dziećmi z drugiej żony Stanisławem, Wojciechem i Anną o podział ćwierci roli i dobytku..."""),

    (425, "fol. 214r (214)", "1683",
     "Dokończenie dekretu rodziny Peoników (spłata po 40 złp dla braci i krowa dla Anny); sesja 29 marca 1683 r.: Maryna Kowalikówna vs Jędrzej Kowalik; Stanisław Kawrocki vs Jakub Wardęga (12 złp, St. Cieszkowic, W. Wardęga); areszt Wojciecha Chrzanowskiego z Podlesia; notatka o ławniku W. Kanaszkowicu",
     "Maciej Peonik, Stanisław Peonik, Wojciech Peonik, Anna Peonikówna, Maryna Kowalikówna, Grzegorz Kowalik (zmarły), Andrzej Kowalik, Stanisław Kawrocki, Jakub Wardęga, Stanisław Cieszkowic, Wawrzyniec Wardęga, Wojciech Chrzanowski (z Podlesia / Siedlisk?), Szpadyka [?] (zmarły), P. Pawłowski [?], Wojciech Kanaszkowic (ławnik), Wawrzyniec Chrzanowski [?]",
     "40 złp, 12 złp, 8 złp",
     "Wpisy na fol. 214r: 1) dokończenie dekretu działowego Peoników (Maciej ma spłacić braciom Stanisławowi i Wojciechowi po 40 złp oraz wydać siostrze Annie krowę i wyprawę); 2) sesja w poniedziałek po Zwiastowaniu NMP 1683 r. (29 marca): Maryna Kowalikówna (córka niegd. Grzegorza Kowalika) vs Jędrzej Kowalik o kwaterę roli; 3) skazanie Jakuba Wardęgi na więzienie w sprawie Stanisława Kawrockiego oraz zeznania St. Cieszkowica i Wawrzyńca Wardęgi o 12 złp; 4) areszt Wojciecha Chrzanowskiego na domu po zmarłym Szpadyce; 5) notatka o egzekucji 8 złp przy udziale ławnika Wojciecha Kanaszkowica.",
     """[fol. 214r]
[...] dlatego aby Maciej Peonik z pierwszego małżeństwa najstarszy miał część roli, a spłacił braciom swym Stanisławowi i Wojciechowi po złotych czterdzieści (40 złp) oraz siostrze Annie wydał krowę i wyprawę.

Actum Feria Secunda post Festum Annuntiationis B.M.V. prox[ima] Anno Dni 1683.
Inter Marinam Kowalikowna Actricem olim Gregorii Kowalik et Andream Kowalik Citatum.
W sprawie o sukcesyą po niegd. Grzegorzu Kowaliku o kwaterę roli przeciw Jędrzejowi Kowalikowi, dylacya do dwóch niedziel.

Inter Dnum Stanislaum Kawrocki Actorem et Iacobum Wardęga Citatum.
Ponieważ pozwany nie stanął na termin zawity w sprawie o klacz, sąd skazuje go na więzienie i nakłady; nadto Aktor protestuje o 12 złp zabranych.
1. Testis: Stanisław Cieszkowic zeznał o tym, jak Wardęga mówił Kawrockiemu o 12 złp.
2dus Testis: Wawrzyniec Wardęga zeznał zgodnie z pierwszym świadkiem.

Laboriosus Albertus Chrzanowski de Villa Podlesie [Siedliska?] Primum Arestum posuit super Domum Successorum olim Szpadyki [?].

Sławetni P.P. Pawłowski [?] i Wojciech Kanaszkowic ławnik kraśnicki z ramienia wójta odnotowali egzekucyą złotych ośmiu (8 złp) z instancyi Wawrzyńca Chrzanowskiego [?].""")
]

cat_map = {
    401: "Obdukcja Ran (1683 r.)",
    402: "Inkwizycja / Manifestacja",
    403: "Inkwizycja Świadków",
    404: "Rezygnacja Gruntowa (100 złp)",
    405: "Rezygnacja Placu w Rynku (110 złp)",
    406: "Zeznania / Submisja / Kontumacja",
    407: "Dekret / Dylacja / Kontumacja",
    408: "Więzienie / Inkwizycja / Spór o Plac",
    409: "Manifestacja / Obdukcja Ran",
    410: "Testament Anny Dubielowej (100 złp)",
    411: "Testament Anny Dubielowej (Oficjalny)",
    412: "Manifestacja (Goraj) / Rezygnacja (36 złp)",
    413: "Dekret / Zeznania Świadków",
    414: "Spór Sukcesyjny / Fideiussio",
    415: "Dekrety / Protestacja Przeciw Testamentowi",
    416: "Protestacja / Spadek / Manifestacja",
    417: "Wyderkaf Szpitalny / Dekret (8 złp)",
    418: "Dług / Obdukcja Ran Kominkowica",
    419: "Dekrety / Podział Dóbr Pioników",
    420: "Dekret Działowy Biernatków (30 złp)",
    421: "Dekret / Wizja Szkody (Jajczyk)",
    422: "Protestacja / Dług / Spadek Szafranków",
    423: "Kontumacja / Nieważność Testamentu",
    424: "Dekret Działowy Peoników",
    425: "Dekret Peoników / Zeznania / Areszt"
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

with open("main_data_j21_part17.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part17.json: {len(main_data)} skanow.")
