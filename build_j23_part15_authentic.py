import json

with open("main_data_j23_part14.json", "r", encoding="utf-8") as f:
    data = json.load(f)

assert len(data) == 350, f"Oczekiwano 350 rekordów, jest {len(data)}"

new_records = [
    {
        "nr_skanu": 351,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 176v",
        "data_rok": "1669",
        "data_szczegolowa": "IX 1669 (post S. Matthaei)",
        "kategoria": "Zeznania świadków w sprawie Żyda Barana przeciw Marcinowi Sitarskiemu",
        "osoby_i_podmioty": "Baran (Żyd); Marcin Sitarski; Wojciech Młodowski [Młodecki?]; Wojciech Kudrelik [Kuderlik?]; Bartłomiej Kałdas; Wojciech Kuropatnik",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Zeznania świadków w sprawie Żyda Barana przeciw sławetnemu Marcinowi Sitarskiemu o pobicie i odebranie koni koło łąki (świadkowie: Wojciech Młodowski [Młodecki?], Wojciech Kudrelik [Kuderlik?], Bartłomiej Kałdas oraz Wojciech Kuropatnik; dylacja na dalszych świadków).",
        "transkrypcja": "Actum Fra 4ta post Festum S. Matthaei Apli pxae [1669].\nInter Infidum Judaeum Baran actorem et Famat. Martinum Sitarski Citatum.\nSkarżył się Aktor Żyd na pozwanego o pobicie y koni pozbawienie według zdania świadków. Pozwany... sprawiedliwością się bronił... Tandem Aktor stawił świadków przysiężnych: Naprzód Młodowski [lub Młodecki?], Woyciech Kudrelik [lub Kuderlik?], Bartłomiey Kałdas, którzy przysięgając pod przysięgą zeznali: iż przyszliśmy do sieni... Żyd Baran stał a konia na pastwisku... Pan Sitarski ostrygał Sitarski... na konia na łąkę, a ten Żydowi... biczem uderzył go... a skóra... 2dus Testis Woyciech Kuropatnik zeznał pod przysięgą... że siedział na łące... nie widział tylko słyszał kiedy Baran wołał... Tandem Aktor prosił o dalszą dylacyą na świadków...",
        "uwagi": "Ciąg dalszy sprawy Żyda Barana z Marcinem Sitarskim ze skanu #349.",
        "link_swa": "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990144"
    },
    {
        "nr_skanu": 352,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 177r (pag. 177)",
        "data_rok": "1669",
        "data_szczegolowa": "II–III 1669 (ante Purificationis / ante Judica)",
        "kategoria": "Elekcja Magistratu i Cechmistrzów Miasta Kraśnika (1669)",
        "osoby_i_podmioty": "Grzegorz Fox (rajca); Wojciech Kuczowic [Kuczewicz?] (rajca/burmistrz); Grzegorz Onackowic [Orackowic?] (rajca); Wojciech Szafrankowic (rajca/prokonsul); Ubald Janaszkowic (wójt); Paweł Słonkowski (ławnik); Paweł Baran (ławnik); Szymon Wiąckowic (ławnik/poborca); Michał Dubik (cechmistrz szewski); Wawrzyniec Żytkowic (cechmistrz krawiecki); Paweł Mątkowski (cechmistrz kowalski); Sebastian Bałusieński (cechmistrz kowalski); Jan Grymuza (poborca); Marcin Darycz [Darysz?] (poborca); Jakub Popowski [Sosowski?]",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1. Uroczysta elekcja władz miejskich Kraśnika z 1 II 1669 r. (ante Purificationis BMV): wybór rajców (Grzegorz Fox, Wojciech Kuczowic [Kuczewicz?], Grzegorz Onackowic [Orackowic?], Wojciech Szafrankowic), wójta (Ubald Janaszkowic), ławników (Paweł Słonkowski, Paweł Baran, Szymon Wiąckowic), cechmistrzów (kuśnierze: Wojciech Kuczowic; szewcy: Michał Dubik; krawcy: Wawrzyniec Żytkowic; kowale: Paweł Mątkowski i Sebastian Bałusieński) oraz poborców (Jan Grymuza, Marcin Darycz [Darysz?], Szymon Wiąckowic). 2. Przekazanie urzędu prokonsulata od Wojciecha Kuczowica Wojciechowi Szafrankowicowi wraz ze skarbem miejskim. 3. Zeznanie Wawrzyńca Żytkowica o zastawie z Jakubem Popowskim [Sosowskim?].",
        "transkrypcja": "Actum Feria 6ta 1669. Electio Magistratus Feria 6ta Ante Festum Purificationis B. Mariae V. pxae A. 1669 [1 II 1669].\n1. In primis ex Beneplacito... Consules Residentes Famati Gregorius Fox et Famatus Albertus Kuczowic [lub Kuczewicz?], Advocatus cum Scabinis lateri eius assidentibus... Consules Residentes: Gregorius Onackowic [lub Orackowic?], quartus Consul Residen. Albertus Szafrankowic. In Advocatum et Judicem Ord. Jurat. Crasn.: Ubaldus Janaszkowic... Scabini antiqui: Paulus Słonkowski, Paulus Baran, Simon Wiąckowic... Jurati Crasn. elegerunt et constituerunt: Pellionum: Famatus Albertus Kuczowic Consul Crasn.; Sutorum: Famatus Michael Dubik; Sartorum: Hon. Laurentius Żytkowic; Fabrorum: Hon. Paulus Mątkowski et Hon. Sebastianus Bałusieński. In Exactores ad Rationes publicas: Honesti Joannes Grymuza et Martinus Darycz [lub Darysz?]... Exactor Proventuum Civitatis Crasn. Hon. Simon Wiąckowic. Absoluta itaque Electione Famatus Dnus Albertus Kuczowic offm Proconsulatus una cum Thesauro Reipublicae suscepit.\n2. Actum Crasnicij coram Offo Composito... Feria Quinta ante Dnicam Judica Quadragesimalem pxa Anno Dni 1669: Relatio Proconsulatus a Fto Alberto Kuczowic ad Ftum Albertum Szafrankowic in praesenti Obligatione... Thesauris Civitatis... Exactores Joannes Grymuza et Martinus Darycz [lub Darysz?] ab offo approbati sunt.\n3. Actum Crasnicij coram Offo Consulari Fa Sexta ante Dnicam Judica: Wawrzyniec Żytkowic... zeznał i przyznał przed urzędem Jakuba Popowskiego [lub Sosowskiego?]... [ciąg dalszy na fol. 177v].",
        "uwagi": "Kluczowa karta ustrojowa Jednostki 23: pełny skład magistratu i cechów kraśnickich na rok 1669.",
        "link_swa": "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990144"
    },
    {
        "nr_skanu": 353,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 177v",
        "data_rok": "1669",
        "data_szczegolowa": "III–IV 1669 (post Judica / ante Palmarum)",
        "kategoria": "Manifestacja szlachcica o zastaw u Żyda Kopla i wyroki konsularne",
        "osoby_i_podmioty": "Bartosz; Wojciech Socha; Maciej Doryk [Dożyk?]; Stanisław Leśniewski; Kopel (Żyd); ks. Antoni Dzierżacki [Dzierżanowski?]; Marcin [NN]; Wojciech Wilczek",
        "kwoty_podatki": "4 złp 20 gr (dług Wilczka konwentowi)",
        "opis_pozycji": "1. Dokończenie wpisu o zastawie na Suchyni (wzmianka o Bartoszu). 2. Wyrok w sprawie Wojciecha Sochy przeciw Maciejowi Dorykowi [Dożykowi?] o służbę roczną. 3. Manifestacja szlachetnego Stanisława Leśniewskiego przeciw Żydowi Koplowi o wykup zastawu. 4. Sprawa ks. Antoniego Dzierżackiego [Dzierżanowskiego?] przeciw Marcinowi oraz wyrok nakazujący Wojciechowi Wilczkowi zapłatę 4 złp 20 gr konwentowi.",
        "transkrypcja": "1. [Dokończenie z fol. 177r:] ...Mieszczanina Kraśnickiego na Suchyni zastawa... Bartosza...\n2. Actum Crasn. Coram Offo Consulari Feria 2da post Dnicam Judica pxma A. 1669: Inter H. Albertum Socha Actorem et Mathiam Doryk [lub Dożyk?] Citatum: Ex Decreto... ponieważ pozwany służbę roczną u Aktora opuścił... nakazuie aby dosłużył do roku.\n3. Actum Crasnicii coram Offo Consulari Feria Quarta Ante Dnicam Palmarum pxa A. 1669: Generosus Dnus Stanislaus Leśniewski Manifestatus est contra Perfidum Judaeum Kopel Incolam Crasnicen.: przed urzędem oblicznie... iż gdy zastaw swój wykupić chce, a Żyd Kopel trudności czyni... manifestuje się.\n4. Actum Crasnicij coram Offo Consulari Feria Quinta ante Palmarum pxa A. 1669: Inter Rdum Ptrem Antonium Dzierżacki [lub Dzierżanowski?] Actorem et Martinum [N.N.]... Item Inter Rdum Ptrem Antonium Dzierżacki et Albertum Wilczek Citatum: Ex Decreto... nakazano iest, aby Wilczek fl. 4 gr 20 [4 złp 20 gr] Konwentowi oddał.",
        "uwagi": "Kontakty szlachty (Stanisław Leśniewski) z kraśnickim kredytem żydowskim.",
        "link_swa": "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990144"
    },
    {
        "nr_skanu": 354,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 178r (pag. 178)",
        "data_rok": "1669",
        "data_szczegolowa": "V 1669 (ante Ascensionis)",
        "kategoria": "Spór o targowe cechu kowalskiego i wyrok o zniewagę",
        "osoby_i_podmioty": "Szymon Wolexiacik [Wolesiak?]; Wawrzyniec Kowalikiewicz [Kowalik?]; Stanisław Nawrocki (instygator); Cechmistrzowie kowalscy; Wawrzyniec Kowalczyk; Marcin Bałusieński; Wawrzyniec Grymuza; Stanisław Dzierżanowski",
        "kwoty_podatki": "10 grzywien (na naprawę ratusza); 3 gr (targowe od garncarzy)",
        "opis_pozycji": "1. Wyrok w sprawie Szymona Wolexiacika [Wolesiaka?] przeciw Wawrzyńcowi Kowalikiewiczowi o zniewagę słowną (kara 3 dni więzienia, przeproszenie przy 4 osobach i 10 grzywien na naprawę ratusza). 2. Sprawa instygatora urzędu Stanisława Nawrockiego przeciw cechmistrzom kowalskim o nieprawne pobieranie od garncarzy po 3 grosze targowego na jarmarku (dylacja na okazanie przywileju). 3. Zapis poręczycieli (Marcin Bałusieński, Wawrzyniec Grymuza, Stanisław Dzierżanowski) za Wawrzyńca Kowalczyka.",
        "transkrypcja": "Actum Feria 6ta ante Festum Ascensionis Chsti pxma AD 1669.\n1. Inter Simonem Wolexiacik [lub Wolesiak?] Actorem et Laurentium Kowalikiewicz success. Crasn. Citatum: Skarżył się Aktor na pozwanego o zelżywe słowa y obmowę słowną... Sąd nakazuje przeprosić Aktora przed białogłowami y czterema osobami... nadto 3 dni więzienia y grzywien dziesięć [10 grzywien], które się mają obrócić na naprawę ratusza.\n2. Inter Stanislaum Nawrocki Instigatore Offi Actorem et Cechmagistros Contubernij Fabrorum Citatos: W sprawie y skardze przez Instygatora podaney przeciwko pozwanym o nieprawne zbieranie targowego y jarmarcznego. Dana iest dillatia do poniedziałku na pokazanie przywileiu ieżeli od garncarzów po groszy trzy [3 gr] brać mogą w jarmark.\n3. Actum Sabbatho... AD 1669. Fideiussores pro Malefico Laurentio Kowalczyk [lub Kowalik?]: Panowie Marcin Bałusieński, Maciej [N.N.], Wawrzyniec Grymuza, Stanisław Dzierżanowski ręczą za niego... stawić się na każde żądanie sądu.",
        "uwagi": "Ważny spór kompetencyjny o przywilej cechu kowalskiego do pobierania targowego od garncarzy.",
        "link_swa": "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990144"
    },
    {
        "nr_skanu": 355,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 178v",
        "data_rok": "1669",
        "data_szczegolowa": "VII–15 VIII 1669 (post Visitationis / Assumptionis)",
        "kategoria": "Translacja burmistrzostwa i wilkierz o płacach żniwnych (10 gr/dzień)",
        "osoby_i_podmioty": "Wojciech Szafrankowic (burmistrz); Grzegorz Fox (burmistrz); Michał Dubik (instygator); Łukasz Baranowski (instygator)",
        "kwoty_podatki": "10 gr (płaca dzienna za żniwa); 30 grzywien (kara pospólstwu); 15 grzywien (kara sądowi)",
        "opis_pozycji": "1. Przekazanie rezydencji burmistrzowskiej po I kwartale od Wojciecha Szafrankowica sławetnemu Grzegorzowi Foxowi. 2. Uchwała (wilkierz) Burmistrza, Rady, Wójta, Ławników i Pospólstwa Miasta Kraśnika z 15 VIII 1669 r. regulująca maksymalną płacę za dzień pracy przy żniwach (10 groszy za dzień) z powodu potanienia zbóż; ustanowienie kary 30 grzywien pospólstwu i 15 grzywien sądowi za przekroczenie taksy oraz powołanie instygatorów Michała Dubika i Łukasza Baranowskiego.",
        "transkrypcja": "1. Actum Crasnicij in Offo Consulari Feria 4ta Post Visitationis Beatae Mariae Virginis pxa 1669. Translatio Residentiae Consulatus: Według zwyczaiu y praw Miasta Kraśnika po wyjściu pierwszego kwartału przez sławetnego Pana Woyciecha Szafrankowica z wszelkiemi przynależnościami... przypadła rezydencya na Sławetnego Pana Grzegorza Foxa, który szczęśliwie otrzymał.\n2. Actum Crasnicij coram Offo Fa 6ta ipso die festi Assumptionis Beatae Mariae Virginis [15 VIII] Anno Dni 1669 coram Consulari, Advocati et Scabin. Jurat. Crasn.: Burmistrz, Rayce y Woyt z Ławnikami Miasta Kraśnika tudzież też y zgromadzeni ludzie sławni Kraśniccy, przy tym Pospólstwo zgromadzili się do Pana Grzegorza Foxa Burmistrza na ten czas rezydującego... widząc iak wielkie drogości w robocie są, kiedy zboża potaniały, a robotnik mniejszą się kwotą kontentować nie chce... postanowili jednostaynemi głosy takową taksę: aby od dnia żniwa nie płacono więcey nad groszy dziesięć [10 gr] bez żadney obrazy... A kto by się ważył nad tę taksę więcej dać albo wziąć, ma przepadać winy grzywien trzydzieści [30 grzywien] Pospólstwu, zaś sądowi grzywien piętnaście [15 grzywien]... Do egzekucyi tego postanowienia wybrani są za Instygatorów sławetni Pan Michał Dubik y Pan Łukasz Baranowski.",
        "uwagi": "Unikatowy wilkierz miejski regulujący rynek pracy i maksymalne stawki najmu żniwnego w 1669 r.",
        "link_swa": "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990144"
    },
    {
        "nr_skanu": 356,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 179r (pag. 179)",
        "data_rok": "1669",
        "data_szczegolowa": "13 XII 1669 (ipso die S. Luciae)",
        "kategoria": "Proces kryminalny Grzegorza Bałajczyka i Michała Kozaka (kradzieże)",
        "osoby_i_podmioty": "Grzegorz Bałajczyk; Michał Kozak; Błażej Kołodziejczyk (ławnik); Piotr Kołodziej; Feliks (Żyd); Marcin Kudniczek [Rudniczek?]",
        "kwoty_podatki": "22 pary butów i 10 skór (Kołodziejczyk); 300 złp (Feliks)",
        "opis_pozycji": "Rozpoczęcie wielkiego procesu kryminalnego z 13 XII 1669 r. przeciwko Grzegorzowi Bałajczykowi i Michałowi Kozakowi o liczne włamania i kradzieże: 1. Ławnik Błażej Kołodziejczyk oskarża o wyłamanie sklepu i kradzież 22 par butów oraz 10 skór. 2. Piotr Kołodziej o kradzież kół wozowych ze szpitala. 3. Żyd Feliks o włamanie do domu i kradzież sukna i towaru na 300 złp. 4. Wzmianka o Marcinie Kudniczku [Rudniczku?] w drodze do Lublina/Urzędowa.",
        "transkrypcja": "Actum Crasnicii coram Judicio Composito Fa 6ta ipso die Festi S. Luciae Virginis et Martir. Anno Dni 1669 [13 XII 1669].\nActio contra Gregorium Bałajczyk et Michaelem Kozak inculpatos ratione furti proposita et alios complices coram per infra scriptos Actores.\n1. Naprzód Sławetny Błażej Kołodziejczyk Ławnik Przys. Kraśn. skarżył na oskarżonych o ukradzenie botów par dwadzieścia y dwie [22] y skór dziesięć [10], zadając iż Bałajczyk z synem swoim y z Michałem Kozakiem... wyłamali ze sklepu y wzięli.\n2. Actor Piotr Kołodziej... skarżył na tychże obwinionych, iż mu z szpitala ukradli kół dwie... y w Stróży sprzedali... na co dowód iest.\n3. Actor Feliks Judaeus skarżył się na tychże obwinionych iż mu w nocy do domu iego własnego weszli, sukna wiele z towarem wzięli... taksuiąc sobie szkody y straty na Złotych trzysta [300 złp].\n4. ...Marcin Kudniczek [lub Rudniczek?]... z Kraśnika do Urzędowa [lub Lublina?]... [ciąg dalszy na fol. 179v].",
        "uwagi": "Początek wielowątkowego procesu kryminalnego szajki Bałajczyka i Kozaka z grudnia 1669 r.",
        "link_swa": "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990144"
    },
    {
        "nr_skanu": 357,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 179v",
        "data_rok": "1669",
        "data_szczegolowa": "XII 1669",
        "kategoria": "Dalszy ciąg oskarżeń przeciw Grzegorzowi Bałajczykowi i Michałowi Kozakowi",
        "osoby_i_podmioty": "Grzegorz Bałajczyk; Michał Kozak; Jakub Mucha; Marek Kramarz [Krawiec?]; Moszek Kopel (Żyd); Jan Szada; Dawid Rzeźnik (Żyd)",
        "kwoty_podatki": "50 złp (Marek Kramarz); 15 złp (Jan Szada); 15 złp (Dawid Rzeźnik)",
        "opis_pozycji": "Kolejne akty oskarżenia przeciwko Grzegorzowi Bałajczykowi i Michałowi Kozakowi: 4. Jakub Mucha o kradzież miodu. 5. Marek Kramarz [Krawiec?] o dwa postawy sukna wartości ok. 50 złp. 6. Moszek Kopel o kradzież rzeczy w czasie nieobecności w domu. 7. Jan Szada o kradzież na 15 złp. 8. Dawid Rzeźnik o kradzież towaru i skór baranich wartości 15 złp.",
        "transkrypcja": "4. Czwarty Actor Jakub Mucha skarżył się o ukradzenie miodu... jako się przyznał.\n5. Piąty Actor Marek Kramarz [lub Krawiec?] skarżył się na tychże obwinionych o dwóch postawów sukna... szacunku pod złotych pięćdziesiąt [50 złp] mniey albo więcey.\n6. Szósty Actor Moszek Kopel skarżył się przeciwko temuż Bałajowi... o wybranie rzeczy ze sklepu... gdy w drodze był.\n7. Siódmy Actor Jan Szada skarżył się iż mu z komory... na złotych piętnaście [15 złp] ukradli.\n8. Ósmy Actor Dawid Rzeźnik skarżył się na tychże o skradzenie towaru y skór baranich na złotych piętnaście [15 złp].",
        "uwagi": "Kontynuacja zeznań poszkodowanych chrześcijan i Żydów w procesie z grudnia 1669 r.",
        "link_swa": "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990144"
    },
    {
        "nr_skanu": 358,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 180r (pag. 180)",
        "data_rok": "1669",
        "data_szczegolowa": "18 XII 1669 (ante S. Thomae)",
        "kategoria": "Proces Żyda Feliksa przeciw Marcinowi Kudniczkowi o srebrny pas",
        "osoby_i_podmioty": "Feliks (Żyd); Marcin Kudniczek [Rudniczek?]; Grzegorz Bałajczyk; Michał Kozak",
        "kwoty_podatki": "brak (srebrny pas)",
        "opis_pozycji": "Rozprawa z 18 XII 1669 r. z oskarżenia Żyda Feliksa przeciwko Marcinowi Kudniczkowi [Rudniczkowi?] o udział w szajce Grzegorza Bałajczyka i Michała Kozaka oraz przyjęcie skradzionego pasa srebrnego. Kudniczek zeznaje, że pas otrzymał od Bałaji na przechowanie i zaniósł do bednarza w Chrzanowie nie wiedząc o kradzieży.",
        "transkrypcja": "Actum Fra 4ta Coram Judicio Composito ante Festum S. Thomae Apli pxa [18 XII 1669].\nActio contra Martinum Kudniczek [lub Rudniczek?] furti accusatum per Infidum Juda Felix proposita acti actorem.\nSkargę swą Aktor przeciwko obwinionemu Marcinowi Kudniczkowi [lub Rudniczkowi?] przekładał, iż on związki z kompanią y towarzystwo z złodzieiami miał, a osobliwie z Bałajem y z Michałem Kozakiem... pas srebrny wziął... Sąd nakazuje aby obwiniony odpowiedział... Obwiniony odpowiedział iż nigdy żadnego towarzystwa z złodzieiami nie miał ani sam kradł, tylko pas ten od Bałaji wziął na przechowanie y zaniósł go do Chrzanowa do bednarza... nie wiedział że kradziony... [ciąg dalszy na fol. 180v].",
        "uwagi": "Wątek paserstwa i kontaktów między Kraśnikiem a Chrzanowem.",
        "link_swa": "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990144"
    },
    {
        "nr_skanu": 359,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "fol. 180v",
        "data_rok": "1669",
        "data_szczegolowa": "18–20 XII 1669",
        "kategoria": "Wyrok na Kudniczka oraz zeznania na torturach Bałajczyka i Kozaka",
        "osoby_i_podmioty": "Marcin Kudniczek [Rudniczek?]; Feliks (Żyd); Grzegorz Bałajczyk; Michał Kozak; Marek (Żyd); Bartosz Kępka",
        "kwoty_podatki": "10 grzywien (kara sądowi)",
        "opis_pozycji": "1. Dokończenie dekretu w sprawie Marcina Kudniczka [Rudniczka?]: nakaz złożenia przysięgi oczyszczającej, zwrotu pasa lub wartości brakującego srebra, zapłaty 10 grzywien sądowi oraz stawienia poręczycieli z Chrzanowa. 2. Protokół z 20 XII 1669 r. (in Vigilia S. Thomae) z zeznań Grzegorza Bałajczyka i Michała Kozaka podczas przesłuchania na torturach (wzmianki o sprzedaży sukna Żydowi Markowi z Kraśnika oraz Bartoszowi Kępce).",
        "transkrypcja": "1. [Dokończenie dekretu Kudniczka:] ...poradnie po tym bliższym do odprzysiężenia się przysięgą cielesną... jako żadnego porozumienia z złodzieiami nie miał... pas ma oddać a za brakujące srebro zapłacić... nadto Grzywien Dziesięć [10 grzywien] Sądowi odłożyć y poręczycieli z Chrzanowa stawić... Quod quidem Juramentum in facie Judicii praestitit.\n2. Actum Feria 6ta ante Festum S. Thomae in Vigilia S. Thomae Apli pxae A. 1669 [20 XII 1669].\nNa terminie dzisieyszym od Sądu według Dekretu ferowanego dla wykonania Dekretu... na Questyach pytani byli obwinieni Grzegorz Bałajczyk y Michał Kozak aby się dobrowolnie przyznali... powiedzieli że nic więcej nie wiedzą tylko to co już przed sądem wyznali... iż sukno sprzedali Markowi Żydowi z Kraśnika, Bartoszowi Kępce... y że na pierwszym terminie przyprowadzeni byli... na drugim terminie... odnieść jako krewnemu swemu.",
        "uwagi": "Ostatnia karta aktowa Jednostki 23.",
        "link_swa": "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990144"
    },
    {
        "nr_skanu": 360,
        "sygnatura_arch": "35/40/0/1/23",
        "pagina": "Karta końcowa mikrofilmu",
        "data_rok": "1959",
        "data_szczegolowa": "3 XI 1959",
        "kategoria": "Metryka końcowa mikrofilmu AP Lublin",
        "osoby_i_podmioty": "Brak (karta techniczna mikrofilmu)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Karta końcowa mikrofilmu Wojewódzkiego Archiwum Państwowego w Lublinie: Akta Miasta Kraśnika, nr tomu 9, nr mikrofilmu 110401, Laboratorium Mikrofilmowe Archiwum Dokumentacji Mechanicznej, Koniec, dn. 3 m-ca XI rok 1959.",
        "transkrypcja": "WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE LUBLIN\nAKTA MIASTA: KRAŚNIKA\nNR TOMU 9\nNR MIKROFILMU 110401\nLAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\nKoniec\nDN. 3 M-C 11 ROK 1959 r.",
        "uwagi": "Ostatni skan (360 z 360) Jednostki 23.",
        "link_swa": "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990144"
    }
]

data.extend(new_records)
assert len(data) == 360, f"Oczekiwano 360 rekordów, jest {len(data)}"

with open("main_data_j23_part15.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j23_part15.json:", len(data), "rekordów.")
