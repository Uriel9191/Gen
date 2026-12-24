import json

with open('/home/ubuntu/workspace/Gen/main_data_j21_part21.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

data = [r for r in data if r['nr_skanu'] <= 525]

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"

new_records = [
    {
        "nr_skanu": 526,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 265v",
        "data_rok": "1684",
        "data_szczegolowa": "2 X 1684",
        "kategoria": "Kondemnata / Obdukcja Ran (Pochwata vs Fox)",
        "osoby_i_podmioty": "Tomasz Koczanowski, Herszko Wigdor (Żyd), Tomasz Jajczyk, Marcin Sitarski, Stanisław Pochwata [Pochfata?], Adam Fox, Paweł Balukowicz [Batykowicz?] (ławnik), Jan Grymuza (ławnik), Wojciech Łanaszkowic (pisarz)",
        "kwoty_podatki": "16 złp 10 gr (dług Koczanowskiego dla H. Wigdora)",
        "opis_pozycji": "Sesja z 2 X 1684 r.: 1) Kondemnata na Tomasza Koczanowskiego z instancji Herszka Wigdora Żyda o 16 złp 10 gr; 2) Manifestacja Tomasza Jajczyka przeciw Marcinowi Sitarskiemu; 3) Obdukcja ciężkich ran Stanisława Pochwaty [Pochfaty?] zadanych na drodze przez Adama Foxa.",
        "transkrypcja": """265v

Actum Feria Secunda post Festum S. Hieronimi Doctoris proxa 1684 Die 2 Octobris.

Contumax Tomas Koczanowski ex instantia perfidi Hersko Wydgor ratione nie zapłacenia długu Złotych 16:10.

Manifestatio ex parte Tomar [Tomasz] Jajczyk [?] Contra Famatum Sitarski że on będąc Aktorem nie stawa do Sprawy przed Sądem Ninieyszym Woytowskim Ławniczym.

Obductio Vulnerum Stanislai Pochfata [Pochwata].
Na Affektatią Stanisława Pochfaty byli Deputowany z ramienia Sławetnego P. Balcego Jakóbkowica [Waldego Jakaśkowica?] Sędziego y Woyta Kraśnickiego do Domu pomienionego Pochfaty to iest Sław. P. Balukowicz [Batykowicz?] Ławnik y Jan Grymuza y Woyciech Łanaszkowic Pisarz Mieyscy takowe razy widzieli.
Naprzód na głowie nad lewem okiem Rzęs cięty głęboko aż do kości o półtora członka Item pod tem razem raz krwią zaszedł o półtora członka Item na Prawey stronie gęby to iest na policzku raz krwawy na półtora członka Item na gardle na tey stronie drat krwawy na półczłonka Item na plecach na obu Łopatkach sinością zaszło na łokciu lutwie mięsie że nie może tomować w tych razach winę daie Adamowi Foxowi y zaraz przy tych razach protestował się solennissime na tegoż Foxa że na Dobrowolney Drodze zastąpiwszy chciał mię zabić a in quantum ieby niebezpie... [urwane]""",
        "uwagi": "Wpisy z 2 X 1684 r.; obdukcja rewanżowa Adama Foxa na #527.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 527,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 266r",
        "data_rok": "1684",
        "data_szczegolowa": "2–6 X 1684",
        "kategoria": "Obdukcja Ran / Protestacja / Spór o Kontusz w Lublinie",
        "osoby_i_podmioty": "Adam Fox, Batykowicz [Balukowicz?] (ławnik), Jan Grymuza (ławnik), Stanisław Rożeński, Stanisław Pochwata, Wojciech Dziewanowski, Błażej Kobieszowski [Kobierzowski?]",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Obdukcja ran Adama Foxa przeciw Stanisławowi Rożeńskiemu i Pochwacie; 2) Protestacja Stanisława Rożeńskiego z płaczem przeciw Foxowi (groźba przebicia nożem); 3) Sesja z 6 X 1684 r.: początek sprawy Wojciecha Dziewanowskiego przeciw Błażejowi Kobieszowskiemu [Kobierzowskiemu?] o kontusz zatrzymany w Lublinie.",
        "transkrypcja": """266

Obductio Vulnerum Adami Fox.
Przyszedłszy do Sądu Woytowskiego y Ławniczego Kraśnickiego żądał aby razy oglądani były pomienionego y zapisani na które byli Deputowani Sław. P. Balukowicz [Batykowicz?] Ławnik P. Sławet. Jan Grymuza y sługa Mieyski takowe tedy razy oglądali. Naprzód Na Nosie na lewey Stronie drat krwawy o członka Item także na lewey Jagodzie drat krwawy o paznogieć każdy drat krwawy krwawy o dwa członka mięsie aż go za gardło wzięto y chciał go dusić Na szyi od dołka samego do poławicy karku krwią nasiadło że palce znać Item Na lewey ręce raz siny krwawy nasiadł od łokcia na prawey ręce raz siny krwawy nasiadły także od łokcia Na lewey Nodze Wyżey Kolana krwią zaszło na biegło y sino o piędzi wszerz y wzdłuż Na prawey nodze takież raz krwią zaszedł siny o piędzi wszerz y wzdłuż Na karku y głowie Lutwie y boki iego po łomali to iest w tych tedy razach daie winę Stanisławowi Pochwacie y Stanisławowi Rożeńskiemu.

Protestatio Stanislai Rozenski.
Do Urzędu y Akt ninieyszych Woytowskich Ławniczych Kraśnickich przyszedłszy Solenniter się Cum Lacrimis Protestował że Fox Adam obiecał go Nożem przebić A to z tey raciey rękę zajął za szyję ciągnął na Co się iterum atque iterum protestował.

Actum Feria Sexta post Festum Sancti Francisci Confessoris proxima 1684 Die 6 Octobris.
Inter Albertum Dziewanowski Actorem et Blasium Kobieszowski [Kobierzowski?] Citatum.
W Sprawie Między Woyc. Dziewanowskim Aktorem O nakład y pewne Ratione Kontusza Zatrzymanego w Lublinie przed sześcią Lat Zatrzymanego A przez Sąd Burgrabski Lubelski... [ciąg dalszy na #528]""",
        "uwagi": "Wpisy z 2–6 X 1684 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 528,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 266v",
        "data_rok": "1684",
        "data_szczegolowa": "6 X 1684",
        "kategoria": "Spór o Kontusz w Lublinie (cd.)",
        "osoby_i_podmioty": "Wojciech Dziewanowski, Błażej Kobieszowski [Kobierzowski?], Marianna Kobieszowska [Kobierzowska?]",
        "kwoty_podatki": "30 złp (wartość kontusza)",
        "opis_pozycji": "Kontynuacja sprawy Wojciecha Dziewanowskiego przeciw Błażejowi i Mariannie Kobieszowskim [Kobierzowskim?] o kontusz wartości 30 złp zatrzymany w Lublinie przed 6 laty oraz o dekret sądu burgrabskiego lubelskiego.",
        "transkrypcja": """266v

Dekret Aktora wyłożonego Strony pozwanej Błażeja Kobieszowskiego [Kobierzowskiego?] y Małżonki Marianny Pozwanej Intentowaney A na dzisieyszem terminie według Submissiey przez tegoż... przed Sądem Woytowskim Grodzkiem z Mariej Ulicy Lubelskiey uczynioney Do Sądu Ninieyszego Kraśnickiego przypadłey y toczącey się gdzie Aktor skarżył pozwanego iednak gdy był tenże z pewnego lat temu 6 po swey potrzebie w Lublinie Małżonka pozwanego rzekła na ten Pas który będzie zatrzymała mu Kontusz dany do schowania pretenduiąc sobie iakiey Arendy z gruntów oycowskich że musiał Aktor mieszkać dla tey Sprawy w Lublinie y aż przez Sąd Dekret JM. P. Burgrabiego Zamku Lubelskiego przysiądz go musiała ten Kontusz przesło co stracił na fl 30 Które aby oddała żądał.

Pozwani Małżonkowie Kobieszowscy odpowiedzieli osobliwie sama Małżonka iako wiadomo iż temu lat 6 iako siostra moia młodsza zatrzymała była ten Kontusz A te rzeczy po odeyściu Oyca swego z Kraśnika zostały były... w Lublinie nie dali byśmy pomieniony Kontusz bez Dekretu JM. P. Burgrabiego oddać karani byli obydwa Sądzie.""",
        "uwagi": "Kontynuacja z #527 (6 X 1684 r.).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 529,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 267r",
        "data_rok": "1684",
        "data_szczegolowa": "21 IV / X 1684",
        "kategoria": "Spór Rodzinny / Dyspozycja Dziedzictwa Zdebików",
        "osoby_i_podmioty": "Adam Pyzik, Paweł Kusirek [Kusiorek / Kuśmierek?], Paweł Konkowski (podwójci), Sebastian Batykowicz (ławnik), Jan Grymuza (ławnik), Jan Łogakowski (pisarz), Katarzyna Zdebikowa (wdowa), Tomasz Zdebik (syn), Wojciech Chudzik",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Sprawa Adama Pyzika przeciw zięciowi Pawłowi Kusirkowi [Kusiorkowi?] o grunt żony; 2) Akt z 21 IV 1684 r. (wpisany po październiku): zeznanie Katarzyny Zdebikowej na Zarzeczu w obecności urzędu, przekazujące synowi Tomaszowi Zdebikowi dziedzictwo ćwierci roli Zdebiowskiej.",
        "transkrypcja": """267

Na Terminie dzisieyszym z Pozwu przypadaiącym Uczciwy Adam Pyzik Sprawy ninieyszey Aktor proponował przeciwko Pozwanemu Pawłowi Kusirkowi [Kusiorkowi / Kuśmierkowi?] Zięciowi swemu Pozwanemu Aby Pozwany odebrał Grunt który Żonie iego a Córce moiey Rempionki [?] własny należy.
Pozwany oczywiście stanąwszy intulit że temu dosyć nie mogę uczynić bo nie tylko Żona moia ale y Siostra Żony moiey do niego należy Za czym proszę o pozwolenie Dylatiey do tygodnia.
Urząd tedy ninieyszy affektatiey dosyć czyniąc Pozwanego takowey Dylatiey do tygodnia pozwala y aby z Żoną y z siostrą na Termin naznaczony stanął nakazuie A potem oświadczy co słuszna y Sprawiedliwa będzie.

Actum Feria Sexta ante Dominicam Jubilate proxima d. 21 Aprilis Anno Domini 1684.
[Na marginesie: Zdebiowa constituit Haeredem quartae Lanei Hortum filium suum.]
Z Dekretu ninieyszego Urzędu we środę blisko przeszłą między Woyciechem Chudzikiem Aktorem a Thomaszem Zdebikiem ferowanego Sławetni Panowie Paweł Konkowski Podwóyci Sebastian Batykowicz Jan Grymuza Ławnicy y Jan Łogakowski Pisarz Przysięgli Kraśniccy na Instantią z domu tychże wyżey pomienionych zeszli do Domu albo do Zarzecza do Katarzyny Zdebika Przedmieszczanina Kraśnickiego pozostałey Wdowy na wyrozumienie z niey iakim sposobem Zdebiowa ten Grunt do Synowa Thomasza Zdebika Synowi swoiemu itidem Haeredem grunta które nie może według Dekretu nadane bydź mieć dla rozłączenia Stron pomienionych. Dla Sławnego Urzędu stawiła się dobrze Tedy lubo na Ciele schorzała na umyśle iednak zdrowa y przy dobrym baczeniu będąc... [kustosz: będąc]""",
        "uwagi": "Wpis z 21 IV 1684 r. uzupełniony w księdze po aktach październikowych; dokończenie na #530.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 530,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 267v",
        "data_rok": "1684",
        "data_szczegolowa": "21 IV 1684",
        "kategoria": "Dyspozycja Spadkowa / Wyderkauf Bractwa",
        "osoby_i_podmioty": "Katarzyna Zdebikowa (wdowa), Tomasz Zdebik (syn), Wojciech Chudzik (zięć), Katarzyna Chudzikowa (córka), Anna Zdebikówna (córka), Jan Zdebik (syn), Szymon Zdebik (syn), Jan Grymuza (ławnik)",
        "kwoty_podatki": "50 złp (wyderkauf Bractwa Różańca Świętego)",
        "opis_pozycji": "Dokończenie dyspozycji Katarzyny Zdebikowej (21 IV 1684): przekazanie synowi Tomaszowi Zdebikowi ćwierci roli obciążonej 50 złp wyderkaufu Bractwa Różańca Świętego oraz podział pozostałej wartości na 6 części (dożywocie matki, Tomasz, Katarzyna Chudzikowa, Anna, Jan i Szymon).",
        "transkrypcja": """267v

będąc przybrawszy sobie do tego Aktu Sławetnego Jana Grymuzę Ławnika Przysięgłego Kraśnickiego w te Słowa przed nami zeznała Iż ia tę ćwierć mnie zupełnie Prawem po Oycu moim Nieboszczyku Konstantym [?] służącą dlatego puściła była Thomaszowi Synowi memu żem iey sama dla Starości moiey y słabego Zdrowia trzymać nie mogła, zwłaszcza że Summa Wyderkaffową Przynależną Złotych Pięćdziesiąt do Bractwa Różańca Świętego należącą obciążona iest y podatki tak publiczne iako y Mieyskie z niey ponosić y Czynsze płacić potrzeba czemu ia wystarczyć nie mogła y srodze pozarastała. Tedy mu ią takowym sposobem puściwszy teraz tego potwierdzam y Dziedzicem go iey wiecznymi czasy y iego Sukcesorów czynię. Z tą iednak Conditią aby ią Urzędnie oszacowawszy na sześć części podzielona była Pierwszą część sobie zostawię do czasu życia mego z którey mię pomieniony Syn Thomasz po śmierci pochować powinien będzie a po tym iemu będzie należała. Druga temuż pomienionemu Synowi memu Izena Katarzynie żenie którąm za Chudzika wydał. Czwarta Annie także Córce, Piąta Janowi, Szósta Szymonowi Dzieciom moim małoletnim. Pod tym oszacowaniem powinien będzie tenże Thomasz Syn móy część Katarzynie żenie moiey Woyciecha Chudzika Małżonce Siostrze swoiey bez odwłoki zapłacić bo ią też z domu za Mąż Wyprawy iey nie dała. Jeśli zaś innych moich Anny, Jana y Szymona Dzieci moich małoletnich mnie Prowizią do śmierci płacić będzie powinien; a po śmierci iak podorastaią pomienione Dzieci moie każdemu swoią część spłacić powinien będzie iednak im także nim podorastaią a mnie by Pan Bóg powołał z tego Świata Interese z niey płacić powinien. A po tym też... [kustosz: takowa]""",
        "uwagi": "Ostatnia karta z 1684 r. przed składką z roku 1662 (#531–#549).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 531,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 268r",
        "data_rok": "1662",
        "data_szczegolowa": "10 I 1662",
        "kategoria": "Elekcja Władz Miejskich i Cechów (1662 r.)",
        "osoby_i_podmioty": "Jan Zamoyski (wojewoda sandomierski), Bartłomiej Sarmułtowski (tenutariusz kraśnicki), Wojciech Szafrankowic (rajca), Walenty Thazka [Tharzka / Tarka?] (rajca / cechmistrz kuśnierzy), Błażej Kołodzieiczyk (rajca / cechmistrz szewców), Marcin Sitarski (rajca / burmistrz), Wojciech Janaszkowic (wójt), Marcin Starzyński (ławnik), Stanisław Szczurkowic (ławnik), Jan Chudzikowic (ławnik), Grzegorz Fox (ławnik / egzaktor), Stanisław Cichoń (ławnik), Stanisław Nawrocki (ławnik / rajca), Jan Reikiett [Reichet?] (wiceburmistrz), Lenta [Penta?] (cechmistrz krawców), Bartłomiej Dąbrowski (cechmistrz kowali), Sebastian Batusik [Batykowicz?] (cechmistrz tkaczy), Wojciech Zarębek (egzaktor), Łukasz Baczan [Paczan?] (egzaktor)",
        "kwoty_podatki": "-",
        "opis_pozycji": "Początek zachowanej składki z 1662 r.: uroczysta elekcja władz miejskich Kraśnika z 10 I 1662 r. (rajcy: W. Szafrankowic, W. Thazka, B. Kołodzieiczyk, M. Sitarski; wójt: W. Janaszkowic; ławnicy: M. Starzyński, S. Szczurkowic, J. Chudzikowic, G. Fox, S. Cichoń, S. Nawrocki; cechmistrze kuśnierzy, szewców, krawców, kowali, tkaczy oraz egzaktorowie).",
        "transkrypcja": """268 C. T. D.

Sollennis et Laudabilis Magistratus Civilis Crasnicen. in praesentia totius Magistratus et Communitatis celebrata Feria 3tia post Festum Epiphaniarum in Domo Famati Dni Alberti Janaskowic Advocati et Judicis Ordinarii Jurati Crasnicen. Anno Domini Millesimo Sexcentesimo Sexagesimo Secundo [10 I 1662].

Et in primis ex Brachio Illmi ac Magnifici Dni D. Joannis de Zamoscio Zamoyski Palatini Sandomirien. Dni Nri Illmi Clementissimi Cossus ac Magnificus Dnus Bartholomeus Sarmułtowski Tenutarius Clavis Crasnicen. elegit duos Consules Residentes Famat. D. Albertum Szafrankowic et Famat. Dnum Walentinum Thazka [Tharzka / Tarka?].
Advocatus cum Scabinis suis assistentibus Dni Illmi Contuberniorum totiusque Communitatis confirmaverunt in Consulem Residentem Famat. D. Blasium Kołodzieiczyk.
Qui quidem tres tali modo electi et confirmati adiecerunt sibi quartum Consulem Residentem Famat. Dnum Martinum Sitarski.
In Advocatum vero et Judicem Ordinarium Juratum Crasnicen. Proconsul cum Consulibus Residentibus Archi Magi totiusque Communitatis elegerunt et constituerunt Famat. D. Albertum Janaszkowic. Quem statum Procons. ac Magnificus Dnus a tota commoritate Ordinavit approbando et confirmavit.

Scabini antiqui Martinus Starzyński, Stanislaus Szczurkowic, Joannes Chudzikowic, Gregorius Fox et Stanislaus Cichoń ad quos elegerunt et constituerunt Famat. D. Stanislaum Nawrocki Civem et Consulem antiquum Crasnicen. Qui quidem supra Offo Scabinatus sui corporale Juramentum iuxta rotam in Jure Magdeburgen. descriptam praestitit.
In Assessorem ad Judicia Gratiae Tribunalia Zamoscen. Famat. Gregor. Fox Civem et Scabin. Juratum Crasnicen. relegerunt et constituerunt.
Absoluta itaque Electione Famat. D. Martinus Sitarski Offm Proconsulatus una cum Dno Joanne Reikiett [Reichet?] Suscepit.
Proinde in Domo Famati D. Proconsulis Archi Magi cum Societate taliter sunt electi.

MaychiMorum [Magistri Contuberniorum]:
Pellionum Famat. D. Walentinus Thazka Consulen. Crasn.
Sutorum Fam. D. Blasius Kołodzieiczyk Consulen. Crasn.
Sartorum H. Lenta [Penta?] Civis Crasnicen.
Fabrorum H. Bartholomeus Dąbrowski Civis Crasn.
Textorum H. Sebastianus Batusik [Batykowicz?] Civis Crasn. elegerunt et constituerunt.

In Exactores ad exactiones publicas Honestos Albertum Zarębek et Lucam Baczan [Paczan?] Cives Crasnicen. elegerunt et constituerunt qui quidem supra Offm Exactoratus sui corporale Juramentum praestiterunt. Exactor Proventuum Civitatis Crasnicen. H. Gregorius Fox electus et constitutus est.""",
        "uwagi": "Przeskok chronologiczny o 22 lata wstecz: karty fol. 268r–277v (#531–#549) stanowią składkę z roku 1662!",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 532,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 268v",
        "data_rok": "1662",
        "data_szczegolowa": "18 I 1662",
        "kategoria": "Sąd Wielki / Sprawy Szpitalne (1662 r.)",
        "osoby_i_podmioty": "Sebastian Węgorzkowic (jałmużnik ubogich), Jan Grymuszka, Wojciech Rogalowski (zm.), Zofia Rogalowska, Ewa Rogalowska, Ks. Grzegorz Cichoprawic (prepozyt szpitala), Maciej Tharzka [Tarka?] (rajca / prowizor szpitalny), Stanisław Ćwieczka, Stanisław Szczurkowic (ławnik), Grzegorz Fox (ławnik), Jadwiga Zwierdzina alias Sobieszcza [Sobieska?]",
        "kwoty_podatki": "10 złp (dług Rogalowskiego), 50 złp (wyderkauf szpitalny)",
        "opis_pozycji": "Sąd Wielki z 18 I 1662 r.: 1) Sebastian Węgorzkowic (jałmużnik ubogich) vs Jan Grymuszka o 10 złp po zm. Wojciechu Rogalowskim; 2) Ks. Grzegorz Cichoprawic (prepozyt szpitala św. Ducha) i Maciej Tharzka (prowizor) vs Stanisław Ćwieczka o 50 złp wyderkaufu szpitalnego; 3) Początek sprawy Macieja Tharzki przeciw Jadwidze Zwierdzinie alias Sobieszczce.",
        "transkrypcja": """268v

Judicium Magnum expositum Necessario Bancum per Famat. D. Advocatum et Scabinos Juratos ut supra in Electione specificatos bene celebratum Fria 4ta ante Festum Conversionis S. Pauli Apli proxa 1662 [18 I 1662].

Pro Pauperca Eleemosinarium Sebast. Węgorzkowic Actorem ac Hon. Joan. Grymuszka anteoppid. Crasnicen. Cit.
Przejrzawszy dług ubogich Dzieci który Citatus przyznawa bydź winien Aktorowi iako należyty Joanni Chilion [Kilian?] to iest Zophiei y Ewy Córkom Nieboszczyka Woyciecha Rogalowskiego z pierwszego Małżeństwa spłodzonych iako Opiekun tychże Dzieci który przyznawa pomieniony Dług przez Nieboszczyka Woyciecha Rogalowskiego Oyca pomienionych... bydź zaciągniony. Sąd ninieyszy Woytowski y Ławniczy Przysięgły Kraśnicki nakazuie aby iako Opiekun tychże Dzieciów od Urzędu Radzieckiego przedtym przydany ten dług fl 10 z części wedle działu na te dzieci należytey do rąk Aktora zasiedzieł y dacie dosyć uczynił. Decretum ab utraque parte susceptum est.

Pro Eadem Item Gregor. Cichoprawic [?] Can. Regularis Conv. Cras. Praepos. Hospit. S. Spiritus et Famat. Matthiam Tharzka [Tarka?] Consul. Cras. Provisorem eiusdem Hospit. Actores ac Hon. Stan. Ćwieczka anteoppid. Crasn. Cit.
Ponieważ Citatus tot Diebus przypozwany y decretowany będąc od Urzędu ninieyszego Dekretem dosyć nie czyni że złotych Pięćdziesiąt wyderkafu Szpitalowi oddany fl 50 zatrzymał a tego spłacić nie chce wymawiając się ubożstwem wielkim mówiąc że nie ma czym płacić. Tedy Aktorowie pokazali iż ma na Czym to dzierżeć i przekazać y ztądze swoiey Deputaciey Sądowey Stanisława Szczurkowica y Grzegorza Foxa którzy dnia dzisieyszego przy spowiedziach naszych do domu Pozwanego z oblicznością sługi przysięgłego albo krowę lub konia zpatrzyli y przyłapali. Obowiązuią się do siebie Mężów Dwóch maią to otaxować czego y się stało a ieżliby zaś wyderkaf należący z tey wdowy y z tego superfluum zbywało tedy powinno bydź Pozwanemu oddać a ieżeliby zaś tego do tey niedołężney opuściła Sądowa stawało tedy powinien będzie za eksanse długi; albo bydło które PP Ławnicy z łaski za opieką nosić będą one Aktorowie do szpitala użyią. Decretum ab utraque parte susceptum est.

Actum Coram Offo Subdelegati et Scabin. Jurat. Crasnicen. Fria 4ta ante Festum Conversionis S. Pauli Apli proxa 1662 [18 I 1662].
Int. Famat. Matthiam Tharzka Consul. Crasn. Provisorem Hospit. Actorem ac Hon. Hedvigim Zwierdzina als Sobieszcza [Sobieska?] Cit. [ciąg dalszy na #533].""",
        "uwagi": "Wpisy ze stycznia 1662 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 533,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 269r",
        "data_rok": "1662",
        "data_szczegolowa": "18 I – 1 II 1662",
        "kategoria": "Obdukcja Ran / Długi Żydowskie (1662 r.)",
        "osoby_i_podmioty": "Marina Gierulikowa [Gyrulikowa?], Jakub Mucha (poddany z Budzynia), Lejba (Żyd), Wojciech Janaszkowic (wójt), Marcin Starzyński (ławnik), Stanisław Szczurkowic (ławnik), Grzegorz Fox (ławnik), Stanisław Cichoń (ławnik), Izrael (Żyd, zięć Konieczkorisa), Łukasz Baczanowski [Paczanowski?], Jan Grymuszka",
        "kwoty_podatki": "7 złp (Izrael Żyd vs Starzyński), 100 złp (Baczanowski vs Grymuszka)",
        "opis_pozycji": "1) Koniec obdukcji ran Mariny Gierulikowej [Gyrulikowej?] przeciw Jakubowi Musze z Budzynia i Żydowi Lejbie; 2) Sesja z 1 II 1662 r.: Izrael Żyd przeciw ławnikowi Marcinowi Starzyńskiemu o 7 złp z cyrografu; 3) Pozew Łukasza Baczanowskiego [Paczanowskiego?] przeciw Janowi Grymuszce o 100 złp.",
        "transkrypcja": """269

razów pomienionego affectata których powróciwszy się od Marce [Mariny?] Gierulika [Gyrulika?] takowe razy w pomienioney affectata będąc widzieli które pod przysięgą na Urząd swóy zeznali. Naprzód na prawey łopatce raz siny krwią zaszedłszy na prawey ręce raz krwawy w obłokach na lewey ręce raz stłuczony siny krwawy o członku na prawey ręce raz stłuczony który iakoby od upadku na lewey stronie na żebrach raz stłuczony opuchły na piersi raz od upadku na lewey ręce raz stłuczony opuchły wedle łokcia i na lewey stronie na żebrach raz spuchły krwią zaszły na Oku prawym podbite siny skłóte pod spuchłe uczyniło nie może od którego razu a to spuchło y Nos. W tejże sprawie na prawey stronie raz stłuczony opuchły iak zaszłe koło oka na lewey stronie wierzchu głowy rana cięta z wierzchu napuchła okrągła a w głąb do kości zaniesiona Któreż to w tych razach swoich pracowitemu Jakubowi Musze poddanemu ze wsi Budzynia przeciwko rzuceniu tegoż bez przyczyny z Żyda Leyby gdy przyszedł po podatek dla Ratusza w karczmie chorey pobił w którey chałupie zginęła mu czapka kireya który kupował Quae quidem Rellatio Dnorum Scabinorum ad affectationem supradicti affectantis Actis praesentibus inserta et connotata est idque manu firmata.

Actum Coram Offo Advocati p[rae]sente Famato D. Advocato praesentibus Famat. Martino Starzyński, Stanislao Szczurkowic, Gregorio Fox et Stanislao Cichoń Scabinis Juratis Crasnicen. Fria 4ta in Vigilia Festi Glor. Purificationis B.M. Virginis proxa 1662 [1 II 1662].

Int. perfidum Judeum Israel p. Judeum Konieczkoris Generum Actorem ac Famat. Martinum Starzyński Scabin. Jurat. Crasn. Citat.
Luboć to Citatus firmiter asserit iż ten dług Aktorowi Żydowi złotych siedm oddał czego onże Citatus y świadkiem iednym dowodzi ale że wcale tego Cyrografu od Aktora nie odebrał który mu był dał na pomieniony dług ani też przez lat 6 w sobie przez ten Cyrograf nie upominał się, Sąd ninieyszy Woytowski y Ławniczy Kraśnicki nakazuie Pozwanemu aby fria 6ta pxe beatam [3 II] compleat tego Juramento tacto pectore iuxta immunitates rotam iako ten Cyrograf iest zatracony y iako nic Żydowi Aktorowi nie winien quo praestito liber ab impetitione Actoris praesens erit. Decretum ab utraque parte susceptum est.

Int. Hon. Lucam Baczanowski [Paczanowski?] Actorem ac Hon. Joannem Grymuszka Citat.
Skarżył się Aktor na Pozwanego o dług złotych Sto które mu przed lat kilka pożyczył... [ciąg dalszy na #534]""",
        "uwagi": "Wpisy z 18 I i 1 II 1662 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 534,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 269v (k. 270)",
        "data_rok": "1662",
        "data_szczegolowa": "1 II 1662",
        "kategoria": "Sprawa o 100 złp / Submisja Szpitalna / Protestacja przeciw Żydom",
        "osoby_i_podmioty": "Łukasz Baczanowski [Paczanowski?], Jan Grymuszka, Stanisław Ćwieczka, Ks. Grzegorz Cichoprawic (przeor), Ks. Adam Tafiszewski [Tafiszowski?] (doktor teologii), Maciej Tharzka (rajca / prowizor), Marcin Sitarski (burmistrz), Icek [Jek?] Łoboda (Żyd), Dawid Rzeźnik (Żyd)",
        "kwoty_podatki": "72 złp (reszta długu Grymuszki), 18 złp (wyderkauf szpitalny Ćwieczki)",
        "opis_pozycji": "1) Koniec sprawy Łukasz Baczanowski vs Jan Grymuszka (zasądzenie 72 złp reszty długu); 2) Submisja Stanisława Ćwieczki wobec przeora ks. Grzegorza Cichoprawica, ks. dra Adama Tafiszewskiego i rajcy Macieja Tharzki na 18 złp wyderkaufu szpitalnego; 3) Wieczorna protestacja burmistrza Marcina Sitarskiego przeciw Żydom Ickowi Łobodzie i Dawidowi Rzeźnikowi.",
        "transkrypcja": """270

przed Sądem tak odpowiedział że ia co zeznał winien Aktorowi złotych Sto, alem mu na ten dług dał Ratkę w złotych dwudziestu ośmiu którą on odebrać przyjął z oney dziękuje y z siebie nie zapieram się tylko złotych Siedmdziesiąt Dwa których teraz nie skąd zapłacić przeto proszę Sądu Woytowskiego aby mi daley poczekał aż iak będę mógł będę go płacił daiąc mu teraz złotych sześć y dwakroć na Raty ostatek przy niechay poczeka do którego czasu. Aktor replicando wniósł że przyzwalam tego że ten dług Rzetelny zastrzeżonem iest tylko że się dług wlecze ociągał się ale że się ludziom niecnotliwie potrzebuie iścić przeto proszę Sądu aby mi ostatek oddał. Sąd tedy ninieyszy Woytowski y Ławniczy Kraśnicki nakazał Pozwanemu aby ten dług przyznany złotych Siedmdziesiąt Dwa zasiedzieł w rátach do rąk Aktora oddał. Decretum ab utraque parte Susceptum est.

Submissio et Obligatio Honesti Stanislai Ćwieczka anteoppid. Crasnicen. Provisoribus Hospitalis Crasnicen.
Przed Urzędem y Aktami ninieyszemi Woytowskiemi y Ławniczemi Przysięgłemi Kraśnickiemi stanąwszy oblicze Admodum Rdus Pr Gregorius Cichoprawic Canonicus Regularis Lateranensis Ordinis S. Augustini Episcopi Conventus Crasnicen. Prior, et Hospitalis Eccliae S. Spiritus Praepositus suo et vice Admodum Rdi Dni Adami Tafiszewski Sacrae Theologiae Doctoris Can. Reg. Lateranen. Ordinis S. Augustini Episcopi Conventus Crasn. Praepositi ad Actum praesentem demissi, una cum Famato Mathia Tharzka Consule Crasnicen. Provisore eiusdem Hospitalis Crasnicen. recognoverunt ingenue et fatebantur: Iż oni lubo otrzymali byli Decret przeciwko Stanisławowi Ćwieczce Przedmieszczaninowi Kraśnickiemu względem pewney części wierzytelney krowy na niebie zapisaney zł 18 na ostatnie wzięli byli bydło według Dekretu Sądu Woytowskiego y Ławniczego Kraśn. Sub Actu fria 4ta ante festum Conv. S. Pauli Apli anno pnti 1662 inter partes praedictas lata, tedy za zezwoleniem Ichmciów PP. O. Poddanych Konwentu Kraśnickiego z swoim zezwoleniem przyprowadzili ugodę taką: A pomieniony Stanisław Ćwieczka na ten dług który winien iest ubogim szpitala za przeszłe fl 18 daie teraz zaraz złotych osm de quibus quietatur perenne, a złotych dziesięć w zapisiech blisko przyszłych Submittuie się y Obliguie tenże Ćwieczka sub vadio similis summae do rąk PP. Prowizorów oddać.

Eodem die Tempore Vespertino.
Famat. D. Martinus Sitarski eo tempore Proconsul Crasn. Protestatur contra Judaeos.
Do Urzędu y Akt ninieyszych Woytowskich y Ławniczych Przysięgłych Kraśnickich przyszedłszy oblicze Sławetny Marcin Sitarski Burmistrz na ten czas Radziecki Kraśnicki... przeciwko Niewiernym Żydom Ickowi... [ciąg dalszy na #535]""",
        "uwagi": "Wpisy z 1 II 1662 r.; na skanie numeracja przeskakuje z 269r na 270.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 535,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 270v",
        "data_rok": "1662",
        "data_szczegolowa": "1–3 II 1662",
        "kategoria": "Pobicie Sług Miejskich przez Żydów / Ugoda",
        "osoby_i_podmioty": "Marcin Sitarski (burmistrz), Icek [Jek?] Łoboda (Żyd), Dawid Rzeźnik (Żyd), Grzegorz Fox (egzaktor), Stanisław Szczurkowic (ławnik), Stanisław Cichoń (ławnik), Stanisław Jastrzębski (sługa miejski), Łukasz Rzepka (sługa miejski), Jakub Łokieć [Kocot?] (sługa miejski), Sebastian Węgorzkowic, Jan Grymuszka",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Koniec protestacji burmistrza Marcina Sitarskiego przeciw Żydom Ickowi Łobodzie i Dawidowi Rzeźnikowi o pobicie sług miejskich przy egzekucji podatków (obdukcja ran Stanisława Jastrzębskiego, Łukasza Rzepki i Jakuba Łokcia przez ławników); 2) Sesja z 3 II 1662 r.: ugoda Sebastiana Węgorzkowica z Janem Grymuszką.",
        "transkrypcja": """270v

Łobodzie y Dawidowi Rzeźnikowi w ten sposób. Przyszedł do mnie P. Fox iako Exactor Alleguiąc że prosi o przełożenie długi żydom Żydzi Aceyże wydawać nie chcą aby ich mógł rayc zagrabić w tym gdy oni poszli do kramnic gdy chcieli płacić y upominali ich... aby się sami odrzekli od P. Foxa tedy oni zaraz chatas wielki uczynili y przywiedli sługi pobili gwałtu zawołali a nawet gdy przyszli do Dziadowskiego aby postał Pachołków swych żeby pośledli bronić sługów aby ich Żydzi nie pozabijali tedy u tego Żydka Szkolnika kramik była Kuna nie mała... zatoli y ran zadawali. Ażeby ten dowód nie przepadł spisali się do Sądu ninieyszego aby od Jurysdykcyi odniesli co iest praestito...

Którzy więc z władzą prawdziwey rellatiey swoiey ciało rany obdukcyi zrobili pod Przysięgą na swoy Urząd.
Naprzód u Stanisława Jastrzębskiego Pachołka alias Hayduka takowe razy widzieli na prawey ręce wedle średniego palca u teyże ręki średni palec przekopany do kości Na wierzchu ręki członek tenże przekopany do kości Na bok lewy lutował cierpiąc żyły.
U Łukasza Rzepki Sługi Radzieckiego na twarzy pod lewym okiem raz przetarty do kości na prawey stronie nade brwią raz krwawy przedrapany na prawey stronie twarzy przedrapana do kości na prawey stronie na szyi raz krwawy.
U Jakuba Łokcia [Kocota?] Sługi Radzieckiego ręka lewa u pięści którą mu postronkiem Żydzi związali... przeciwko którym Niewiernym Żydom Ickowi Łobodzie y Dawidowi Rzeźnikowi protestował się Sławetny Pan Burmistrz...

Actum Coram Offo Advocati p[rae]sente D. Advocato praesentibus Famat. Martino Starzyński, Stan. Szczurkowic et Stan. Cichoń Scabinis Juratis Crasnicen. Fria 6ta in Passione Festi Glor. Purificationis B.M. Virginis proxa 1662 [3 II 1662].

Pro Eleemosinar. Sebast. Węgorzkowic Actorem ac Hon. Joannem Grymuszka Cras.
Luboć z Dekretu... za dług po Nieboszczyku Wojciechu Rogalowskim... po zgodzeniu się dobrowolnie Aktor za prośbą Pozwanego poczekał długu do S. Jerzego... [ciąg dalszy na #536].""",
        "uwagi": "Głośny incydent pobicia trzech sług miejskich przez Żydów przy egzekucji podatkowej w 1662 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 536,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 271r",
        "data_rok": "1662",
        "data_szczegolowa": "3–14 II 1662",
        "kategoria": "Przysięga / Wyrok / Świadkowie Spadkowi (1662 r.)",
        "osoby_i_podmioty": "Sebastian Węgorzkowic, Jan Grymuszka, Marcin Starzyński (ławnik), Izrael (Żyd), Jan Golicki, Piotr Dzierżek (szlachetny), Jan Karczmarzowic (z Lublina), Wojciech Ciechowicz alias Kuśmierz (starszy ławnik), Adam Karczmarzowic (zm. rajca), Krzysztof Karczmarzyk (zm.), Jakub Kaluta [Kulata?], Marcin Karczmarzyk (przedmieszczanin lubelski)",
        "kwoty_podatki": "10 złp (ugoda), 2 grzywny (Golicki vs Dzierżek)",
        "opis_pozycji": "1) Koniec ugody Węgorzkowic vs Grymuszka (10 złp na św. Jerzego); 2) Przysięga ławnika Marcina Starzyńskiego przeciw Izraelowi Żydowi; 3) Jan Golicki vs Szl. Piotr Dzierżek o 2 grzywny; 4) Sesja z 14 II 1662 r.: zeznanie Wojciecha Ciechowicza alias Kuśmierza dla Jana Karczmarzowica z Lublina o podziale niwki po zm. rajcy Adamie Karczmarzowicu.",
        "transkrypcja": """271

Scabinique Jurati Crasnicen. ex consensu partium Vigore Decreti sui decernit concordiam hanc inter ipsos initam approbat nakazuiąc Pozwanemu aby pomieniony dług złotych Dziesięć z sadu gdy ich kolwiek włożą do S. Jerzego roku pnti 1662 a ante vel post prout Fideiussoribus praesentibus luit... gr 12 drzewk Aktorowi lub owoce lub pieniędzmi zapłacił. Et Decretum ab utraque parte susceptum est.

Juramentum Famati Martini Starzyński Scabini Jurati Crasnicen. contra Pfidum Judeum Israel.
Famat. Martinus Starzyński Scabinus Juratus Crasnicen. Coram Offo pnti comparens in termino iuxta Decretum sub Offo Fria 4ta in Vigilia Festi Glor. Purificationis B.M. Virginis anno Dni 1662 inter se et pfidum Judeum Israel Marci Sartoris Generum ab Offo praefixum iuxta contenta eiusdem Decreti praestitit Juramentum.

Int. Hon. Joan. Golicki Actorem ac Nobilem Petrum Dzierzek Civem Crasnicen. Citat.
Iż Pozwany Szlachetny Piotr Dzierżek tot Diebus do Urzędu wzywanym będąc nie stawał Sąd nakazaie aby dwie grzywny winy Aktorowi oddał. Et Decretum ab utraque parte susceptum est.

Actum Coram Offo Advocati p[rae]sente D. Advocato praesentibus Famat. Greg. Fox et Stan. Cichoń Scabinis Jurat. Crasnicen. Fria 3tia ipso die Festo S. Valentini Martyris 1662 [14 II 1662].

Testimonium p[ro] parte Honorati Adolescentis Joannis Karczmarzowic.
Ad affectationem Honorati Adolescentis Joannis Karczmarzowic de Lublin Testes infrascripti per Bedellum Juratum ad Offm pns adducti.
Ac in primis Testis Albertus Ciechowicz als Kuśmierz Civis et Scabinus antiquus Crasnicen. recognovit: Iż dobrze wiem że po Nieboszczyku niegdy Sławetnym Adamie Karczmarzowicu Raycy Kraśnickim została Niwka z Ogrodem y Sadkiem która iest czworaka z tey działów na cztery części Pierwsza część należy Annie która iest w Modliborzycach za Mężem druga Marynie Córce Nieboszczyka Krzysztofa Karczmarzyka która teraz iest za mężem Jakubem Kalutą [Kulatą?] Przedmieszczaninem Kraśn. Trzecia część należy Marcinowi Karczmarzykowi Przedmieszczaninowi Lubelskiemu która część... [kustosz: należy]""",
        "uwagi": "Wpisy z 3 i 14 II 1662 r.; dokończenie zeznań dla Jana Karczmarzowica na #537.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 537,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 271v",
        "data_rok": "1662",
        "data_szczegolowa": "14–17 II 1662",
        "kategoria": "Świadkowie / Spór Spadkowy (Maraszek vs Mysak)",
        "osoby_i_podmioty": "Marcin Szczerbak [Szczerbus?], Jan Karczmarzowic, Sebastian Maraszek, Wawrzyniec Mysak (grabarz/cmentarny), Marina Mysakowa (Maraszkówna), Marcin Kwaszowic (zm.), Wojciech Szafrankowic (wójt), Wojciech Krzycki [Krzysztof?]",
        "kwoty_podatki": "14 złp, 7 złp, 24 złp, 15 złp (rozliczenia spadkowe)",
        "opis_pozycji": "1) Zeznanie 2. świadka Marcina Szczerbaka [Szczerbusa?] dla Jana Karczmarzowica; 2) Sesja z 17 II 1662 r.: proces Sebastiana Maraszka przeciw Wawrzyńcowi Mysakowi (cmentarnemu) i żonie jego Marinie o pieniądze i rzeczy po zm. matce i bracie Marcinie Kwaszowicu.",
        "transkrypcja": """271v

niwczyn nie iest zawiedziona tylko drzędy części swoiey płaci Maryna y Katarzyna.
2dus Testis Hon. Martinus Szczerbak [Szczerbus?] Birzedatus Scultetus Suburbii Crasnicen. recognovit ut supra.

Actum Coram Offo Advocati et Scabin. Jurat. Crasnicen. Fria 6ta post Festum S. Valentini Martyris proxa 1662 [17 II 1662].

Int. Sebastianum Maraszek Actorem ac Laurentium Mysak Cemetarium et consortem eius Marinam Citat.
W Sprawie y Akciey Sądowey między Sebast. Maraszkiem Aktorem z iedney, a Wawrzyńcem Mysakiem Winiarzem y Małżonką iego Maryną Pozwanymi z drugiey strony. Skarżył się Aktor na Pozwanego o złotych czternaście których bratu memu dał na Złotych siedm kabat którego z niey wykupić miał y o zł 14 od brata Kwaszowica wziętych y o insze rzeczy po śmierci matki i brata.
Pozwany stanąwszy oblicze przed Sądem takową replikę podał iż nieboszczykowi Marcinowi Kwaszowicowi pożyczyłem był zł 24 na pochówek, y zł 4 na potrzebę szpitalną y zł 15 po śmierci Matki iego dałem; także przytoczył skargę o pobicie w domu P. Woyciech Szafrankowica... [ciąg dalszy na #538]""",
        "uwagi": "Wpisy z 14–17 II 1662 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 538,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 272r",
        "data_rok": "1662",
        "data_szczegolowa": "17–18 II 1662",
        "kategoria": "Dekret (Maraszek vs Mysak) / Protestacja Trybunalska",
        "osoby_i_podmioty": "Sebastian Maraszek, Wawrzyniec Mysak, Marina Mysakowa, Maciej Tharzka (rajca), Wojciech Kurzowic (rajca), Paweł Kozycki",
        "kwoty_podatki": "5 złp (zasądzone Maraszkowi)",
        "opis_pozycji": "1) Dekret z 17 II 1662 r. w sprawie Maraszek vs Mysak (zasądzenie 5 złp Aktorowi w ciągu 2 tygodni); 2) Sesja z 18 II 1662 r. (sobota przed Popielcem): protestacja rajców Macieja Tharzki i Wojciecha Kurzowica przeciw Pawłowi Kozyckiemu o egzekucję dekretu trybunalskiego zamojskiego.",
        "transkrypcja": """272

na Przedmieściu którego także nieprzystoynie się zachował ze Miasta zastąpił wybito go było dobrze iest że nie zabił...

Decretum.
Sąd tedy ninieyszy Woytowski y Ławniczy Przysięgły Kraśnicki zważywszy iż się to iasnie pokazało z relatiey Starosty Kraśnickiego że zł 15 kosztuło było po Nieboszczyku Maraszku... nakazuie Pozwanym aby złotych Pięć Aktorowi oddali albo raczey ze przez lat dwanaście części iego używał, które złotych Pięć in spatio duarum Septimanarum ma oddać. Decretum ab utraque parte Susceptum est.

Actum Sabbato ante Cineres proxa 1662 [18 II 1662].
Famati Mathias Tharzka et Albertus Kurzowic Protestatur contra Hones. Paulum Kozycki Civem Crasn.
Ad Offm pns Advocati et Scabin. Jurat. Crasnicen. p[er]s[ona]l[ite]r venientes Famati Mathias Tharzka et Albertus Kurzowic Cives et Consules Crasnicen. protestati sunt contra Hon. Paulum Kozycki Civem Crasnicen. pro eo, iż on według Dekretu Trybunalskiego Zamoyskiego Dnia S. Walentego w Roku 1662 z Zamościa przysłanego dosyć nie czyni...""",
        "uwagi": "Wpisy z 17–18 II 1662 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 539,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 272v",
        "data_rok": "1662",
        "data_szczegolowa": "28 II 1662",
        "kategoria": "Obdukcja Ran w Budzyniu (Karczma Żydówki)",
        "osoby_i_podmioty": "Stanisław Bańka (poddany z Budzynia), Maciej Bańka (ojciec), Wojciech Janaszkowic (wójt), Stanisław Szczurkowic (ławnik), Stanisław Cichoń (ławnik), Augustyn Maryszek [Marypek?], Bartosz Gaiowczyk [Gaiowczak?]",
        "kwoty_podatki": "2 gr (pół garnca miodu w karczmie)",
        "opis_pozycji": "Sesja z 28 II 1662 r.: obdukcja ciężko pobitego Stanisława Bańki (syna Macieja) w Budzyniu przez ławników S. Szczurkowica i S. Cichonia oraz szczegółowa relacja o bójce w karczmie u Żydówki w Budzyniu przeciw Augustynowi Maryszkowi [Marypkowi?] i Bartoszowi Gaiowczykowi.",
        "transkrypcja": """272v

Actum Coram Offo Advocati et Scabin. Jurat. Crasnicen. Fria 3tia ante Festum S. Casimiri Confessoris proxa 1662 [28 II 1662].

Obductio Stanislai Bańka Laboriosi Mathiae Bańka filii Subditi de Villa Budzyń.
Z ramienia Sławetnego P. Waldego Janaszkowica Woyta y Sędziego Przysięgłego Kraśnickiego z raciey Sławetnego Mathyasza Bańki poddanego ze wsi Budzynia byli zesłani y deputowani Sławetni Mężowie Stanisław Szczurkowic y Stanisław Cichoń Ławnicy Przysięgli Kraśniccy na obaczenie razów y pobicia syna iego imieniem Stanisława którzy powróciwszy się ze wsi Budzynia mocą y władzą prawdziwey rellatiey swoiey pod przysięgą na Urząd swóy takową rellatią uczynili: y przyszedłszy do pomienionego Mathyasza zastali pomienionego syna iego Stanisława w pościeli leżącego chorego w gorączce wielkiey leżącego, u którego widzieli tak boki obydwa iako też y piersi spuchłe także y żywot wszytek spuchły y z łóżka na ten czas odłożywszy zaraz krew charkał.
Winę dał tenże pomieniony Stanisław Bańka w tych razach swoich Sławetnemu Augustynowi Marypkowi [Maryszkowi?] y Bartoszowi Gaiowczykowi ze wsi Budzynia którzy w dzień Sobotni przystąpił do karczmy u Żydówki gdzie pili gorzałkę y miód za groszy dwa, potem wyszedłszy przed karczmę tenże Maryszek y Gaiowczyk zbili go kijem przez krzyż y na ziemi leżącego tłukli... [ciąg dalszy na #540]""",
        "uwagi": "Barwny opis zajścia w karczmie żydowskiej w Budzyniu w 1662 r.; ciąg dalszy na #540.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 540,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 273r",
        "data_rok": "1662",
        "data_szczegolowa": "22–28 II 1662",
        "kategoria": "Obdukcja (cd.) / Sprawy Sądowe i Kontumacja (1662 r.)",
        "osoby_i_podmioty": "Stanisław Bańka, Augustyn Maryszek [Marypek?], Bartosz Gaiowczyk, Wojciech Szafrankowic (rajca), Maryna Kwaszowica (wdowa), Zofia Orłowa [Ortowa?], Szymon Szyngiel, Jadwiga Szynglowa (zm.), Paweł Kozycki, Maciej Tharzka, Wojciech Kurzowic, Jan Krzowski (woźny)",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Koniec manifestacji Stanisława Bańki (z cytacją Speculum Saxonum Lib. 2 Artic. 13); 2) Sesja z 22 II 1662 r.: dylacja dla Maryny Kwaszowicy w sprawie z Wojciechem Szafrankowicem; 3) Zofia Orłowa [Ortowa?] vs Szymon Szyngiel o dobra po zm. Jadwidze Szynglowej; 4) Kontumacja Pawła Kozyckiego z instancji rajców M. Tharzki i W. Kurzowica (relacja woźnego Jana Krzowskiego).",
        "transkrypcja": """273

tych razów zszedł, tedy śmiertelnie się tu y Manifestuie iż ob eam et non aliam causam de auta tych rąk pomienionego Augustyna Maryszka y Bartka Gaiowczyka do takiej wielkiey ciężkości przyszedł... powołując się na Speculum Saxonum Lib. 2 Artic. 13. Quae Rellatio Actis praesentibus inserta et connotata est.

Actum Coram Offo Advocati et Scabin. Jurat. Crasnicen. Fria 4ta post Dnicam primam Quadrag. proxa 1662 [22 II 1662].

Inter Famat. Albertum Szafrankowic Consulem Crasn. Actorem ac Hon. Marinam Kwaszowica Viduam Citat.
Datur dillatio Citat. ad friam sextam proximam na przygotowanie się do Sprawy.

Pro Hon. Zophia Ortowa [Orłowa?] anteoppid. Crasnicen. Actricem ac Hon. Simonem Szyngiel anteoppid. Crasnicen. Citat.
Sententiatum est aby Citatus fria 6ta pxe przyszłą stawił świadków iako o dziecie... po Nieboszczce Jadwidze Szynglowey...

Sub eodem Actu Coram Offo Composito Consulari Advocati et Scabin. Jurat. Crasnicen.
Contumax Paulus Kozycki ex instantia Famatorum Matthiae Tharzka et Alberti Kurzowic Consulum Crasnicen.
Providus Joannes Krzowski Offii Advocati et Scabin. Jurat. Crasnicen. Bedellus Juratus fecit rellationem ex instantia Famatorum Alberti Kurzowic et Matthiae Tharzka Consulum... [ciąg dalszy na #541]""",
        "uwagi": "Cytacja 'Speculum Saxonum Lib. 2 Artic. 13' (Zwierciadło Saskie) w sprawie z Budzynia.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 541,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 273v",
        "data_rok": "1662",
        "data_szczegolowa": "3 III 1662",
        "kategoria": "Spór o Wyderkauf Konwentu (Szafrankowic vs Kwaszowica)",
        "osoby_i_podmioty": "Paweł Kozycki, Maciej Tharzka, Wojciech Kurzowic, Wojciech Szafrankowic (rajca), Maryna Kwaszowica (wdowa), Stanisław Szczurkowic (ławnik / opiekun), Andrzej Kwaszowic (zm.), Jan Grząskowski [Gryńkowski?] (zm.)",
        "kwoty_podatki": "61 złp (dług Kwaszowica)",
        "opis_pozycji": "1) Koniec kontumacji Pawła Kozyckiego; 2) Sesja z 3 III 1662 r. (wigilia św. Kazimierza): skarga rajcy Wojciecha Szafrankowica przeciw wdowie Marynie Kwaszowicy (z opiekunem Stanisławem Szczurkowicem) o 61 złp długu po zm. Andrzeju Kwaszowicu i niepłacony wyderkauf konwentowi z niwki Foxowskiej.",
        "transkrypcja": """273v

Consulum Crasnicen. ze po trzykroć razy ad executionem Decreti Supremi Judicii Tribunalis Zamoscen. pisany Pozwany pozwał Pawła Kozyckiego Mieszczanina Kraśnickiego...

Actum Coram Offo Composito Advocati Consulari et Scabin. Jurat. Crasnicen. Fria 6ta in Vigilia Festi S. Casimiri Confessoris proxa Anno Dni 1662 [3 III 1662].

Inter Famat. Albertum Szafrankowic Consulem Crasnicen. Actorem ac Honestam Viduam Marinam Kwaszowica et Tutorem eius Famat. Stanislaum Szczurkowic Scabin. Jurat. Crasn. ab Offo ei additum.
W Sprawie y Akciey Sądowey między Sławetnym Woyciechem Szafrankowicem Raycą Kraśnickim Aktorem z iedney, a Uczciwą Wdową Maryną Kwaszowicą y Opiekunem iey Stanisławem Szczurkowicem Ławnikiem Przysięgłym Kraśnickim z drugiey strony. Skarżył się Aktor na Pozwaną o dług winny złotych sześćdziesiąt ieden Polskich który dług Nieboszczyk Małżonek iey Andrzej Kwaszowic zaciągnął był... na niwce Foxowską zwaney, y wyderkaufem do Konwentu Kraśnickiego po Nieboszczyku P. Janu Grząskowskim [Gryńkowskim?]... nie płaciła czynszu... [ciąg dalszy na #542]""",
        "uwagi": "Początek obszernego procesu majątkowego Szafrankowic vs Kwaszowica (ciąg dalszy na #542–#543).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 542,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 274r",
        "data_rok": "1662",
        "data_szczegolowa": "3 III 1662",
        "kategoria": "Replika Wdowy Kwaszowicy (1662 r.)",
        "osoby_i_podmioty": "Maryna Kwaszowica (wdowa), Wojciech Szafrankowic, Stanisław Szczurkowic, Andrzej Kwaszowic (zm.), Jan Grząskowski [Gryńkowski?] (zm.)",
        "kwoty_podatki": "61 złp / 20 złp / 60 złp",
        "opis_pozycji": "Obszerna replika wdowy Maryny Kwaszowicy przeciw rajcy Wojciechowi Szafrankowicowi (przyznanie jedynie 20 złp długu mężowskiego i skarga na areszt nałożony na jej własną niwkę).",
        "transkrypcja": """274

w trzymaniu tey Niwki będąc... tedy żądał Aktor aby ten dług zł 61 oddała albo żeby z tej Niwki Foxowskiey... Pozwana stanąwszy oblicze przed Sądem z asystencyą opiekuna swego takową replikę podała:
Skarży się na mnie P. Szafrankowic o zł 60 których mu nigdy nie winna pokazuię za to Oblig przed Sądem z Nieboszczykiem Małżonkiem moim z których przyznaię że Nieboszczyk wziął był złotych dwadzieścia na pogrzeb Cyrulika y z onego wezwania... a co się tycze innych długów z Nieboszczykiem moim oświadczenia iakoby miał zaciągnąć na kilka tysięcy to nieprawda... a teraz P. Szafrankowic położył areszt na Niwce moiey własney nie dopuszczając mi siewu... [ciąg dalszy na #543]""",
        "uwagi": "Kontynuacja z #541; dokończenie na #543.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 543,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 274v",
        "data_rok": "1662",
        "data_szczegolowa": "3 III 1662",
        "kategoria": "Deliberacja / Wyrok 72 złp / Egzekucja Trybunalska",
        "osoby_i_podmioty": "Wojciech Szafrankowic, Maryna Kwaszowica, Tomasz Kwaszowic, Łukasz Baczanowski [Paczanowski?], Jan Grymuszka, Maciej Tharzka, Wojciech Kurzowic, Paweł Kozycki, Jan Krzowski (woźny)",
        "kwoty_podatki": "72 złp (Baczanowski vs Grymuszka)",
        "opis_pozycji": "1) Deliberacja sądu w sprawie Szafrankowic vs Kwaszowica (odroczenie do 3 dni); 2) Wyrok w sprawie Łukasz Baczanowski [Paczanowski?] vs Jan Grymuszka o zapłatę 72 złp; 3) Relacja woźnego Jana Krzowskiego o trzykrotnym wywołaniu Pawła Kozyckiego z instancji rajców M. Tharzki i W. Kurzowica.",
        "transkrypcja": """274v

nie winna przeto ia proszę Sądu aby wolna od impeticiey Aktora... Aktor replicando wniósł że ma Oblig od Tomasza Kwaszowica... Sąd tedy ninieyszy Woytowski Radziecki y Ławniczy Przysięgły Kraśnicki uważywszy że ta Sprawa iest zawiła bierze sobie na Deliberatią do trzeciego dnia aby obie strony stanęły bez pozwu.

Int. Hon. Lucam Baczanowski [Paczanowski?] Actorem ac Hon. Joan. Grymuszka Citat.
Inhaerendo priori Decreto... nakazano było dług winny złotych siedmdziesiąt dwa zasiedzić do rąk Aktora oddać czego że nie uczynił Sąd ninieyszy nakazuie aby pomieniony dług zł 72 do rąk Aktora niezwłocznie oddał. Decretum ab utraque parte susceptum est.

Decretum ex parte Famatorum Mathiae Tharzka et Alberti Kurzowic Consulum Crasnicen. contra Paulum Kozycki in Contumatiam obtentum.
Providus Joannes Krzowski Offii Advocati et Scabin. Jurat. Crasnicen. Bedellus Juratus fecit rellationem ex instantia Famatorum Matthiae Tharzka et Alberti Kurzowic Consulum Crasnicen. że zniósłszy Pawła Kozyckiego y Małżonkę iego w Księgach Kraśnickich trzykroć razy wywołali... [ciąg dalszy na #544]""",
        "uwagi": "Dokończenie dekretu i intromisji przeciw Pawłowi Kozyckiemu na #544.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 544,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 275r",
        "data_rok": "1662",
        "data_szczegolowa": "3 III 1662",
        "kategoria": "Intromisja Trybunalska / Sprawa Zaginionego Dziecka",
        "osoby_i_podmioty": "Maciej Tharzka (rajca), Wojciech Kurzowic (rajca), Paweł Kozycki, Katarzyna Kozycka, Jan Drągi [Drąś?], Jan Pszczoła, Stanisław Szczurkowic, Stanisław Cichoń, Zofia Orłowa [Ortowa?], Paweł Jurek (opiekun), Szymon Szyngiel",
        "kwoty_podatki": "55 złp (egzekucja trybunalska na dobrach Kozyckiego)",
        "opis_pozycji": "1) Intromisja rajców Macieja Tharzki i Wojciecha Kurzowica w dobra Pawła i Katarzyny Kozyckich (w tym ogród na ul. Lubelskiej między placami Jana Drągiego i Jana Pszczoły) za 55 złp z dekretu Trybunału Zamojskiego; 2) Początek sprawy Zofii Orłowej [Ortowej?] i Pawła Jurka przeciw Szymonowi Szynglowi.",
        "transkrypcja": """275

razy pisany pozwany przybył... w dobrach iego takichże przystąpił... według Dekretu Sądu Najwyższego Trybunalskiego Zamoyskiego... na pięćdziesiąt pięć złotych fl 55... Sąd ninieyszy Woytowski Radziecki y Ławniczy Kraśnicki podaie Aktorom w dobra wszystkie, osobliwie iednak w Ogród na Ulicy Lubelskiey leżący między placem Jana Drągiego [Drąsia?] z iedney a placem Jana Pszczoły z drugiey strony... przez Sławetnych Stanisława Szczurkowica y Stanisława Cichonia Ławników Kraśnickich...
Eo incontinenti data et assignata est realis et effectualis Intromissio Authoritate Offii et Vigore Juris Famat. Matthiae Tharzka et Alberto Kurzowic Cons. Crasnicen. in Bona Pauli Kozycki et Catharinae Consortis eius...

Inter Hon. Zophiam Ortowa [Orłowa?] et Tutorem eius Paulum Jurek anteoppid. Crasnicen. Actores, ac Honestum Simonem Szyngiel anteoppid. Crasnicen. Citat.
[Ciąg dalszy na #545].""",
        "uwagi": "Ważna wzmianka topograficzna o ulicy Lubelskiej i egzekucji dekretu Trybunału Zamojskiego.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 545,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 275v",
        "data_rok": "1662",
        "data_szczegolowa": "3 III 1662",
        "kategoria": "Sprawa Zaginionego Dziecka i Opieki (1662 r.)",
        "osoby_i_podmioty": "Zofia Orłowa [Ortowa?], Paweł Jurek (opiekun), Szymon Szyngiel, Stanisław Szyngiel (zm.), Elżbieta Szynglowa (zm.), Maryna Szynglówna (dziecko zaginione)",
        "kwoty_podatki": "-",
        "opis_pozycji": "Dramatyczna skarga Zofii Orłowej [Ortowej?] (z opiekunem Pawłem Jurkiem) przeciw Szymonowi Szynglowi o zaginięcie 5-letniej bratanicy Maryny (córki zm. Stanisława i Elżbiety Szynglów) wraz z przejętym przez niego majątkiem sierocym; zeznania świadków i początek dekretu.",
        "transkrypcja": """275v

Na terminie dzisieyszym z dillatiey niegdy ferowaney do Sądu przypadłym Stanęła Zophia Ortowa [Orłowa?] przy obecności Dobrego Pawła Jurka przedmieszczanina Kraśnickiego Opiekuna swego do tego Aktu uproszonego takową skargę w parata copia spisaną przeciwko Uczciwemu Simonowi Szynglowi Przedmieszczaninowi Kraśnickiemu podała:
Łaskawy Panie Woycie społem z Ławnikami Sądzie Nieboszczyk Stanisław Szyngiel brat móy rodzony przybył z Żoną swoią Elżbietą która umieraiąc zostawiła Córkę imieniem Marynę w piątym roku będąca oboie zaś rodzice w przedmieściu Kraśnickim pomarli po których zgonie tenże Szymon Szyngiel tak dobra wszystkie powziął iakoby to dziecie do siebie odebrał obiecuiąc iak swoie własne wychować y oto trzeci rok będzie od przednowku że to dziecie Szymon Szyngiel gdzieś podział gdzie nie wiedzieć żeby ludzie o pogrzebie wiedzieli ale sam dlatego o nie nie dbał aby dobra pozostałe po rodzicach tego dziecięcia pod siebie pobrał, przeto ia proszę Sądu aby powiedział gdzie to dziecie podział gdyż ia iako Ciotka tego dziecięcia nie dam się ztąd ruszyć póki nie zobaczę tego dziecięcia lub nie odbiorę dóbr po bracie moim...

Pozwany oczywiście stanąwszy powiedział że to dziecie na pierwszym roku pomarło y pogrzebione zostało ale że świadków na to nie miał Sąd wysłuchał zeznań świadków z obu stron y przystąpił do Dekretu...

Decretum.
Sąd tedy ninieyszy Woytowski y Ławniczy Przysięgły Kraśnicki przesłuchawszy Controwersyi Stron obodwu y dobrze uważywszy... [ciąg dalszy na #546]""",
        "uwagi": "Niezwykle poruszająca sprawa zaginionego 5-letniego dziecka i majątku sierocego (dokończenie na #546).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 546,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 276r",
        "data_rok": "1662",
        "data_szczegolowa": "3–13 III 1662",
        "kategoria": "Dekret o Dziecko / Kwitacja / Sprzedaż Domu (1662 r.)",
        "osoby_i_podmioty": "Szymon Szyngiel, Zofia Orłowa [Ortowa?], Maryna Szynglówna, Sebastian Maraszek, Wawrzyniec Mysak, Marina Mysakowa, Marcin Starzyński, Stanisław Nawrocki, Stanisław Szczurkowic, Stanisław Cichoń, Grzegorz Onaszkowic, Andrzej Miedzianka",
        "kwoty_podatki": "5 złp (kwitacja Maraszka)",
        "opis_pozycji": "1) Koniec dekretu Orłowa vs Szyngiel (nakaz odszukania dziecka i zdania rachunku z dóbr); 2) Kwitacja Sebastiana Maraszka dla Wawrzyńca Mysaka i żony Mariny z 5 złp; 3) Sesja z 13 III 1662 r.: początek transakcji kupna-sprzedaży domu między Szl. Grzegorzem Onaszkowicem a Andrzejem Miedzianką.",
        "transkrypcja": """276

aby po odejściu tego dziecięcia Szymon Szyngiel miał iakie staranie żeby się o nim pytał gdzie się podziało, nakazuie Pozwanemu aby pilnie się o to dziecie pytał gdzie się podziało y oną sprawę prowadził wedle Działaństwa Dekretowego gdyby tego nie uczynił pozwala się mu rzetelna sukcesya dziecięcia do kielku lat dorasta dla lepszej wiary y pewności powinien będzie z każdego miejsca lub ze wsi lub z miasta gdzieby tylko tego dziecięcia szukał przynieść Atestatią iako go prawdziwie szukał. Quod attinet dóbr Nieboszczykowskich na to dziecię należących które dobra w przytomności tychże Urzędu albo do rąk Aktorki opieki dziecięcey oddać powinien... Decretum ab utraque parte susceptum est.

Sebastianus Maraszek Laurentium Mysak et Consortem eius Marinam de Sorte Quietant.
Przed Urzędem y Aktami ninieyszemi Woytowskiemi y Ławniczemi Przysięgłemi Kraśnickiemi stanąwszy oblicze dobrze urodzony Sebastian Maraszek brat rodzony Mariny Maraszkówny Małżonki Wawrzyńca Mysaka dobrowolnie zeznał iż mu się dosyć stało w odebraniu złotych pięciu zasądzonych dekretem z dnia 17 II 1662... kwituie y wolnym czyni.

Actum Coram Offo Advocati p[rae]sente D. Advocato praesentibus Famat. Martino Starzyński, Stan. Nawrocki, Stan. Szczurkowic et Stan. Cichoń Scabinis Jurat. Crasnicen. Fria 2da ante Festum S. Josephi Confessoris proxi Anno Dni 1662 [13 III 1662].

Mercipotus Enosi D. Gregorii Onaszkowic cum Hon. Andrea Miedzianka Cive Crasnicen. [ciąg dalszy na #547].""",
        "uwagi": "Wpisy z 3 i 13 III 1662 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 547,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 276v",
        "data_rok": "1662",
        "data_szczegolowa": "10–13 III 1662",
        "kategoria": "Sprzedaż Domu na ul. Kościelnej / Areszt / Manifestacja (1662 r.)",
        "osoby_i_podmioty": "Wojciech Janaszkowic (wójt), Andrzej Miedzianka, Anna Miedziankowa, Stanisław Szczurkowic (landwójt / opiekun), Grzegorz Onaszkowic (szlachetny), Marika [Maryna?] Onaszkowicowa, Stanisław Kopyto [Kogut?], Wojciech Szafrankowic (rajca), Paweł Listowski (zm.), Marek Dłanowski (kramarz), Jan Krzowski (woźny), Maryna Kwaszowica (wdowa)",
        "kwoty_podatki": "130 złp (sprzedaż domu na ul. Kościelnej)",
        "opis_pozycji": "1) Sprzedaż domu na ulicy Kościelnej przez Andrzeja i Annę Miedzianków na rzecz Szl. Grzegorza i Mariki Onaszkowiców za 130 złp (13 III 1662); 2) Sesja z 10 III 1662 r.: areszt Wojciecha Szafrankowica na skrzynię zm. Pawła Listowskiego u kramarza Marka Dłanowskiego; 3) Manifestacja Wojciecha Szafrankowica przeciw wdowie Marynie Kwaszowicy.",
        "transkrypcja": """276v

W Domu Sławet. Pana Waldego Janaszkowica Woyta y Sędziego Przysięgłego Kraśnickiego przy obecności Jego samego y Sławetnych Panów Ławników wyżey opisanych przybyli... Uczciwy Andrzej Miedzianka z Małżonką swoią Anną Mieszkańcy Kraśniccy także z Opiekunem swoim Sławetnym Stanisławem Szczurkowicem Landwójtem Kraśnickim dobrowolnie przedali Dom swóy własny na Ulicy Kościelney między domem Stanisława Kopyta [Koguta?] z iedney, a z drugiey strony pustego placu Bołtowskiego [Bołkowskiego?] za Summę pewną złotych Polskich Sto Trzydzieści Szlachetnemu Grzegorzowi Onaszkowicowi y Małżonce iego Marice [Marynie?] kupcom z drugiej strony... Litkup zapisuią.

Actum Coram Offo Composito Advocati Consulari et Scabin. Jurat. Crasnicen. Fria 6ta ante Festum S. Gregorii Papae proxa 1662 [10 III 1662].

Famat. Albertus Szafrankowic Consul Crasnicensis Arrestum imponit Super arcam Paratam Pauli Listowski.
Do Urzędu zobopólnego Woytowskiego Radzieckiego y Ławników Przysięgłych Kraśnickich przyszedłszy oblicze Sławetny Woyciech Szafrankowic Rayca Kraśnicki położył Areszt na Skrzynię Nieboszczyka Pawła Listowskiego będącą u Marka Dłanowskiego Kramarza względem długu dziesiątego... przez Opatrznego Jana Krzowskiego Sługę Przysięgłego.

Manifestatur Famat. Albertus Szafrankowic contra Hon. Marinam Kwaszowicowa Viduam.
Przed Urzędem zobopólnym Woytowskim Radzieckim y Ławnikami Przysięgłemi Kraśnickiemi stanąwszy oblicze Sławetny Woyciech Szafrankowic Rayca Kraśnicki oświadczył się... [ciąg dalszy na #548]""",
        "uwagi": "Wpisy z 10–13 III 1662 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 548,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 277r",
        "data_rok": "1662",
        "data_szczegolowa": "14–15 III 1662",
        "kategoria": "Obdukcja Ran (Zacharski vs Trela) / Sesja Sądowa (1662 r.)",
        "osoby_i_podmioty": "Wojciech Szafrankowic, Maryna Kwaszowica, Paweł Zacharski, Stanisław Trela, Stanisław Szczurkowic (ławnik), Stanisław Cichoń (ławnik), Stanisław Nawrocki (ławnik), Grzegorz Fox (ławnik)",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Koniec manifestacji Wojciecha Szafrankowica przeciw Marynie Kwaszowicy; 2) Sesja z 14 III 1662 r.: obdukcja ran Pawła Zacharskiego pobitego przez Stanisława Trelę przy powrocie z piwem od Żydówki (wyrwanie konwi i pobicie kijem); 3) Nagłówek sesji z 15 III 1662 r.",
        "transkrypcja": """277

oświadczył się przeciwko Uczciwey Wdowie Marynie Kwaszowicy y dał zapisać pilność swoią że ona wiedząc dobrze o terminie dzisieyszym do rozprawy między stronami przypadaiącym nie stawa.

Actum Fria 3tia ante Festum S. Josephi Confessoris 1662 [14 III 1662].
Obductio Pauli Zacharski et Rellatio Dnorum Scabinorum.
Do Urzędu y Akt ninieyszych Woytowskich y Ławniczych Przysięgłych Kraśnickich przyszedłszy oblicze Uczciwy Paweł Zacharski Sługą gruntowy... protestatus est in et contra Providum Stanislaum Trela pro eo, iż przyszła Żydówka stara po niego aby ią przyprowadził piwa nosić do karczmy y gdy wszedłszy do karczmy niósł konew piwa w ręku, a Stanisław Trela przyszedłszy wyrwał mu konew z ręki y dał mu w łeb kijem aż się krwią zalał...
Na którą obdukcyą Sławetni Stanisław Szczurkowic y Stanisław Cichoń Ławnicy Przysięgli Kraśniccy wyiechali y widzieli pomienionego pobitego... przeciwko któremu iterum atque iterum protestatus est.

Actum Coram Offo Advocati p[rae]sente D. Advocato praesentibus Famat. Stan. Nawrocki, Stan. Szczurkowic, Gregorio Fox et Stan. Cichoń Scabinis Jurat. Crasnicen. Fria 4ta ante Festum S. Josephi Confessoris proxa 1662 [15 III 1662].""",
        "uwagi": "Wpisy z 14–15 III 1662 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 549,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 277v",
        "data_rok": "1662",
        "data_szczegolowa": "15 III 1662",
        "kategoria": "Spór Rajców / Egzekucja Podatków u Żyda Lejby (1662 r.)",
        "osoby_i_podmioty": "Marcin Sitarski (burmistrz), Maciej Konieca [Konopka?] (rajca dawny), Maciej Jerzykowic (egzaktor), Lejba (Żyd), Jan Zacharski (świadek)",
        "kwoty_podatki": "-",
        "opis_pozycji": "Sesja z 15 III 1662 r.: 1) Dylacja w sporze burmistrza Marcina Sitarskiego ze starym rajcą Maciejem Koniecą [Konopką?]; 2) Zeznania Macieja Koniecy i Jana Zacharskiego dla egzaktora miejskiego Macieja Jerzykowica o zajściu podczas egzekucji podatków (zabrania siana jako fantu) u Żyda Lejby.",
        "transkrypcja": """277v

Int. Famatum Martinum Sitarski Proconsulem Crasnicen. Actorem ac Famat. Mathiam Konieca [Konopka?] Consulem Antiquum Crasnicen. Citat.
Dana y pozwolona iest dillatia Pozwanemu do niedziel dwóch na przygotowanie się do Sprawy.

Testimonium ex parte Honesti Mathiae Jerzykowic Exactoris et Justificationis Offii coram Joan. Batiyj [?] productum.
Ad instantiam Dni Mathiae Jerzykowic Civis Crasnicen. Exactoris Offii Consulari Crasnicen. Testes infrascripti per Bedellum Juratum adhibiti...

Ac in primis Famat. Mathias Konieca [Konopka?] Civis et Consul antiquus Crasnicen. in Vim suae et fidelis rellationis sub Juramento super Offm suum recognovit: We czwartek przeszły zabraliśmy byli siano Sławetne do Żyda Leyby za nie zapłacony podatek do którego po przedtem upominano... a w tem przyszedł Pan Burmistrz z sługami y zacięto się spierać o to siano że Burmistrz bronił Żyda mówiąc co się tu dzieje y kazał oddać siano...

2dus Testis Providus Joannes Zacharski post praestitum examen... sub Juramento corporali... recognovit: Przyszedłem z potrzeby swey do Żydówki Zelkowey [Lejbowey?] a gdy wyszedłem widziałem że pobili sługów przy sianie...""",
        "uwagi": "Ostatnia karta składki z 1662 r.; na kolejnym skanie #550 księga wraca do roku 1683!",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 550,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 278r",
        "data_rok": "1683",
        "data_szczegolowa": "1683",
        "kategoria": "Dekret (25 złp) / Areszt Roli Zdebiowskiej (Powrót do 1683 r.)",
        "osoby_i_podmioty": "Jan Dębnicki (woźny przysięgły), Wojciech Chudzik, Katarzyna Zdebikówna (Chudzikowa), Tomasz Zdebik",
        "kwoty_podatki": "25 złp (zasądzone z ćwierci roli)",
        "opis_pozycji": "Powrót księgi do roku 1683: 1) Koniec dekretu zasądzającego 25 złp z ćwierci roli (z odesłaniem w sprawie listu z zamku); 2) Relacja woźnego Jana Dębnickiego o założeniu aresztu z instancji Wojciecha Chudzika i jego żony Katarzyny Zdebikówny na ćwierci roli Zdebiowskiej przeciw Tomaszowi Zdebikowi.",
        "transkrypcja": """278 1683.

et Officium Advocatiale et Scabinale Crasnicense Partium suprascriptarum ambarum personaliter coram Se comparentium controversiis auditis et intellectis eoque considerato Quandoquidem contra Decretum Actori re praestanda Solutione Florenorum Viginti quinque Polonicalium de quarta Parte Lanei provenientium Decreto Offii praesentis adiudicata huiusque non satisfecit Proinde in termino satisfacere et litis expensas eidem solvat mandavit. Quoad vero Ratum ex quo Status allegat ab Arce Crasnicensi illud sibi excusandum esse eo si ita est ut allegat Status datur Decretum.

[Na marginesie: Relatio Bedelli impositi Arresti super quarta parte Lanei Zdebiowska ad Instantiam Alberti Chudzik concessi.]
Ad Officium et Acta praesentia Advocatialia et Scabinalia Crasnicensia personaliter veniens Providus Joannes Dębnicki Bedellus Offii praesentis Juratus in Vim suae verae ac fidelis Relationis recognovit Quia ille ex Mandato Offii praesentis ad Instantiam Honesti Alberti Chudzik suo et Honestae Catharinae Zdebikowna Consortis suae Nomine agentis, tantum Juridicum Arrestum in et super quarta Parte Lanei Zdebiowska dicta suprascriptam Consortem Instantis Jure Divino et naturali Successionis titulo concernente die hodierna imposuit et ne eandem Partem Lanei Honestus Thomas Zdebik Anteoppidanus Crasnicensis ad experiundum cum Instante Judicium terminare audeat Authoritate Offii praesentis inhibuit, eundemque ad videndum et audiendum idem arrestum conservari citavit. Sic et non aliter factum esse referens, de quo hanc suam fidelem per expressum fecit Relationem.""",
        "uwagi": "Powrót chronologiczny z 1662 r. (#531–#549) do roku 1683 (oznaczono '1683' u góry karty 278r).",
        "link_swa": SWA_LINK
    }
]

data.extend(new_records)
with open('/home/ubuntu/workspace/Gen/main_data_j21_part22.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part22.json: {len(data)} skanow.")
