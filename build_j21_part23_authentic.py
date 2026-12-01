import json

with open('/home/ubuntu/workspace/Gen/main_data_j21_part22.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

data = [r for r in data if r['nr_skanu'] <= 550]

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"

new_records = [
    {
        "nr_skanu": 551,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 278v",
        "data_rok": "1683",
        "data_szczegolowa": "4 V 1683",
        "kategoria": "Kwitacja Rodzinna (25 złp)",
        "osoby_i_podmioty": "Katarzyna Kiliankowa, Wawrzyniec Kilianek, Stanisław Kafarski (opiekun), Grzegorz Łazik [Łozik?], Agnieszka Łazikowa [Łozikowa?], Zuzanna Magierowska (zm. matka), Wawrzyniec Czichietka [?] (1. mąż), Stanisław Magierowski (2. mąż)",
        "kwoty_podatki": "25 złp",
        "opis_pozycji": "Akt z 4 V 1683 r.: kwitacja Katarzyny Kiliankowej (w nieobecności męża Wawrzyńca Kilianka, w asyście opiekuna Stanisława Kafarskiego) dla szwagra Grzegorza Łazika [Łozika?] i przyrodniej siostry Agnieszki z sumy 25 złp za półćwierć roli po zm. matce Zuzannie (primo voto Czichietkowej [?], secundo voto Stanisławowej Magierowskiej).",
        "transkrypcja": """278v

Relationem Quod Actis praesentibus connotatum est.

Actum Feria Tertia post Dominicam Misericordiae proxima Die Quarta Maji Ao Dni 1683 [4 V 1683].
[Na marginesie: Kiliankowa quietat Łazikow Coniuges de 25 florenis.]
Coram Officio et Actis praesentibus Advocatialibus et Scabinalibus Crasnicensibus personaliter comparens Honesta Catherina Honesti Laurentii Kilianek Anteoppidani Crasnicensis Consors legitima absente dicto Marito sui in assistentia Famati Stanislai Kafarski sui pro tunc Tutoris ad hunc Actum assumpti et officiose approbati agens sana Mente et Corpore existens palam libere ac per expressum recognovit praesentibusque recognoscit Quia illa Honestum Gregorium Łazik [Łozik?] Anteoppidanum Crasnicensem et Agnetem Consortem eius legitimam Sororem suam Uterinam de Summa Florenorum Viginti quinque Polonicalium de media quarta Parte Lanei alias z pułćwierci Łanu ad Se Jure naturalis Successionis post fata Honestae Zuzannae primi Laurentii Czichietki [?] secundi autem Voti Stanislai Magierowski Consortis Matris utriusque Partis devoluta Decreto Offii praesentis adiudicata et realiter ac in effectu de manibus praefatae sororis suae percepit et numeravit tum de eadem actione eo Nomine Sibi fatis sorori suae Tutoribus eius Marito ad Offm praesentem... quietat perpetuo praesentibus et in aevum Nihil amplius dictis Dominis fratris ac praefatae... [ciąg dalszy na #552].""",
        "uwagi": "Cenna genealogia macierzysta Katarzyny Kiliankowej i Agnieszki Łazikowej (córki Zuzanny z dwóch małżeństw).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 552,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 279r",
        "data_rok": "1683",
        "data_szczegolowa": "4–5 V 1683",
        "kategoria": "Kwitacja (cd.) / Spór Nawrocki vs Wardęga",
        "osoby_i_podmioty": "Katarzyna Kiliankowa, Grzegorz Łazik [Łozik?], Agnieszka Łazikowa, Stanisław Nawrocki (rajca dawny), Jakub Wardęga, Jan Młodowski (wójt)",
        "kwoty_podatki": "60 złp (wzmianka o składce)",
        "opis_pozycji": "1) Koniec kwitacji Katarzyny Kiliankowej dla Grzegorza i Agnieszki Łazików; 2) Sesja z 5 V 1683 r.: wznowienie procesu Stanisława Nawrockiego przeciw Jakubowi Wardędze (odpowiedź Wardęgi powołującego się na kompromis spisany przez wójta Jana Młodowskiego w sprawie świni, konia i 60 złp).",
        "transkrypcja": """279

statos Successoresque eorum reservando aut quovis modo excipiendo verum totalem et effectualem Satisfactionem in praemissis per eosdem Quietatos recognovit Sibi praestitam Satisfactionem suo Nomine causam et Actionem ratione praemissorum spem Quietatis ad Officium praesens institutam et alios suos Terminos atque quamvis Decreta ea in Causa subsecuta abrogat annihilat nulliusque Momenti esse declarant perpetuumque ratione praemissorum Sibi et Suis Successoribus imponit ac indicit Silentium. Praesenti Recognitione quietatoria ad praemissa mediante.

Actum Feria Quarta post Dominicam Misericordiae proxima Die 5ta Maji Ao Dni 1683 [5 V 1683].
[Na marginesie: Inter Stanislaum Nawrocki Actorem et Jacobum Wardega Citatum.]
Na Terminie dzisieyszym z Dilatiey na odpowiedź pozwoloney Sławetny Stanisław Nawrocki Rayca dawny Kraśnicki Sprawy ninieyszey Aktor ponowił Skargę swoię w sprawie przeciwko Jakubowi Wardędze Pozwanemu intentowaney według Propositiey na pierwszym Terminie zafundowaney prosząc z niego sprawiedliwości.
Ex adverso Citatus personaliter comparens Respondendo per directum intulit że mię niesłusznie Pan Nawrocki o świnię Ubogiego Człowieka y do dobytku przywodzi gdyż mi był nie powinien świni brać y konia mi czyni wziąć; a do tego iuż ta Sprawa była przed JMością Panem Młodowskim y pokazał Kompromis pokazał też y potwierdzenie Kompromisu przez Pana Młodowskiego napisane. Wniósł y to że według Kompromisu Pan Nawrocki nie miał mi dać ani za świnię, ani za konia że mi tedy konia wziął... [kustosz: wziął]""",
        "uwagi": "Początek wielkiego sporu Stanisława Nawrockiego z Jakubem Wardęgą (ciąg dalszy na #553–#555, #559–#563).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 553,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 279v",
        "data_rok": "1683",
        "data_szczegolowa": "5 V 1683",
        "kategoria": "Spór Nawrocki vs Wardęga (Replika)",
        "osoby_i_podmioty": "Stanisław Nawrocki, Jakub Wardęga, Jan Młodowski (wójt)",
        "kwoty_podatki": "60 złp (wzmianka)",
        "opis_pozycji": "Replika Stanisława Nawrockiego w sprawie przeciw Jakubowi Wardędze (wyjaśnienie roli wójtów i dziesiętników przy szacowaniu składek oraz nieobecności wójta Jana Młodowskiego przebywającego w Gdańsku).",
        "transkrypcja": """279v

wziął na Poli iako się przyznał tedy to uczynił z rozkazania Pana Młodowskiego: bo y nakładów od tegoż Pana Nawrockiego (iako allegavit) przyszło mi Złotych Sześćdziesiąt. Wnosząc to że iuž kom ieden był cały Żądał tedy Sądu aby był od Impeticiey Aktora wolny y żeby go więcey nie turbował.

Actor Replicando intulit żem ia nie brał Pozwanemu świni żadnych anim ich na swóy prywatny pożytek obrócił; ale ex autoritate brali Woytowie y inni szacowali a czemu Pozwany przed Aktami tchórzy? czemu aby był z Aktami oddał a słusznie odebrał będąc obestany oddać nie chciał y owszem z pozwanymi odpowiedział niech ich sobie Panowie siedzą. Jest Relatia wywiedziona z Aktorów y iasnie się to pokaże tak z Woytów Przedmieyskich iako y Dziesiętników. Konia mu nigdy nie brałem ani o tym wiem. A czemu oto przez lat kilkanaście milczał y Ociec iego? bo im to iuż Pospólstwo nagrodziło. Że Sąd Pana Młodowskiego alleguie nie mógł mię Pan Młodowski sądzić ale wprzód Mieyski Urząd dopiero przez Appellatią ieżliby należała do mego Samego. Lecz Pan Młodowski zmówiwszy się iakom w Propositiey wniósł z mienionemi przeciwko mnie... nienależyty zagaieł mnie zaraz przez Pozwanego stawać y odpowiedać przymusił iako chciał... [kustosz: dzit]""",
        "uwagi": "Kontynuacja na #554.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 554,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 280r",
        "data_rok": "1683",
        "data_szczegolowa": "5 V 1683",
        "kategoria": "Spór Nawrocki vs Wardęga (Replika cd.)",
        "osoby_i_podmioty": "Stanisław Nawrocki, Jakub Wardęga, Jan Młodowski (wójt)",
        "kwoty_podatki": "26 złp (świnia), 15 złp (koń), 120 złp (dwa młode konie)",
        "opis_pozycji": "Dalszy ciąg repliki Stanisława Nawrockiego przeciw Jakubowi Wardędze: wspomnienie pobytu Pana Wójta we Gdańsku, przymuszenie do kompromisu oraz zestawienie szkód: 26 złp za świnię, 15 złp za konia i 120 złp za dwa młode konie.",
        "transkrypcja": """280

dzit kompromis wysadzić Chciałem approbować nie dopuścił. Na ostatku mi konia gwałtownie wziąć kazał Niech przyznaią summę na dobrym sumieniu którzy przy tym kompromisie byli żem ia go przyimować nie chciał protestowałem się. W ostatku do przyiazdu Pana Woyta który na ten czas we Gdańsku był iako tego wszystkiego wiadomego brałem sobie Nie słuchano tego ale mię do płacenia Wardędze przymuszono. Niech y to na ostatku Pozwany pokaże ieśli ten Sąd y Kompromis w Aktach iest; czego nie pokaże. Ale nad to pokazuie że JM. P. Młodowski Dobrodziey iako niesłuszny ten kompromis zganił y skassował y świnie zabrane zasię płacić kazał. A że wnosi Wardęga Pozwany żem mu nie stał według kompromisu za świnie y konie y dlatego konia z pola wyprzągł tedy to źle mówi. Gwałtowny to na mnie y nagły Sąd był; nie wypuszczono mię ażem mu za świnię Złotych dwadzieścia sześć położyć musiał. Za konia Złotych Piętnaście. A on sobie pretendował iakieś nakłady na Złotych sześćdziesiąt; te to snać co Panu Młodowskiemu dał dla tey Sprawy Tedy potem naiechawszy na Pole koni mi parę wziął które przed Sądy z mego, a to w tych nakładach, sam nie wiem iakich. A co wnosi że ślepy był móy ieden koń nie brać mi ich było. Konie to były młode piękne bo ich znali ludzie dobre za które miałbym był zawsze Złotych Sto dwadzieścia... [kustosz: orzywie]""",
        "uwagi": "Wzmianka o pobycie wójta w Gdańsku oraz cenach koni (120 złp za parę młodych koni).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 555,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 280v",
        "data_rok": "1683",
        "data_szczegolowa": "5 V 1683",
        "kategoria": "Spór Nawrocki vs Wardęga (Duplika i Zwołanie Sądu Złożonego)",
        "osoby_i_podmioty": "Jakub Wardęga, Stanisław Nawrocki, Jan Młodowski",
        "kwoty_podatki": "-",
        "opis_pozycji": "Duplika Jakuba Wardęgi w sprawie z Stanisławem Nawrockim oraz dekret sądu wójtowsko-ławniczego zwołujący na oktawę sąd złożony obu urzędów ze starszymi pospólstwa, wójtami przedmiejskimi i dziesiętnikami (z powodu wagi publicznej sporu o składki miejskie).",
        "transkrypcja": """280v

orzywie się tedy y niesłusznie Pozwany Wardęga broni, z którego ia proszę nie odłoczney świętey Sprawiedliwości.

Duplicando Pozwany wniósł y to że ia przy Dekretach Pana Młodowskiego stawam iuż to ta Sprawa osądzona y stoi mię to kosztem na Złotych kilkadziesiąt niech mię więcey proszę Pan Nawrocki nie turbuie.

Sąd tedy Woytowski y Ławniczy Kraśnicki niewdaiąc się in Disquisitionem tey sprawy na dzisieyszy Termin przypadaiącey; a Uważając to że to sprawa de novo emergenti Jeśli Burmistrz Składki które ex autoritate de consensu totius Communitatis wybieraią y one na pospolite potrzeby Mieyskie obracaią y temerarios w oddaniu Podatków grabią ma bydź sądzony y stoi in toxovimen rei ut hanc causam ad octavam Na którym Terminie ma oboy Sąd tak Radziecki Woytowski y Ławniczy Kraśnicki na tę sprawę zasieść y convocowawszy oraz y starszych z Pospólstwa także Woytów Przedmieyskich y Dziesiętników dla Informatiey iako wiadomych tego wszystkiego dla lepszego rozsądzenia tey sprawy na ten czas quod Juris et aequitatis fuerit Decisio stanie. Stronom obiema assignando Terminum peremptorium Decrevit Decreti praesentis Vigore.
Quod Decretum ab Utraque Parte susceptum.""",
        "uwagi": "Zwołanie szerokiego sądu złożonego z udziałem starszych pospólstwa, wójtów przedmiejskich i dziesiętników (odbyło się 12 V 1683 r., zob. #559–#562).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 556,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 281r",
        "data_rok": "1683",
        "data_szczegolowa": "7 V 1683",
        "kategoria": "Protestacja Cechu Kuśnierskiego / Spór o Rolę",
        "osoby_i_podmioty": "Bartłomiej Gnidmowicz [Gnidmiewicz?], Wojciech Rata [Rafa?], Jan Gnidmowicz, Stanisław Lęskowic [Łęskowic?], Tomasz Paszkowic (kuśnierz / cechmistrz), Stanisław Sadzik, Andrzej Jasiewicz, Jakub Sadzik (zm.), Dorota Mataczka [Matziorka?]",
        "kwoty_podatki": "kilkaset złotych (szkoda w cechu kuśnierskim)",
        "opis_pozycji": "1) Protestacja młodszych braci cechu kuśnierskiego (Bartłomiej Gnidmowicz, Wojciech Rata, Jan Gnidmowicz, Stanisław Lęskowic) przeciw cechmistrzowi Tomaszowi Paszkowicowi o zadłużenie cechu na kilkaset złotych i brak rachunków; 2) Sesja z 7 V 1683 r.: początek sprawy Stanisława Sadzika przeciw Andrzejowi Jasiewiczowi (synowi zm. Jakuba Sadzika i Doroty Mataczki).",
        "transkrypcja": """281

Ad Officium et Acta Compositi Officii scilicet Consularis Advocatialis et Scabinalis Crasnicensis personaliter venientes Honesti Bartholomeus Gnidmowicz [Gnidmiewicz?] Albertus Rata [Rafa?] Joannes Gnidmowicz et Stanislaus Lęskowic [Łęskowic?] Fratres Juniores Contubernii Pellionum Cives Crasnicenses solennissime modis quibus de Jure potuerunt quam firmissimis suo et aliorum dicti Contubernii Fratrum nomine manifestati et protestati sunt in et contra Famatum Thomam Paszkowic Pellionem Civem Crasnicensem pro eo, Iż pomieniony Sławetny Paszkowic tak wiele razy bywszy Cechu Kuśnierskiego Starszym Cech pomieniony zubożył i w dług wprowadził y na kilkaset Złotych poszkodował, a cowiększa żadnego Cechmistrzostwa swego według zwyczaiu w każdym Cechu zachowanego Rachunku nie uczynił. A nadto źle y niecnotliwie zachowawszy się w Kontumatiey dla czego by Przełożeni sobie nie powinni w rządy cechowe się wdawać. Przeto pomienieni Protestantes powtórnie protestuią się przeciwko niemu o to, tego wszystkiego mu dowieść y tempore et loco competentibus z nim czynić. Quam se praesentem Protestationem.
[Na marginesie: Protestantur Fratres Contubernii Pellionum Juniores contra Fam. Paszkowicz.]

Actum Feria Sexta ante Dominicam Jubilate proxima Die 7ma Maji Ao Dni 1683 [7 V 1683].
Na Terminie dzisieyszym z Dilatiey do czterech Niedziel pozwoloney Pozwany Stanisław Sadzik [Aktor Stanisław Sadzik] Pozwanego niegdy Jakuba Sadzika z Dorotą Mataczką [Matziorką?]... [ciąg dalszy na #557].""",
        "uwagi": "Cenne źródło do dziejów cechu kuśnierskiego w Kraśniku (bunt młodszych braci przeciw cechmistrzowi Tomaszowi Paszkowicowi).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 557,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 281v",
        "data_rok": "1683",
        "data_szczegolowa": "7 V 1683",
        "kategoria": "Spór o Półćwierć Roli (Sadzik vs Jasiewicz)",
        "osoby_i_podmioty": "Stanisław Sadzik, Andrzej Jasiewicz, Jakub Sadzik (zm.), Dorota Mataczka [Matziorka?]",
        "kwoty_podatki": "30 złp + 20 złp (spłata długów rodzicielskich)",
        "opis_pozycji": "Kontynuacja sprawy Stanisław Sadzik vs Andrzej Jasiewicz: wyjaśnienie pozwanego (brata przyrodniego) o spłacie długów po rodzicach (30 złp i 20 złp) i wieloletnim posiadaniu półćwierci roli; dylacja 4-niedzielna na dokumenty.",
        "transkrypcja": """281v

Mataczką [Matziorką?] rodzonego Syna, ponowił Skargę swoię przeciwko Pozwanemu Jasiewiczowi Przedmieszczaninowi Kraśnickiemu w sprawie o półćwierci Roli iakoby niesłusznie Prawem nabyłey Pozwanemu intentowaney.
[Na marginesie: Stanislaus Sadzik Actor contra Jasiewicz Citatum.]

Z przeciwney Strony stawaiąc Uczciwy Andrzej Jasiewicz per directum to wniósł że nic nie może tego Aktor zadawać abym nie miał słusznym Prawem tey pułćwierci Roli o którą mię pozywa trzymać. Albowiem Brat móy starszy bywszy Ociec Aktorów na nią długów kilkanaście których nie mógł od niego odyskać, zapłaciłem mu po tym za nią Złotych Trzydzieści y Dwadzieścia na osądzonych samego dał Złotych 20 a po tym tę pułćwierć Roli pomieniony Brat móy puścił mi w zamianę za inszą Rolę w zupełney własności... przeto proszę o wywiedzenie brata mego dobrym prawem nabywszy trzymać ią przedemną lat kilkanaście tedy y ia z niey nie powinnem ustępować y proszę od Impeticiey Aktora o uwolnienie.

Replicando Pars Actorea intulit a osobliwie Matka moia że Brat Pozwanego tę pułćwierć Roli wezelkami temi któremi dawał zastawił ale prawa na nie nie pokazuie Petens ut supra.

Et Officium Advocatiale et Scabinale Crasnicense Partium ambarum Controversiis auditis Dilationem Citato ad inquirenda alia documenta pro Defensione sui ad quatuor... [kustosz: septimanas]""",
        "uwagi": "Kontynuacja na #558.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 558,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 282r",
        "data_rok": "1683",
        "data_szczegolowa": "30 IV – 7 V 1683",
        "kategoria": "Spór o Półćwierć Sułki / Przysięga Grząski",
        "osoby_i_podmioty": "Stanisław Sadzik, Andrzej Jasiewicz, Katarzyna Darszyna [Darzyna?], Jan Grudniewicz (opiekun), Wawrzyniec Piotrowski, Grzegorz Sułka (zm.), Jan Młodowski (wójt), Szymon Grząska [Grzązka?], Jan Jasiewicz",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Koniec dylacji Sadzik vs Jasiewicz; 2) Pozew Katarzyny Darszyny [Darzyny?] (z opiekunem Janem Grudniewiczem) przeciw Wawrzyńcowi Piotrowskiemu o półćwierć roli po zm. Grzegorzu Sułce (dylacja 1-niedzielna do przyjazdu wójta Jana Młodowskiego); 3) Wykonanie przysięgi przez Szymona Grząskę [Grzązkę?] przeciw Janowi Jasiewiczowi (z dekretu z 30 IV 1683 r.).",
        "transkrypcja": """282

septimanas concessit Decreti praesentis Vigore. Quod Decretum ab Utraque Parte susceptum.

In Termino hodierno ex Citatione Verbali legitime ad praesens incidente Honesta Catherina Darszyna [Darzyna?] Vidua in assistentia Honesti Joannis Grudniewicz Consanguinei et Tutoris sui agens salva quemvis Alienatione proposuit in et contra Honestum Laurentium Piotrowski Citatum pro eo że pozwany trzyma Rolę pułćwierci Nieboszczyka Grzegorza Sułki, którego tu teraz nie masz, nie wiedzieć iakim prawem zażywa y spustoszył ią, proszę iako Siostra Stryieczna pomienionego Sułki aby się iey o to sprawił.
[Na marginesie: Catherina Darszyna Actrix contra Laurentium Piotrowski Citatum.]

Ex adverso Citatus personaliter comparens intulit że tę pułćwierć Roli P. Woyt trzymał w zastawie za długi albo raczey zaręczował, a ia zaś po tym teraz lubom ią siał tedym za tego nie donosił bez dozwolenia Urzędu iako w tey roli mieszkać y proszę sobie Dilationem do stawienia Pana Młodowskiego na przyszłe Sądy iako tego wiadomego.

Et Officium Advocatiale et Scabinale ex petito Dilationem ad primam Juris Citato concessit sub eodem Juris Vigore.

In Causa Simonis Grząska [Grzązka?] Anteoppidani Crasnicensis ratione consersionis Porci contra Honestum Joannem Jasiewicz Citatum intentata praestitit Juramentum iuxta Rotham in Decreto Feria Sexta ante Dominicam Misericordiae proxima Die Ultima Aprilis Ao 1683tio lata et liber ab impetitione Actoris pronunciatus est.
[Na marginesie: Praestitit Juramentum Jasiewicz in Causa cum Simone Grząska.]""",
        "uwagi": "Wpisy z 7 V 1683 r. oraz wzmianka dekretu z 30 IV 1683 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 559,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 282v",
        "data_rok": "1683",
        "data_szczegolowa": "12 V 1683",
        "kategoria": "Sąd Złożony (Nawrocki vs Wardęga)",
        "osoby_i_podmioty": "Stanisław Nawrocki (rajca dawny), Jakub Wardęga, Dudkowic (egzaktor)",
        "kwoty_podatki": "-",
        "opis_pozycji": "Sesja połączonego sądu z 12 V 1683 r. w sprawie Stanisława Nawrockiego przeciw Jakubowi Wardędze: przedstawienie inkwizycji i relacji egzaktora Dudkowica oraz żądanie wyjaśnień od wójtów i dziesiętników przedmiejskich.",
        "transkrypcja": """282v

Actum coram composito Officio Advocatiali Consulari et Scabinali Crasnicensi Jurato Feria Quarta post Dominicam Jubilate proxima Die Duodecima Maji Anno Dni 1683 [12 V 1683].

[Na marginesie: Inter Stanislaum Nawrocki Actorem et Jacobum Wardega Citatum.]
Na Terminie dzisieyszym ex Reiectione przypadaiącym Sławetny Stanisław Nawrocki Rayca dawny Kraśnicki sprawy ninieyszey Aktor ponowił sprawę swoię Jakubowi Wardędze według swoiey Propositiey originalney do Urzędu ninieyszego intentowaney Prosząc według pomienioney Propositiey y dowodów na przeszłym Terminie wniesionych nieodwłoczney świętey Sprawiedliwości.

Pozwany oczywiście stanąwszy referował się do swoiey także obrony y Kompromisu na przeszłym Terminie allegowanego petens ab impetitione Actoris libertatem.

Actor insuper produkował Inquisitią y Relatią Dudkowica Exaktora na ten czas będącego gminnych. Także żądał Urzędu aby Woytowie y Dziesiętnicy Przedmieyscy zeznali którzy te świnie szacowali. Także iako żadnego konia nie brał, z tego żądał aby niektóre osoby zeznały które na ten Kompromis zasadzane nigdy nie pozwalał y przyimować go nie chciał y iako się z przymusem stało suplikuiąc tę Sprawę na rozsądek Sądu ninieyszego. Sąd.""",
        "uwagi": "Kontynuacja procesu na #560–#562.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 560,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 283r",
        "data_rok": "1683",
        "data_szczegolowa": "12 V 1683",
        "kategoria": "Dekret Sądu Złożonego (Nawrocki vs Wardęga)",
        "osoby_i_podmioty": "Stanisław Nawrocki, Jakub Wardęga, Krzysztof Troycak (wójt przedmiejski), Paweł Maciej (wójt przedmiejski), Maciej Lis (wójt przedmiejski), Maciej Pilaszkowic (rajca), Paweł Konkowski (podwójci)",
        "kwoty_podatki": "14 złp (zaległa składka Wardęgi)",
        "opis_pozycji": "Początek obszernego wyroku sądu złożonego z 12 V 1683 r. (z udziałem starszych pospólstwa, wójtów przedmiejskich K. Troycaka, P. Macieja, M. Lisa oraz dziesiętników): ustalenie, iż Jakub Wardęga zalegał ze składką publiczną 14 złp, uciekł do Dzierzkowic, a jego świnia została zabrana i oszacowana przez egzaktorów na potrzeby miasta.",
        "transkrypcja": """283

Sąd tedy ninieyszy Woytowski y Ławniczy Kraśnicki społem z Urzędem Radzieckim convowawszy do tey Sprawy y Starszych z Pospólstwa także y Woytów Przedmieyskich y Dziesiętników a przesłuchawszy pilnie Skargi Aktora y odpowiedzi Pozwanego y wszelkie kontrowersye Stron obodwoch, allegata et probata pro et contra illata także Inquisitiey Relatiey Woytów y Dziesiętników y innych osób Urzędowych wiadomych tey Sprawy przesłuchawszy y wszystkie circumstantie zrozumiawszy takowy Dekret uczynił. Ponieważ się to iasnie pokazuie z świadectwa Pospólstwa także z Relatiey Woytów Przedmieyskich a osobliwie Krzysztofa Troycaka Pawła Macieia y Macieia Lisa iż Jakub Wardęga Pozwany został był winien Składek publicznych Złotych Szternaście przed któremi to Exaktorami uciekł do Dzierzkowic y tam przez długi czas mieszkaiąc nie chciał oddać ani o nie dbał: y że świnie za Consensem Urzędowym pośledowane były iż Składkowie one na potrzeby na ten czas gwałtowne Mieyskie sprzedać musieli; a nadto Wardęga przez czas nie mały w Dzierzkowicach mieszkał y o to nie mówił y nie dbał: dopiero w patrzywszy czas sobie sposobny fraudulenter Aktora Stanisława Nawrockiego (sam że sobie winien będąc) niewinnie Terminami y Sądami nienależytemi aggrawował; y iako Relatia osób niektórych mianowicie Sławetnych Matyasza Pilaszkowica Raycy y Pawła Konkowskiego Podwóyciego stanęła że Aktor Stanisław Nawrocki na ten Kompromis... [kustosz: kompromis]""",
        "uwagi": "Wpis potwierdzający zbiegostwo Jakuba Wardęgi przed podatkami do Dzierzkowic; ciąg dalszy na #561.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 561,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 283v",
        "data_rok": "1683",
        "data_szczegolowa": "12 V 1683",
        "kategoria": "Dekret Sądu Złożonego (cd.)",
        "osoby_i_podmioty": "Stanisław Nawrocki, Jakub Wardęga, Jan Młodowski",
        "kwoty_podatki": "26 złp (świnia), 15 złp (koń)",
        "opis_pozycji": "Dalszy ciąg wyroku z 12 V 1683 r.: skasowanie kompromisu Jana Młodowskiego, uwolnienie Stanisława Nawrockiego oraz nakaz zwrotu przez Jakuba Wardęgę 26 złp za świnię, 15 złp za konia oraz dwóch koni zabranych z pola.",
        "transkrypcja": """283v

kompromis nie pozwalał, protestował się; y iż sami Relatorowie na tenże Kompromis nie zezwalali iako nie słuszny y odeszli. Do tego y to iasnie pokazało się że Konia Aktor Stanisław Nawrocki nigdy nie brał Wardędze; ale żołnierze na ten czas Jaśnie Wielmożnego JMci Pana Ordynata na ten czas gminnym pobrali y te konie Pospólstwo tak Wardędze iako y Rybkowi zapłaciło y iuż to temu lat kilkanaście minęło. Tedy z tych wszystkich oczywistych ratiy y przez Pozwanego Wardęgi a stosuiąc się do Praeiudicatam S.P. Jaśnie Wielmożnego JMci Pana Dobrodzieia Pana Naszego Miłościwego między tymże Wardęgą a Urzędem naszym ferowanego gdzie JMść Mieyską Sprawę przy Nas wszystkich Sądzie naganiwszy ten Dekret Pana Młodowskiego skasował y aby zaś Wardęga konie niesłusznie zabrane stawił nakazał. Z tych tedy wszystkich Ratiy y Dowodów Urząd ninieyszy winny bydź tegoż Wardęgę nakazuie aby Pozwany Wardęga Aktorowi cokolwiek od niego za gwałtownym y nienależytym Dekretem brał to iest Złotych Dwadzieścia y Sześć za świnię y za konia Złotych Piętnaście oddał. A zaś co się tycze koni gwałtownie przez Pozwanego na Polu Aktorowi wziętych na szkodzie które sobie Aktor szacuie na Złotych Sto tedy reduciendo ad taxam y stosuiąc się do Relatiey y Informatiey osób wiary godnych którzy te konie znali aby za nie tenże Wardęga Aktorowi... [kustosz: Aktorowi]""",
        "uwagi": "Wzmianka o ordynacie zamojskim i sąsiedzie Rybku sprzed kilkunastu lat; koniec wyroku na #562.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 562,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 284r",
        "data_rok": "1683",
        "data_szczegolowa": "12 V 1683",
        "kategoria": "Dekret Sądu Złożonego (Koniec i Apelacja)",
        "osoby_i_podmioty": "Jakub Wardęga, Stanisław Nawrocki",
        "kwoty_podatki": "70 złp + 30 złp (zasądzone Nawrockiemu), 14 grzywien (kara)",
        "opis_pozycji": "Zakończenie dekretu z 12 V 1683 r.: zasądzenie 70 złp i 30 złp dla Stanisława Nawrockiego, kary 14 grzywien i 2 niedziel więzienia na Jakuba Wardęgę; wniesienie apelacji przez Wardęgę do Pana Podstarościego i Pani Dziedziczki.",
        "transkrypcja": """284

Aktorowi Nawrockiemu Złotych Siedmdziesiąt oddał nakazuie. Osobno za koszty omieszkania sprawy nakłady od wzięcia koni do teraznieyszego czasu które sobie Aktor także na Złotych Sto tey to wszystkie lubo by Citatus Wardęga in toto temerarius litigans y iako ten który dał occasionem damni refundere był powinien, iednak z swey łaskawości moderuiąc aby Citatus Złotych Trzydzieści Aktorowi oddał y wynagrodził któremu Dekretowi ma Citatus Wardęga dość uczynić ab hinc w ciągu za Niedziel dwie sub duplici pensione Partis Actoris Judicio vero Lub. poena quatuordecim Marcarum luenda. Porro in casu contraventionis Decreto praesenti in Termino assignato conservatur Terminus peremptorius Citato. A że tenże Citatus ważył się takowe violentias naieżdżać y konie gwałtownie brać z tey ratiy by według Prawa Mieyskiego y wina nienależyte karanie ad exemplum innych ale ex benignitate sua Citato indulget sesio manum minus iniungendo aby a simili ausu na potem Citatus abstineat. Decrevit Decreti praesentis Vigore.

Quod Decretum pro Jure suspexit Citatus vero ad Illmum Dnum Podstarościego Appellavit. Et Ideo ninieyszy zobopólny Sąd uznawszy że ta sprawa od Samey JMci Dobrodzieyki Pani Miłościwey iest do Sądu ninieyszego odesłana tedy tey Samey sprawie do Sądu Samey JMci Dobrodzieyki Samey Naszey Miłościwey cum ea qua decet Reverentia per Viam... [kustosz: Appellationis]""",
        "uwagi": "Apelacja Wardęgi do podstarościego i Pani Dziedziczki (Doroty z Leszczyńskich Zamoyskiej).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 563,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 284v",
        "data_rok": "1683",
        "data_szczegolowa": "12 V 1683",
        "kategoria": "Opiekuństwo Dóbr Kulkowskich / Protestacja",
        "osoby_i_podmioty": "Jakub Wardęga, Katarzyna Jarozina [Jarożowa?], Maciej Jaroza [Jaroż?] (zm.), Jan Grudniewicz (opiekun), Jan Kulka (nieobecny), Stanisław Grymuza (prokonsul / opiekun), Krzysztof Troycak (wójt przedmiejski / opiekun), Szafarz [Mensator] (mieszkaniec urzędowski)",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Koniec przyjęcia apelacji Wardęgi; 2) Wyznaczenie opiekunów (prokonsula Stanisława Grymuzy i wójta przedmiejskiego Krzysztofa Troycaka) dla opustoszałych dóbr nieobecnego Jana Kulki na przedmieściu Piasek (na wniosek jego siostry Katarzyny Jaroziny w asyście Jana Grudniewicza) oraz natychmiastowa protestacja opiekunów przeciw mieszkańcowi urzędowskiemu Szafarzowi [Mensatorowi].",
        "transkrypcja": """284v

Appellationis odsyła Naznaczając stronom Terminum continuandae Appellationis iako się w przeszłym JMci Pani Nasza Miłościwa zbliży albo gdy strona stroną ad continuandam eandem Appellationem przypozwie.

[Na marginesie: Adduntur Tutores Bonis Kulkovianis.]
Ad Instantiam Honestae Catherinae Famati olim Matthiae Jaroza [Jaroża?] Civis Crasnicensis consortis relictae Viduae cum assistentia Honesti Joannis Grudniewicz consanguinei sui Tutoris ad hunc Actum assumpti et officiose approbati pro Honesto Joanne Kulka Fratre suo Germano pro tunc praesenti absentis factam Officium praesens Bonorum immobilium Scilicet quartae Partis Lanei et Domus ruinosae in Suburbio Piasek dictae sitae et iacentis praefatum Joannem Kulka Jure naturali Successionis post fata Parentum ipsius concernentium Tutores Famatum Stanislaum Grymuza pro tunc Proconsulem Civitatis Crasnicensis Residentem et Christophorum Troycak Communitatis Suburbanae Crasnicensis Praefectum assignaverunt.

[Na marginesie: Protestantur Tutores Kulkoviani contra Famatum Mensatorem Incolam Urzędoviensem.]
Qui quidem Tutores sic assignati et electi Suscepta eiusmodi Tutela praefatorum Bonorum dicti Honesti Joannis Kulka protestati sunt officiose in et contra Famatum Mensatorem Civem Urzędoviensem pro eo Iż on te Dobra Kulkowskie trzyma y kilka razy one spustoszył y rujnuie, o co salvam Actionem sibi et cum eo loco et tempore competentibus reservant.""",
        "uwagi": "Opieka nad opuszczonym gospodarstwem Jana Kulki na przedmieściu Piasek i spór z urzędowianinem.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 564,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 285r",
        "data_rok": "1683",
        "data_szczegolowa": "12 V 1683",
        "kategoria": "Spór o Spłatę z Domu po P. Dzierżku (1657–1683)",
        "osoby_i_podmioty": "Monika Kościerzanka (Lubowiecka), Maciej Lubowiecki (szewc lubelski), Wojciech Dziewanowski (patron), Marcin Sitarski (dawny rajca), Paweł Dzierżek (zm.)",
        "kwoty_podatki": "80 złp (reszta ze 100 złp z 1657 r., po odliczeniu 20 złp)",
        "opis_pozycji": "Pozew Moniki Kościerzanki (żony szewca lubelskiego Macieja Lubowieckiego, w asyście męża i patrona Wojciecha Dziewanowskiego) przeciw Marcinowi Sitarskiemu o 80 złp reszty ze 100 złp ze sprzedaży domu niegdy Pawłowi Dzierżkowi w 1657 r. (wypłacono tylko 20 złp).",
        "transkrypcja": """285

In Termino hodierno ex Citatione Literali legitime ad praesens incidente Honesta Monica Kościerzanka Famati Matthiae Lubowiecki Sutoris Lublinensis Consors legitima in assistentia dicti Mariti Sui Tutoris coniugalis et Famati Alberti Dziewanowski Patroni ad Causam assumpti proposuit in et contra Famatum Martinum Sitarski Consulem Antiquum Crasnicensem pro eo Aby Pan Pozwany residuitatem Summae to iest Złotych ośmdziesiąt od Princypalney Złotych Sta z przedaży Domu niegdy Pawłowi Dzierżkowi i iego Sukcesorom Domu zruinowanego w Kraśniku na ten czas względem którego iako o tym Inscriptio Venditoria eo Nomine Sibi ab Actrice concesse coram Officio Consulari Crasnicensi Sub Actu Feria Quinta ipso Festo Sanctae Annae Millesimo Sexcentesimo Quinquagesimo Septimo [26 VII 1657] docet: bo na tę Summę Actrix od Pana Pozwanego tylko Złotych dwadzieścia odebrała. Proinde że takey Summy przez tak wiele lat zażywał zapłacił y iuris expensas et Ratas Actrici nagrodził Petens Sibi quoad omnia Propositionis Sui Puncta indulgeri uti in Causa Juris Hospitum administrari Justitiam.
[Na marginesie: Inter Monicam Lubowiecka Actricem et Martinum Sitarski Citatum.]

Ex adverso Citatus personaliter comparens non agnoscendo competentiam Actionis Actricis intulit żem iuż y zapomniał co w tym Nomine Actrix tanquam Plenipotens Dziewanowski niegdy Sukcesorom na pomieniony Dom zapis zeznawał bo to iuż lat Dwadzieścia y pięć minęło... [kustosz: Za czym]""",
        "uwagi": "Wcześniejsza faza głośnego procesu Moniki Kościerzanki-Lubowieckiej z Marcinem Sitarskim (zob. też #437–#441); wpis poświadcza kontrakt z 26 VII 1657 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 565,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 285v",
        "data_rok": "1683",
        "data_szczegolowa": "12 V 1683",
        "kategoria": "Spór o Dom (cd.) / Świadek Maryny Smokówny",
        "osoby_i_podmioty": "Monika Lubowiecka, Maciej Lubowiecki, Wojciech Dziewanowski, Marcin Sitarski, Maryna Smokówna (Kowalikówna), Andrzej Kowalik (z Urzędowa), Tomasz Jajczyk (opiekun), Zuzanna Kowalikowa (wdowa / świadek)",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Dylacja 4-niedzielna dla Marcina Sitarskiego w sporze z Moniką Lubowiecką i formalne pełnomocnictwo Moniki dla Wojciecha Dziewanowskiego; 2) Stawienie świadka (leciwej wdowy Zuzanny Kowalikowej) przez Marynę Smokównę (w asyście opiekuna Tomasza Jajczyka) w sporze z Andrzejem Kowalikiem z Urzędowa o półćwierć roli.",
        "transkrypcja": """285v

Za czym iak Actrix ex sua Negligentia tak długi czas milczała wolna bydź w tey Sprawie Prezryią proszę w tey Sprawie Dylatiey do Niedziel czterech na odpowiedź.

Et Officium Advocatiale et Scabinale Crasnicense Partium ambarum modo quo supra comparentium controversiis auditis et intellectis eo in consideratione habito Quandoquidem Actrix ea in Causa nullum Impedimentum Juridicum habens procul a Civitate Crasnicensi obstans ex mera negligentia in Causa sua tam diu siluit. Proinde ea hac ratione Citato Dilationem pro Defensione sui ad quatuor Septimanas concedendam esse censuit prout et consentit Decreti praesentis Vigore. Quod quidem Decretum ab Utraque Parte susceptum.

Eo demum Instanti suprascripta Actrix cum assistentia dicti Mariti Sui et ipsius spontaneo consensu ea in Causa Plenipotentiam Famato Alberto Dziewanowski contulit omnem ratihabitionem cavendo. Quae omnia Actis praesentibus sunt connotata.

Ad Instantiam et affectationem Honestae Marynae Smokówna [Kowalikówny] Causae ratione mediae Partis quartae Lanei Honesto Andreae Kowalik Anteoppidano Urzędoviensi intentatae Actricis cum assistentia Honesti Thomae Jajczyk Anteoppidani Crasnicensis Tutoris ad hanc Actionem Actrici per Offm additi agens Testis Honesta Zuzanna Kowalikowa Vidua Mulier senio confecta ad proponendum fidele Testimonium ea in Causa et... citata existens Sub Juramento Corporali per elevationem duorum... [ciąg dalszy na #566].""",
        "uwagi": "Ciąg dalszy zeznania Zuzanny Kowalikowej na #566.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 566,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 286r",
        "data_rok": "1683",
        "data_szczegolowa": "12 V 1683",
        "kategoria": "Zeznanie Zuzanny Kowalikowej / Dekret",
        "osoby_i_podmioty": "Zuzanna Kowalikowa (wdowa), Grzegorz Kowalik (zm.), Wojciech Kowalik (zm.), Maryna Smokówna, Andrzej Kowalik",
        "kwoty_podatki": "7 złp (koszty pogrzebu i płótna)",
        "opis_pozycji": "Zeznanie Zuzanny Kowalikowej wdowy o braciach Grzegorzu i Wojciechu Kowalikach oraz dwóch ćwierciach roli (Grzegorz zachorował i zmarł po Kozakach, a Wojciech spłacił jego pogrzeb i 7 złp); początek dekretu w sprawie Maryny Smokówny przeciw Andrzejowi Kowalikowi.",
        "transkrypcja": """286

digitorum solum Manus dextrae digitorum contextis Verbis praestito diligenter examinata ex officio recognovit in eum qui sequitur modum. Znałam dobrze Nieboszczyków Kowalików Grzegorza y Woyciecha braci Rodzonych mieli obadwa po pułćwierci Roley wedle siebie. Po tym ten Brat Grzegorz puścił swoię pułćwierć Woyciechowi y siał ią w rękach za żywota iego, ale iakim sposobem tego nie wiem; tylko to powiedali ludzie iakoby ią miał zastawić Woyciech Grzegorzowi. A po tym tenże Grzegorz naprzód z moiey Matki dwie lecie; a potem u mnie pożyczył być dwa korce; y zmarł zachorowawszy po Kozakach bo ludzie na ten czas marli; y dał mu był tenże Woyciech pulgrzywny na pogrzeb y Płótna na koszulę Złotych Siedm. Jednak to zeznawam że tę rolą całą siał y z tego użytku był do Kupiey swoiey iednak za żywota pomienionego Grzegorza Brata swego.

Quam Depositionem Testis Actrix Actis praesentibus connotari curavit. Deinde Sententiam ea in Causa ferri postulavit super quo suam intentionem praetendit et Citatus consensit.

Et Officium utriusque Advocatiale et Scabinale Crasnicense Partium ambarum rationibus auditis et intellectis eo in consideratione habito Quamvis Actrix nullam Inscriptionem super controversa media quarta Parte Lanei producit nihilominus quia constat ex Testimoniis tam per Partem Actricam quam Citati inde mutuum... a Honesto olim Gregorio Fratre suo Actricis autem Patruo eandem emptivo modo acquisivisse eidemque postmodum defuncto Sepulturam... [ciąg dalszy na #567].""",
        "uwagi": "Wspomnienie zarazy i czasów 'po Kozakach' (połowa XVII w.); koniec wyroku na #567.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 567,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 286v",
        "data_rok": "1683",
        "data_szczegolowa": "12–14 V 1683",
        "kategoria": "Dekret (Smokówna vs Kowalik) / Spór o 4 złp",
        "osoby_i_podmioty": "Maryna Smokówna, Andrzej Kowalik, Jakub Młynarczyk, Wawrzyniec Kilianek",
        "kwoty_podatki": "4 złp (reszta z 30 złp za role)",
        "opis_pozycji": "1) Koniec dekretu Maryna Smokówna vs Andrzej Kowalik (oddalenie roszczeń do roli z powodu 40-letniego przedawnienia, nakaz zdania sprawy z opuszczonego domu); 2) Sesja z 14 V 1683 r.: sprawa Jakuba Młynarczyka z żoną przeciw Wawrzyńcowi Kiliankowi o 4 złp reszty z 30 złp za role.",
        "transkrypcja": """286v

procurasse silentio ea in Causa per quadraginta Annos Actricis praescriptionem intercessisse Proinde et de iisdem rationibus importante ac eandem Causam praesenter Citato iustissime adimere et a qua litis temeraria Citatum liberum pronunciavit. Nihilominus quia super area controversa Domus per Patrem Actricis extantia fuisse asseritur Proinde in iisdem contentatis bonis pro asserta Domo Citatus Actrici intra duas Septimanas proximas respondere mandavit... Decreti praesentis Vigore. Quo Decreto Utraque Pars acquievit.

Actum Feria Sexta post Dominicam Jubilate proxima Die Decima quarta Maji Ao Dni 1683 [14 V 1683].
Honestus Jacobus Młynarczyk et Dorothea Consors eius Actores contra Laurentium Kilianek Anteoppidanum Crasnicensem Citatum proponunt in et contra Citatum pro eo Aby Pozwany Starey Summy to iest czterech złotych od Złotych Trzydziestu za role które u nich kupił pozostałych... oddał...
Ex adverso Citatus personaliter comparens intulit że mi się udawało tey Summy w nędzy u żniwa przeto iey nie mogę spłacić... [ciąg dalszy na #568].""",
        "uwagi": "Wpis z 14 V 1683 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 568,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 287r",
        "data_rok": "1683",
        "data_szczegolowa": "14–19 V 1683",
        "kategoria": "Dekret 4 złp / Spór Zakrystiana z Chyłką",
        "osoby_i_podmioty": "Jakub Młynarczyk, Wawrzyniec Kilianek, Ks. Wojciech Zataszowicz [Tafiszowicz?] (zakrystian), Wojciech Chyłka, Grzegorz Główka (zm.), Katarzyna Chyłkowa",
        "kwoty_podatki": "4 złp (Młynarczyk vs Kilianek), 16 złp (Zataszowicz vs Chyłka)",
        "opis_pozycji": "1) Koniec dekretu Młynarczyk vs Kilianek (nakaz zapłaty 4 złp w żniwa); 2) Sesja z 19 V 1683 r.: pozew ks. Wojciecha Zataszowicza [Tafiszowicza?], zakrystiana konwentu kraśnickiego, przeciw Wojciechowi Chyłce o 16 złp przekazanych do zakrystii przez zm. Grzegorza Główkę (wystąpienie żony Katarzyny Chyłkowej).",
        "transkrypcja": """287

Officium Advocatiale et Scabinale Crasnicense Partium controversiis auditis et intellectis Citatum Citato Actori residuitatem Summae Florenorum pro prato controverso quatuor restituat et si quid... in Termino ad żniwa peremptorie Actores eundem conveniant Decrevit D.S.P. Quod Decretum ab Utraque Parte susceptum.

Actum Feria Quarta post Dominicam Cantate proxima d. 19 Maji Ao Dni 1683 [19 V 1683].
In Termino hodierno ex Citatione Verbali legitime ad praesens incidente Adm Rndus Albertus Zataszowicz [Tafiszowicz?] Sacristianus Conventus Canonicorum Regularium Lateranensium Ecclesiae Crasnicensis Causae praesentis Actor proposuit in et contra Honestum Albertum Chyłka pro eo citatum Aby Pozwany Ks. Aktorowi oddał Złotych Szesnaście przez Nieboszczyka Grzegorza Główkę z Wyżnicy [?] do Zakrystiey przekazanych petens solutionem decerni.
[Na marginesie: Adm. Rndus Zataszowicz Autor contra Chyłka Citatum.]

Ex adverso Honesta Catherina Consors Citati personaliter comparens Nomine Mariti Sui absentis intulit że żadnego móy Małżonek nie winien bydź długu Nieboszczykowi Główce za cokolwiek Małżonka mego nie mógł przekazać.

In oppositum Actor intulit że ia nie mam żadney Sprawy z Małżonką samego tu męża potrzeba. Et Officium Advocatiale et Scabinale Crasnicense Quatenus pro Marito Consors... prima Juris quo Nomine ipsi Dilatio conceditur... [ciąg dalszy na #569].""",
        "uwagi": "Wpisy z 14 i 19 V 1683 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 569,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 287v",
        "data_rok": "1683",
        "data_szczegolowa": "19 V 1683 (oblaty z 1675 i 1681)",
        "kategoria": "Kontumacja Sitarskiego / Oblata Dokumentów Spalonych w Pożarze",
        "osoby_i_podmioty": "Szymon Solecki, Marcin Sitarski (dawny rajca), Andrzej Bełżecki (zm.), Marcin Rymarczyk, Jan Wiatrek, Agnieszka Harbecka [Karbecka?]",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Koniec dylacji Zataszowicz vs Chyłka; 2) Kontumacja Marcina Sitarskiego w sporze z Szymonem Soleckim o plac po zm. wuju Andrzeju Bełżeckim; 3) Oblata trzech wcześniejszych aktów (z 1675 i 1681 r.) dokonana przez Marcina Rymarczyka, ponieważ oryginały spłonęły w pożarze całego miasta.",
        "transkrypcja": """287v

compareat Decrevit Decreti sui praesentis Vigore Quo Decreto Utraque Pars acquievit.

In Termino hodierno ex Dilatione ad sex Septimanas concessa legitime ad praesens incidente Famatus Martinus Sitarski Consul Antiquus Crasnicensis ad praesens Citatus non paruit Honesto Simoni Solecki Patricio Crasnicensi Actori ratione Areae in Civitate Crasnicensi post obitum olim Famati Andreae Bełżecki Avunculi sui... iure Successionis competentis Agenti Cui acclamato et non comparenti Actor Citato contumaciam peremptoriam annotare curavit Salvo legali impedimento in termino per Citatum inferendo quod ipsi de Juris forma utere licebit.
[Na marginesie: Simon Solecki Actor contra Martinum Sitarski Citatum.]

Ad Officium et Acta praesentia Advocatialia et Scabinalia Crasnicensia personaliter veniens Honestus Martinus Rymarczyk Anteoppidanus Crasnicensis obtulit eidem Officio et Actis inscribendas tres Inscriptiones...
Primam Super Quarta Parte Lanei in Suburbio Zarzecze dicta Sita Emptionis Titulo ab Honesto Joanne Wiatrek Anteoppidano Crasnicensi de Actu Feria Sexta post Festum Sanctorum Omnium Ao Millesimo Sexcentesimo Septuagesimo Quinto [8 XI 1675] acquisita cum Anno Feria tempore Inscriptionis totius Civitatis igne sunt consumptae...
Alteram Super Horto in Podzamcze iacente per Honestam Agnetem Harbecka [Karbecka?] Viduam Sibi de Actu... [ciąg dalszy na #570].
[Na marginesie: Oblatatio trium Inscriptionum per Honestum Martinum Rymarczyk Anteoppidanum Crasnicensem.]""",
        "uwagi": "Niezwykle ważne świadectwo o wielkim pożarze Kraśnika między 1681 a 1683 r. (spłonęły oryginalne wypisy i akty mieszczan!).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 570,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 288r",
        "data_rok": "1683",
        "data_szczegolowa": "19 V 1683 (oblata z 1675 r.)",
        "kategoria": "Oblata Transakcji z 1675 r. (Wiatrek -> Rymarczyk)",
        "osoby_i_podmioty": "Marcin Rymarczyk, Wojciech Butka, Ubald Janaszkowic (wójt), Jan Wiatrek, Anna Wiatrkowa",
        "kwoty_podatki": "15 złp (kwitacja Butki z 1681 r.)",
        "opis_pozycji": "Dokończenie oblaty Marcina Rymarczyka (3. wpis: kwitacja Wojciecha Butki z 1681 r. na 15 złp za ogród na Podzamczu) oraz pełna treść 1. wpisu z 8 XI 1675 r. (sprzedaż półćwierci roli na Zarzeczu przez Jana i Annę Wiatrków Marcinowi Rymarczykowi w obecności wójta Ubalda Janaszkowica).",
        "transkrypcja": """288

Feria Quarta post Festum Sancti Mathiae Apostoli Anno Millesimo Sexcentesimo Octuagesimo Primo [26 II 1681] Venditionis. Tertiam Quietatoriam de Summa Florenorum Quindecim Polonicalium Honesto Alberto Butka pro Horto ab ipso empto etiam in Podzamcze iacente de Actu Feria Secunda ante Festum Sancti Casimiri Ao Millesimo Sexcentesimo Octuagesimo Primo [3 III 1681] praestita recognitas ex Actis Officii Advocatialis Jurati Crasnicensis depromptas Sigilloque eiusdem Officii communitas e Manu Notarii Actuarii Civitatis Crasnicensis proprias singulas Sanas Salvas et Illaesas omnibusque Suspicionis Notis carentes petens easdem in omnem meliorem Juris et rei eventum ad Acta praesentia suscipi et ingrossari Quod ab eodem Officio obtinuit. Quarum Inscriptionum Tenor sequitur estque talis.

Prima Inscriptionis Tenor eiusmodi.
Actum coram Judicio Magno Bannito exposito necessario per Famatum Dominum Ubaldum Janaszkowic Advocatum et Judicem Ordinarium Juratum Crasnicensem et Scabinos Juratos lateri eius assidentes legitime celebrato Sub Actu Feria Sexta post Festum Sanctorum Omnium Anno Domini Millesimo Sexcentesimo Septuagesimo Quinto [8 XI 1675].
W Domu Sławetnego Pana Ubalda Janaszkowica Woyta y Sędziego Przysięgłego Kraśnickiego w przytomności Jego samego y Ławników przy boku iego na ten czas zostaiących Stali się pewne y wieczne a nigdy nieodwołane kupno między Stronami iedną Uczciwym Janem Wiatrkiem y Anną Małżonką iego Przedmieszczany Kraśnickiemi a Uczciwym Marcinem Rymarczykiem Przedmieszczaninem... [ciąg dalszy na #571].""",
        "uwagi": "Oblata z 19 V 1683 r. odtwarzająca dokument z 8 XI 1675 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 571,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 288v",
        "data_rok": "1683",
        "data_szczegolowa": "19 V 1683 (oblata z 1675 r.)",
        "kategoria": "Oblata Transakcji z 1675 r. (cd.)",
        "osoby_i_podmioty": "Jan Wiatrek, Anna Wiatrkowa, Marcin Rymarczyk, Tomasz Grudnik [Grudniewic?], Zajączkowska, Wawrzyniec Myszak",
        "kwoty_podatki": "25 złp (za półćwierć roli)",
        "opis_pozycji": "Dokończenie oblatowanej sprzedaży z 1675 r.: Jan i Anna Wiatrkowie sprzedają Marcinowi Rymarczykowi półćwierć roli na Zarzeczu (przy miedzach Tomasza Grudnika [Grudniewica?] i Zajączkowskiej) za 25 złp oraz zagony od Wawrzyńca Myszaka.",
        "transkrypcja": """288v

szczaninem Kraśnickiem z drugiey Strony w ten niżej opisany sposób Iż pomieniony Jan Wiatrek z połową zagony trzeciey z Anną Małżonką swoią przedali ćwierć Roley których to dworskiey własney połowey Panie dziedziczno wiecznemi czasy nikomu w niwczym niezaudzioney leżącey na Przedmieściu Zarzeczu między miedzami z iedney Strony y miedzą y szerzą między Uczciwego Thomasza Grudnika [Grudniewica?] Przedmieszczanina Kraśnickiego z drugiey Strony miedzą y szerzą Zajączkowskiey Uczciwemu Marcinowi Rymarczykowi Przedmieszczaninowi Kraśnickiemu która ćwierć Roley zaczyna się od Błonia na Zarzeczu Przedmieściu a wyciąga się wzdłuż do samych Gramichowskich [?] a to za Summę Złotych Polskich Dwadzieścia y Pięć Monety y liczby na ten czas w Koronie idącey w każdy Złoty rachując po groszy trzydzieści z których gotowych y odliczonych y skutecznie odebranych przy Urzędzie pomienieni Przedawcy Kupca swego y Sukcesorów iego czasy wiecznemi z Małżonką swoią kwituią y wolnymi czynią żadnego sobie Prawa ani Sukcesorom swoim które przedtym mieli do pomienioney ćwierci Roley nie zostawuiąc. Lecz to wszystko Prawo własności y Dziedzictwa swoie na Kupca swego i Sukcesorów iego czasy wiecznemi zlewaią y podaią przez Urzędne osoby wspomnieć ćwierć Roley do tegoż swoiemu Intromisią y realną Possesią którego długiey mocen zażywać y na swóy Pożytek iako chce obracać. Dobra temusz długowi przedał Wawrzyniec Myszak w pierwszym staje zagonów... [ciąg dalszy na #572].""",
        "uwagi": "Kontynuacja oblaty z 1675 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 572,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 289r",
        "data_rok": "1683",
        "data_szczegolowa": "19 V 1683 (oblata z 1681 r.)",
        "kategoria": "Oblata Transakcji z 1681 r. (Karbecka -> Rymarczyk)",
        "osoby_i_podmioty": "Wawrzyniec Myszak, Marcin Rymarczyk, Agnieszka Karbecka [Harbecka?], Walenty Karbecki (zm.), Ubald Janaszkowic (wójt), Piotr Kępka",
        "kwoty_podatki": "7 złp (za 3 zagony)",
        "opis_pozycji": "1) Koniec 1. oblaty (7 złp za 3 zagony); 2) Druga oblatowana transakcja z 26 II 1681 r.: Agnieszka Karbecka (wdowa po Walentym Karbeckim) sprzedaje Marcinowi Rymarczykowi ogród na Podzamczu (przy drodze ku Zamczysku i łące Piotra Kępki).",
        "transkrypcja": """289

zagonów trzy w teyże pułćwierci Roley za Złotych Siedm z których także Przedawca Kupca swego czasy wiecznemi kwituie. Które to kupno dla lepszej wiary z obodwu Stron iest Litkupem stwierdzone y do Akt wiecznych przyjęte y zapisane; y przez Pisarza z tychże Akt wiecznych wyięte y Pieczęcią przyciśnięciem stwierdzone Ex Actis Advocatialibus et Scabinalibus Juratis Crasnicensibus extraditum.

Alterius Inscriptionis Tenor Sequitur eiusmodi: Mercipotus inter Agnetem Karbecka Viduam olim Valentini Karbecki ac Martinum Rymarczyk Suburbanum Crasnicensem ex altera Parte.
Sub Actu Feria Quarta post Festum Sancti Mathiae Apostoli Anno Domini Millesimo Sexcentesimo Octuagesimo Primo [26 II 1681].
W Domu Sławetnego Pana Ubalda Janaszkowica Woyta Przysięgłego Sędziego Kraśnickiego in praesentia Jego samego y Ławników przy boku iego zostających stał się pewny targ y nieodmienne kupno między Uczciwą Agnieszką Karbecką Wdową z iedney a Uczciwym Marcinem Rymarczykiem Przedmieszczaninem Kraśnickim z drugiey Strony w ten niżej opisany sposób Iż pomieniona Agnieszka Karbecka przedała ogród swóy własny nikomu niezawiedziony który był jeszcze Nieboszczykowi Mężowi iey wezwał y targ z Uczciwym Marcinem Rymarczykiem Przedmieszczaninem Kraśnickim leżący na Podzamczu między Łąkami y ogrodami ciągnąc się od Ulicy pospolitey poczynaiąc od Zamczyska wzdłuż aż ku Przedmieściu Zarzeczu nazwanym na do drogę y Ulicę pospolitą poczynaiąc od miedzy y Łąki Piotra Kępki a ciągnąc się... [ciąg dalszy na #573].""",
        "uwagi": "Cenna wzmianka topograficzna o Zamczysku i drodze ku Podzamczu.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 573,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 289v",
        "data_rok": "1683",
        "data_szczegolowa": "19 V 1683 (oblaty z 1681 r.)",
        "kategoria": "Oblata Transakcji z 1681 r. (cd.)",
        "osoby_i_podmioty": "Agnieszka Karbecka, Walenty Karbecki (zm.), Marcin Rymarczyk, Marcin Stadnicki, Ubald Janaszkowic (wójt), Wojciech Butka",
        "kwoty_podatki": "20 złp (9 złp + 11 złp za ogród)",
        "opis_pozycji": "1) Koniec 2. oblaty (sprzedaż ogrodu przy ogrodzie Marcina Stadnickiego za 20 złp: 9 złp dla zm. męża i 11 złp dla wdowy); 2) Początek 3. oblaty z 3 III 1681 r. (Wojciech Butka).",
        "transkrypcja": """289v

do Ogroda Marcina Stadnickiego a to za Summę Złotych Polskich Dwadzieścia Monety y liczby w Koronie na ten czas idącey z których według targu zapisanego Nieboszczyk Mężey Złotych Dziewięć co Małżonka iego zostaie Wdową zeznaie A Złotych Jedenaście ex nunc od Kupca swego przy Urzędzie zupełnie odbiera z których o odebraniu pieniędzy Kupca swego czasy wiecznemi y z Sukcesorami swoiemi kwituie y wolnym czyni Podaiąc Kupcowi swemu wspomnieć Ogród w realną Intromisyą y Possesią przez Urzędne osoby A że Prowizią przy odebraniu pieniędzy nastąpiła aby pomieniona Żona iego w tym pewnie stała które był Nieboszczyk Mąż iey zaciągał po części wypłaciła y sprzątała do rąk iey własnych by zastępując Kupca swego wszelakimi onerami które powinna wypłacać co winien mąż iey z tey dziedziny a nie z tego Ogroda który iest własnie przedany y skutecznie pieniądze zań odebrane. Quod est connotatum.

Tertia demum Tenor talis: Judicium Magnum Bannitum necessarium coram Officio Crasnicensi Advocatiali et Scabinali Jurato Crasnicensi legitime celebratum in praesentia Famati Domini Ubaldi Janaszkowic Advocati et Judicis Ordinarii Sub Actu Feria Secunda ante Festum Sancti Casimiri Confessoris proxima Anno Domini Millesimo Sexcentesimo Octuagesimo Primo [3 III 1681]. Mercipotus inter Albertum Butka... [urwane w tym miejscu].""",
        "uwagi": "Trzecia oblata kończy się nagłówkiem z 1681 r., a od #574 wracają akta bieżące z 1683 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 574,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 290r",
        "data_rok": "1683",
        "data_szczegolowa": "XI 1683",
        "kategoria": "Protestacja Burmistrza Przeciw Sitarskim",
        "osoby_i_podmioty": "Maciej Pilaszkowic (burmistrz), Marcin Sitarski (stary rajca), Marianna Sitarska (żona)",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Dwa wiersze końca poprzedniego wyroku; 2) Uroczysta protestacja burmistrza Macieja Pilaszkowica (w imieniu własnym i urzędu) przeciw dawnemu rajcy Marcinowi Sitarskiemu i jego żonie Mariannie o niepłacenie składki miejskiej, znieważenie egzekucji urzędowej przez Mariannę oraz brak reakcji jej męża.",
        "transkrypcja": """290

prawnych oddali nakazał Władzą ninieyszego Dekretu. Którym się obiedwie Stronie contentowały.

Ad Officium et Acta praesentia Advocatialia et Scabinalia Crasnicensia personaliter veniens Famatus Matthias Pilaszkowicz Proconsul Crasnicensis suo et aliorum suorum Collegarum Nomine agens solennissime et gravi cum querela modis quibus potuit de Jure quam firmissimis questus et protestatus est in et contra Famatum Martinum Sitarski Antiquum Consulem Crasnicensem et Mariannam Sitarskie Coniuges pro eo Iż pomienieni Sitarszey Małżonkowie będąc Składki winni Mieyskiey nie chcieli iey na kilka requisitii Protestantis oddać. Więc tedy Pan Protestans iednakowoż do tego pilną potrzebą na się napędzony zesłał Exekutią do Domu pomienionych Sitarskich którą Exekutią sama Sitarska zdesperowała y bić chciała A nad to tym się nie contentuiąc na lżenie Honoru y Urzędu Pana Protestanta słów na niego y na cały Urząd obelżywych nawołała których teraz dla srogości Aktor nie wymienia ani specyfikuje dowieść ich Świadkami deklaruie się. Co lubo widział y słyszał sam Sitarski Małżonek iey nie tylko iey tego nie strofował, ale y owszem że iey w tym nie hamował pobłażał A że ten Contempt nie tylko samego Protestanta się tyka ale y całego Urzędu przez co y pokój pospolity iest zgwałcony, tedy nie tylko o teraźnieyszy despekt ale y o insze excessa które pomienieni Sitarszey przedtem popełnili... [kustosz: a osobliwie]
[Na marginesie: Fam. Pilaszkowicz suo et Nomine Publico protestatur contra Famatum Martinum Sitarski et Mariannam Coniuges.]""",
        "uwagi": "Ostra konfrontacja burmistrza Macieja Pilaszkowica z dawnym rajcą Marcinem Sitarskim i jego żoną Marianną (ciąg dalszy na #575).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 575,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 290v",
        "data_rok": "1683",
        "data_szczegolowa": "19 XI 1683",
        "kategoria": "Protestacja (cd.) / Wyderkauf Bractwa Różańca Świętego",
        "osoby_i_podmioty": "Maciej Pilaszkowic, Marcin Sitarski, Marianna Sitarska, Paweł Jurek (zm.), Wojciech Tarasek [Puraszek?], Bractwo Różańca Świętego NMP",
        "kwoty_podatki": "20 złp (wyderkauf Bractwa na roli Jurkowskiej)",
        "opis_pozycji": "1) Koniec protestacji burmistrza Pilaszkowica przeciw Sitarskim; 2) Sesja z 19 XI 1683 r.: pozew Bractwa Różańca Świętego przy kościele farnym przeciw wdowie po zm. Pawle Jurku, a obecnie żonie Wojciecha Taraska [Puraszka?], o zaległy wyderkauf od 20 złp na półćwierci roli Jurkowskiej na Piasku.",
        "transkrypcja": """290v

a osobliwie Sama Małżonka czynić y prawnie na nich tego wszystkiego sięgać ofiaruie się Protestans Salvo eiusmodi Protestationis Jure augendi minuendi corrigendi etc. dum opus fuerit pleno in robore reservato.

Actum Feria Sexta ante Festum Presentationis Beatissimae Mariae Virginis proxima d. 19 Novembris Ao Dni 1683 [19 XI 1683].
Na dzisieyszym Terminie z Przygozwania przypadaiącym Sławetni Bractwa Różańca Świętego Naswiętszey Panny Mariey przy Kościele Farnym Kraśnickim Fundowanego Promotorowie Sprawy ninieyszey Aktorowie przełożyli Skargę na Uczciwą Pozwanego niegdy Pawła Jurka Przedmieszczanina Kraśnickiego pierwszego, a teraz Uczciwego Woyciecha Taraska [Puraszka?] także Przedmieszczanina Kraśnickiego powtórnego Małżeństwa Małżonkę za przytomnością Małżonka swego iako Opiekuna małżeńskiego Pozwaną, a to o to Aby Pozwana Wyderkaff do Bractwa Różańca Świętego od Summy pryncypalney Złotych Dwadzieścia na pułćwierci Roley Jurkowskiey na Piasku leżącey zapisaney od ostatniego Kwitu zatrzymany una cum damnis et litis expensis zapłaciła Petentes contenta Propositionis decerni.
[Na marginesie: Confraternitas Smi Rosarii BMV contra Jurkowa Citatam.]

Pozwana z przeciwney Strony oczywiście stanąwszy odpowiedziała że ia iuż tey Roley dawno nie trzymam, tych Bractwo pozwać miało... [ciąg dalszy na #576 w Partii 24].""",
        "uwagi": "Ostatni skan Partii 23 (19 XI 1683 r.); ciąg dalszy od #576 w Partii 24.",
        "link_swa": SWA_LINK
    }
]

data.extend(new_records)
with open('/home/ubuntu/workspace/Gen/main_data_j21_part23.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part23.json: {len(data)} skanow.")
