# -*- coding: utf-8 -*-
import json

with open("main_data_j22_part1.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989946"

new_records = [
    {
        "nr_skanu": 26,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 12v",
        "data_rok": "1667",
        "data_szczegolowa": "17 V 1667",
        "kategoria": "Spór o obelgę / Elekcja prokonsula",
        "osoby_i_podmioty": "Sebastian Masiarczyk [Maślarczyk?], Zofia Kłopotowa, Maciej Pansa [Pańsa?] (ustępujący prokonsul), Stanisław Nawrocki (nowy prokonsul)",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Wyrok w sprawie Sebastiana Masiarczyka przeciw Zofii Kłopotowej; uroczyste złożenie urzędu prokonsula przez Macieja Pansę [Pańsę?] i przekazanie skrzynki miejskiej (Arca Civitatis) nowemu prokonsulowi Stanisławowi Nawrockiemu (17 V 1667).",
        "transkrypcja": """fol. 12v [17 V 1667]

[Dokończenie sprawy ze skanu #25:]
ale dlaczego ie zaciągała... Małgorzata...
Officium praesens Consulare Crasnicense considerando... nakazuje aby do zgody przyszli...

Proconsulatus Fam. Dni Stan. Nawrocki.
Actum Feria Tertia post Dominicam Rogationum proxima [17 V] A. D. 1667.

Famatus Matthias Pansa [Pańsa?] Protunc Proconsul Civitatis Crasnicensis iuxta mentem... Officii et totius Civitatis benigne ac reverenter collatis et praxim Juris Maideburgensis infrascripta pagendo... Officium suum Proconsulatus in praesentia Dnor. Collegarum suorum, tum Dni Advocati Civitatis Crasnicensis et Scabinorum atque Seniorum Contubernalium, non minus totius Communitatis... resignavit, suumque Proconsulem esse Civitatis Crasnicensis cessavit. Hocque Munus et Officium Proconsulatus in personam Famati Stanislai Nawrocki (uti in ordine sequentis in Electione Anni praesentis) publice transtulit. Eidemque noviter Constituto Dno Proconsuli praesenti Arcam Civitatis [ciąg dalszy na #27]""",
        "uwagi": "Protokół przekazania urzędu burmistrza (prokonsula) 17 V 1667 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 27,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 13r",
        "data_rok": "1667",
        "data_szczegolowa": "17 V 1667",
        "kategoria": "Przekazanie urzędu / Protestacja wójta",
        "osoby_i_podmioty": "Maciej Pansa [Pańsa?], Stanisław Nawrocki (prokonsul), Ubald Janaszkowic (wójt kraśnicki), Ławnicy kraśniccy",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Przekazanie przywilejów i pieczęci miejskiej Stanisławowi Nawrockiemu; uroczysta protestacja wójta Ubalda Janaszkowica i ławników przeciwko przedwczesnemu złożeniu urzędu przez Macieja Pansę bez rozliczenia ze składek i prowentów miejskich (17 V 1667).",
        "transkrypcja": """fol. 13r [17 V 1667]

[Na marginesie: Contra Advocati cum Scabinis Manifestatio.]
Civitatis, Insignia et Privilegia Juraque omnia... et sigillum Civitatis simile tradidit. Non minus, more solito et consueto, Clavem Arcae Civitatis, Marsubium unum... dedit...

Aliud.
Przy tymże teraz postanowieniu Burmistrza P. Stanisława Nawrockiego y Panow Colegow iegoż, tudzież Panow Cechmistrzow Cechow Krasnickich y pospolstwa Krasnickiego, Solenniter Manifestował się P. Ubaldy Janaszkowic B. Woyt y Radca przysięgły Miasta Krasnika swoiem y Panow Ławnikow imieniem, y Oświadczył iż... cavendo bono publico Civitatis Crasnicensis oto iż ninieysze Burmistrzostwo przełożenie... nie iest według dawnego zwyczaiu, y nie według Elekcyey uczynione. Także też Rachunku iuxta lauda, za Redencyi P. Matyiasa Pansy, ze Składek publicznych y Prowentow Mieyskich nie iest uczynione. Z tymże też Manifestuią iż ieśli na potym iaka Szkoda Miasta albo iaki uszczerbek pokaże się, tedy iako na te dzisieysze przełożenie Burmistrzostwa nie pozwalał y nie pozwala tak też Contradikował, y Contradikuie. Także też ieśli iakoby bida przez to Miastu y Obywatelom iego będzie, iako niżby z Okazyey do tego z PP. Collegami swemi tym się ludom rozpadaią... żadney winy nie będzie. De quibus praemissis hanc suam [ciąg dalszy na #28]""",
        "uwagi": "Ostry spór ustrojowy między wójtem Ubaldem Janaszkowicem a radą miejską przy przekazaniu burmistrzostwa.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 28,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 13v",
        "data_rok": "1667",
        "data_szczegolowa": "17 V i 7 VI 1667",
        "kategoria": "Kontrmanifestacja prokonsula / Składki",
        "osoby_i_podmioty": "Stanisław Nawrocki (prokonsul), Michał Dubiko (egzaktor), Matyjasz Zytomil (egzaktor)",
        "kwoty_podatki": "Składki publiczne",
        "opis_pozycji": "Kontrmanifestacja nowego prokonsula Stanisława Nawrockiego w obronie legalności objęcia urzędu (17 V 1667); początek wpisu egzaktorów Michała Dubika i Matyjasza Zytomila z 7 VI 1667 r.",
        "transkrypcja": """fol. 13v [17 V i 7 VI 1667]

[Na marginesie: Manifestatio F. Proconsulis sub modo Contradictionis.]
suam Solennem fecit Manifestationem. Eaque Manifestatione... cavendo et singula mediante sibi...

Ibidem In Continenti: In praesentia Eorundem Dominorum Circa eandem Proconsulatus Celebrationem Famatus Stanislaus Nawrocki ad praesens Proconsul Civitatis Crasnicensis ea Authoritate qua ad praesens fungitur Proconsulari Solenniter Manifestatus est, Cavendo damno Civitatis, atque iis iż on to Officium Proconsulatus za zgodnym zezwoleniem tak Panow Collegow swoich, iak PP. Mieszczan Krasnickich, Cechmistrzow y Wszystkiego Pospolstwa Krasnickiego przyiął. Pracowac tedy będzie iż iesliby iaka Szkoda Miastu, albo odebranie dzisieyszego swego Burmistrzostwa, ktore nie według Czasu y Elekcyey odbiera, że me on w tym nie będzie, y nie iest, in Causa mali, sed in quantum apparet. Insuper de eo Manifestatus est iż iesli do tego Urzędu Proconsulatus (ile pod takie Czasy Nieszczęśliwe Stanie nieprzyiacielskiego Zołnierza) nie będzie miał od PP. Collegow swoich y innych należytey Suffragii, albo nieposłuszeństwo PP. Mieszczan y Obywatelow tego Miasta, tedy na tym niezdrował, hac sua Manifestatione praesenti.

Actum Feria Tertia ante Festum Sacratissimi Corporis Christi Domini proxima [7 VI] A. D. 1667.

Inter Mich. Dubiko, et Matt. Zytomil [Szytomil?].
Ad Legitimam eorum officiosam affectationem H. Michael Dubiko [ciąg dalszy na #29]""",
        "uwagi": "Wzmianka o trudnych czasach i zagrożeniu żołnierskim w 1667 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 29,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 14r",
        "data_rok": "1667",
        "data_szczegolowa": "7 VI 1667",
        "kategoria": "Egzekucja składek / Manifestacja",
        "osoby_i_podmioty": "Michał Dubiko (egzaktor), Matyjasz Zytomil (egzaktor), Paweł Sandomirski (szewc), Iczek Łobodka (Żyd)",
        "kwoty_podatki": "Składki publiczne",
        "opis_pozycji": "Dokończenie dekretu dla egzaktorów Michała Dubika i Matyjasza Zytomila; manifestacja gotowości szewca Pawła Sandomirskiego przeciw Żydowi Iczkowi Łobodce (7 VI 1667).",
        "transkrypcja": """fol. 14r [7 VI 1667]

Dubiko in Contumaciam et H. Matthiae Zytomil [Szytomil?]...
... Officium praesens Consulare... Decrevit quatenus Citatus, ter exinde Citatus, ut compareat... sub poena incarcerationis...

Manifestat Paulus Sandomirski contra Infidum Iczek Łobodka Incola Crasnicensi.
Ad Officium praesens Consulare Crasnicense Personaliter Veniens Honestus Paulus Sandomirski Civis et Sutor Crasnicensis Solenniter est Manifestatus contra Infidum Iczek Łobodka Judaeum iż on gotów był sprawić się temu Żydowi iako pozwanemu, a że teraz Żyd iako Actor non paruit...
Officium praesens... liberum a termino praedicto esse pronuntiavit. Actum ut supra.""",
        "uwagi": "Paweł Sandomirski występuje z określeniem zawodu: Sutor (szewc).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 30,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 14v",
        "data_rok": "1667",
        "data_szczegolowa": "10 VI 1667",
        "kategoria": "Protestacja przeciw Żydom",
        "osoby_i_podmioty": "Ks. Franciszek Antoni Grot (notariusz apostolski i pisarz miejski), Stanisław Nawrocki (prokonsul), Żydzi kraśniccy",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Uroczysta protestacja szlachetnego i wielebnego ks. Franciszka Antoniego Grota, notariusza apostolskiego i pisarza przysięgłego kraśnickiego, przeciwko wszystkim Żydom kraśnickim o potężne krzywdy i oszczerstwa (10 VI 1667).",
        "transkrypcja": """fol. 14v [10 VI 1667]

Actum Feria Sexta postridie Festi Sacratissimi Corporis Christi Domini Nostri [10 VI] A. D. 1667.

Protestat Nobilis ac Venerandus Franciscus Anthonius Grot Sacra Authoritate Apostolica, Publicus et Civitatis Crasnicensis pro tunc Notarius Juratus. In et contra Judaeos omnes Incolas Crasnicenses.

Ad Officium praesens Consulare Crasnicense Personaliter veniens Nobilis ac Venerandus Franciscus Anthonius Grot Publicus Sacra Authoritate Apostolica, et Civitatis Crasnicensis pro tunc Notarius Juratus Solenniter Cum ea qua decet Reverentia Juris sui proprii... est protestatus tenore tali. Sławetni Panie Burmistrzu Krasnicki, nec non et Pani Collegami...
[Ks. Franciszek Antoni Grot wnosi uroczystą protestację wobec całego urzędu burmistrzowsko-radzieckiego i wójtowskiego przeciwko wszystkim Żydom kraśnickim o rzucane na niego obelgi i fałszywe oskarżenia]. [ciąg dalszy na #31]""",
        "uwagi": "Data 10 VI 1667 r. (piątek po Bożym Ciele).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 31,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 15r",
        "data_rok": "1667",
        "data_szczegolowa": "10 VI 1667",
        "kategoria": "Protestacja przeciw Żydom",
        "osoby_i_podmioty": "Ks. Franciszek Antoni Grot, Żydzi kraśniccy",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Ciąg dalszy protestacji ks. Franciszka Antoniego Grota przeciwko Żydom kraśnickim o tumulty, oszczerstwa i groźby skarg w Lublinie.",
        "transkrypcja": """fol. 15r [10 VI 1667]

... przeciwko mnie... a to przeciwko Żydom...
... ad Actum Lublinensem...
... et tumultu... (iako protestatia do Akt)...
... Gens perfida Sanguinis Christi...
... a to dla tego iż oni przeciwko prawu y wolnościom miasta Kraśnika źle udali y złą intencyą... [ciąg dalszy na #32]""",
        "uwagi": "Wypowiedź utrzymana w ostrej retoryce polemicznej epoki.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 32,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 15v",
        "data_rok": "1667",
        "data_szczegolowa": "10 VI / 17 VI 1667",
        "kategoria": "Protestacja / Proces egzaktora",
        "osoby_i_podmioty": "Ks. Franciszek Antoni Grot, Instygator sądowy, Michał Dubiko (egzaktor)",
        "kwoty_podatki": "Składki publiczne",
        "opis_pozycji": "Koniec protestacji ks. Franciszka Antoniego Grota wpisanej za zgodą całego magistratu; początek procesu instygatora sądowego przeciwko egzaktorowi Michałowi Dubikowi o zaniedbanie w poborze składek (10/17 VI 1667).",
        "transkrypcja": """fol. 15v [10/17 VI 1667]

... ad Actum Lublinensem... protestans...
... salvis salvis in suo foro competenti...
Quod est ad Acta praesentia de Consensu totius Magistratus Crasnicensis Consulare susceptum et coram... connotatum.

Actum Feria Sexta intra Octavas Sacratissimi Corporis Christi Domini Nostri proxima [10 lub 17 VI] A. D. 1667.

Inter Honestum Dubiko, et Instigatorem.
Proposuit Instigator Officii praesentis in et contra Michaelem Dubiko Exactorem Contributionum Publicarum Civitatis Crasnicensis [ciąg dalszy na #33]""",
        "uwagi": "Rozpoczęcie głośnego procesu dyscyplinarnego przeciwko egzaktorowi Michałowi Dubikowi.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 33,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 16r",
        "data_rok": "1667",
        "data_szczegolowa": "10/17 VI 1667",
        "kategoria": "Proces egzaktora / Wyrok więzienia",
        "osoby_i_podmioty": "Instygator sądowy, Michał Dubiko (egzaktor)",
        "kwoty_podatki": "35 złp, 14 złp (łącznie 49 złp) / 39 złp 9 gr (na #34)",
        "opis_pozycji": "Oskarżenie egzaktora Michała Dubika przez instygatora o rażące zaniedbania w poborze składek i niestawiennictwo; wyrok sądu radzieckiego skazujący Dubika na uwięzienie na ratuszu do pełnego rozliczenia.",
        "transkrypcja": """fol. 16r [10/17 VI 1667]

Civitatis Crasnicensis. In hoc articulo Decretum et Laudis Publicis... że Negligentia in Exigendis et amovendis Contributionibus...
... Summa Florenorum Triginta quinque, et quatuor decem [35 + 14 złp]...
Ex adverso Citatus intulit... że składek wybierać nie mógł...
Officium praesens Consulare Crasnicense auditis partium allegationibus... post Dominicam Reminiscere... napomniony y osądzony że ma zapłacić sine mora retenta. Nadto że do Dekretow do Więzienia, aż do oddania, z ktorego więzienia teraz w fide iussoria zostawa... do totalem satisfactionem Civitati... [ciąg dalszy na #34]""",
        "uwagi": "Surowa odpowiedzialność majątkowa i osobista poborcy miejskiego.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 34,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 16v",
        "data_rok": "1667",
        "data_szczegolowa": "15 VI 1667",
        "kategoria": "Wyrok skarbowy / Odrzucenie apelacji",
        "osoby_i_podmioty": "Michał Dubiko (egzaktor), Instygator sądowy",
        "kwoty_podatki": "39 złp 9 gr, 25 złp 9 gr",
        "opis_pozycji": "Dokończenie dekretu przeciw Michałowi Dubikowi (uwięzienie na kaźni do spłaty 39 złp 9 gr i odrzucenie jego apelacji jako niedopuszczalnej w sprawie skarbowej); kolejny pozew instygatora przeciw Dubikowi z 15 VI 1667 r.",
        "transkrypcja": """fol. 16v [15 VI 1667]

creta procedunt non vero retrocedunt. Pnie na kaźnię, aż wszystko quod restat faciat in instanti. Sub onere Carceris. A ktożby nie wiedział że pomieniona Summa retentorum Złotych Trzydzieści Dziewięć, y groszy Dziewięć [39 złp 9 gr] przez niego zatrzymana, w winney Calumnie... A ponieważ teraz się pokaże że tam dat Złotych Dwadzieścia pięć y groszy Dziewięć [25 złp 9 gr] czego na nim... Tedy z Więzienia nie wyidzie, aż je odda ad Officium praesens, do ktorego Więzienia ma iść natychmiast...
A quo Decreto Appellavit Citatus ad Judicium Advocatiale Crasnicense. Officium praesens eo attento Iż Citatus ad Extraordinarium Judicem Appellationis Appellavit (contra mentem Privilegiorum Civitatis Crasnicensis) A do tego w tey Causa fisci, quae moram pati non debet. Dlatego też Appellationi non detulit.

Actum Feria Quarta intra Octavas Sacratissimi Corporis Christi Domini [15 VI] A. D. 1667.

Inter Instigatorem, et Dubiko.
Proposuit Instigator Officii praesentis in et contra Michaelem Dubiko Civem Crasnicensem ratione retentorum Contributionum... petens ut de proprio solvat. [ciąg dalszy na #35]""",
        "uwagi": "Odmowa przyjęcia apelacji w sprawie skarbowej (causa fisci).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 35,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 17r",
        "data_rok": "1667",
        "data_szczegolowa": "15 VI 1667",
        "kategoria": "Poręczenie / Zwolnienie z więzienia",
        "osoby_i_podmioty": "Michał Dubiko, Sebastian Balusik [Batusik], Szymon Wiaszek [Wiązkowic?], Wojciech Nogaj, Bartłomiej (zm.)",
        "kwoty_podatki": "63 złp 6 gr",
        "opis_pozycji": "Warunkowe zwolnienie Michała Dubika z więzienia na podstawie wyliczenia 63 złp 6 gr i uroczystego poręczenia złożonego przez mieszczan kraśnickich Sebastiana Balusika, Szymona Wiaszka [Wiązkowica?] i Wojciecha Nogaja (15 VI 1667).",
        "transkrypcja": """fol. 17r [15 VI 1667]

Citatus petit se liberari ex Carceribus et sibi concedi tempus emonendi earum Contributionum retentarum...
Officium praesens Consulare Crasnicense Considerando... Quatenus ex Carceribus liberando... Summa quae się pokazała... Złotych Sześcdziesiąt y trzy y groszy sześć [63 złp 6 gr]... Submittuje się... Sebastyanem Balusikiem [Batusikiem], y Szymonem Wiaszkiem [Wiązkowicem?], także y Wojciechem Nogajem, Mieszczany Krasnickiemi. Że pomienione retenta ktorych dotąd nie dobrał iako z Regestru pokaże, ma y powinien na dzień... po zm. Bartłomieju... oddać.
Sub poena incarcerationis... et de proprio solvere... [ciąg dalszy na #36]""",
        "uwagi": "Poręczenie trzech mieszczan kraśnickich za uwięzionego egzaktora.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 36,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 17v",
        "data_rok": "1667",
        "data_szczegolowa": "18 VI 1667",
        "kategoria": "Protestacja burmistrza / Znieważenie urzędu",
        "osoby_i_podmioty": "Stanisław Nawrocki (burmistrz), Michał Dubiko (egzaktor)",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Protestacja burmistrza kraśnickiego Stanisława Nawrockiego przeciwko Michałowi Dubikowi o dobycie szabli, znieważenie burmistrza i grożenie mu utratą życia podczas wykonywania egzekucji więziennej (18 VI 1667).",
        "transkrypcja": """fol. 17v [18 VI 1667]

[Dokończenie dekretu ze skanu #35]

Protestatur Fam. Nawrocki contra Dubiko.
Sławetny Pan Stanisław Nawrocki Burmistrz na ten Czas Reziduiący Krasnicki, powstawszy z mieysca swego, Solenniter Protestował się naprzeciwko Uczciwemu Michałowi Dubikowi Mieszczaninowi Krasnickiemu. Oto Iż gdy Dnia wczorayszego pomieniony Dubiko z Dekretu Urzędu ninieyszego do więzienia był wsadzony o retenta Składek Publicznych, pomieniony Dubiko niepamiętaiąc na Urząd, przed kilką osób pewnych, ktorych ma pod ręką na ten Czas, Burmistrza naśmiewał słowami bardzo sromotnemi, tegoż Dubika znieważył, y do Szabel się porwawszy, groził czasem choć źle, A tak przedradzając na zdrowie Protestanta ledwo oddał. Więc ninieyszy Protestant przestrzegaiąc Całość zdrowia swego y Dóbr swoich, ieśli się mu co kolwiek od pomienionego Dubika albo z ręki iego na zdrowiu lub na Dobrach bądź teraz bądź na potym w Mieście albo na przedmieściu albo też gdzie indziey stanie, na pomienionego Michała Dubika tego vindicare submittuie...
Actum Sabbato post Octavas Sacratissimi Corporis Christi Domini [18 VI] Anno [1667].""",
        "uwagi": "Groźba użycia szabli przeciwko urzędującemu burmistrzowi w trakcie osadzania w więzieniu.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 37,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 18r",
        "data_rok": "1667",
        "data_szczegolowa": "18 VI 1667",
        "kategoria": "Długi rzemieślnicze",
        "osoby_i_podmioty": "Izaak Łobodka (Żyd), Paweł Sandomirski (szewc), Matyjasz Pionik [Peonik?], Jakub Dużyło [Ruczyło?] (sługa urzędu)",
        "kwoty_podatki": "11 złp, 70 gr",
        "opis_pozycji": "Sprawa Żyda Izaaka Łobodki przeciwko szewcowi Pawłowi Sandomirskiemu o 11 złp za skóry (z prośbą o 4 raty) oraz przeciw Matyjaszowi Pionikowi [Peonikowi?] o 70 gr za skóry (18 VI 1667).",
        "transkrypcja": """fol. 18r [18 VI 1667]

Anno eiusdem Domini 1667.

Inter Infidum Łobodka Actorem et Paulum Sandomirski Citatum.
Proponował Aktor przeciwko Pozwanemu o zapłacenie Summy Złotych Jedenaście Polskich [11 złp], ktore mu powinien za Skóry rzemień, prosząc sobie in instanti zapłacić.
Ex adverso Citatus personaliter comparens przyznał że winien Aktorowi Złotych Jedenaście, ale się onemi ratami wypłacać submittował, to iest że ma dać pierwszą ratę na S. Gerwazy, drugą na S. Jakuba, trzecią na S. Annę, czwartą na S. Marcin...
Officium praesens Consulare Crasnicense... na kaźnię... quod asserit probet in proximis...

Inter eundem Łobodka et Matthiam Pionik [Peonik?].
Proposuit Infidus Actor et Citatus ratione solutionis groszorum Septuaginta [70 gr] libere cibatus... za skóry zapłacić.
Citatus Personaliter Comparens Negavit Narrata per Actorem... Actor probando sua narrata induxit Testem... Providus Jacobus Dużyło [Ruczyło?] famulus officii praesentis... [ciąg dalszy na #38]""",
        "uwagi": "Rozliczenia rzemieślnicze za skóry między Żydem Łobodką a szewcami.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 38,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 18v",
        "data_rok": "1667",
        "data_szczegolowa": "20 VI 1667",
        "kategoria": "Długi / Protestacja wójta",
        "osoby_i_podmioty": "Icek (Żyd), Ubald Janaszkowic (wójt kraśnicki), Marcin Sitarski (dawny rajca), Grzegorz Onaszkowic (rajca rezydent)",
        "kwoty_podatki": "70 gr",
        "opis_pozycji": "Dekret w sprawie 70 gr długu; wpis z 20 VI 1667 r.: uroczysta protestacja wójta kraśnickiego Ubalda Janaszkowica przeciwko dawnemu rajcy Marcinowi Sitarskiemu i rajcy Grzegorzowi Onaszkowicowi.",
        "transkrypcja": """fol. 18v [20 VI 1667]

[Dokończenie wpisu ze skanu #37:]
... groszy Siedmdziesiąt... na niedzielę... do trzeciego Dnia zapłacić...

Actum Feria Secunda ante Festum Sancti Joannis Baptistae proxima [20 VI] 1667.

Protestatur Fam. Ubaldus Janaszkowicz Advocatus Civitatis Crasnicensis contra Fam. Martinum Sitarski et Gregorium Onaszkowicz.
Ad Officium praesens Consulare Crasnicense Actaque eiusdem Officii Personaliter Veniens Famatus Ubaldus Janaszkowicz Advocatus Juratus et Judex Causarum Civilium Crasnicensium Solenniter et gravi cum querella Protestatus est in et contra Famatum Martinum Sitarski ante- [ciąg dalszy na #39]""",
        "uwagi": "Data 20 VI 1667 r. (poniedziałek przed św. Janem Chrzcicielem).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 39,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 19r",
        "data_rok": "1667",
        "data_szczegolowa": "20 VI 1667",
        "kategoria": "Protestacja wójta / Obdukcja ran",
        "osoby_i_podmioty": "Ubald Janaszkowic (wójt), Marcin Sitarski (dawny rajca), Grzegorz Onaszkowic (rajca), Stanisław Nawrocki (burmistrz), Maciej Pansa (rajca), Grzegorz Fox (rajca)",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Koniec protestacji wójta Ubalda Janaszkowica; obdukcja ciężkich ran dawnego rajcy Marcina Sitarskiego dokonana w jego domu przez delegowanych przez burmistrza Stanisława Nawrockiego rajców Macieja Pansę i Grzegorza Foxa (20 VI 1667).",
        "transkrypcja": """fol. 19r [20 VI 1667]

cedaneum Consulem Crasnicensem et Famatum Gregorium Onaszkowicz Consulem Residentem Anni praesentis... prout dabit in parata Copia.
Tandem Quoniam non porrecta est Copia solus Manifestat Notarius praecavendo indemnitati suae.

Actum Feria Secunda ante Festum Sancti Joannis Baptistae proxima [20 VI] 1667.

Obductio Fam. Martini Sitarski.
Na instantyą y affektacyą Sławetnego Pana Marcina Sitarskiego przeszłego Rayce Krasnickiego, z ramienia Sławetnego Pana Stanisława Nawrockiego na ten Czas Burmistrza Reziduiącego Krasnickiego Deputowani byli w dom pomienionego Instanta Sławetni PP. Matyiasz Pansa y Grzegorz Fox Raycy Rezidentowie na ten Rok obrani Miasta Krasnika, z Pisarzem przysięgłym, dla oglądania razow upomienionego Instanta. Ktorzy in vim sui verae et fidelis relationis retulerunt. Naprzod: z Szedzszy w dom pomienionego Instanta, tego zastali na Łóżku w Komnacie leżącego. U ktorego takie razy takowe: Naprzod: obie Oczy podbite sine y spuchłe, z Nosą krew y z Gęby zaszłe. Item na Skroni ubitkowane, sine iakoby mu do Skroni co przyrwano. Item na Lewey ręce stłuczone. Item na Biodrze ubitkowane. Item na Lewym policzku spuchłe, y palce dwa na lewey ręce stłuczone... Rzekł: Pan Woyt... że wczora... dał Wine nieprzez... Sławetnemu Panu Ubaldemu [ciąg dalszy na #40]""",
        "uwagi": "Szczegółowa obdukcja lekko pobitego byłego rajcy Marcina Sitarskiego.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 40,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 19v",
        "data_rok": "1667",
        "data_szczegolowa": "20 VI 1667",
        "kategoria": "Obdukcja ran / Bójka z wójtem",
        "osoby_i_podmioty": "Marcin Sitarski, Ubald Janaszkowic (wójt), Pani Ubaldowa (wójtowa), Regina Sitarska, Maciej Pansa (rajca), Grzegorz Fox (rajca)",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Zeznanie Marcina Sitarskiego o pobiciu go przez wójta Ubalda Janaszkowica przed jego kamienicą (wybicie zębów, skopanie i pobicie kijem, przerwane interwencją żony wójta); obdukcja ran Reginy Sitarskiej pobitej kijem dębowym przez wójta.",
        "transkrypcja": """fol. 19v [20 VI 1667]

Ubaldemu Janaszkowiczowi Woytowi Krasnickiemu mieniąc że go Dnia wczorayszego po zachodzie Słońca, idącego za sobą przed swą Kamienicą na drodze dobrowolney, tak pobił, Mienił że mu od tego pobicia krew Gębą y Nosem ciekła, także mienił że go na Ziemi leżącego pięścią w Gębę y Kolanami w piersi bił, y tłukł tak dalece iż mu podawało ku ziemi leżącego, aże go Pani Małzonka tegoż Pana Ubalda odratowała, mówiąc Chłopie zabijesz go, a w tym na krzyki y tak potłuczonego na Ziemi leżącego przed swoią Kamienicą odszedł. Aże Małzonka iego po niego przyszła. Quod est ad affectationem Instantis Actis praesentibus Connotatum Memorialibusque Sollicitatum.

Obductio Hon. Reginae Sitarska.
Na instantyą Uczciwey Reginy Sław. Marcina Sitarskiego Małzonki, ciż pomienieni PP. w tymże Domu Instantki oglądali razy u niey. U ktorey takie razy widzieli: In vim sui verae ac fidelis relationis zeznali. Naprzod raz na prawey Ręce pod samym ramieniem na pięć [?]... szerzą wzdłuż, a wszerz na dwoy, spuchły, zsiniały... z Krwią zaszły, na tym razie dwa razy ale aż do Krwi przetrącone, koło paznokci zsiniałe... Mieniła że ią w twarz uderzono. Dała winę tego wszystkiego zaiste Sławetnemu Panu Ubaldemu Janaszkowiczowi Woytowi Krasnickiemu, mieniąc że ią Dnia wczorayszego w wieczór, po Zachodzie Słońca, gdy iey dano znać [ciąg dalszy na #41]""",
        "uwagi": "Dramatyczna relacja z bójki przed kamienicą wójtowską i interwencji żony wójta.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 41,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 20r",
        "data_rok": "1667",
        "data_szczegolowa": "20 VI 1667",
        "kategoria": "Obdukcja ran / Bójka z wójtem",
        "osoby_i_podmioty": "Regina Sitarska, Ubald Janaszkowic (wójt), Walenty Sitarski, Stanisław Nawrocki (burmistrz), Maciej Pansa (rajca), Grzegorz Fox (rajca)",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Koniec obdukcji Reginy Sitarskiej (obicie kijem dębowym przed kamienicą wójta); obdukcja ran trzeciej ofiary zajścia — Walentego Sitarskiego (stłuczona lewa ręka i ból pod łopatką).",
        "transkrypcja": """fol. 20r [20 VI 1667]

o iey Małżonku pobitym, gdy po niego przyszła przed Kamienicę Pana Ubaldego, y zastała leżącego na Ziemi y pobitego do Domu wzięła, doganiaiąc iey tegoż Małzonka swego prowadzącey do Domu swego, takie iey razy Kiiem Dębowym zadał, y słowa iey nieuczciwe zadawał mowiąc iey ty Kurwo etc. Aliis talis pro in Protestatione...
Quod ad affectationem supradicti Instantis Actis praesentibus susceptum et uti in tali Memorialibus firmatum.

Obductio Hon. Valentini Sitarski.
Na Instancyą y affectacyą Uczciwego Walentego Sitarskiego, z ramienia Sławetnego Pana Stanisława Nawrockiego Burmistrza na ten Czas Reziduiącego Krasnickiego, Zesłani byli Sławetni PP. Matyjasz Pansa y Grzegorz Fox Raycy Rezidentowie Miasta Krasnika, na ten Rok obrani, na oglądanie razow u pomienionego Instanta. Ktorzy in vim verae ac fidelis relationis zeznali Iż wszedłszy w dom P. Marcina Sitarskiego do Komory weszli, w ktorey Instans mieszka, zastali go na Łóżku leżącego, Naprzod Ręka lewa, począwszy od Łokcia y Łokieć sam na dłoni, stłuczone drwa zaszłe y napuchłe bardzo, a raz ten krwią zaszły y siny Długością od Łokcia aż ku pięści ciągnie się, y bardzo utyskował na tę Rękę, y mienił że iey nie może podnieść. Item od Łopatki począwszy... aż do pasa... wszystkie ciało boli od tegoż pobicia [ciąg dalszy na #42]""",
        "uwagi": "Trzecia obdukcja z tego samego zajścia (Walenty Sitarski).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 42,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 20v",
        "data_rok": "1667",
        "data_szczegolowa": "20 VI i 25 VI 1667",
        "kategoria": "Obdukcja ran / Protestacja wójta",
        "osoby_i_podmioty": "Walenty Sitarski, Ubald Janaszkowic (wójt), Pani Ubaldowa (wójtowa), Maciej Szewc [?], Wojciech Szafrankowicz (rajca) i synowie",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Koniec obdukcji Walentego Sitarskiego; wpis z 25 VI 1667 r.: protestacja wójta Ubalda Janaszkowica przed sądem złożonym przeciwko Wojciechowi Szafrankowiczowi i jego synom.",
        "transkrypcja": """fol. 20v [20 VI i 25 VI 1667]

tłuczenia plecowego, y z tego kości napuchły y bardzo się źle na zdrowiu y stękaiący bardzo widzieć dał. Dał winę tych razow Sławetnemu Panu Ubaldemu Janaszkowiczowi Woytowi Krasnickiemu mieniąc że go pomieniony Pan Woyt tak bardzo przed Domkiem Paczanowskiego, w Rynku... gdy mu dał znać Maciej Szewc, że Pana Sitarskiego zabić chcą... gdy przyszedł... Pan Woyt po zachodzie Słońca... bez żadnego dania przyczyny, to iest poznawszy Pana Sitarskiego, mienił acz nie kłócił, kilkakroć w kość mu po łbie dał, y półkować chciał, a na koniec uderzeniem na ziemię go powalił, a potem gdy padł na ziemię tak go na ziemi potłukł y mienił że by był zabit, ale się mu ładnie uprosił, a wójtowa ledwo obroniła. Quod est ad affectationem Instantis acceptum et connotatum Memorialibus firmatum.

Actum Sabbato postridie Festi Sancti Joannis Baptistae [25 VI] Anno Dni 1667.

Protestatur Fam. Ubaldus Janaszkowicz Advocatus Crasnicensis contra Fam. Albertum Szafrankowicz et Filios eius.
Ad Judicium praesens Compositum Consulare et Scabinalem Crasnicense [ciąg dalszy na #43]""",
        "uwagi": "Wpis z 25 VI 1667 r. wprowadza kolejny konflikt wójta — tym razem z rodziną Szafrankowiczów.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 43,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 21r",
        "data_rok": "1667",
        "data_szczegolowa": "25 VI 1667",
        "kategoria": "Protestacja / Zeznanie świadka",
        "osoby_i_podmioty": "Ubald Janaszkowic (wójt), Stanisław Nawrocki (prokonsul), Maciej Pansa (rajca), Grzegorz Fox (rajca), Wojciech Kurzewic (ławnik), Błażej Kołodziejczyk (ławnik), Wojciech Szafrankowicz, Stefan Szafrankowicz, Baltazar Szafrankowicz, Wojciech Łaciński (młynarz)",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Protestacja wójta Ubalda Janaszkowica przed sądem złożonym przeciw Wojciechowi Szafrankowiczowi oraz jego synom Stefanowi i Baltazarowi; zeznanie młynarza Wojciecha Łacińskiego o szukaniu wójta przez Stefana Szafrankowicza z szablą (25 VI 1667).",
        "transkrypcja": """fol. 21r [25 VI 1667]

Crasnicense, Actaque eiusdem Officii Personaliter veniens Famatus Ubaldus Janaszkowicz Advocatus et Judex Juratus Causarum Civitatis Crasnicensis, In praesentia Fam. Dnorum Stanislai Nawrocki protunc Proconsulis Crasnicensis, Matthiae Pansa, et Gregorii Fox Consulum, tum Alberti Kurzewic, atque Blasii Kołodziejczyk Scabinorum Crasnicensium, Solenniter est protestatus, in et contra Famatum Albertum Szafrankowicz, et Ingenuos Stephanum, atque Baltasarum filios eius, prout dabit in Copia parata. Tandem quoniam non porrecta eadem protestationis Copia per longa intervalla temporis, et usque ad tempus praesentis Anni continuationis, Notarius praecavendo indemnitati suae est manifestatus.

Testis ad instantiam Famati Janaszkowicz Advocati Crasnicensis contra Szafrankowicze.
Ad instantiam, et affectationem Fam. Ubaldi Janaszkowicz Advocati Jurati Civitatis Crasnicensis, Citatus Honestus Albertus Łacinski Molitor Civis Crasnicensis, ad perhibendum fidele Veritatis Testimonium, ratione et ex parte inferius expressorum. Qui Diligenter per Officium praesens Consulare Crasnicense Examinatus Sub Conscientia fideliter est testatus, modo infrascripto, id est taliter. Dnia dzisiejszego, gdym robił u młyna, przyszedł do mnie Stefan Szafrankowicz, spytał mnie co robię, a po tym obaczywszy iakiegoś człowieka na błoniu, spytał mnie kto tam stoi, iam rzekł nie wiem, a on rzekł z tamisią [ciąg dalszy na #44]""",
        "uwagi": "Zeznanie młynarza Wojciecha Łacińskiego.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 44,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 21v",
        "data_rok": "1667",
        "data_szczegolowa": "25 VI i 11 VII 1667",
        "kategoria": "Zeznanie / Wyrok dyscyplinarny (Podymne)",
        "osoby_i_podmioty": "Wojciech Łaciński, Stefan Szafrankowicz, Maciej Pansa (rajca), Instygator sądowy, Michał Dubiko, Grzegorz Strzyżewski (cechmistrz kowalski)",
        "kwoty_podatki": "Suplement podymnego",
        "opis_pozycji": "Koniec zeznania młynarza Łacińskiego (Stefan Szafrankowicz pobiegł z szablą szukać wójta); protestacja instygatora przeciw Michałowi Dubikowi; wyrok z 11 VII 1667 r. skazujący Grzegorza Strzyżewskiego na więzienie na kaźni za nieposłuszeństwo przy suplemencie podymnego.",
        "transkrypcja": """fol. 21v [25 VI i 11 VII 1667]

z tamisią, a on z tego mieysca potrzebnie... bo ma pono Szabelkę, teraz z sobą, y pobiegł maiąc szablę przypasaną, a w tym przyszedł do mnie P. Pansa, iak mu to powiedziałem, mówiąc Czemu to szuka Pana Woyta Szafrankowiczów Syn z Szablą, a Pan Pansa odpowiedział nie wiem. Quod est ad affectationem inducentis Connotatum.

Protestatur Instigator contra H. Michaelem Dubiko.
Ad Officium praesens Consulare Crasnicense Personaliter Veniens Instigator Civitatis Crasnicensis est Protestatus, in et contra H. Michaelem Dubiko Civem Crasnicensem. Iż... quia ipse supradictus Dubiko, ausus est Personas in officio Consulari sinistre traducere, et diffamare, in loco certo, nempe pro Sub... inquisitione deducenda...

Inter Instigatorem, et Gregorium Strzyżewski. Decretum.
Officium praesens Consulare Crasnicense Eo attento Iż Pozwany Grzegorz Strzyżewski nieposłuszny był gdy go Urząd ninieyszy słał, aby młodszego z Cechu swego posłał, y na pozwy nie stawał, Przez onego skazuie do Więzienia, z ktorego nie ma wyniść, aż Winy pięć złoży, na Supplement Podymnego.

Actum Feria Secunda ante Festum Sanctae Margarethae Virginis et Martyris proxima [11 VII] 1667. [ciąg dalszy na #45]""",
        "uwagi": "Data 11 VII 1667 r. (poniedziałek przed św. Małgorzatą).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 45,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 22r",
        "data_rok": "1667",
        "data_szczegolowa": "11 VII 1667",
        "kategoria": "Sprawa cechowa / Ułaskawienie",
        "osoby_i_podmioty": "Instygator sądowy, Grzegorz Strzyżewski (cechmistrz kowalski), Bracia cechu kowalskiego",
        "kwoty_podatki": "10 grzywien (vadium)",
        "opis_pozycji": "Rozprawa Grzegorza Strzyżewskiego z 11 VII 1667 r.: wstawiennictwo braci cechu kowalskiego i zwolnienie Strzyżewskiego z więzienia pod warunkiem spłaty długu z własnego majątku (nie ze skrzynki cechowej) oraz pod karą 10 grzywien na przyszłość.",
        "transkrypcja": """fol. 22r [11 VII 1667]

Inter Instigatorem et Gregorium Strzyżewski.
Przypozwany do Urzędu ninieyszego Burmistrzowskiego Krasnickiego Uczciwy Grzegorz Strzyżewski Miasta Krasnika na Instancyą Instygatora żeby był wzięty do Więzienia według Dekretu przeszłego, vel in defectu...
Citatus Personaliter Comparens, intulit: Dla Cechu w nieuszanowaniu oskarżony. Owszem z Bracią dla ktorych mnie oskarżono... Et in continenti eiusdem Contubernales omnes, za nim intercedowali prosząc o odpuszczenie mu winy w Dekrecie przeszłym na niego nakazaney, bo musiałbyśmy te winy musieli dać za niego ze Skrzynki Cechowey, co by nie było bez szkody Cechu Naszego.
Officium praesens Consulare Crasnicense Eo Considerato Quandoquidem Decreta procedunt non vero retrocedunt, Executioque rei Judicatae vertitur. Ideo mandavit, ut Citatus in instanti, Decreto anteriori, satisfaciat. Idque non de Erario Contubernali, sed de proprio, Quandoquidem et ad praesens Comparens, minus modeste se gessit, immo quasi turibundo comparuit.
Nihilominus eius Confratres Contubernales instantiis suis reiteratis, tamen officium praesens, adversa instantia, eoque ne demeriti Confratrum ipsi Contubernales gremium laedant temere cum quibus processisse, Eidem Citato poenas in Decreto anteriori specificatas, dimisit, Liberumque Statum ad praesens ab eisdem poenis fecit et declaravit. Sed ut Citatus, et alii ab eiusmodi temeritate abstineant, poenam Decem Marcarum [10 grzywien] super in similibus accusatos interposuit [ciąg dalszy na #46]""",
        "uwagi": "Interesujący mechanizm ochrony skrzynki cechowej przed pokrywaniem osobistych kar cechmistrza.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 46,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 22v",
        "data_rok": "1667",
        "data_szczegolowa": "11 VII 1667",
        "kategoria": "Kontumacja / Wizja nieruchomości",
        "osoby_i_podmioty": "Instygator sądowy, Michał Dubiko, Jakub Dużyło [Ruczyło?] (sługa urzędu), Paczkowie (zm.)",
        "kwoty_podatki": "Składki publiczne",
        "opis_pozycji": "Koniec dekretu dla Strzyżewskiego; kontumacja na Michale Dubiku (po relacji sługi Jakuba Dużyły) i uznanie go za buntownika przeciw magistratowi; początek rewizji opustoszałego domu po zm. Paczkach.",
        "transkrypcja": """fol. 22v [11 VII 1667]

cum Sessione Carceris, et aliis poenis officii arbitrariis.

Inter Instigatorem, et Dubiko.
Ad Citati fuit Instigator Officii praesentis Consularis Crasnicensis Honestum Michaelem Dubiko Civem, et Subditum Civitatis Crasnicensis Idque Citatione literali peremptoria ad Conservandum terminum ad satisfaciendum Laudo et Decreto, ac eiusdem Ipsius Laudi ratione retentorum Contributionum Publicarum...
Et propter melius allegatae obtestationis suae documentum Statuit eius Instigator famulum Officii praesentis Providum Jacobum Dużyło [Ruczyło?]... qui in vim suae verae ac fidelis relationis retulit se dictum Michaelem Dubiko per diem... ad satisfaciendum Decreto anteriori adcitavisse...
Officium praesens Consulare Crasnicense ad legitimam Instigatoris instantiam dictum Dubiko uti rebellem Juri et Magistratui Contumacem declaravit uti in Causa fisci.

Revisio Domus desolatae Paczkowskie [Pączkowskie]. [ciąg dalszy na #47]""",
        "uwagi": "Ostateczne uznanie Michała Dubika za buntownika (rebellis) w sprawie skarbowej.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 47,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 23r",
        "data_rok": "1667",
        "data_szczegolowa": "11–12 VII 1667",
        "kategoria": "Wizja nieruchomości / Protestacja przeciw Żydom",
        "osoby_i_podmioty": "Maciej Pansa (rajca i opiekun), Marcin Starzyński, Marcin Łuczek [Łuczyk?], Marcin Durzyr, Paczkowie (zm.), ks. Franciszek Antoni Grot, Stanisław Nawrocki (prokonsul), Grzegorz Fox (rajca), Żydzi kraśniccy, Marek [Miarowicz? / Mianowicz?] (Żyd)",
        "kwoty_podatki": "Brak (wizja i zastawy)",
        "opis_pozycji": "Delegowanie komisji (Marcina Starzyńskiego, Marcina Łuczka [Łuczyka?] i Marcina Durzyra) na wniosek rajcy Macieja Pansy do obejrzenia opustoszałego domu po zm. Paczkach; protestacja ks. Franciszka Antoniego Grota przeciw Żydom kraśnickim (m.in. Markowi) o przetrzymywanie zastawów.",
        "transkrypcja": """fol. 23r [11–12 VII 1667]

Ad Officium praesens Consulare Crasnicense... Personaliter Veniens Famatus Matthias Pansa Consul Residens in Anno praesenti Civitatis Crasnicensis, Tutor Pupillorum ex olim Paczkowskie, petiit Deputari Fidei dignos ad inspiciendam Domum nimis desolatam Paczkowską...
Officium praesens Consulare Crasnicense ad ipsius affectationem praemissae Domus adesse Honestos Martinum Starzyński, Martinum Łuczek [Łuczyk?], atque Martinum Durzyr, tum et quando instans, id fieri voluerit, assignavit et Deputavit.

Manifestatur Nobilis, ac Venerandus Franciscus Ant. Grot, Publicus et Civitatis Crasnicensis Notarius, contra Judaeos Crasnicenses.
Ad Officium praesens Consulare Crasnicense Personaliter Veniens Nobilis ac Venerandus Franciscus Anthonius Grot Publicus Sacra Authoritate Apostolica, et Civitatis Crasnicensis Notarius Juratus, In Personali Praesentia Fam. Stanislai Nawrocki protunc Proconsulis Crasnicensis, Gregorii Fox, atque Matthiae Pansa Consulum Residentium Crasnicensium Solenniter est Manifestatus in et contra Infidos Judaeos Crasnicenses...
Iż on kilkakroć upominając Żydów Mianowicie Markowi [Miarowiczowi? / Mianowiczowi?] Żydowi Miarowskiemu, u ktorego ma Kelim Turecki swoy w Zastawie [ciąg dalszy na #48]""",
        "uwagi": "Wzmianka o kilimie tureckim w zastawie u Żyda.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 48,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 23v",
        "data_rok": "1667",
        "data_szczegolowa": "12 VII 1667",
        "kategoria": "Protestacja / Zastawy u Żydów",
        "osoby_i_podmioty": "Ks. Franciszek Antoni Grot, Jakub (Żyd), Żydzi kraśniccy",
        "kwoty_podatki": "8 złp, 70 złp",
        "opis_pozycji": "Koniec protestacji ks. Franciszka Antoniego Grota z 12 VII 1667 r. przeciwko Żydom kraśnickim (m.in. Jakubowi) o odmowę wydania zastawionych rzeczy (spódnicy materialnej, szuby zielonej) mimo oferowanego wykupu.",
        "transkrypcja": """fol. 23v [12 VII 1667]

w zastawie, na Złotych ośm Polskich [8 złp], u Jakuba... którego ma Spódnicę Materyalną... szubę zieloną... Złotych siedmdziesiąt [70 złp]... że na Relacyey... do tych pomienionych Żydow y z podarkiem... a oni oddawać nie chcieli, a pomienieni Żydzi...
... Manifestował się... w obecności... Ludzi... do tych...
... In non comparitione reasumit fidem Magistratus praesentis, że Dnia wczorayszego... Urzędowi... prosił żeby napomniał pomienionych Żydow, żeby mu te fanty oddali, gotów będąc pieniądze, winną sumę im oddać...
Insuper Protestatus est że iesli przed... tymże pomienionym Żydom... szkodę mieć będzie... na tych Żydach... dochodzić będzie.
Quod est de Consensu Officii praesentis Crasnicensis connotatum Actis praesentibus.
Actum Feria Tertia pridie Festi Sanctae Margarethae Virginis et Martyris [12 VII] A. D. 1667.""",
        "uwagi": "Data 12 VII 1667 r. (wtorek w wigilię św. Małgorzaty).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 49,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 24r",
        "data_rok": "1667",
        "data_szczegolowa": "12 VII 1667",
        "kategoria": "Wizja i wycena nieruchomości / Zniszczenia wojenne",
        "osoby_i_podmioty": "Marcin Starzyński (dawny rajca), Marcin Łuczek [Łuczyk?], Marcin Durzyr, Maciej Pansa (rajca), Stanisław Nawrocki (burmistrz), Paczkowie (zm.), Jan Solecki (mularz), Szwedzi",
        "kwoty_podatki": "12 złp (wycena pustki)",
        "opis_pozycji": "Relacja z wizji opustoszałego domu po zm. Paczkach zniszczonego i spalonego przez żołnierzy i Szwedów oraz oszacowanego na 12 złp, który sprzedano mularzowi Janowi Soleckiemu; manifestacja opiekuna Macieja Pansy (12 VII 1667).",
        "transkrypcja": """fol. 24r [12 VII 1667]

Relatio Visionis Domus Paczkowskie [Pączkowskie].
Famati Dni Martinus Starzyński antecedaneus Consul Civitatis Crasnicensis, Martinus Łuczek [Łuczyk?] Scabinus, atque Martinus Durzyr cives oppidani Crasnicenses de revisione Domus Paczkowskiej desolatae ad instantiam Famati Matthiae Pansa Consulis Residentis Crasnicensis in termino anteriori per Officium praesens Consulare assignati, et deputati hac sua relatione expedita, in vim suae verae ac fidelis relationis Officio praesenti exposuerunt praesentibus Dom. Leso... Stanisław Nawrocki Burmistrz Krasnicki, nec non et Pani Collegami swemi: Byliśmy dwie Niedzieli prawie na tym przez Urząd wysłani na przeszłym terminie w sobotę, y oglądaliśmy to Domostwo po śmierci Nieboszczyków Paczków pozostałe, które iest bardzo spustoszałe y prawie mało co Drzewa z budynków zostało, które przez woienne nieudolności nam dobrze wypiesznione (Chorągwie Żołnierskie, a mianowicie przez Żołnierzow J. M. Pana Zamoyskiego fundus zniszczone y spalone), Tamże zaraz na affektacyą Urzędu Jana Soleckiego Mularza te pustki Drzewa oszacowaliśmy na Summę Złotych Dwanaście [12 złp]. Quod est ad affectationem supradicti Matthiae Pansa connotatum.

Manifestatio F. Matthiae Pansa.
Przed Urzędem ninieyszym Burmistrzowskim Krasnickim oczywiście stanąwszy P. Matthias Pansa Rayca Reziduiący Krasnicki, przestrzegaiąc całości swey, jako opiekun komu należy Domostwo pozostałe niegdy Wawrzyńca Paczka [ciąg dalszy na #50]""",
        "uwagi": "Bezcenne świadectwo zniszczeń wojennych Kraśnika z okresu potopu szwedzkiego i przemarszów wojsk.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 50,
        "sygnatura_arch": "35/40/0/1/22",
        "pagina": "fol. 24v",
        "data_rok": "1667",
        "data_szczegolowa": "12 VII 1667",
        "kategoria": "Sprzedaż nieruchomości / Skrypt dłużny",
        "osoby_i_podmioty": "Maciej Pansa (rajca i opiekun), Wawrzyniec Paczek (zm.), Jan Solecki (mularz), Zofia Solecka",
        "kwoty_podatki": "12 złp",
        "opis_pozycji": "Koniec manifestacji Macieja Pansy; skrypt dłużny mularza Jana Soleckiego i jego żony Zofii na sumę 12 złp należną Maciejowi Pansie i sukcesorom zm. Paczków za zakupione pustki (12 VII 1667).",
        "transkrypcja": """fol. 24v [12 VII 1667]

Paczka y Małzonki pozostałe, do ostatniego zniweczenia przyszłe, iakoby nie było Sukcessorom, ponieważ nie ma w sobie ten budynek ale tylko... Sukcessorow mało... z wolą urzędniczą sprzedał domostwo... Janowi Soleckiemu Mularzowi Krasnickiemu za Summę Złotych Polskich Dwanaście [12 złp] według Taxy od Urzędu ninieyszego specifikowaney... Quod est ad affectationem supradicti Matthiae Pansa susceptum et connotatum.

Soleckie Coniuges Debent fl. 12 F. Matthiae Pansa, sive Successoribus Paczkow.
Przed Urzędem ninieyszym Radzieckim Krasnickim oczywiście stanąwszy Uczciwy Jan Solecki Mularz y Mieszczanin Krasnicki, y Zofia Małzonkowie, będąc zdrowi na Umyśle y na Ciele, iawnie y dobrowolnie zeznali iż są dłużni za Drzewo y plac z budynkiem z dawna z Dóbr po śmierci Nieb. Paczkow Małzonkow, winni zostali y zapłacić Sławetnemu P. Matyjaszowi Pansie iako aktorowi y opiekunowi na Summę małżonkom... obliguią się pomienionemu P. Pansie iako Opiekunowi Sukcessorow Nieb. Paczkow Małżonkow, albo ktożkolwiek z Sukcessorow, za Rok zapłacić gotowemi Pieniędzmi, a nie żadnemi fantami. Quod est ad affectationem F. Pansa connotatum. [ciąg dalszy na #51 w Partii 3]""",
        "uwagi": "Jan Solecki występuje wyraźnie z określeniem zawodu: Mularz (murator).",
        "link_swa": SWA_LINK
    }
]

existing_ids = {s["nr_skanu"] for s in main_data}
for rec in new_records:
    assert rec["nr_skanu"] not in existing_ids, f"Duplikat skanu {rec['nr_skanu']}"
    main_data.append(rec)

main_data.sort(key=lambda x: x["nr_skanu"])
assert len(main_data) == 50, f"Oczekiwano 50 skanow, jest {len(main_data)}"

with open("main_data_j22_part2.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j22_part2.json: {len(main_data)} skanow.")
