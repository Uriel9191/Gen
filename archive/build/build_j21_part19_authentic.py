import json

with open('/home/ubuntu/workspace/Gen/main_data_j21_part18.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

data = [r for r in data if r['nr_skanu'] <= 450]

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"

new_records = [
    {
        "nr_skanu": 451,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 227v",
        "data_rok": "1683",
        "data_szczegolowa": "17 VIII 1683",
        "kategoria": "Sprawa Kryminalna / Dekret o Czary",
        "osoby_i_podmioty": "Stanisław Dunin Borkowski (Kasztelan Połaniecki), Szymon Diak, Zofia Diakowa, Jan Skokowski (zm.), Elżbieta Skokowska, Sąd Wójtowsko-Radziecki Kraśnicki",
        "kwoty_podatki": "-",
        "opis_pozycji": "Aprobata dekretu opolskiego przez kasztelana połanieckiego (zapisanego jako Sutaniecki [Połanieckiego?]), odesłanie oskarżonych o czary do więzienia w Kraśniku na 20 dni; egzekucja na Zofii Diakowej oraz zgoda Elżbiety Skokowskiej i kasztelana na uwolnienie Szymona Diaka po złożeniu przysięgi oczyszczającej.",
        "transkrypcja": """227v

Pan Sutaniecki [Połanieckiego?] tey sprawy Proces przed sobą przeczytany należycie zważywszy Inquisitie y Kontrowersias pro et contra illatas zrozumiawszy Dekret pomienionego Urzędu iako Prawu y Sprawiedliwości świętey w niczym nie przeciwiący approbował. Jednak Egzekutią tego Dekretu robionemi ex certis rationibus Animum suum permoventibus do dni dwudziestu differował; a Obwinionych do Więzienia do Kraśnika odesłać rozkazał Jako tey sprawy Proces w pomienionym Urzędzie Opolskim agitowaney łatwiey w sobie granica obloquitur. A że po wyjściu tych dwudziestu dni nim do Egzekutiey z Obwinionemi przyszło sama Diakowa w Więzieniu Kraśnickim Umarła [lub: przed Egzekutią?], a to dla przebywania się w Więzieniu Opolskim Razem przed Torturami; o czym Strona Powodowa dobrze dowiedziawszy się niepragnąc Krwie pozostałego iey męża to iest Szymona Diaka od konwikciey sponte odstąpiła y na uwolnienie go z Więzienia (nihilominus aby się Przysięgą odwiodł że niewinien Śmierci Nieboszczyka niegdy pomienionego Slachetnego Skokowskiego) zezwoliła. Na co y Sam Jaśnie Wielmożny JMść Pan Kasztelan Sutaniecki [Połaniecki?] Clementiey swoiey Pańskiey nad Obwinionym używszy zezwolił y listownie deklarował. Przeto Urząd ninieyszy spólny Woytowski y Radziecki Kraśnicki maiąc Relatią ze Strona czyniąca dobrowolnie od konwikciey Obwinionego odstąpiła y na wypuszczenie go z Więzienia zezwoliła; a osobliwie stosuiąc się do Deklaratiey listowney Jaśnie Wielmożnego JMść Pana Kasztelana Sutanieckiego [Połanieckiego?] pomienionego Obwinionego przed się y z okow z Więzienia przyprowadzić kazał. Który od pomienionego Urzędu skoro inquisitus będzie Jeśli oboie to iest Nieboszczka Żona iego y on sam winni śmierci Nieboszczyka Pana Skokowskiego przez poprzysiężenie go... [kustosze: zezenie go]""",
        "uwagi": "Kontynuacja procesu o czary z Opola (#449–#450). Nazwisko/tytuł kasztelana połanieckiego zapisano w akcie jako 'Sutaniecki [Połanieckiego?]'.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 452,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 228r",
        "data_rok": "1683",
        "data_szczegolowa": "17 VIII 1683",
        "kategoria": "Sprawa Kryminalna / Zeznanie",
        "osoby_i_podmioty": "Szymon Diak, Zofia Diakowa (zm.), Wilkowski [?], Jan Skokowski (zm.)",
        "kwoty_podatki": "-",
        "opis_pozycji": "Zeznanie Szymona Diaka w sądzie kraśnickim o zabobonnych modlitwach i praktykach zmarłej żony Zofii w kościele (modlitwy krzyżem na ziemi na śmierć Pana Skokowskiego) oraz o groźbach nożem wobec męża.",
        "transkrypcja": """228

zezenie go pod Figurą przed Crucifixem y przez zabobonne modlitwy które na Nieboszczyka w Kościele (iako Świadkowie zeznali) czynili? Respondit his formalibus: Jam ia nie winien śmierci iego y nie poprzysięgałem go z nią pod Figurą przed Crucifixem anim poźniej czarował, tylkom to głosił dlatego aby nam był Nieboszczyk co pieniędzy widział [?]. Prawda że to Nieboszczka moia powiedała przedemną że ona sama poprzysięgła pod Figurą przed Crucifixem na tego zelaznota [?] Wilkowskiego y za tymże raz zmarł tego mężczyzna y słuchałam tego mówi Dział [?]. Co gdy przedemną powiedała że to uczyniła strofowałem ią z tego, y biłem potem mi odgrażała Nożem mię przebić. Y gdy zaś ludzie tego wiedzieli; a osobliwie niektórzy z tych Świadków co w tey sprawie świadczyli że na Nieboszczyka zabobonne Modły czyniła zwłaszcza przy Mszy Świętey kiedy Naświętszy Sakrament podnoszono głowę ku ziemi zwieszaiąc y Krzyżem na Ziemi padaiąc coś na Niebka [?] (bo my tam tego postrzegli) szeptała co często w Święta y Niedziele czyniła. O co gdy się iey pytał coby to za zabobony y na coby ie czyniła? Powiedała że na Pana Skokowskiego aby zdechł y na szepraę [?] y kiedym ią o to bił, aby była tego nie czyniła tedy się mi odgrażała Nożem mię przebić musiałem ią od niey pójść y rozumiem że robotą między ludźmi bawiła, a ona takież zwierzęta w domu y konie tak nie przestała aż swego dokazała bo czego iey y kuratowa Nieboszczka ze dziur[ca]... [kustosz: ca]""",
        "uwagi": "Ciąg dalszy zeznań Szymona Diaka przed sądem w Kraśniku.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 453,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 228v",
        "data_rok": "1683",
        "data_szczegolowa": "17 VIII 1683",
        "kategoria": "Sprawa Kryminalna / Dekret Uwolnienia",
        "osoby_i_podmioty": "Szymon Diak, Zofia Diakowa (zm.), Elżbieta Skokowska, Jan Skokowski (zm.)",
        "kwoty_podatki": "3 złp [trzy czeskie?]",
        "opis_pozycji": "Dalsze zeznanie Szymona Diaka (czary z mlekiem, propozycja 3 złp od Pani Skokowskiej za odczynienie uroku, tłumaczenie milczenia na torturach) oraz wyrok sądu kraśnickiego uwalniający go od kary śmierci po złożeniu przysięgi oczyszczającej.",
        "transkrypcja": """228v

ca mocnego się Męża swego dopomagała. Bo też y ta Czarownica była Zastałem był bowiem raz obudzień a ony przez czary Mleko nagrawiały co ia obaczywszy potłukłem był z mlekiem garnki y od tych czas się mnie chroniła. Gdy też Pani Skokowska do niey przyieżdżała, daiąc iey Trzy czeski [trzy złote?] Złotych aby była ten Uczynek Nieboszczykowi odczyniła; powiedała że to już nie rychło Ale lepiey Pani Skokowska wie co tam z sobą gadały, y na co iey furtek wełniany Nieboszczka moia dawała, bom ia poszedł na ten czas y nie słuchałem tego co tam z sobą mówiły. Za czym wiem to dobrze że Nieboszczyk Mąż iey to iest Pan Skokowski z iey czar Umarł: Bo nim na tę Suchotę miał chorować że mu się to stać miało tak mu odpowiedała y podczas choroby że nie miał żyć dograżała. Potem interrogatus czemu tego przynaymniey na Kwestiach nie powiedział. Respondit żem się na ten czas tak niepamiętnym stał iakbym niczym nie wiedział. Tandem hac Inquisitione peracta Urząd ninieyszy aby się Obwiniony żadnemi gustami y czarami nie bawił sub Rigore tegoż Dekretu przeciwko niemu ferowanego nakazawszy w te Rotę żem ia nie winien śmierci Nieboszczyka Pana Skokowskiego, y nie czarowałem go z Żoną Nieboszczką anim go pod Figurą poprzysięgał y żadney żem mu przyczyny do śmierci nie dał przysięgę flexis genibus et appositis Manus dextrae... [kustosz: dextrae]""",
        "uwagi": "Wzmianka o kwocie: 'Trzy czeski [trzy złote?] Złotych'.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 454,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 229r",
        "data_rok": "1683",
        "data_szczegolowa": "17 VIII 1683",
        "kategoria": "Sprawa Kryminalna / Przysięga Kaucjonalna",
        "osoby_i_podmioty": "Szymon Diak, Elżbieta Skokowska, Stanisław Dunin Borkowski (Kasztelan Połaniecki)",
        "kwoty_podatki": "-",
        "opis_pozycji": "Złożenie przysięgi oczyszczającej oraz kaucjonalnej (de non laedendo) przez Szymona Diaka; uwolnienie z więzienia i zdjęcia kajdan (17 VIII 1683 r.).",
        "transkrypcja": """229

dextrae digitis super Imagine Crucifixi Christi Domini o duszę mu się rozkazać. A ponieważ Criminaliter był obwiniony y będąc od świadectw przekonany poena colli miał być skazany; iednak że Strona powodowa nie pragnąc Krwie iego od konwikciey odstąpiła, y na uwolnienie go z Więzienia zezwoliła; we czym y Jaśnie Wielmożnego JMść Pana Sutanieckiego [Połanieckiego?] listowna Deklaratia zaszła Tedy aby obwiniony nie chciał się mścić tego nad kim że będąc criminaliter oskarżony y świadectwy convictus na Kwestie zdany a potem na śmierć osądzony Juratoriam Cautionem de non laedendo (ponieważ Fideiussoria in criminalibus nie idzie ani iey też in tali casu Inculpatus mieć nie może) in eam Juramenti Rotam że ia tak sam przez się iako y moich pokrewnych y przez żadne inne osoby na to Subordinowane na Stronie powodowey na Świadkach y odsieczy Pańskiey tey sprawy mścić się nie będę y tego niewspomnię ale owszem w zapomnienie puszczę także flexis genibus et appositis Manus dextrae super Imagine Crucifixi Christi Domini digitis praestandam iniunxit. A że obwiniony Diak według Dekretu Juramenta nakazane tak evasionis iako y de non laedendo cautionalium według Roth wzwyż opisanych wykonał tedy z Więzienia Uwolniony y z kaydan relaxowany y przy więzney sławie iest darowany. Cum ea Declaratione że mu żadna obiectio tey sprawy y sławie iego szkodzić nie ma Co do Akt ninieyszych iest zapisano.
Actum Feria Tertia post Festum Assumptionis Beatissimae Mariae Virginis [17 VIII 1683].""",
        "uwagi": "Zakończenie sprawy Szymona Diaka (17 VIII 1683 r., wtorek po Wniebowzięciu NMP).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 455,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 229v",
        "data_rok": "1683",
        "data_szczegolowa": "17–18 VIII 1683",
        "kategoria": "Areszt Roli / Relacja Woźnego",
        "osoby_i_podmioty": "Maciej Psikit [Psikit / Pszkiet?], Wawrzyniec Kilian (Kilianek), Jan Dębnicki (woźny przysięgły)",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Areszt z instancji Macieja Psikita [Psikit / Pszkiet?] (mieszczanina kraśnickiego i mieszkańca urzędowskiego) na półćwierci roli Psikitowskiej w Zarzeczu przeciw Wawrzyńcowi Kilianowi (17 VIII 1683); 2) Początek relacji woźnego Jana Dębnickiego o założeniu aresztu (18 VIII 1683).",
        "transkrypcja": """229v

Die Decima Septima Augusti Ao Dni 1683.
[Na marginesie: Arrestat Matthias Pszkiet Quateram a Laurentio Kilian.]
Ad Instantiam Honesti Matthiae Pszkiet [Psikit / Pszkiet?] Sacrae R. M. Crasnicen. Incolae autem Urzedovien. officiose factam Officium praesens Advocatiale Crasnicen. eidem Instanti tantum Juridicum arrestum Super media quarta Parte agri Psikietowska dicta in Zarzecze sita imponendum concessit ne de eadem media quarta Parte agri Honestus Laurentius Kilian frumenta messa colligere ad experiundum Judicium cum Instante quonam Juris titulo dictam mediam quartam Partem agri Jure Successionis ad Se spectantem possideat, audeat per Bedellum officii praesentis Juratum inhibuit eundemque pro Feria sexta ad videndum et audiendum idem Arrestum in suo robore debere conservari citari mandavit. Quod Actis praesentibus connotatum est.

Actum Feria Quarta post Festum Assumptionis Beatae Mariae Virginis in solum pro xma d. 18 Augusti 1683.
Ad Officium et Acta praesentia Advocatialia et Scabinalia Crasnicen. personaliter veniens Providus Joannes Dębnicki Bedellus officii praesentis Juratus in Vim suae Verae ac fidelis Relationis recognovit se Arrestum tantum Juridicum ex Instantia Honesti Matthiae Pszkiet [Psikit / Pszkiet?] Scabini sac. Incolae autem Urzędoviensis, super media quarta Parte agri, Psikietowska dicta...""",
        "uwagi": "Dwa wpisy z 17 i 18 VIII 1683 r.; ciąg dalszy relacji woźnego na #456.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 456,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 230r",
        "data_rok": "1683",
        "data_szczegolowa": "18 VIII 1683",
        "kategoria": "Sprawa Małżeńska / Relacja Woźnego",
        "osoby_i_podmioty": "Jan Dębnicki (woźny), Wawrzyniec Kilianek, Maciej Psikit [Psikit / Pszkiet?], Wojciech Nawoyski (ze wsi Sienadowska [Strzadowska?]), Mikołaj Kuczmański, Żona Wojciecha Nawoyskiego",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Dokończenie relacji woźnego Jana Dębnickiego o areszcie na półćwierci roli Psikitowskiej przeciw Wawrzyńcowi Kiliankowi; 2) Pozew Wojciecha Nawoyskiego ze wsi Sienadowska [Strzadowska?] przeciw Mikołajowi Kuczmańskiemu i własnej żonie o 3-letnie nieślubne współżycie podczas jego nieobecności.",
        "transkrypcja": """230

dicta per Honestum Laurentium Kilianek possessa, et in Zarzecze sita, imposuisse, et ne de eadem media quarta Parte agri, prefatus Kilianek frumenta ad experiundum cum Instante Judicium colligere audeat, inhibuisse, eundemque eo Nomine pro feria sexta ratione Verbali Consorti eius denunciata, citasse; sic et non aliter factum esse referens, de quo hanc suam fidelem per expressum fecit Relationem. Quod Actis praesentibus connotatum est.
[Na marginesie: Relatio Bedelli impositi Arresti super Quarta parte agri Psikietowska dicti.]

In Termino hodierno ex Citatione Verbali legitime ad praesens incidente Honestus Albertus Nawoyski de Villa Sienadowska [Strzadowska / Szenadowska?] dicta Subditus, Causae praesentis Actor proposuit in et contra Honestum Nicolaum Kuczmański Incolam Crasnicen. et unam consortem suam pro eo: Iż Pozwany ważył się z Żoną Actora ślubną trzy lata mieszkać swoią ad cohabitationem Ubi Priori Marito eandem Pactem Jure mediante cogi dictumque Citatum Kuczmański pro eiusmodi ausu condigne puniri.
[Na marginesie: Nawoyski contra Kuczmański et Consortem suam.]

Ex adverso Citati personaliter comparentes per directum intulerunt Et primo quidem Kuczmański: Żem ia nie wiedział iesli ona miała Męża albo nie; a toli lubom się z nią zrekował alem z nią dlatego ślubu nie brał że słychać było że Actor teraźnieyszy a Mąż iey żyie. Za czym że się do niey odzywa niech weźmie iako swoią pretensyą.
Consors autem Citata intulit. Prawda żem ia z Aktorem ślub wzięła y przyznaię go... [kustosz: bydz]""",
        "uwagi": "Ciąg dalszy sprawy małżeńskiej na #457.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 457,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 230v",
        "data_rok": "1683",
        "data_szczegolowa": "18 VIII 1683",
        "kategoria": "Sprawa Małżeńska / Dekret",
        "osoby_i_podmioty": "Wojciech Nawoyski, Mikołaj Kuczmański, Żona Wojciecha Nawoyskiego, Sąd Wójtowsko-Ławniczy Kraśnicki",
        "kwoty_podatki": "-",
        "opis_pozycji": "Dokończenie sprawy małżeńskiej Wojciecha Nawoyskiego (powrót po kilkunastu latach służby i niewoli) z Mikołajem Kuczmańskim i żoną; wyrok sądu nakazujący powrót żony do ślubnego męża dla uniknięcia dalszego zgorszenia.",
        "transkrypcja": """230v

bydź za pierwszego Małżonka, ale iego lat kilkanaście nie było iako mię odszedł y dlategom z teraźnieyszym Pozwanym poznawszy z nim em się była zrekowała, alem dlatego ślubu z nim nie brała że mię słuchy dochodziły że żyie. Przeto że się teraz powrócił iam z nim gotowa mieszkać.

Replicando Actor intulit Prawda iuż temu lat iest kilkanaście iakom od niey odszedłszy naypierwey em się służbą bawił, a potem em był w Niewolą wzięty iednak teraz powróciwszy iako do swoiey pytam się.

Et Officium Compositum Consulare Advocatiale et Scabinale Crasnicen. Partium ambarum modo quo supra coram se comparentium Controversiis auditis et intellectis eo in consideratione habito Aczkolwiek by ta Sprawa ile in Casu Matrimonii in officio praesenti forum sortiri nie miała ale by powinna bydź ad competens forum spirituale odesłana: iednak zabiegaiąc ne peiora fiant deteriora ponieważ ta Sprawa inter Viles Persones intercedit niechby iey ex Remissione Partes continuować nie chciały tedy stosuiąc się ad Dispositionem Juris tamże w tey sprawie iasnie chyba nie radząc z Żoną ślubną Actora zamykało aby ona opuściwszy Pozwanego nie ślubnego z Aktorem pierwszym Małżonkiem ślubnym mieszkała. A ponieważ de novo na Wiarę ważyła mieszkać z Pozwanym przeciwko Prawu...""",
        "uwagi": "Wpis na dole nie ma pełnej formuły kary, a kolejna strona #458 zaczyna się od innego aktu (możliwa luka lub wpis przerwany).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 458,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 231r",
        "data_rok": "1683",
        "data_szczegolowa": "18 VIII 1683",
        "kategoria": "Sprzedaż Ogrodu / Kwitacja",
        "osoby_i_podmioty": "Wojciech Butka, Marcin Rymarczyk (przedmieszczanin), Marcin Sitarski (sławetny)",
        "kwoty_podatki": "15 złp (po 30 gr)",
        "opis_pozycji": "Rezygnacja i kwitacja Wojciecha Butki dla Marcina Rymarczyka (przedmieszczanina kraśnickiego) ze sprzedaży ogrodu ojczystego na Podzamczu Kraśnickim (przy rzece, klasztornej sadzawce i ogrodzie Marcina Sitarskiego) za 15 złp.",
        "transkrypcja": """231

ka et Marcinum Rymarczyk Suburbanos Crasnicen.
Resignatio Supradicti Alberti Butka Honesto Martino Rymarczyk et Quietatio de Summa Florenorum Quindecim Polonicalium.
Przed Urzędem y Aktami Woytowskiemi y Ławniczemi Przysięgłemi Kraśnickiemi stanąwszy personaliter Uczciwy Woyciech Butka będąc zdrowy na ciele y umyśle nieprzymuszony ani żadnym błędem uwiedziony lecz iasnie iawnie wyraźliwemi sam przez się słowy dobrowolnie zeznał y wyznał Iż mu się zadosyć stało od Uczciwego Marcina Rymarczyka Przedmieszczanina Kraśnickiego któremu pomieniony Woyciech Butka przedał Ogród swóy własny Oyczysty leżący na Podzamczu Kraśnickim z iedney strony nad Rzeką do Klasztorney Sadzawki idący wszęrz wedle porównania się od Ladu Parkanu Bożego a z drugiey po miedzę y ogród Sławetnego Marcina Sitarskiego a to za Summę Złotych Polskich Piętnaście Monety y liczby na ten czas w Koronie idącey Każdy Złoty rachuiąc po groszy Trzydzieści Których w gotowych odebrania Pieniędzy Przedawca Kupca swego y Sukcesorów iego czasy wiecznemi kwituie y wolnym czyni żadnego sobie Prawa ani Sukcesorom swoim do pomienionego ogrodu nie zostawuiąc ale wszelkie Prawo y Własność Dziedzictwa Swego na Kupca pomienionego cale zlewa y podaie pomieniony ogród przez osoby Urzędne wezwałemu za to wysłużony y realny Possesii którego iest mocen zażywać y na swóy pożytek iako chce... [kustosz: obracać]

[Na marginesie:]
Quietat. Hortum Butka Hortum Martinum Rymarczyk Anteoppidanum Crasnicen. de Summa fl 15 pro Horto et pro percepta.""",
        "uwagi": "Dokończenie na #459.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 459,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 231v",
        "data_rok": "1683",
        "data_szczegolowa": "18 VIII 1683",
        "kategoria": "Targ o Ćwierć Roli / Opiekuństwo",
        "osoby_i_podmioty": "Stanisław Grymuza (burmistrz), Krzysztof Troycak (wójt przedmieszczan), Jan Sułka (zm.), Grzegorz Sułka (syn), Wawrzyniec Piotrowczyk (przedmieszczanin)",
        "kwoty_podatki": "70 złp",
        "opis_pozycji": "1) Ekstrakt i zwrot oryginałów wpisów z ksiąg wójtowskich; 2) Kontrakt opiekuńczy (Stanisław Grymuza burmistrz i Krzysztof Troycak wójt przedmieszczan jako opiekunowie dóbr zm. Jana Sułki i jego nieobecnego syna Grzegorza Sułki) o sprzedaż ćwierci roli Wawrzyńcowi Piotrowczykowi za 70 złp.",
        "transkrypcja": """231v

obracać które to Iura są lekugem [?] zobudwu stron potwierdzone y z Akt Woytowskich y Ławniczych Kraśnickich Przyiętych per Extractum wyięte pod pieczęć Urzędu Woytowskiego przywieszeniem. Ex Actis Advocatialibus et Scabinalibus Juratis Crasnicensibus extraditum Locus Sigilli Officii Advocatialis et Scabinalis Crasnicen.
Quas quidem Inscriptiones originales in Acta praesentia ingrossatas idem Offerens ad se recepit et officium praesens de extraditione earum quietavit.

Stało się pewne postanowienie y targ między Sławetnymi Stanisławem Grymuzą Burmistrzem pro tunc y między Uczciwym Krzysztofem Troycakiem Woytem Przedmieścia Kraśnickiego iako opiekunami Dóbr nieboszczyka Jana Sułki opiekunami z iedney, a Uczciwym Wawrzyńcem Piotrowczykiem Przedmieszczaninem Kraśnickim z drugiey Strony w takowy sposób Iż pomienieni Sławetni opiekunowie niechcąc aby ćwierć pomienionego nieboszczyka Jana Sułki pustoszała która do Uczciwego Grzegorza Sułki Syna iego Justo iure sukcesywnie należy którego ad praesens w Kraśniku nie masz, o takową ćwierć z pomienionym Piotrowczykiem targ za Złotych Siedmdziesiąt Złotych Zapis, Litkup y Intromisyą ma bydź odprawiona. Warunki które między niemi ma bydź na iakim pewnym y niezaurzedzonym gruncie legowana aby sukcesorowi firma trwała. A ieżeli iednak conditio że ieśliby się pomieniony Sukcesor miał powrócić tedy mu wolno będzie...

[Na marginesie:]
Uczynienie Targu o ćwierć Sułczyńską między Sławetnym Stan. Grymuzą y Krzysztofem Troycakiem iako sukcesora [opiekunami] nieboszczyka Jana Sułki z opiekunami Uczciwym Wawrzyńcem Piotrowczykiem.""",
        "uwagi": "Ostatni wpis z roku 1683 przed przeskokiem chronologicznym na k. 232r (rok 1684).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 460,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 232r",
        "data_rok": "1684",
        "data_szczegolowa": "26 VI – 31 VII 1684",
        "kategoria": "Sprawy Sądowe / Szkoda w Zbożu / Dylacja",
        "osoby_i_podmioty": "Rożeński, Peionek [Pejonk?], Tomasz Jajczyk, Wawrzyniec Piotrowski, Jan Smoczek, Stanisław Nawrocki, Pielatkowski [Prolatkowski?], Pieleskowic [Pielszkowic?]",
        "kwoty_podatki": "-",
        "opis_pozycji": "Sesje z czerwca–lipca 1684 r. (przeskok chronologiczny z 1683 r.): 1) Rożeński vs Peionek (spór o przedanie); 2) Tomasz Jajczyk vs Wawrzyniec Piotrowski (niezagrodzenie zagrody i szkody); 3) Niestawiennictwo Jana Smoczka w terminie Jajczykowym; 4) Dylacja w sprawie Pielatkowskiego [Prolatkowskiego?] / Stanisława Nawrockiego z Pieleskowicem [Pielszkowicem?] (31 VII 1684).",
        "transkrypcja": """232

Actum Feria Secunda post Festum S. Joannis Baptistae Die 26 Junii Ao Dni 1684.
[Wpisy wyblakłe poniżej nagłówka nieczytelne.]

Actum Feria Secunda Ante Festum S. Jacobi Apostoli [24 VII 1684].
Inter Actorem Rozenski et Citatum Peionek.
Sąd ninieyszy uznawszy Actora tagstwa [?] Rozenskiego Pierwszego de sa opowiedania s[ądowego] Citatus Maciey [?] Peionek O przedanie Sąd Actor pozwolił temuż Peionkowi do za tym Sąd co obie Strony Citatus że taki nie ostrożny że dom a kupca przedawa Na wyiąśnie dobrowolna trzydniowe w którym się ma ukazać.

Inter Jajczyk Tomas Actorem et Laurentium Piotrowski.
Zważywszy Sąd Actora który przełożył skargę swoię O uczynienie szkody y nie zagrodzenia zagrody Sąd uznawszy Actorowi Jajczykowi Aby Citatus zagrodę zagrodził wedle innych sąsiadów A Actor O szkodę swoię wszystkich tych którzy wyganiania maią poprzysiąc abym mu była szkoda nagrodzona Citatus że nie grodził koszty aby wszystkie Actorowi oddał.

Contumax Jo[anne]s Smoczek.
Na Zawity termin Jo[anne]s Smoczek Niestanut w terminie Jajczykowym.

Actum Fria secunda Die 31 Julii Ao Dni 1684.
Inter Pielatkowski [Prolatkowski?] Stanislaum Nawrocki et Pieleskovic [Pielszkowic?].
Datur Dilitio ad Feriam Sextam cum Dni Pielatkowski [Prolatkowski?] al[ias] stanął pod tenże terminem na Piątek Ratione Desolationis.""",
        "uwagi": "Zmiana rocznika na 1684 r. (przeskok o ok. 10 miesięcy względem fol. 231v).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 461,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 232v",
        "data_rok": "1684",
        "data_szczegolowa": "VII–VIII 1684",
        "kategoria": "Sprawy Sądowe / Podkupienie Wieprza",
        "osoby_i_podmioty": "Stanisław Nawrocki, Michał Pietrowski, Tomasz Jajczyk, Wawrzyniec Piotrowski",
        "kwoty_podatki": "grzywny na szpital i dla aktora",
        "opis_pozycji": "1) Sprawa Stanisława Nawrockiego przeciw Michałowi Pietrowskiemu o podkupienie wieprza i sprzedawanie dwóm kupcom (kara grzywny na szpital, 3 dni więzienia, zwrot nakładów i przeproszenie); 2) Dekret wykonawczy w sprawie Tomasza Jajczyka z Wawrzyńcem Piotrowskim.",
        "transkrypcja": """232v

Inter Stanislaum Nawrocki et Michaelem Pietrowski.
Skarżeł się Actor o podkupienie Wieprza że się ważył dwiema kupcom przedawać Sąd uznawszy kazał aby Citatus Grzywnę aby szpitalowi dał tenże aby na trzydniowe Więzienie poszedł y grzywnę wyżey temuż Szpitalowi oddał. Tłuczyła [?] że się ważył podkupować aby Grzywnę wynidał y na więzienie aby poszedł Actorowi aby Nakłady oddał y przeprosił Actora.

Decretum inter Jajczyk et Laurentium Piotrowski.
Sąd uznawszy aby Jajczyka uspokoił w tey szkodzie Citatus aby pożywał tych którzy tam tędy gonią na bliską przyszłą środę a iż Citatus nie zagrodził wedle Dekretu tedy ma iść aż na więzienie y Nakłady aby uspokoił Actorowi.

[Poniżej bardzo wyblakły nagłówek:]
Actum Feria Secunda Ante Festum Sancti Laurentii Mart[yris].""",
        "uwagi": "Kontynuacja z fol. 232r (lato 1684 r.).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 462,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 233r",
        "data_rok": "1684",
        "data_szczegolowa": "24 IV 1684",
        "kategoria": "Taksacja Roli / Wyderkauf Bractwa",
        "osoby_i_podmioty": "Wojciech Chudzik, Tomasz Zdebik [Zdebik / Zdebrowska?], Paweł Konkowski (podwójci), Sebastian Małachowicz [Małaszowicz?] (ławnik), Jan Grymuza (ławnik), Jan Łogakowski [Łozański / Pogakowski?] (pisarz przysięgły), Jakub Lis, Jan Siatka [Skatka?], Jan Łanek [Łonek / Janek?], Grzegorz Łęgka [Łęcka?] (zm.), Katarzyna Zdebikowa (wdowa po Tomaszu Zdebiku), Bractwo Różańca Świętego",
        "kwoty_podatki": "80 złp (wyderkauf 50 złp + 30 złp reszty)",
        "opis_pozycji": "Taksacja ćwierci roli Zdebiowskiej (Zdebrowskiej) na Zarzeczu w sporze Wojciecha Chudzika z Tomaszem Zdebikiem: wycena na 80 złp (w tym 50 złp wyderkaufu dla Bractwa Różańca Świętego oraz 30 złp podzielone na 4 części między wdowę Katarzynę i troje małoletnich dzieci).",
        "transkrypcja": """1684. 233

Z Dekretu Urzędu ninieyszego Woytowskiego y Ławniczego Kraśnickiego między Woyciechem Chudzikiem Aktorem a Thomaszem Zdebikiem dnia dzisieyszego ferowanego Sławetni Paweł Konkowski Podwóyci Sebastian Małachowicz [Małaszowicz?] y Jan Grymuza Ławnicy także Jan Łogakowski [Łozański / Pogakowski?] Pisarz Przysięgły Kraśniccy przybrawszy do siebie Uczciwych Jakuba Lisa y Jana Siatkę [Skatkę?] Przedmieszczan Kraśnickich na cenie gruntów się znaiących otaxowali ćwierć Roli Zdebiowska nazwaney na Zarzeczu między miedzami z iedney strony Jana Łanka [Łonka / Janka?] a z drugiey Nieboszczyka Grzegorza Łęgki [Łęcki?] szerzą obudwoch stron leżącey a do Katarzyny Nieboszczyka Thomasza Zdebika pozostałey Małżonki Wdowy y prawem przyrodzonego Następstwa do Nieboszczyka Woyciecha Zdebika dzieci iey należącey, in cuius summe Wyderkaffową Złotych Polskich Pięćdziesiąt do Bractwa Różańca Świętego na tey ćwierci będąca za Złotych Polskich Dziewięćdziesiąt [przekreślone, niżej 80 złp]. A że Thomasz Zdebik któremu tę ćwierć pomieniona Zdebowa Matka iego dziedzicznym Prawem pusciła drogo bydź takową ćwierć oszacowaną rozumiejąc z takowego tey ćwierci Dziedzictwa się wymawiał Twierdząc że Pięćdziesiąt Złotych Summą do Bractwa Różańca Świętego należącą iest obciążona, a druga że tylko Szósta część należy z teyże zaś innych współsukcesorów spłacać potrzeba: tenże zaś szacunek grunta w niedrogiey cenie. Tedy pomienieni Panowie Taxatorowie gdy to referowali pomienioney Zdebowey ona iako Dziedziczka będąc tey ćwierci takową iey taxę na ośmdziesiąt Złotych zredukowała Obligując pomienionego Syna aby według iey Dyspozitiey dnia dzisieyszego uczynioney Wyderkaff do Bractwa Różańca Świętego płacił. Ze czterech zaś części to iest iedney sobie do czasu życia zostawioney a trzech troygu Dzieciom małoletnim należących...

[Na marginesie:]
Taxatio quartae Lanae Zdebrowska dicta.""",
        "uwagi": "Dokończenie taksacji na #463 (z datą 24 IV 1684).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 463,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 233v",
        "data_rok": "1684",
        "data_szczegolowa": "24 IV 1684",
        "kategoria": "Taksacja Roli / Submisja",
        "osoby_i_podmioty": "Tomasz Zdebik, Wojciech Chudzik, Maciej Pilaszkowic (burmistrz), Wojciech Chmielowski (burmistrz/plenipotent), Jan Zdankowic",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Dokończenie taksacji roli Zdebiowskiej (spłata Wojciecha Chudzika i zgoda Tomasza Zdebika, 24 IV 1684); 2) Submisja burmistrza Macieja Pilaszkowica dla Jana Zdankowica (reprezentowanego przez Wojciecha Chmielowskiego) o wykonanie dekretu z 16 I 1682 r. do św. Michała 1684 r.",
        "transkrypcja": """233v

należących Prowizią do czasu życia swego ieyże oddawać a po śmierci iey z tey części pochować. y Woyciecha Chudzika za część która iego żenie należy uspokoić. Na co wszystko pomieniony Thomasz Zdebik pozwolił.
Co do Akt ninieyszych iest zapisano.
Actum Feria Secunda postridie Dominicae Jubilate proxima d. 24 Aprilis Ao Dni 1684.

[Na marginesie: Submittit se Pilaszkowic Zdankowicowi.]
Przed Urzędem y Aktami ninieyszemi Woytowskiemi y Ławniczemi Kraśnickiemi oczywiście stanąwszy Sławetny Maciey Pilaszkowicz Burmistrz Kraśnicki zdrowy na umyśle y ciele będąc zeznał wyraźnemi słowy Iż on za zezwoleniem Sławetnego Woyciecha Chmielowskiego Burmistrza iako Plenipotenta Uczciwego Jana Zdankowica Mieszczanina Chmielowskiego przychylaiąc się do Dekretu w sprawie sobie przez niegoż intentowaney de Data et Actu Die Decima sexta Januarii Anno Millesimo Sexcentesimo Octuagesimo Secundo ferowanego Ponieważ Jan Grudniewicz według Dekretu wzwyż pomienionego wspomnionemu Janu Zdankowicowi w oddaniu Summy tymże Dekretem do zapłacenia nakazaney nie dosić uczynił tedy on przyimuie na się tęż Summę asekuruiąc się iż bez żadnych Terminów prawnych y zwłok sub Vadio Similis Summae na S. Michał w Roku teraźnieyszym Tysiąc sześćsetnym Ośmdziesiątym Czwartym oddać y realiter albo samemu Panu Zdankowicowi albo iego wyżey pomienionemu Plenipotentowi zapłacić.
Która Submissia Urzędnie uczyniona do Akt ninieyszych iest zapisana.

Na Instancyą...""",
        "uwagi": "Ostatnie słowa 'Na Instancyą' są początkiem zeznania, którego dalszy ciąg zapisano na #464 (prawdopodobnie brak jednej lub więcej kart między fol. 233v a 234r, mimo ciągłości numeracji foliowej).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 464,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 234r",
        "data_rok": "1684",
        "data_szczegolowa": "24 III 1684",
        "kategoria": "Zeznanie / Sprawa o Drzewo i Budulec",
        "osoby_i_podmioty": "Maciej Pilaszkowic (prokonsul), Stanisław Nawrocki (stary burmistrz), Maciej Biernatok, Tomasz Starybracik",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Dokończenie zeznania o zabieraniu drzewa z zawalonego domu i znoszeniu go przez Macieja Pilaszkowica oraz o włożeniu do domu Stanisława Nawrockiego; 2) Odroczenie sprawy Macieja Pilaszkowica ze Stanisławem Nawrockim (24 III 1684); 3) Skarga Macieja Biernatoka na Tomasza Starybracika o zabranie drzewa na stodołę.",
        "transkrypcja": """234

zoieg [?] kazał był Drzewo z ściany Domu iego która się była wywaliła y Pokład z Izby który się także walił do Domu swego poznosić którem y ia znosił. Z drugiey zaś Izby tenże Pan Pilaszkowicz kazawszy Przedmieszczanom tak Pokład iako y ścianę na Wstrony [?] w Domu Pana Nawrockiego złożyć Com zabić rozkazał Co wszystko uczyniono Gdzie by się zaś to Drzewo które Pan Pilaszkowicz do siebie kazał poznosić y to co na kupę w Domu Pana Nawrockiego złożone było podziało tego nie wiem Et tantum.
Które zeznanie pomienionych Świadków do Akt ninieyszych iest zapisane.

Actum Feria Sexta in Vigilia Festi Annuntiationis Btae Mariae Virginis d. 24 Martii Ao Dni 1684.
[Na marginesie: Prorogatio Dilationis in Causa Nawrockiego cu[m] Famato Pilaszkowicz.]
In Causa Famati Matthiae Pilaszkowicz Proconsulis cum Famato Stanislao Nawrocki Antiquo Consule Cras. intentata. Ponieważ Strony obiedwie u siebie rzeczy swe podawały czego y Actor Urzędnie poświadczył. Tedy że Dylatiey swoiey na dowód zadanych sobie rzeczy na dzisieyszy Termin pozwoloney Strony nie dość uczyniły, aby w Piątek przy expiratiey Limity po przewodniey Niedzieli dość takowey Dylatiey uczyniły Urząd nakazuie y takowąż Dilatią do takowegoż czasu proroguie.

[Na marginesie: Biernatok contra Starybracik.]
Na dzisieyszym Terminie z przypozwania przypadaiącym Uczciwy Maciey Biernatok przełożył Skargę przeciwko Thomaszowi Staremu Bracikowi A to o to Iż on Starybracik mu Drzewo na iego gruncie w oziemku przygotowane na Stodołę zabrał prosząc aby mu go oddał y o... [kustosz: to był]""",
        "uwagi": "Wpisy z 24 III 1684 r. (kontynuacja na #465).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 465,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 234v",
        "data_rok": "1684",
        "data_szczegolowa": "14 IV 1684",
        "kategoria": "Limitacja Sądów / Dług za Woły",
        "osoby_i_podmioty": "Maciej Biernatok, Tomasz Starybracik, Wawrzyniec Piotrowczyk, Jan Jasiowic",
        "kwoty_podatki": "42 złp (za woły)",
        "opis_pozycji": "1) Dylacja na dowód w sprawie Biernatok vs Starybracik; 2) Generalna limitacja spraw sądowych z powodu Wielkanocy (14 IV 1684); 3) Sprawa Wawrzyńca Piotrowczyka przeciw Janowi Jasiowicowi o 42 złp za kupione woły.",
        "transkrypcja": """234v

to był karany.
Pozwany oczywiście stanąwszy negavit contenta Propositionis Actora.
Urząd tedy na Dowód Propozytiey swoiey Dylatiey do Piątku po przewodney Niedzieli pozwala Aktorowi.

[Na marginesie: Limitatio Causarum Generalis.]
Causae et Actiones omnes ob imminentia Festa solennia Sacri Paschatis Authoritate Officii praesentis ad Feriam Sextam post Dominicam Conductus Paschae proximam limitantur. Exceptis Causis Juris Hospitum, Regiminis et recentium Criminum.

Actum Feria Sexta ante Dominicam Misericordiae proxima d. 14 Aprilis Anno Dni 1684to.

[Na marginesie: Piotrowczyk contra Jasiowicz.]
Na Terminie dzisieyszym z Pozwu przypadaiącym Uczciwy Wawrzyniec Piotrowczyk sprawy ninieyszey Aktor przełożył Skargę na Uczciwego Jana Jasiowica Pozwanego o Złotych Czterdzieści y dwa za Woły które u Aktora kupił a miał był takową Summę Actorowi oddać na Świątki przeszłe a do tych czas nie oddaie.
Pozwany oczywiście stanąwszy per directum odpowiedział że teraz nie mam czym zapłacić ale ieśli Actor chce niech sobie Woły weźmie.
Actor wniósł iż wołów nie akceptuie.
Urząd tedy ninieyszy Ponieważ Pozwany długu w Propozytiey specyfikowanego nie neguie tylko że nie ma go czym płacić aleguie albo tedy nazad takowe Woły...""",
        "uwagi": "Wpisy z 14 IV 1684 r.; dół niedokończony lub przejście do innej karty.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 466,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 235r",
        "data_rok": "1684",
        "data_szczegolowa": "15 III 1684",
        "kategoria": "Sąd Złożony / Poręczenie i Grabież w Chmielowie",
        "osoby_i_podmioty": "Łukasz Paczanowski [Pęczanowski?] (zm.), Grzegorz Gurski [Surski?], Jan Pękaj [Zękaj / Pekay?] (mieszczanin chmielowski), Maciej Pilaszkowic (rajca kraśnicki), Maciej Zdankowic (mieszczanin chmielowski)",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Koniec roty przysięgi na krucyfiksie dotyczącej zm. Łukasza Paczanowskiego [Pęczanowskiego?] (brak pokrewieństwa); 2) Sąd złożony radziecko-wójtowsko-ławniczy kraśnicki (15 III 1684): skarga Grzegorza Gurskiego [Surskiego?] i Jana Pękaja [Zękaja / Pekaya?] na Macieja Pilaszkowica o szkody poniesione przez poręczenie za niego w Chmielowie przed Maciejem Zdankowicem.",
        "transkrypcja": """235

ptam flexis genibus, et appositis Manus dextrae super Imagine Crucifixi Christi Domini digitis servatis aliis servandis Solennitatibus praestitit. Et quod olim Łukasz Paczanowski [Pęczanowski?] in fatiis nullus esset ipsi consanguineus indebiteque et illegitime Jus cessionis quasi Avunculi Jui a Saepefato Domino Actore praetendebat declaravit.
Quae omnia Actis praesentibus sunt connotata.

Actum coram composito Officio Consulari Advocatiali et Scabinali Jurato Crasnicen. Feria Quarta post Dominicam Laetare Quadragesimalem proxima d. 15 Martii Ao Dni 1684.

[Na marginesie: Surski et Pekay contra Pilaszkowicz.]
Na Terminie ninieyszym z przypozwania na dzisieyszy dzień przypadaiącym Sławetni Grzegorz Gurski [Surski?] Kraśnicki y Jan Pekay [Pękaj / Zękaj?] Chmielowski Mieszczanie sprawy ninieyszey Aktorowie przełożyli Skargę na Sławetnego Macieia Pilaszkowica Raycę Kraśnickiego a to o to Pozwanego Iż Uczciwy Maciey Zdankowicz Mieszczanin Chmielowski zaaresztowawszy pomienionego Pana Pilaszkowica Pozwanego o iakieś pretensie, z Aresztu go któregom na niego tamteyszny Urząd pozwolił wypuścić nie chciał, ażesmy go na iego proźbę wyręczyli A że pomienionego Zdankowica do tych czas w takowych pretensiach Pan Pozwany nie uspokoił tedy za niego na Nas tamteyszny Urząd grabieży pozwolił za którym pozwoleniem tenże Zdankowicz nas pograbił Przeto prosimy aby Nas z tego iż zań... [kustosz: wolnił]""",
        "uwagi": "Początek obszernego procesu złożonego przed połączonymi sądami kraśnickimi (ciąg dalszy na #467–#472).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 467,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 235v",
        "data_rok": "1684",
        "data_szczegolowa": "15 III 1684",
        "kategoria": "Sąd Złożony / Obrona Pozwanego",
        "osoby_i_podmioty": "Maciej Pilaszkowic, Jan Zdankowic, Grzegorz Gurski [Surski?], Jan Pękaj [Zękaj / Pekay?], Jan Gniewicz [Grudniewicz / Gindniewicz?]",
        "kwoty_podatki": "-",
        "opis_pozycji": "Replika i obrona Macieja Pilaszkowica: aresztowany przez Zdankowica w Chmielowie (towar z końmi zagrabiony), nie został uwolniony przez powodów (siedział tydzień i potem kilka razy); powołanie na dekret kraśnicki dający dylację do 12 niedziel na stawienie pryncypała Jana Gniewicza [Grudniewicza?] oraz na testimonium chmielowskie z 23 IX 1683 r.",
        "transkrypcja": """235v

wolnił, y Szkody Nam nagrodził.
Z przeciwney Strony wyżey pomieniony Pan Pilaszkowicz Pozwany oczywiście stanąwszy na Obronę wniósł to: Prawda to moi Łaskawi Panowie że gdy mię pomieniony Zdankowicz za pozwoleniem Urzędu Chmielowskiego zaaresztował we Chmielowie, Towar z końmi zagrabił y mnie samego wziąć chciał rad nierad Prosiłem pomienionych Panów Aktorów żem się mu miał za co uspokoić aby za mnie ręczyli. Któremum stosuiąc się stawił nie dość dosyć iżem bo nie tylko w tydzień, ale y potem we Chmielowie kilka razy byłem z Dekretem się przecież niechcą Sławetnego Urzędu Woytowskiego że w tey że w tey sprawie dylatiey mnie łaskawi nie pozwolić do stawienia Jana Gniewicza [Grudniewicza?] Pryncypała do Niedziel dwunastu bronił. Tedy że mię Panowie Aktorowie przez stawienie się z tego nie zamiernie wolnili; druga nie o Summę żadną za mnie ręczyli ale żem się był miał stawić do Chmielowa pomienionemu Zdankowicowi iako mu temu dosić uczynił; bo to y sama Przedmowa tegoż Urzędu Chmielowskiego świadczy Aktorom pod datą Die Decima tertia Septembris Anno proxime praeterito przez nich uczyniona to y Urząd tamteczny nie miał był pozwalać ani Zdankowicz przeciw słuszności y Sprawiedliwości takowey dedamy [?] słać grabieży. Za czym należało by aby iako iest za pozwoleniem Urzędowym pograbił te grabieży powrócił y te Szkody które Aktorowie przez te grabieży ponieśli tak Zdankowicz że do tego za... [kustosz: pozwoleniem]""",
        "uwagi": "Ciąg dalszy obrony Pilaszkowica na #468.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 468,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 236r",
        "data_rok": "1684",
        "data_szczegolowa": "15 III 1684",
        "kategoria": "Sąd Złożony / Kontrowersja Prawna",
        "osoby_i_podmioty": "Maciej Pilaszkowic, Jan Zdankowic, Grzegorz Gurski [Surski?], Jan Pękaj [Zękaj / Pekay?], Sąd Złożony Kraśnicki",
        "kwoty_podatki": "-",
        "opis_pozycji": "Dalszy ciąg obrony Pilaszkowica (zarzut zaciągnięcia bezprawnych represaliów i pogwałcenia prawa koronnego i magdeburskiego przez Zdankowica i urząd chmielowski) oraz przystąpienie sądu złożonego kraśnickiego do narady nad wyrokiem.",
        "transkrypcja": """236

pozwoleniem Urzędowym domyślił, iako y Urząd że mu tego przeciw Duchownemu Pospolitemu Koronnemu y Maydeburskiemu Prawu pozwolił, nagrodził. Jan Zdankowicz albowiem zacząwszy ze mną Sprawę w Urzędzie tutejszym w pretensiach swoich miał iż iako po nim dekret stanął do niegoż tutejszego Urzędu o toż się kończyć, a zakazanym w Prawie Sposobem tak ze mną (iako na to Protestatia w Urzędzie tutejszym przeciwko niemu wyszła) iako y z tymi ludźmi nie postępować. Ale że wzgardził takowym Dekretem, gdy nie iest drążąc do kontinuatiey tey Sprawy, ani żadney o niedosic sobie uczynienie w pretensiach do mnie mianych uczyniwszy Manifestatiey: (bo któż wie iesli że mu albo od Grudniewicza albo od kogo innego zadość nie stało: bo my na tę Summę po zaczęciu tey Sprawy we Lublinie odebrał Złotych Trzydzieści bez prawa sobie ze mną y z temi ludźmi przez grabieży postąpił). Tedy za tych ratiy proszę abym był wolnym od Impeticiey Aktorów. A oni sobie za ich za niesłusznym pozwoleniem Urzędu Chmielowskiego Zdankowicowi pograbić grabieży powrócić y Szkody swoie tu y z Urzędem nagrodzić. A on tu sam niech siedzi za mu się sprawie co słuszna y Sprawiedliwa będzie przed należytym tutejszym Prawem gotów.

Urząd tedy Woytowski y Ławniczy Przysięgły Kraśnicki spólnie z Urzędem Radzieckim Kraśnickim na tę sprawę zasiadłszy Stron obodwoch oczywiście przed sobą stawających Controversias pro et contra wniesione wysłuchawszy y circumstantie wszystkie do tey Sprawy służące należycie zrozumiawszy... [kustosz: także]""",
        "uwagi": "Wzmianka o odebraniu 30 złp w Lublinie; początek wyroku na #469.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 469,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 236v",
        "data_rok": "1684",
        "data_szczegolowa": "15 III 1684",
        "kategoria": "Sąd Złożony / Dekret",
        "osoby_i_podmioty": "Maciej Pilaszkowic (rajca/osesjonat kraśnicki), Maciej Zdankowic (Jan Zdankowic), Sąd Złożony Kraśnicki",
        "kwoty_podatki": "-",
        "opis_pozycji": "Uzasadnienie dekretu sądu złożonego kraśnickiego: Zdankowic (zapisany tu jako Matthiasz Zdankowicz) złamał zasadę 'Actor debet sequi forum Rei', naruszył prawo przeciw represaliom, zagrabił konie, wozy i zamknął w łańcuch osiadłego rajcę kraśnickiego Macieja Pilaszkowica mimo poręki chmielowskiej z 23 IX 1683 r.",
        "transkrypcja": """236v

także Fideiussionem przez Aktorów w Urzędzie Chmielowskim za Sławetnego Pilaszkowica Zdankowiczowi Die Decima tertia Septembris Anno Millesimo Sexcentesimo Octuagesimo Tertio praesento uczynioną; tudzież y Dekret tey sprawy między pomienionym Zdankowicem Aktorem y Sławetnym Macieiem Pilaszkowicem Pozwanym Feria Sexta Die Decima quinta Januarii Anno itidem praeterito ferowany przeczytawszy. Ponieważ się to oczywiście pokazuie z Dekretu pomienionego; że Matthiasz Zdankowicz zacząwszy Sprawę z Sławetnym Macieiem Pilaszkowicem teraźnieyszym Pozwanym w Urzędzie ninieyszym Woytowskim Kraśnickim oney iako pomieniony zaczął według Prawa nie continuował (bo Actor debet sequi forum Rei) ważył się postępować Tedy ninieyszy, przeciwko Prawu wyraźnemu Repressalia alias Grabieży surowo zakazuiącemu pomienionego Sławetnego Macieia Pilaszkowica tu dobrze osiadłego y in Officio Consulari Crasnicensi existentem tak na osobie iego iako y koniach wozie y towarze grabić y w łańcuch zamykać et ad genus aggrawować; iako o tym protestatia moderni status świadczy w ninieyszym Urzędzie uczyniona; tak dalece że rad nie rad compulsus et coactus od tamtecznego Urzędu przez teraźnieyszych Aktorów ręczyć się musiał; iako się miał trzeciego dnia po S. Michale do Chmielowa temuż Zdankowicowi (iako Fideiussio Die Vigesima tertia Septembris Anno proxime praeterito officiose we Chmielowie uczyniona świadczy) miał stawić. A w tey zaś Fideiussiey żadney wzmianki nie masz aby pro principali Negotio Actores za tegoż Sławetnego... [kustosz: Sławetnego]""",
        "uwagi": "Imię Zdankowica waha się między 'Maciej' (tu: Matthiasz) a 'Jan' (#463, #467, #468).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 470,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 237r",
        "data_rok": "1684",
        "data_szczegolowa": "15 III 1684",
        "kategoria": "Sąd Złożony / Dekret (Cytacja Lipsiusa)",
        "osoby_i_podmioty": "Maciej Pilaszkowic, Jan Gniewicz [Grudniewicz?], Grzegorz Gurski [Surski?], Jan Pękaj [Zękaj / Pekay?], Maciej Zdankowic (Jan Zdankowic)",
        "kwoty_podatki": "-",
        "opis_pozycji": "Dalszy ciąg dekretu sądu złożonego kraśnickiego: uwolnienie Macieja Pilaszkowica od roszczeń poręczycieli Gurskiego i Pękaja (ponieważ stawił się w Chmielowie i miał dylację z 1 IX 1683 r. na stawienie Jana Gniewicza); uznanie represaliów Zdankowica za bezprawne z powołaniem na Justusa Lipsiusa (Cent. 4, Obs. 9).",
        "transkrypcja": """237

Sławetnego Pilaszkowica ręczyć mieli; a Pan Pilaszkowicz też dosyć czyniąc słowu przyobiecanemu stawił się do Chmielowa pro Termino in Fideiussione determinato. Tedy przez takowe stawienie się Aktorów ab hoc Onere Fideiussionis eliberował. Bo iako y Actores agnoscunt że y Dekret Urzędu ninieyszego tenże Pan Pilaszkowicz z rękoiemstwa swoiego za Jana Gniewicza [Grudniewicza?] zacytowanego na Quarta ipso Die S. Egidii Abbatis prima Septembris Anno proxime praeterito ferowany produxował. Którym Dekretem Urząd ninieyszy ad Instantiam Pozwanego Pana Pilaszkowica na ten czas Aktora ten rękoiemiec Dylatiey do Niedziel dwunastu do stawienia Pryncypała Jana Gniewicza [Grudniewicza?] pozwolił. Z tych tedy Ratiy oczywistych miał by bydź simpliciter Pozwany Pan Pilaszkowicz od Impeticiey Sławetnych Gurskiego [Surskiego?] y Jana Pekaya [Pękaja / Zękaja?] Aktorów uwolniony. Ale że do tych ratiy y to accedit iako się wyżey wspomniało że Prawo Fideiussionem przez Aktorów za Sławetnego Pilaszkowica interpositam tychże Aktorów Zdankowicz y Urzędem Chmielowskim Repressaliis aggrawavit; bo nie ratione Negotii principalis za niego ręczyli ale tylko ratione Statutionis czego mu satisfactum iako się wyżey rzekło; toć iako Reguła Juris sądzi że nemo ultra obligationem suam potest obligi za niesłuszną y Sprawiedliwości świętey sprzeciwiającą się grabieżą, wszelakim Prawem tak Duchownym Pospolitym Koronnym y Maydeburskim (iako o tym Lipsius Cent. 4ta Obs. 9. Nro 2do pisze) zakazaną za nieważną być Urząd ninieyszy Uznawa. Który grabież pomieniony... [kustosz: Zdan-]""",
        "uwagi": "Niezwykle erudycyjny dekret sądu miejskiego w Kraśniku cytujący 'Justus Lipsius, Centuria IV, Observatio 9'.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 471,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 237v",
        "data_rok": "1684",
        "data_szczegolowa": "15 III 1684",
        "kategoria": "Sąd Złożony / Dekret (cd.)",
        "osoby_i_podmioty": "Maciej Zdankowic (Jan Zdankowic), Maciej Pilaszkowic, Grzegorz Gurski [Surski?], Jan Pękaj [Zękaj / Pekay?]",
        "kwoty_podatki": "30 złp (wzmianka o sumie w Lublinie)",
        "opis_pozycji": "Dalszy ciąg dekretu: nakaz zwrotu grabieży i szkód przez Zdankowica oraz urząd chmielowski, odesłanie Zdankowica z pretensjami wobec Pilaszkowica przed sąd kraśnicki, kolejna cytacja Lipsiusa (Obs. 16).",
        "transkrypcja": """237v

Zdankowicz Aktorom powrócić y spólnie z Urzędem Chmielowskim że mu przeciw allegowanemu Prawu takowey grabieży pozwolił Szkody wszystkie nagrodzić ma. Zdankowicz zaś sprawę z Panem Pilaszkowicem w pretensiach swoich w Urzędzie ninieyszym zaczętą (Sub Juris ordinatia tedy Panu Pilaszkowicowi competit Forum kończyć powinien, aby Judicio Officii praesentis innotescat iesli iuż tey Summy Zdankowicz od kogo nie rekuperował. Ponieważ pendente ea in favorem iako Actores asserunt wziął na tę Summę Złotych trzydzieści we Lublinie za czym praesumitur że y ostatek mógł odebrać. A lubo by y za te Summy które sobie tenże Zdankowicz u Pana Pilaszkowica praetendit Actores ręczyli (co non agnoscitur) tedy pokiby wprzód Zdankowicz exspirimentu prawnego z Panem Pilaszkowicem iako z słowem dobrze osiadłym y na Urzędzie Radzieckim zostaiącym nie uczynił Aktorów turbować by do Prawa (iako o tym tenże Lipsius Cent. 4ta Obs. 16to his Verbis pisze Tuendum quod Fideiussor molestari non debet quam diu Principalis conveniri potest) nie powinien. Z tych tedy wszystkich ratiy wyżey wyrażonych ab impetitione Actorum Status Pilaszkowicz liber pronunciatur. A iesliby pomieniony Zdankowicz spólnie z Urzędem Chmielowskim w przywrot tey Grabieży Aktorom wyrok nie chciał tedy Aktoribus mocen wezwym ich y Pan Pilaszkowicz iurze iako iniustitie gravatus, tak przeciw Zdankowiczowi za te ich ważył przeciw zakazanemu prawu niemu grabić iako y Urzędowi Chmielowskiemu że mu takowey grabieży... [kustosz: pozwo-]""",
        "uwagi": "Druga cytacja Justusa Lipsiusa (Cent. IV, Obs. 16).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 472,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 238r",
        "data_rok": "1684",
        "data_szczegolowa": "15 III 1684",
        "kategoria": "Sąd Złożony / Protestacja do Trybunału; Sprawa o Dług",
        "osoby_i_podmioty": "Grzegorz Gurski [Surski?], Maciej Zdankowic (Jan Zdankowic), Mikołaj Mauckrowicz [Manckrowicz?] (mularz), Jan Cieśla (zięć Kłopotowej), Kłopotowa (zm.), Wojciech Antoni Krakowczyk (mularz z Modliborzyc)",
        "kwoty_podatki": "9 złp",
        "opis_pozycji": "1) Koniec dekretu z 15 III 1684 r.: zastrzeżenie protestacji kryminalnej do Trybunału Koronnego w imieniu miasta Kraśnika przeciw Zdankowicowi i urzędowi chmielowskiemu za bezprawne pograbienie współmieszczanina Gurskiego; 2) Sprawa Mikołaja Mauckrowicza [Manckrowicza?] mularza przeciw Janowi Cieśli (zięciowi Kłopotowej) o 9 złp długu.",
        "transkrypcja": """238

pozwolił salva Actio ad Forum Juri intentanda reservatur W czym sobie Urząd ninieyszy una cum tota Communitate Miasta Kraśnika uymuiąc się za kolentig [?] takową Sławetnemu Gurskiemu [Surskiemu?] Współmieszczaninowi swemu Kraśnickiemu przez pograbienie go nienależycie uczynioną, zaniósłszy Criminalem Protestationem, salvam Actionem cum Assistentia Instigatoris ad Tribunal Regni tak Zdankowicowi, iako y Urzędowi Chmielowskiemu ratione praemissorum intentandam reservat, ofiaruiąc się zeznach poenas tanquam de Violatoribus Pacis et Securitatis publicae in Legibus Regni severissime sancitas, requirować będzie Decreti praesentis Vigore.
Quod Decretum Actis praesentibus connotatum est.

[Na marginesie: Mauckrowicz con. Jannem Cieśla.]
Na Terminie dzisieyszym z przypozwania przypadaiącym Uczciwy Mikołay Mauckrowicz [Manckrowicz?] Mularz Mieszczanin Kraśnicki Sprawy ninieyszey Aktor przełożył Skargę na Jana Cieślę Zięcia y Sukcesora Nieboszczki Kłopotowey Pozwanego; aby Pozwany Aktorowi Złotych dziewięć za Summę którey mu creditował wraz z szkodami y wydatkami prawnemi oddał.
Z przeciwney Strony Pozwany stanąwszy oczywiście broniąc się wniósł że Aktor tę Summę przeiął u Woyciecha Antoniego Krakowczyka Mularza który teraz w Modliborzycach mieszka takowem kształtem że ten Mularz winien był Matce moiey Żony Nieboszczce za piwo Złotych dziewięć y gorszeń [?] matka pomieniona wspominała u niego, on niemaiąc czym zapłacić uprosił Aktora aby tako... [kustosz: wą]""",
        "uwagi": "Wpis o mularzu z Kraśnika i mularzu z Modliborzyc; dokończenie na #473.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 473,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 238v",
        "data_rok": "1684",
        "data_szczegolowa": "15 III 1684",
        "kategoria": "Sprawa o Dług / Reasumpcja Rękojemstwa",
        "osoby_i_podmioty": "Mikołaj Mauckrowicz [Manckrowicz?], Jan Cieśla, Wojciech Antoni Krakowczyk (mularz), Maciej Pilaszkowic (burmistrz), Paweł Konkowski (podwójci), Stanisław Nawrocki, Jan Grudniewicz",
        "kwoty_podatki": "9 złp",
        "opis_pozycji": "1) Dekret w sprawie Mauckrowicz vs Jan Cieśla: nakaz przysięgi dla powoda za 2 tygodnie i zapłaty 9 złp przez pozwanego; 2) Reasumpcja sprawy Macieja Pilaszkowica (burmistrza) przeciw rękojemcom Jana Grudniewicza (Pawłowi Konkowskiemu podwójciemu, Stanisławowi Nawrockiemu i innym).",
        "transkrypcja": """238v

wą Summę przeiął y obiecał mu ią odrabiać na co Aktor przy ludziach zezwolił, Za czym de iey iuż nie mnie ale temu Mularzowi upominać ma Aktor petens libertatem.
Replicando Actor intulit żem ia tey Summy u tego Mularza nie przeimował gotów będę sumieniem poprawić et Jurare petens.
Urząd tedy Woytowski y Ławniczy Kraśnicki Stron obodwoch Controversias przesłuchawszy y one należycie zrozumiawszy Ponieważ Pozwany nie neguie Długu o który go Aktor pozywa iednak że składa że go Aktor przeiął u Woyciecha Krakowczyka Mularza: tego zaś Aktor neguie. Tedy ma Aktor przysiądz za niedziel dwie od dzisieyszego dnia computando, iako tego długu albo w nim Pozwany winien nie przeimował u pomienionego Krakowczyka Mularza: po którey Przysiędze powinien Pozwany takowy Dług Aktorowi zapłacić; osądził Władzą ninieyszego Dekretu.
Który Dekret obiedwie Strony przyjęły.

[Na marginesie: Pilaszkowicz contra Fidejussores Joannis Grudniewic.]
Na Terminie dzisieyszym z Dylatiey z przypozwania przypadaiącym Sławetny Maciey Pilaszkowicz Burmistrz na ten czas Kraśnicki Sprawy ninieyszey Aktor reasumował Propositią swoię przeciwko Sławetnym Pawłowi Konkowskiemu Podwóyciemu Stanisławowi Nawrockiemu y inney Rękomiey Jana Grudniewicza Pozwanym prosząc aby go Aktorowi stawili albo w defekcie Uiszczenia Summy którey Aktorowi winien zapłacili.
Ex adverso Citati...""",
        "uwagi": "Dokończenie sprawy o rękojemstwo za Jana Grudniewicza na #474.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 474,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 239r",
        "data_rok": "1684",
        "data_szczegolowa": "15 III 1684",
        "kategoria": "Sprawa o Rękojemstwo / Spór Burmistrza z Rajcą",
        "osoby_i_podmioty": "Stanisław Nawrocki (rajca dawny), Maciej Pilaszkowic (burmistrz), Jan Grudniewicz (i jego ojciec)",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Dekret w sprawie Pilaszkowic vs rękojemcy Jana Grudniewicza: nakaz stawienia ojca Jana Grudniewicza w ciągu 4 niedziel; 2) Początek skargi burmistrza Macieja Pilaszkowica na Stanisława Nawrockiego (rajcę dawnego) o zniewagi i spory majątkowo-sądowe.",
        "transkrypcja": """239

Ex adverso Citati per Famatum Stanislaum Nawrocki comparentes intulerunt. Iż to iuż tey Dylatiey w tey Sprawie czas minął; a mysmy na każdą Jurydykę Aktorowi stawali chcąc mu de Jure wieść, ale że on nie stawał sam sobie winien, co by powinien bydź pilnieyszy iako Aktor niżli my Pozwani o coś my się przeciwko niemu de Diligentia protestowali. Za czym żeśmy dziś nieoszli stanęli nie możemy że Aktorowi sprawić y prosimy o Prorogatią w tey Sprawie, pozwoloney Dylatiey bo y Oyca pomienionego Jana Grudniewicza pryncypalnieyszego Rękoimę z Więzienia wypuszczono.
Urząd tedy Woytowski y Ławniczy Kraśnicki Stron obodwoch Controversias przesłuchawszy y one należycie zrozumiawszy Ponieważ Aktor Sprawy z Dylatiey na przeszłe Terminy przypadaiącey nie pilnował o co się Pozwani tożesz quoties protestowali przeciw niemu. Za czym skłaniaiąc się do takowych Protestatiy, zwłaszcza że inni Rękoimia nie stanęła Dylatiey do niedziel czterech Pozwanym ieszcze pozwala. Z czyiey zaś okazyey Ociec Jana Grudniewicza Pryncypała Aktora z Więzienia wyszedł; aby z nim Pozwani o to czynili nakazuie. A po tym w tey Sprawie co słuszna y Sprawiedliwa będzie Obie Strony osądzić Dekr.
Quod Decretum Utroque Pars acceptavit.

[Na marginesie: Pilaszkowicz con. Nawrocki.]
Na Terminie dzisieyszym z przypozwania przypadaiącym Sławetny Maciey Pilaszkowicz Burmistrz Kraśnicki przełożył Skargę na Sławetnego Stanisława Nawrockiego Mieszczanina y Raycę dawnego Kraśnickiego a to o to Naprzód Iż Pan Nawrocki... [kustosz: Pozwany]""",
        "uwagi": "Ciąg dalszy sporu Pilaszkowic vs Nawrocki na #475.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 475,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 239v",
        "data_rok": "1684",
        "data_szczegolowa": "15 III 1684",
        "kategoria": "Spór Burmistrza z Rajcą / Asekuracja Żydowi",
        "osoby_i_podmioty": "Maciej Pilaszkowic (burmistrz), Stanisław Nawrocki (rajca), Jan Grudniewicz, Jan Grymuza (ławnik przysięgły), Herszko Wigdor (Żyd kraśnicki)",
        "kwoty_podatki": "1200 złp (zarzut kosztowania miasta)",
        "opis_pozycji": "1) Kontynuacja sporu Macieja Pilaszkowica ze Stanisławem Nawrockim (wzajemne oskarżenia o zniewagi, rozebranie domu i rzekome kosztowanie miasta na 1200 złp — dylacja na świadków do piątku); 2) Początek asekuracji Jana Grymuzy (ławnika) dla Niewiernego Herszka Wigdora Żyda.",
        "transkrypcja": """239v

Pozwany Aktora przed iegoż Domem znieważył: potem człeka ze Chmielowa który był przyiechał do Aktora, względem długu od Grudniewicza, za którego Pozwany y z inną Rękomią ręczył, znieważył: a na ostatek iako Aktor Pozwanemu miał dom rozebrać y z niego sobie Dom zbudować zadał. Żądając z Pozwanego aby był pro praemissis karany.
Ex adverso Citatus personaliter comparens per directum intulit Iż mi też sam Aktor zadał, iakoby na Miasto kosztowawszy na Dwanaście set Złotych miał być zdraycą. Do zniewagi człeka ze Chmielowa nie znam się.
Urząd tedy ninieyszy Skargi Aktora y odpowiedzi rzetelney Pozwanego przesłuchawszy Ponieważ sobie takie rzeczy obiedwie Stronie zarzuciły Taż ma się sobie tego dowodziły nakazuie. Na co obiema Stronom Dylatiey na wywiedzenie Świadectwa do Piątku blisko przyszłego pozwala. Władzą ninieyszego Dekretu.
Quo audito Decreto Actor in facie officii Gentis eadem Jurato obiecit że Pozwany kosztował Miasto na Dwanaście set Złotych y iako Zdrayca był Przeed. Pro quo solennissime Judicium contra eundem Actorem protestatus est.

[Na marginesie: Assecuratio Joannis Grymuza Herszko Judaeo.]
Przed ninieyszym Woytowskim y Ławniczym Urzędem Kraśnickim y iego Aktami stanąwszy oczywiście Sławetny Jan Grymuza Ławnik Przysięgły Kraśnicki Zdrowy na ciele y umyśle będąc iawnie iasnie y wyraźnie asekurował się Niewiernemu Herszkowi Wigdorowi Żydowi...""",
        "uwagi": "Dokończenie asekuracji dla Herszka Wigdora Żyda na kolejnym skanie (#476 w Partii 20).",
        "link_swa": SWA_LINK
    }
]

data.extend(new_records)
with open('/home/ubuntu/workspace/Gen/main_data_j21_part19.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part19.json: {len(data)} skanow.")
