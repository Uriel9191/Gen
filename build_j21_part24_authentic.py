# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part23.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"

new_records = [
    {
        "nr_skanu": 576,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 291r",
        "data_rok": "1683",
        "data_szczegolowa": "19 XI 1683",
        "kategoria": "Spór o wyderkauf / Spór rodzinny o podatki",
        "osoby_i_podmioty": "Bractwo Różańca Świętego, Taraszkowa (Jurkowa), Stefan Jureka [Augustyn Jureka?], Augustyn Jureka, Marcin Jureka",
        "kwoty_podatki": "3 grzywny (kara)",
        "opis_pozycji": "Zawieszenie sprawy Bractwa Różańca Świętego przeciw Jurkowej/Taraskowej; pozew Stefana [Augustyna?] Jureki przeciw braciom Augustynowi i Marcinowi o równe płacenie podatków i składek z pola ojcowskiego; początek pozwu Bractwa Różańca Św.",
        "transkrypcja": """fol. 291r [19 XI 1683]

[Dokończenie sprawy ze skanu #575:]
co ią trzymaią. Petens libertatem.
Urząd tedy Woytowski y Ławniczy Krasnicki Sprawę z Pozwaną zawiesiwszy Posesorow tey Roley na poniedziałek przypozwać nakazał a tam dopiero kto takową Summę płacić ma osądzi.

[Sprawa 2:]
[Na marginesie: Augustinus Jureka Actor contra Fratres suos Citatos.]
Na Terminie dzisieyszym z Pozwu przypadaiącym Pozwany Stefan Jureka Przedmieszczanin Krasnicki Sprawy nimeyszey Aktor przełożył Skargę na Augustyna y Marcina Bracią swoią rodzoną ato oto Pozwanych Iż oni z Aktorem gruntu Pola Oycowskiego zarownie sieią a podatkow zimnych y Składek płacić niechcą petens Citatos ad communia onera z tey gruntu adigi.
Pozwani z przeciwney Strony stangwszy odpowiadaiąc wniesli to Iż co my sieiemy z tego wszelakie ciężary ponosiemy y podatki płaciemy a czego zaś nie sieiemy płacić nie powinniśmy. Petentes libertatem.
Sąd tedy ninieyszy Woytowski y Ławniczy w Krasniku aby se Strony między sobą co kto z tam powinien pomiarkowali nakazał nato do pierwszych Sądow Stronom Dylaciey pozwala iesli się pomiarkuią bo nie będą osądzeni co słuszna y Sprawiedliwa będzie Stronom Termin zawity zachowuie.

[Sprawa 3:]
Na dzisieyszym Terminie z Pozwu przypadaiącym Sławetni Bractwa Rozanca Swietego [ciąg dalszy na #577]""",
        "uwagi": "Na karcie 291r w tekście głównym zapisano imię powoda jako Stefan Jureka, natomiast na marginesie widnieje Augustinus Jureka.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 577,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 291v",
        "data_rok": "1683",
        "data_szczegolowa": "19 XI 1683",
        "kategoria": "Spór o wyderkauf",
        "osoby_i_podmioty": "Bractwo Różańca Świętego NMP, Anna Foxowa (wdowa po Grzegorzu Foxie), Grzegorz Fox (zm.), Grzegorz Gutski (ławnik)",
        "kwoty_podatki": "50 złp, 20 złp, 75 złp, 100 złp (sumy pryncypalne)",
        "opis_pozycji": "Pozwy promotorów Bractwa Różańca Świętego NMP przeciwko wdowie Annie Foxowej o zaległe 3-letnie czynsze wyderkafowe od 50 złp, 20 złp i 75 złp oraz przeciwko ławnikowi Grzegorzowi Gutskiemu o 3-letni czynsz wyderkafowy od 100 złp.",
        "transkrypcja": """fol. 291v [19 XI 1683]

[Na marginesie: Confraternitas SSmi Rosary BMV contra L. M. Foxowa Citata.]
Naswitszey Panny Kościoła Farnego Krasnickiego Promotorowie Sprawy nimeyszey Aktorowie przełożyli Skargę na Sławetną Annę Sławetnego niegdy Grzegorza Foxa Raycę Krasnickiego pozostałą Małzonkę Wdowę ato oto Pozwaney aby Pozwana troiaki czynsz Wyderkaffowy do Rozanca Naświtszey Panny należący troiakiey Summy pryncypalney naprzod od Złotych Pięćdziesiąt, po tym od Złotych Dwudziestu na Zmarzłowskim gruncie leżącey, a na ostatek od Złotych Siedmdziesiąt piąci na niwce Pozwaney zostaiący ad ostatniego Ratu tu zatrzymany zapłaciła petentes contenta Propositionis decerni.
Pozwana oczywiście stangwszy ządała Dylaciey do powrotu Sławetnego Pana Woyta z Lublina. Urząd tedy ninieyszy affektaciey Pozwaney dogadzaiąc takowey iey Dylaciey niedenegował i Termin Pozwaney zawity za powrotem Pana Woyta naznaczaie.

[Sprawa 2:]
Ciż Sławetni Promotorowie pomienionego Rozanca Swietego skarzyli się na Sławetnego Grzegorza Gutskiego Ławnika Przysięgłego Krasnickiego o czynsz Wyderkaffowy do pomienionego Rozanca Swietego od Summy pryncypalney Złotych Sta za trzy lata zatrzymany. Petentes Contenta Propositionis decerni. [ciąg dalszy na #578]""",
        "uwagi": "Wpisy dotyczą dochodzenia zaległych czynszów wyderkafowych na rzecz Bractwa Różańca Świętego.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 578,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 292r",
        "data_rok": "1683",
        "data_szczegolowa": "3 XII 1683",
        "kategoria": "Długi i kontumacje / Przysięga",
        "osoby_i_podmioty": "Grzegorz Gutski (ławnik), Abraham Gąsiorek (Żyd), Wojciech Kominkowicz (szewc), Tomasz Koczanowski (szewc), Anna Koczanowska, Wigdor Herszkowic (Żyd), ks. Józef Chmarzyński (KRL)",
        "kwoty_podatki": "Brak (długi)",
        "opis_pozycji": "Udzielenie frysztu Grzegorzowi Gutskiemu; odłożenie przysięgi w sprawie Żyda Abrahama Gąsiorka przeciw szewcowi Wojciechowi Kominkowiczowi; kontumacja na szewcu Tomaszu Koczanowskim i żonie Annie na instancję Żyda Wigdora Herszkowica (3 XII 1683); początek sprawy Konwentu przeciw braciom Wardęgom.",
        "transkrypcja": """fol. 292r

Pozwany oczywiście stangwszy ządał sobie o pozwolenie frysztu do niedzieli ktorego mu Urząd pozwolił sub eodem Juris Rigore.

[Sprawa 2:]
[Na marginesie: Reicitur Causa int. Gąsiorek Judaeum et Kominkowicz.]
In Causa Infidi Abraham Gąsiorek Judaei Incolae Crasnicensis Causae Actoris Honesto Alberto Kominkowicz Sutori Civi Crasnicensi et eius Consorti ratione certi debiti mota reicitur Terminus Juramenti praestandi de Consensu utriusque Partis ad primam Juris.

[Sprawa 3:]
[Na marginesie: Inter Herzsko Judaeum et Koczanowskie.]
Honestus Thomas Koczanowski Sutor Civis Crasnicensis et Anna Coniuges Citati existentes ad Officium praesens per Bedellum Juratum non paruerunt ad Instantiam Vigdori Herzskowicz Judaeo Incolae Crasnicensi Actori ad Executionem Decreti Officii praesentis Feria Quarta ante Festum Praesentationis Beatissimae Mariae Virginis [17 XI] nunc currenti inter Partes lati. Quibus acclamatis et non comparentibus Contumacia peremptoria est annotata et in Contumaciam eorum ad Judicis et Actoris Instantiam supraallegatum contra Citatos Decretum latum in toto approbatur ad cuius Executionem adhuc de benignitate Juris una ratione utari debent.
Actum Crasnicy Feria Secunda pridie Festi Sanctae Barbarae Virginis et Martyris et 3tia Decembris A. Dni 1683.

[Sprawa 4:]
In Termino hodierno ex Citatione legitime ad [ciąg dalszy na #579]""",
        "uwagi": "Data dzienna 3 XII 1683 (wigilia św. Barbary).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 579,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 292v",
        "data_rok": "1683",
        "data_szczegolowa": "3 XII 1683",
        "kategoria": "Spór o wyderkauf",
        "osoby_i_podmioty": "Ks. Józef Chmarzyński (KRL), Jakub Wardęga, Wojciech [Albert] Wardęga, Andrzej Wardęga (zm. ojciec)",
        "kwoty_podatki": "50 złp (suma pryncypalna)",
        "opis_pozycji": "Pozew ks. Józefa Chmarzyńskiego z Konwentu Kanoników Regularnych Laterańskich przeciw braciom Jakubowi i Wojciechowi [Albertowi] Wardęgom, synom zm. Andrzeja, o zaległy czynsz wyderkafowy od 50 złp na mocy dekretu z 15 III 1682 r.",
        "transkrypcja": """fol. 292v [3 XII 1683]

[Na marginesie: Conventus Crasnicensis contra Wardęgowie Fratres ratione Censuum Reemptionalium citatos.]
praesens incidente Adm. Rndus Josephus Chmarzynski Canonicorum Regularum Lateranensium Ordinis Sancti Augustini Conventus Crasnicensis Professus eiusdem Conventus Nomine agens Actor proposuit in et contra Honestos Jacobum et Albertum Wardęgowie Fratres germanos Anteoppidanos Crasnicenses Honesti olim Andreae Wardęga Anteoppidani Crasnicensis Filios et Bonorum ipsius legitimos Successores Causae Citatos de et eo ratione Censuum Wydrekaffowych od Summy Pryncypalney Złotych Pięćdziesiąt Polskich od Oyca swego ktorych Successorami zostali subiuncto Decreti Officii praesentis sub Actu Feria Secunda postridie Dominica Quadragesimalis Reminiscere Die Decima quinta Marty Anno Millesimo Sexcentesimo Octuagesimo Secundo [15 III 1682] emanati nakazaney płacić uporczywie niechcą. Petens eosdem ad solutionem eiusmodi Censuum ab eadem Summa retentorum et supraallegato Decreto Officii praesentis adiudicatorum Jure mediante stringi et compelli et ratione contraventionis Decreto Officii praesentis eosdem poenis condignis puniri in damnisque et litis expensis condemnari.
Ex adverso Citati personaliter comparentes contra allegatum per partem Actoream et Officiose reproductum Decretum temere intulerunt Że dla tego takowego Wyderkaffu niepłaciemy bo o tey Summie na Dobrach Oyca naszego niewiemy.""",
        "uwagi": "Wpis powołuje się na wcześniejszy dekret z 15 III 1682 r. (oblatowany na #581–#584).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 580,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 293r",
        "data_rok": "1683",
        "data_szczegolowa": "3 XII 1683",
        "kategoria": "Wyrok / Wyderkauf",
        "osoby_i_podmioty": "Ks. Józef Chmarzyński (KRL), Jakub Wardęga, Wojciech [Albert] Wardęga, Andrzej Wardęga (zm.)",
        "kwoty_podatki": "50 złp (suma pryncypalna)",
        "opis_pozycji": "Wyrok sądu wójtowsko-ławniczego nakazujący braciom Jakubowi i Wojciechowi Wardęgom zapłatę zaległych czynszów wyderkafowych od 50 złp na rzecz Konwentu w ciągu tygodnia pod rygorem egzekucji.",
        "transkrypcja": """fol. 293r [3 XII 1683]

Et Officium Advocatiale et Scabinalem Crasnicense Partium suprascriptarum ambarum modo quo supra coram se comparentium controversys auditis et intellectis eo in Consideratione habito. Quoniam Citati contra evidentiam Sententiae Censuum Reemptionalium a Summa principali Florenorum quinquaginta Polonicalium temere retentum et ex documentis evidentissimis Decreto Officii praesentis sub Actu Feria Secunda post Dominica Reminiscere Quadragesimalis Die Decima quinta Marty Anno Millesimo Sexcentesimo Octuagesimo Secundo lato adiudicatorum hucusque Parti Actoreae non solverunt imo contra idem Decretum solvere renuunt, et ad praesens ratione contraventionis eidem Citati existentes nullas rationes iuridicas ingemunt imo mera temeritate allaborant Decreta autem procedunt non retrocedunt. Proinde inhaerendo eidem Decreto per Partem Actoream allegato et authentice reproductum de Actu ut supra inter Partes lato ex quo evidenter constat eandem Summam principalem a praedecessoribus per successionem post fata Parentis natorum ad illos devoluti haerere quatenus iuxta obloquentiam eiusdem Decreti eiusmodi Census ab eadem Summa pro omnibus Annis retentum ad occasum Solis sub poena quinque Marcarum et Sessione carceris per Septimanam una cum damnis et litis expensis solvant. Et quia ydem Citati multoties Decretis contravenerunt in Poenam itaque luitae per Marcam Officio praesenti in instanti reponant Decrevit, Decreti praesentis Vigore.""",
        "uwagi": "Surowy wyrok egzekucyjny nakładający termin do zachodu słońca i rygor tygodnia więzienia.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 581,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 293v",
        "data_rok": "1683",
        "data_szczegolowa": "3 XII 1683 (oblata z 15 III 1682)",
        "kategoria": "Oblata / Wyderkauf",
        "osoby_i_podmioty": "Ks. Józef Chmarzyński (KRL), Jakub Wardęga, Wojciech Wardęga, Jan Chrzczowski [Chrzczonowski?] (organista)",
        "kwoty_podatki": "50 złp",
        "opis_pozycji": "Oblata autentycznego dekretu z 15 III 1682 r. przedłożona przez ks. Józefa Chmarzyńskiego, w której organista Jan Chrzczowski w imieniu Konwentu pozywał Jakuba i Wojciecha Wardęgów.",
        "transkrypcja": """fol. 293v [3 XII 1683; oblata z 15 III 1682]

Quod Decretum ab utraque Parte acceptatum et ad Acta Officii praesentis susceptum et ingrossatum.

[Oblata dekretu z 15 III 1682:]
[Na marginesie: Oblata Decreti pro Conventu Crasnicensi contra Wardęgowie Fratres citatos.]
Ad Officium et Acta praesentia Advocatialia et Scabinalia Crasnicensia personaliter veniens Adm. Rndus Josephus Chmarzynski Canonicorum Regularum Lateranensium Conventus Crasnicensis Professus suo et dicti Conventus Nomine agens obtulit eidem Officio Decretum Officii praesentis in Causa Jacobo et Alberto Wardęgowie Fratribus Germanis ratione Censuum Reemptionalium intentata Feria Secunda postridie Dominica Reminiscere Quadragesimalis Die Decima quinta Marty Anno Domini Millesimo Sexcentesimo Octuagesimo Secundo inter suum Offerentis Conventum et dictos Wardęgowie latum; de Prothocollo Actorum Officii praesentis authentice depromptum sanum salvum et illaesum omnis suspicionis nota carentem petens illud in omnem memoriam Juris et rei eventum in Acta Officii praesentis suscipi et ingrossari. Quod ab eodem Officio obtinuit. Cuius decreti de Verbo ad Verbum Tenor sequitur et est eiusmodi. Actum Crasnicy Feria Secunda postridie Dominica Reminiscere Quadragesimalis Die Decima quinta Marty Anno Domini Millesimo Sexcentesimo Octuagesimo Secundo.
W Sprawie Wielebnych Kanonikow Zakonnych Konwentu Krasnickiego Aktorow przez Sławetnego Jana Chrzczowskiego [Chrzczonowskiego?] Organistę Plenipotenta zapisanego przeciwko Pozwanym Jakubowi y Woyciechowi Wardęgom Przedmieszczanom Krasnickim [ciąg dalszy na #582]""",
        "uwagi": "Ingrosacja dekretu z 15 III 1682 r. dokumentującego rolę organisty Jana Chrzczowskiego jako plenipotenta konwentu.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 582,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 294r",
        "data_rok": "1683",
        "data_szczegolowa": "3 XII 1683 (oblata z 15 III 1682)",
        "kategoria": "Oblata / Wyderkauf",
        "osoby_i_podmioty": "Andrzej Wardęga (zm.), Jakub Wardęga, Wojciech Wardęga, Magierowski, Jan Chrzczowski [Chrzczonowski?]",
        "kwoty_podatki": "50 złp (wyderkauf)",
        "opis_pozycji": "Dokończenie relacji z oblatowanego dekretu z 15 III 1682 r.: twierdzenie braci Wardęgów, jakoby czynsz miał płacić Magierowski, oraz replika organisty Chrzczowskiego o płaceniu wyderkaufu przez Andrzeja Wardęgę.",
        "transkrypcja": """fol. 294r [oblata z 15 III 1682]

Uczciwego niegdy Andrzeia Wardęgi Przedmieszczanina Krasnickiego pozostałym Synom y Successorom Braciey Rodzoney Pozwanym przyszedłszy do Urzędu ninieyszego Woytowskiego y Ławniczego Krasnickiego o zatrzymanie czynszow Wyderkaffowych od Summy Pryncypalney Złotych Pięćdziesiąt Polskich Kościołowi Krasnickiemu należących od lat trzech albo więcey alias ab Ultima Quietatione niepłaconych intentowaney. Ktore to czynsze Wyderkaffowe zawsze Ociec Nieboszczyk Pozwanych z Dobr swoich ktoreż Pozwani Successorami zostali bez zadnych trudności płacił a teraz Synowie uporczywie płacić niechcą. Za czym Pan Aktorea in Termino hodierno ex Citatione ad praesens legitime incidente petijt eosdem Citatos ad solutionem takowych czynszow Wyderkaffowych mediante Decreto stringi et compelli.
Ex adverso Citati personaliter comparentes per Juramentum intulerunt Iż my nie powinni tego Wyderkaffu płacić ale Magierowski bo my o tym Długu Złotych Pięćdziesiąt niewiemy: a lubo Nasz Ociec płacił tedy niewiedział za co płacił y często narzekał mowiąc że niewiem za co płacę dla Magierowskiego petentes libertatem.
Replicando Pars Actorea dixit Ponieważ Citati agnoscunt że ich Ociec takowy Wyderkaff płacił tedy y oni nieskładaiąc się tą wymowką niesłuszną iako by niewiedział za co płacił, bo musiał wiedzieć za co maiąc dobrze rozum bez zadnych contradictiy płacić powinien. A nad to gdy Pozwanych pomieniony Ociec ten Wyderkaff od Summy Złotych Pięćdziesiąt przy ludziach [ciąg dalszy na #583]""",
        "uwagi": "Wpis dokumentuje spór o pierwotne obciążenie wyderkaufem i próbę przerzucenia go na Magierowskiego.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 583,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 294v",
        "data_rok": "1683",
        "data_szczegolowa": "3 XII 1683 (oblata z 15 III 1682)",
        "kategoria": "Oblata / Wyrok",
        "osoby_i_podmioty": "Jakub Wardęga, Wojciech Wardęga, Andrzej Wardęga (zm.), Konwent Kraśnicki",
        "kwoty_podatki": "50 złp (po 25 złp na brata)",
        "opis_pozycji": "Dalszy ciąg oblatowanego dekretu z 15 III 1682 r.: przyznanie przez Wardęgów podziału długu po ojcu po 25 złp na każdego z braci oraz wywód sądu potwierdzający 30-letnią tradycję płacenia tego wyderkaufu przez Andrzeja Wardęgę.",
        "transkrypcja": """fol. 294v [oblata z 15 III 1682]

Wiary godnych Kościołowi przyznał, y aby czynsze do tey płacili albo iesli by niechcieli Summę pryncypalną znieśli y czynsze od niey zatrzymane oddali rozkazał. Pozwani też Successią Oycowskiego podzieliwszy się ten Dług pro Sorte sua po Złotych Dwudziestu piąci na Dobra swe przyjęli y iuz takowe czynsze od pomienioney Summy po śmierci Oyca swego płacili; tedy się y teraz wymawiać nie mogą, ale co zatrzymali aby zapłacili y żeby przy iusz stanie niechcą aby Winami karani byli petentes praemissa decerni.
Urząd tedy ninieyszy Woytowski y Ławniczy Krasnicki przesłuchawszy pilnie kontrowersiy Stron obodwoch y one dobrze wyrozumiawszy y należycie allegata także y świadectwa zważywszy Ponieważ się to iaśnie pokazuie Że Nieboszczyk Andrzej Wardęga Ociec Pozwanych płacił od lat Trzydziestu pomieniony Wyderkaff od Summy pryncypalney Złotych Pięćdziesiąt corocznie bez żadney kontradictiy aż do śmierci swoiey. Do tego tenże Ociec Pozwanych kiedy Umierał przed Ludźmi Wiary godnemi ktorzy to Urzędownie zeznali Dług Złotych Pięćdziesiąt Kościołowi winny przyznał; y aby Synowie iego teraznieysi Pozwani Wyderkaff płacili albo Summę Pryncypalną złożywszy się z Dobr znieśli rozkazał y napominał. Nad to gdy się Pozwani Wardęgowie iuz po śmierci Oyca swego dzielili Successią tenże Dług przy Przednich ludziach przyznali Kościołowi, y po dziale po połowicy tey Summy to iest po Złotych Dwudziestu piąci każdy pro Sorte sua przyjęli y Wyderkaff rok ieden Już Kościołowi Krasnickiemu płacili. Przed tak iasnych y oczywistych dowodow aby Wardęgowie Pozwani [ciąg dalszy na #584]""",
        "uwagi": "Potwierdzenie 30-letniego okresu płacenia wyderkaufu i testamentarnego uznania długu przed śmiercią przez Andrzeja Wardęgę.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 584,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 295r",
        "data_rok": "1683",
        "data_szczegolowa": "3 XII / 17 XII 1683",
        "kategoria": "Oblata / Wyrok / Proces majątkowy",
        "osoby_i_podmioty": "Jakub Wardęga, Wojciech Wardęga, Magierowski, Jan Łogakowski (pisarz przysięgły), ks. Józef Chmarzyński, Monika Kościerzanka (Lubowiecka), Maciej Lubowiecki (szewc lubelski), Wojciech Dziewanowski",
        "kwoty_podatki": "1 złp 15 gr (czynsz roczny od 25 złp), 50 złp",
        "opis_pozycji": "Koniec oblaty dekretu z 15 III 1682 r. z podpisem pisarza Jana Łogakowskiego i kwitacją ks. Chmarzyńskiego z odbioru oryginału; rozpoczęcie głównej rozprawy Moniki Kościerzanki (Lubowieckiej) z mężem Maciejem Lubowieckim i patronem Wojciechem Dziewanowskim przeciw Marcinowi Sitarskiemu.",
        "transkrypcja": """fol. 295r [3 XII / 17 XII 1683]

Pozwani Bracia Wyderkaff pomieniony Kościołowi Krasnickiemu po Złotych trzy y groszy piętnaście należący quotannis na czas naznaczony Sine Ulla Contradictione od dnia dzisieyszego płacili dokąd Summy pryncypalney Złotych Pięćdziesiąt niezłożą. A to Sub poenis arbitrariis ktore na Pozwanych od Sądu in Casu contraventionis skazane będą. Także zatrzymane od tey Summy czynsze Wyderkaffowe za przeszłe lata do dnia dzisieyszego zupełnie aby zapłacili in Spatio Unius Septimanae Dekretem nakazuie. A że zaś Wardęgowie wnoszą iakoby Magierowski miał pomienioną Summę na Oyca y Dobra ich niesłusznie włożyć a żadnych nato dowodow niepokazuią, wolno im Actią z Magierowskim ieśli słuszne tego pokażą documenta ninieyszy Sąd zostawuie. Quod Decretum ab Utraque Parte acceptatum et Actis praesentibus connotatum est. Sub sigillo Officii Advocatialis et Scabinalis Crasnicensis ex Prothocollo Curiarum Officii Advocatialis et Scabinalis Crasnicensis per me Joannem Łogakowski Notarium Juratum Crasnicensem extraditum mpp.
Quod quidem Decretum Originale idem Adm. Rndus Offerens ad se recepit et Officium praesens de ex traditione eius quietavit.
Quod Actis praesentibus connotatum est.

[Nowa sprawa:]
In Termino hodierno ex Suspensa legitime ad praesens incidente Honesta Koscieszanka Monica Famati Matthiae Lubowiecki Sutoris Civis Lublinensis Consors legitima in assistentia dicti Mariti sui et Tutoris Coniugalis et Famati Alberti Dziewanowski [ciąg dalszy na #585]""",
        "uwagi": "Stawka roczna od 50 złp wynosiła 3 złp 15 gr (tj. 7%).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 585,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 295v",
        "data_rok": "1683",
        "data_szczegolowa": "16 XII 1683",
        "kategoria": "Proces majątkowy / Obrona pozwanego",
        "osoby_i_podmioty": "Monika Kościerzanka (Lubowiecka), Marcin Sitarski (dawny rajca), Paweł Dzierżek (zm.), ks. Marcin Mstowski (KRL, zakrystian)",
        "kwoty_podatki": "40 złp, 20 złp",
        "opis_pozycji": "Replika Marcina Sitarskiego w sporze z Moniką Kościerzanką: wykazanie, że 40 złp złożono u zmarłego, 20 złp odebrała sama powódka, a pozostałe 20 złp Paweł Dzierżek zapisał zakrystii kościoła farnego za dzwonienie (poparte dekretem między ks. Marcinem Mstowskim a powódką z 1658 r.).",
        "transkrypcja": """fol. 295v [16 XII 1683]

[Na marginesie: Koscieszanka Actrix contra Sitarski Citatum.]
Plenipotentis sui agens petit Suspensam in Causa per se Actricem Famato Martino Sitarski Consule Antiquo Crasnicensi ratione in originalis Propositione allatorum mota expediri et in eadem Causa quod Juris et aequitatis sit finaliter decidi ac Sententiari.
Ex adverso Citatus personaliter comparens intulit Że mie ta Pani niesłusznie do Sądu Wmszciow turbowała y do tych czas turbuie y lubo tak wiele szkod y omieszkania domowego takze y wydatkow prawnych przynosi A to z tych racyi rzetelnie y wyraźnie. Naprzod lubom za iey z samey zezwoleniem y poleceniem sobie Plenipotencyey Cześć Dzierżkowi Nieboszczykowi Zapis na rzecz pomienioney zeznal iednakem pieniędzy ogółem Złotych Czterdziestu nieodbierał; z ktorych zaraz sama odebrała Złotych Dwadzieścia iako sama w Propozycyey tey Sprawy przyznała. A drugie dwadzieścia Nieboszczyk Dzierżek za dzwonienie na pobożne Uczynki przekazał; ktorey Summy śmiercią zaciągnęła była Actrix z Nieboszczykiem Mężem pierwszym Małzonkiem swoim; y przed tym takową Summę Kościołowi oddał iako o tym Dekret świadczy Et produxit eo Nomine Decretum inter Adm. Rndum Martinum Mstowski Canonicum Regularem Lateranensem Sacristanum Ecclesiae praeturae Crasnicensis ex se Actricem de Data et Actu coram Officio composito Crasnicensi Feria Sexta post Festa Solemnia Sacri Sacramenti Anno Millesimo Sexcentesimo Quinquagesimo Octavo [1658] latum. Prosząc [ciąg dalszy na #586]""",
        "uwagi": "Wpis przywołuje wyrok z 1658 r. z udziałem ks. Marcina Mstowskiego, zakrystiana kościoła farnego.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 586,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 296r",
        "data_rok": "1683",
        "data_szczegolowa": "16 XII 1683",
        "kategoria": "Proces majątkowy / Obrona pozwanego",
        "osoby_i_podmioty": "Marcin Sitarski, Monika Kościerzanka, Paweł Dzierżek (zm.), Grzegorz Fox (zm. opiekun), Stanisław Siedonkiewicz [Siedon...?] (pisarz przysięgły)",
        "kwoty_podatki": "20 złp, 60 złp",
        "opis_pozycji": "Ciąg dalszy obrony Marcina Sitarskiego: przywołanie przegranego przez powódkę dekretu z Pawłem Dzierżkiem z 1659 r., jej intromisji i powołania Grzegorza Foxa na opiekuna oraz przedłożenie kontraktu spisanego ręką ławnika i pisarza Stanisława Siedonkiewicza.",
        "transkrypcja": """fol. 296r [16 XII 1683]

sze aby mi te Summę Złotych Dwadzieścia ktorąm iey dwa razy niewinnie płacił powrociła y o krzywoprzysięstwo bo wiedzieć musiała że na te Złotych Dwadzieścia obrok [oblatą?] skarana była o zas do Złotych Sześcdziesiąt o ktore do dzisieyszego Terminu Sprawa in Suspenso była; y o te także napasmie mię turbowała. Bo lubom ia ich nieodbierał, tedy ona sama przyiechawszy czymie ta o nie przeciwko Nieboszczykowi Dzierżkowi a ieśli czyniła iakosz tak a nieinaczej bo Dekretem nakazano aby był Nieboszczyk Dzierżek ex Bonis mobilibus takową Actrici zapłacił Summę; toć że się sama tey tchnęła Sprawy iuz mi na to poleconą Plenipotencyą ipso facto et Jure renowowała Et produxit secundum Decretum eo Nomine inter se Actricem et Dzierżek de Data et Actu coram composito Officio Crasnicensi Feria post Festum Sancti Thomae Apostoli Anno Millesimo Sexcentesimo Quinquagesimo Nono [1659] latum. A oprócz ieszcze tych dokumentow gdy niemogła Actrix tey Summy ostatka odebrać wzięła u pomienionego Dom Intromissią; a po tym sobie przybrawszy za opiekunow Nieboszczykow Sławetnych Pawła Dzierżka y Grzegorza Foxa onegoż niegdy Domu na Boleskiego [Lubelskiego?] y Macieia Domu... na tenże ręce ich takowy Dom Nieboszczykowi Sławetnemu Grzegorzowi Foxowi. Et produxit eo Nomine Contractum Manu propria Honorati Stanislai Siedonkiewicza [Siedon...?] Scabini et Notarii Jurati Crasnicensis de Data w Kraśniku we Czwartek przed Nowem Latem inter Partes conscriptum. Proszę tedy przy tych moich dowodach iawnych aby mi te Złotych Dwadzieścia ktorem iey niewinnie zapłacił powrociła szkody y wydatki [ciąg dalszy na #587]""",
        "uwagi": "Przywołano dekret z 1659 r. oraz kontrakt sporządzony przez pisarza Stanisława Siedonkiewicza.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 587,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 296v",
        "data_rok": "1683",
        "data_szczegolowa": "16 XII 1683",
        "kategoria": "Proces majątkowy / Wyrok sądu złożonego",
        "osoby_i_podmioty": "Marcin Sitarski, Monika Kościerzanka, Paweł Dzierżek (zm.)",
        "kwoty_podatki": "20 złp, 60 złp, 80 złp",
        "opis_pozycji": "Konkluzja wywodu Marcina Sitarskiego (żądanie zwrotu 20 złp i kosztów) oraz początek wyroku sądu złożonego wójtowsko-ławniczego badającego autentyczne dokumenty przedłożone przez pozwanego w sprawie 60 złp.",
        "transkrypcja": """fol. 296v [16 XII 1683]

prawne także y omieszkania domowe nagrodziła y o krzywoprzysięstwo, bo wiedziała gdzie się te były dwadzieścia Złotych podziały kiedy tylko o Złotych Sześcdziesiąt przeciw Nieboszczykowi Dzierżkowi a nie o ośmdziesiąt czyniła skazaną byłą.
In oppositum Actrix in absentia prout supra intulit że to pozorne racie Pana Pozwanego ale nieprawne. A naprzod co się tyczy Złotych Dwudziestu do Kościoła przekazanych, te lubo Kościołowi przekazane, ale niewiem iesli są oddane. Co zaś do innych racyi wiedział Pan Pozwany że był powinien takowey ostatku od Dzierżka odebrać Summy aże nie odebrał iakzym sam sobie winien: petens ut supra.
E converso Citatus dixit Iżem ia takowe Złotych Dwadzieścia Conwentowi oddał albo nie; Pani Aktorka by się o to nie miała pytać, bo to mnie do niey należy, ale Conwent to zaś do mnie. Actius racyi refellie się Citatus na zbicie ich do swoich prawnych dokumentow wyzey wniesionych proszę ut supra.
Officium itaque Compositum Advocatiale et Scabinalem Censitare Crasnicense Partium praesentium ambarum coram se personaliter comparentium controversys auditis et intellectis documentisque authenticis per Citatum reproductis bene matureque lectis et perpensis Quantum primo attinet Summam Florenorum Sexaginta Polonicalium Quoniam evidenter constat ex Decreto Officii praesentis per Citatum reproductum [ciąg dalszy na #588]""",
        "uwagi": "Początek obszernego dekretu sądu złożonego w sprawie Kościerzanki przeciw Sitarskiemu.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 588,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 297r",
        "data_rok": "1683",
        "data_szczegolowa": "16 XII 1683",
        "kategoria": "Wyrok sądu złożonego",
        "osoby_i_podmioty": "Monika Kościerzanka, Paweł Dzierżek (zm.), Grzegorz Fox (zm.), Marcin Sitarski, Andrzej Pasieczka",
        "kwoty_podatki": "60 złp, 20 złp",
        "opis_pozycji": "Wyrok sądu złożonego: uwolnienie Marcina Sitarskiego od roszczeń o 60 złp (z pozostawieniem powódce drogi przeciw sukcesorom Pawła Dzierżka) oraz uznanie niesłuszności zapłaty 20 złp, które wcześniej przekazał konwentowi Andrzej Pasieczka z żoną.",
        "transkrypcja": """fol. 297r [16 XII 1683]

quod ipsa Actrix pro eiusmodi residuitate Summae ex Venditione Domus suae contra praedefunctum Dzierżek egit, pro Actricisque Decretum ea in Causa ut isidem Dzierżek Actrici ex Bonis mobilibus eiusmodi Summam solveret, stetit. Deinde Actrix rogatis aliis sibi Tutoribus Vigore Juris Dominegi et Jure choroioci [?] funibus praepensionibus per eosdem eandem Domum suam Famato olim Gregorio Fox conduxit prout contractus conducti et locati eiusdem Domus per Citatum reproductus praemissis latinis obloquitur. Proinde eandem Plenipotentiam Citato ad repetendam residuitatem Summae praefatae Sexaginta Florenorum Polonicalium ipso facto et Jure Actrix ex his rationibus revocavit et stante eiusmodi revocatione Plenipotentia tum aliis electis aliis Tutoribus in locum Citati eiusmodi residuam Summam Citatum non potuisse repetere a Famato Dzierżek et eius Successoribus adinvenit. Et per consequens temere eo Nomine Actricem Citato instituisse ad Officium praesens Actionem sententiavit. A qua Actione Officium praesens Citatum liberum pronuntiavit. Salva nihilominus pro eiusmodi Summa Actrici contra Successores Dzierżkovianos vel Possessores dictae Domus si eam Actrix non recepit Actione reservavit. Quoad autem spectat Summam Florenorum Viginti Polonicalium indebite Actrici per Citatum solutorum Quoniam etiam constat ex Decreto per Citatum Officii praesentis reproductum quod eiusmodi Summam Actrix a Laborioso Andrea Pasieczka cum Uxore Marito suo Antequam contraxerunt quam demum Domum Pasieczka Conventui Crasnicensi apud Citatum legaverat et ut eiusmodi Summam Rndo Sacristano [ciąg dalszy na #589]""",
        "uwagi": "Pojawia się Andrzej Pasieczka jako dawniejszy posiadacz domu i legatariusz na rzecz konwentu.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 589,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 297v",
        "data_rok": "1683",
        "data_szczegolowa": "4 XII / 16 XII 1683",
        "kategoria": "Wyrok / Apelacja / Kontumacja i egzekucja",
        "osoby_i_podmioty": "Monika Kościerzanka, Marcin Sitarski, Dorota Zamoyska (dziedziczka), Wigdor Herszkowic (Żyd), Tomasz Koczanowski, Anna Koczanowska",
        "kwoty_podatki": "20 złp (zwrot), 20 złp (koszty)",
        "opis_pozycji": "Koniec wyroku w sprawie Sitarskiego (nakaz zwrotu 20 złp i zasądzenie 20 złp kosztów od Kościerzanki; apelacja powódki do Doroty Zamoyskiej); dekret opieczętowania mieszkania Tomasza i Anny Koczanowskich na wniosek Żyda Wigdora Herszkowica.",
        "transkrypcja": """fol. 297v [4 XII / 16 XII 1683]

Sacristano Ecclesiae Crasnicensis Citatus solveret Decreto ipsi inventum erat. Proinde ut indebite solutam quatenus Actrix eandem Summam Florenorum Viginti Polonicalium Citato restituat et reddat adinvenit. Quantum autem attinet periurium Actricis ex quo se ignoranter iurasse allegat. Proinde Judicio Dei sui omnium intutoris [intuitus?] remittitur. Forca [Foro] et ita est ut Citata allegat id committitur. Quoad autem damna et litis expensas per Actricem hac temeraria Actione Citato causatas quatenus ea Actrix Una cum Viginti Florenis Citato refundat. Decrevit Decreti praesentis Vigore.
A quo Decreto ad Judicium Illmae Dominae Dorotheae Zamoyska Pani Cracoviensis etc. cuiusmodi Causam iudicandam delegaverint Actrix appellavit. Cuius Appellationi etsi in evidenti iusta non esset, tamen reverenter praefato Iudicio continuandae Appellationis quatuor Septimanarum Terminus Officium praesens decuit.
Quod Decreto Actis praesentibus connotatum est.

[Sprawa 2:]
[Na marginesie: Obsigillatio Manionum Koczanowskich ad Instantiam Herzska Judaei.]
W Sprawie Niewiernego Vigdora Herzskowica Żyda Obywatela Krasnickiego Actora do Urzędu ninieyszego przeciwko Thomaszowi Koczanowskiemu y Annie Małzonkom Pozwanym o pewny dług Sub Actu Feria Quarta ante Festum Praesentationis Beatissimae Mariae Virginis intentowaney. Ponieważ Pozwani będący na dzisieyszy Termin do Exekucyey Dekretu Sub Actu supra allegato w tey Sprawie przeciwko sobie ferowanego przy pozwani, non de lege przez Sługę Przysięgłego trykrot [trzykroć] iako tego Dekret Uczynek będzie przywołany [ciąg dalszy na #590]""",
        "uwagi": "Na karcie występują dwa wpisy: koniec sprawy Kościerzanki (16 XII 1683) oraz egzekucja Wigdora Herszkowica (4 XII 1683).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 590,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 298r",
        "data_rok": "1683",
        "data_szczegolowa": "4 XII / 17 XII 1683",
        "kategoria": "Egzekucja / Reces od apelacji",
        "osoby_i_podmioty": "Wigdor Herszkowic (Żyd), Tomasz Koczanowski, Anna Koczanowska, Maciej Lubowiecki (szewc lubelski), Monika Kościerzanka, Marcin Sitarski",
        "kwoty_podatki": "20 złp",
        "opis_pozycji": "Nakaz opieczętowania mieszkania Koczanowskich z dnia 4 XII 1683 r.; reces od apelacji złożony 17 XII 1683 r. przez Macieja Lubowieckiego i Monikę Kościerzankę z uznaniem wyroku na rzecz Marcina Sitarskiego i zobowiązaniem zapłaty 20 złp po święcie Obrzezania Pańskiego.",
        "transkrypcja": """fol. 298r [4 XII i 17 XII 1683]

poręcznie niestawili. Tedy w Contumacją pomienionych Pozwanych ad legitimam zaś et juridicam Actori Instantiam Urząd ninieyszy zapieczętować Pozwanym mieszkanie nakazuie. De Juris Forma co do Akt ninieyszych zapisano.
Actum Sabbatho ipso die Sanctae Barbarae Virginis et Martyris q. 4ta Decembris A. Dni 1683.

[Wpis 2:]
[Na marginesie: Recedit ab Appellatione Koscieszanka in Causa cum Sitarski.]
Comparentes personaliter coram Officio et Actis praesentibus Advocatialibus et Scabinalibus Crasnicensibus Famatus Matthias Lubowiecki Sutor Civis Lublinensis et Monica Koscieszanka Coniuges legitimi hic pro illa vero et per se et per dictum Maritum suum et Tutorem Coniugalem palam publice libere et per expressum recognoverunt et quilibet eorum suo pro interesse onusmul et in solidum recognovit Quia illi ab Appellatione a Decreto in Causa inter se Recognoscentes et Famatum Martinum Sitarski Citatum agitata hesterna die interposita lato libere recedunt et recesserunt iisdemque Decretum acceptaverunt Summamque Florenorum Viginti Polonicalium eodem Decreto adiudicatam eidem se solvituros statim post Festum Circumcisionis Domini Anno proxime venturo hic Crasnicy sub Vadio Similis Summae assecuraverunt praesenti Assecuratione ad praemissa mediante.
Quod Actis praesentibus connotatum est.
Actum Feria Sexta ante Festum Sancti Thomae Apostoli proxima q. 17 [Decembris 1683].""",
        "uwagi": "Zakończenie wielomiesięcznego procesu Kościerzanki przeciw Sitarskiemu ugodowym recesem z 17 XII 1683 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 591,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 298v",
        "data_rok": "1683",
        "data_szczegolowa": "22 XII 1683",
        "kategoria": "Manifestacja / Protestacja",
        "osoby_i_podmioty": "Stanisław Nawrocki (rajca dawny), Jan Grudniewicz, Maciej Pilaszkowic (burmistrz), Aleksander (prefekt szpitala św. Ducha), Stanisław Cestkowic [Czestkowicz?]",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Manifestacja poręczycieli Jana Grudniewicza ze Stanisławem Nawrockim przeciw nieobecnemu burmistrzowi Maciejowi Pilaszkowicowi (22 XII 1683); protestacja prefekta szpitala św. Ducha Aleksandra przeciw Stanisławowi Cestkowicowi [Czestkowiczowi?] o rozbieranie płotów szpitalnych.",
        "transkrypcja": """fol. 298v [22 XII 1683]

Decembris Anno Domini Millesimo Sexcentesimo Octuagesimo Tertio.

[Na marginesie: Manifestantur Fideiussores Joannis Grudniewicz contra Fam. Pilaszkowicz.]
Przed Urzędem ninieyszym Woytowskim y Ławniczym Krasnickim oczywiście stangwszy Sławetni Stanisław Nawrocki Rayca Dawny Krasnicki manifestowali się z imieniem Jana Grudniewicza przeciw Sławetnemu Maciejowi Pilaszkowicowi Burmistrzowi Krasnickiemu Iż oni będąc od niego na dzisieyszy dzień pozwani na Termin se in stawił ktorego że sam nie attento tak Termino Actor tedy się przeciwko niemu de diligentia item atque iterum manifestuią co do Akt ninieyszych zapisano.
Actum Feria Quarta post Festi Sancti Thomae Apostoli q. 22 Decembris A. Dni 1683.

[Sprawa 2:]
[Na marginesie: Protestatur Hospitale S. Spiritus contra Cestkowicz et alios.]
Ad Officium et Acta praesentia Advocatialia et Scabinalia Crasnicensia personaliter veniens Honestus Alexander Pauperum Hospitalis S. Spiritus Praefectus Nomine eiusdem Hospitalis agens solennissime protestatus est in et contra omnes regimenta dicti Hospitalis diruentes quorum Nomina et Cognomina etsi ad praesens non specifikantur sed postquam de iis resciverit expressaturum se declarat et cum illis acturum se ratione praemissorum offert et obstare primo Stanisławowi Cestkowicowi [Czestkowiczowi?] że go widziano gdy [ciąg dalszy na #592]""",
        "uwagi": "Pierwsza część protestacji szpitalnej dotyczącej kradzieży drewna i płotów.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 592,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 299r",
        "data_rok": "1683",
        "data_szczegolowa": "22 XII 1683",
        "kategoria": "Zeznanie świadka / Spór o nawóz",
        "osoby_i_podmioty": "Stanisław Cestkowic [Czestkowicz?], Aleksander (prefekt szpitala), Jan Ryczewczyk [Rycerzczyk?] (kowal), Szymon Woytek [?], Katarzyna Plewnikowa, Sebastian Dubaj",
        "kwoty_podatki": "Brak (nawóz)",
        "opis_pozycji": "Zeznanie kowala Jana Ryczewczyka [Rycerzczyka?] obciążające Stanisława Cestkowica [Czestkowica?] kradzieżą drzewa szpitalnego na parkan; dekret w sprawie Katarzyny Plewnikowej przeciw Sebastianowi Dubajowi o nawóz.",
        "transkrypcja": """fol. 299r [22 XII 1683]

takowe Płoty rozbierał y drzewa z nich do Domu swego nosił.

In Juris Protestationis Verificationis Statuit Testem Honestum Joannem Ryczewczyk [Rycerzczyk?] Ferrifabrum Crasnicensem qui sub Conscientia his formalibus recognovit. Przed S. Szymonem Woytek bawiłem się w Kuźni kilka godzin w noc, potem Usłyszałem Stanisława Czestkowica drzewo bez płot na tył swoy przekładającego. Ja rozumiejąc że moie drzewo wyszedłszy wołałem na niego co robisz kto wy mie obaczywszy porzucił drzewo, uciekał. Ja przyszedłszy do tego Drzewa poznawszy że nie moie dałem pokoy, a to drzewo było ognięte podobne Szpitalnemu na Parkan nagotowanemu. Po tym zaś niedługo potym spotkała moia Żona tegoż Czestkowica niosącego iakieś drzewo. Ktorą on obaczywszy postawił ie w Bramie.
Referuie się tedy pomieniony Protestant do Świadectwa wywiedzionego zachowuiąc sobie wolne prawo o to przeciw pomienionemu Czestkowicowi co do Akt ninieyszych wszystko zapisano.

[Sprawa 2:]
[Na marginesie: Decretum inter Plewnikowa Actricem et Dubay Citatum.]
W Sprawie Uczciwey Katarzyny Plewnikowey Aktorki o Nawoz Uczciwemu Sebastianowi Dubaiowi do Urzędu ninieyszego intentowaney. Dilaciey na dzisieyszy Termin przydaiący Ponieważ Aktorka nie probuie aby tak wiele Pozwany miał wydrzeć nawozu iako w Propozycyey położyła zatym za ten Nawoz ma się Aktorka contentować Dekretem Sądu ninieyszego y tąż przysięgą.
Ktory Dekret obiedwie Strony przyjęły.""",
        "uwagi": "Zeznanie kowala zawiera cenny opis realiów przedmiejskich (kuźnia, parkan szpitalny, brama).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 593,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 299v",
        "data_rok": "1683",
        "data_szczegolowa": "23 XII 1683",
        "kategoria": "Sprawa kryminalna / Napaść i gwałt na domu wójtowskim",
        "osoby_i_podmioty": "Instygator sądowy, Marek Chaja (Żyd), Stanisław Cestkowicz [Czestkowicz?] (kuśnierz), Matka Stanisława Cestkowicza",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Pozew instygatora sądowego i delatora Żyda Marka Chai przeciwko kuśnierzowi Stanisławowi Cestkowiczowi i jego matce (23 XII 1683) o pijacką napaść na dom Marka Chai, pobicie oraz ściganie go i zuchwały gwałt w samym domu pana wójta.",
        "transkrypcja": """fol. 299v [23 XII 1683]

Actum Feria Quinta pridie Vigiliae Nativitatis Domini Nostri Jesu Christi q. 23 Decembris A. Dni 1683.

[Na marginesie: Decretum.]
In Termino ex reali Citatione legitime ad praesens incidente Instigator Officii praesentis una cum Infido Marco Chaia Judaeo Incola Crasnicensi Delatore suo proposuerunt in et contra Stanislaum Cestkowicz [Czestkowicz?] Pellionem Patricium Crasnicensem et Matrem ipsius.
A naprzod przeciwko Cestkowiczowi Synowi Iż on będąc kilkanaście razy przed tym nieiako inter Instigatos ex Orbitantiis ktore zwykł rożnie stroić tutorem et flagitiosus się ludzi nagabować y Słowy nieuczciwemi za każdym znieważać wstrzymał. Owszem pomimo na tak częste napomnienie ważył się onegoż wieczora z Matką na Dom pomienionego Chaia onego tam Cestkowicz iuz naprzod zmawiał Żydow ktorzy tam na ten czas byli Słowy nieuczciwemi zrespektował. Czym się nie kontentuiąc gdy Delator Chaia poszedł się o to na niego do Sławetnego Pana Woyta skarżyć pobiegłszy za niem chciał mu in praesentia Sławetnego Pana Woyta dać w gębę przez co y Dom pomienionego Sławetnego Pana Woyta zgwałcił y Samego Pana Woyta nieuszanował. Po tym gdy chowano go do Więzienia oto wziął niedał się y owey [ciąg dalszy na #594]""",
        "uwagi": "Wpis z przedednia Wigilii Bożego Narodzenia 1683 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 594,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 300r",
        "data_rok": "1683",
        "data_szczegolowa": "23 XII 1683",
        "kategoria": "Sprawa kryminalna / Obrona i uzasadnienie wyroku",
        "osoby_i_podmioty": "Stanisław Cestkowicz [Czestkowicz?], Matka Cestkowicza, Marek Chaja (Żyd), Instygator sądowy",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Obrona Stanisława Cestkowicza (powołanie się na upojenie alkoholowe i matczyne politowanie) oraz ustalenia sądu wójtowsko-ławniczego uznające winę pobicia Żyda i pogwałcenia uprzywilejowanego domu wójtowskiego.",
        "transkrypcja": """fol. 300r [23 XII 1683]

sługi pobił. Po tym przeciwko Matce Iż ona wiedząc że takowe Syn poczynił Excessa nie dozwoliła go wziąć do Więzienia prosząc na Pozwanych karania.
Z przeciwney Strony Pozwani stangwszy naprzod Syn Cestkowicz wniósł to że niepamiętam iakim iaki hałas dnia wczorayszego był bom był pijany prosząc Clemenciey nad sobą. Matka zaś iego mówiła to Prawda żem broniła a to z politowania iako Matka nad Synem iakiegoś Ludzie bardzo rękali petens id sibi indulgeri.
Urząd tedy Woytowski y Ławniczy Krasnicki Stron obodwoch wysłuchawszy y kontrowersie pro et contra wniesione należycie zważywszy to osobliwie w Pwadze maiąc że to Pozwanemu nie nowina upiwszy się nagabować y Słowy nieuczciwemi lżyć o co wiele razow będąc Urzędownie napomniony poprawić się niechce. Przeto że to iasna z Inquisitiy Iż pozwany Dnia wczorayszego nie tylko w domu Aktora Upiwszy się znieważył y ludzi tam będących pokaleczył: na czym nie maiąc dosyć gdy się na niego Aktor do Sławetnego Pana Woyta poszedł skarżyć przyszedłszy za niem in praesentia Samego Pana Woyta chciał mu dać w gębę przez ktory lekkomyslny swoy Postępek Mieyskie Domy Przywileiowane zgwałcił y Sługom ich za to do więzienia wziąć nie dał y owszem bić chciał. Tedy lubo by Pozwany cięszsze za to skazanie zasłużył iednak [ciąg dalszy na #595]""",
        "uwagi": "Kluczowe podkreślenie nietykalności i uprzywilejowania domów miejskich oraz osoby wójta.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 595,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 300v",
        "data_rok": "1683 / 1684",
        "data_szczegolowa": "23 XII 1683 i 10 I 1684",
        "kategoria": "Wyrok kryminalny / Spadek (1684)",
        "osoby_i_podmioty": "Stanisław Cestkowicz, Matka Cestkowicza, Instygator sądowy, Maciej Pełka, Marcin Rymarczyk",
        "kwoty_podatki": "100 plag, 2 grzywny",
        "opis_pozycji": "Wyrok skazujący Stanisława Cestkowicza na 100 plag (po 25 w cztery niedziele w więzieniu o chlebie i wodzie) i 2 grzywny dla instygatora i sług; zamknięcie roku 1683 i otwarcie roku 1684 (10 I 1684); początek procesu Macieja Pełki przeciw Marcinowi Rymarczykowi.",
        "transkrypcja": """fol. 300v [23 XII 1683 i 10 I 1684]

Sąd do łaskawszego się skłaniaiąc aby był Pozwany w boku sto plag skazany: Więzieniu na Niedziel cztery zasiadł, z ktorego się ma niewiedzieć wyreczyć iako we trzech działach sprawi Gorzałki do Roku aby nie pijał a bowiem czterech Niedziel w Więzieniu o chlebie samym y o wodzie Siedzenia y skazaniem dwu Set grzywien toties quoties by był o to przyświadczony Deprecatio solenną Pani łaskawsza ma uczynić. Matka zaś wiedząc tego nie mogła uczynić że takowy Excess Syn popełnił a brać go broniła aby Instygatorowi y Sługom dwie grzywny winnie dała ninieyszym Dekretem skazuie.
Quod Decretum Actis praesentibus connotatum est.

Finis Anni 1683.
Incipit Utinam felicissime nouus 1684.

Actum Feria Secunda post Festum Sanctorum Trium Regum proxima q. 10 January A. Dni 1684.

[Na marginesie: Pełka Actor contra Rymarczyk Citatum.]
Na Terminie dzisieyszym z przypozwania zadaiącym Uczciwy Matthiasz Pełka Przedmieszczanin Krasnicki proponował przeciwko Uczciwemu Marcinowi Rymarczykowi Przedmieszczaninowi Krasnickiemu ato oto Pozwaniu Aby Pozwany nie bronił Summy od [ciąg dalszy na #596]""",
        "uwagi": "Wyraźna cezura roczna: Finis Anni 1683 / Incipit Utinam felicissime nouus 1684.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 596,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 301r",
        "data_rok": "1684",
        "data_szczegolowa": "10 I 1684",
        "kategoria": "Spór spadkowy",
        "osoby_i_podmioty": "Maciej Pełka, Katarzyna Rymarczykówna (małoletnia pasierbica), Stefan Rymarczyk (zm.), Marcin Rymarczyk",
        "kwoty_podatki": "20 złp, 40 złp",
        "opis_pozycji": "Proces Macieja Pełki przeciw Marcinowi Rymarczykowi o wydanie 20 złp z sumy zapisanej dla małoletniej Katarzyny, córki żony Pełki a niegdyś Stefana Rymarczyka (zm. brata pozwanego); dylacja sądu na przedstawienie inwentarza po zmarłym.",
        "transkrypcja": """fol. 301r [10 I 1684]

Berankowica Złotych Dwudziestu Katarzynę Dziewczęciu nieletniemu Core Małzonki Actora z Nieboszczykiem Uczciwym Stefanem Rymarczykiem Bratem Pozwanego spłodzoney odebrać ponieważ Aktor z Małzonką swoią potrzeby takowemu Dziewczęciu przystoyney zywicy y przyziewaią ią.
Z przeciwney Strony Pozwany iako Stryj pomienionego Dziewczęcia wniósł to że tego nie mogę uczynić. Bo to ta Summa temu Dziewczęciu do wzrostu iey lat przez Oyca y Brata mego na wyprawę zostawiona a Pozwani Strawił by takową Summę. Dziewczę też to maią za co sustentować: pobrali bowiem po Bracie moim a Oycu tego Dziewczęcia tak wiele rzeczy y Zboża na czterdzieści Kóp petens libertatem.
Urząd tedy Woytowski y Ławniczy Stron obodwoch kontrowersiey przesłuchawszy, aby Pozwany Inwentarzem pokazał albo innemi dokumentami co własnie po Oycu tego Dziewczęcia zostało na co mu Sąd Dylatią do przyszłych Sądow pozwala; a dopiero na ten czas w tey Sprawie in Negotio principali co Słuszna y Sprawiedliwa będzie Sąd nakazać Władzą ninieyszego Dekretu.
Ktory Dekret obiedwie Strony acceptowały.
Actum Feria Sexta ante Festum Sanctae [ciąg dalszy na #597]""",
        "uwagi": "Ochrona majątku sierocego przed roztrwonieniem przez ojczyma.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 597,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 301v",
        "data_rok": "1684",
        "data_szczegolowa": "14 I / 19 I 1684",
        "kategoria": "Manifestacja / Przysięga",
        "osoby_i_podmioty": "Maciej Włoszek (młynarz z Wyżnicy), Maryna Włoszkowa, Wojciech Włoszek, Jakub Skorowski [Skorowoski?], Dorota Zamoyska (kasztelanowa kijowska), Stanisław Bielicki [Belizcki?] (podstarości), Maciej Pełka",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Manifestacja gotowości do przysięgi młynarzy z Wyżnicy (Macieja, Maryny i Wojciecha Włoszków) w sprawie o kradzież pszenicy przed podstarościm Stanisławem Bielickim (14 I 1684); początek manifestacji Macieja Pełki z 19 I 1684 r.",
        "transkrypcja": """fol. 301v [14 I / 19 I 1684]

Prischae Virginis et Martyris proxima q. 14 January A. Dni 1684.

[Na marginesie: Manifestantur Włoszkowie Coniuges.]
Pracowici Maciey Włoszek Młynarz y Maryna Małzonkowie także Woyciech Włoszek Bracia Poddani z Wyznice stawiwszy się do Urzędu ninieyszego Woytowskiego y Ławniczego Krasnickiego na wykonanie Juramentu Dekretem Ich Mci Pana Jakuba Skorowskiego [Skorowoskiego?] Zamoyskiego [?]... Ich Mci Paniey Dorothy Zamoyskiey Kasztellanowey Kiowskiey Namesnika w Sprawie Ich Mci Pana Stanisława Belizckiego [Bielickiego?] Podstarościego Krasnickiego Pozwanego Przedwczorayszego pomienionym Włoszkom o pokradnienie pszenice intentowaney z odołania na dzisieyszy Termin przypadaiący ktory czekaiąc Strony Powodowey do wykonania takowego Juramentu do drugiey po południu a niemogąc się doczekać. Tedy przeciwney Indemnitati suae oświadczywszy się że takowy Jurament gotowi byli odprawić odiechać musieli co do Akt ninieyszych zapisano.

Actum Feria Quarta pridie Festi Sanctorum Fabiani et Sebastiani Martyrum q. 19 January A. Dni 1684.

Honestus Matthias Pełka Anteoppidanus Crasnicensis Causae Actor protestatur de diligentia... [urwane na dole karty]""",
        "uwagi": "Wpis dokumentuje rolę podstarościego kraśnickiego i namiestnika kasztelanowej kijowskiej Doroty Zamoyskiej.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 598,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 302r",
        "data_rok": "1684",
        "data_szczegolowa": "1684",
        "kategoria": "Sprawa kryminalna / Protestacja o pobicie",
        "osoby_i_podmioty": "Maryna Szotkowa, Wojciech Szotek (2. mąż), Augustyn Ćwika (krewny), Jakub Łys (przedmieszczanin), Jakub Gruszka (15-letni syn)",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Kryminalna protestacja Maryny Szotkowej (z mężem Wojciechem Szotkiem i krewnym Augustynem Ćwiką) przeciwko Jakubowi Łysowi o okrutne skatowanie siekierą, obuchem i kijem jej 15-letniego syna Jakuba będącego u niego na służbie, skutkujące utratą mowy i stanem agonalnym.",
        "transkrypcja": """fol. 302r [1684]

Marina Szotkowa Przedmieszczka Krasnicka z przytomnością Woyciecha Szotka Małzonka swego wtorego Małzeństwa także z przytomnością Augustina Ćwiki bliskiego krewnego swego Uroczysćie y Kryminalnie iako mogła naylepiej według Prawa Protestowała się z Wielkim Żalem y płaczem przeciwko Uczciwemu Jakubowi Łysowi Przedmieszczaninowi Krasnickiemu Oto Iż on Zapomniawszy Boiazny Boskiey y Miłości Bliźniego niepamiętaiąc na Surowość Prawa Syna iey Jakuba ieszcze niedorosłego y piętnastu Lat niemaiącego Ważył się Okrutnie y niemiłosiernie Siekierą rąbać obuchem tłuc Nogami kopać a potem y na ostatku na Ziemi leżącego kiim bić tak dalece że go ledwo żywo zostawił iako o tym obductia Swieżych razow tegoż Syna teyże Matki a Protestantki teraznieyszey opisana iest. A nadto tak okrutnie czyniąc na śmierć zbitego prawie z Domu swego wypchnąwszy o nym wiedzieć niechciał y iakoby to nic nie zrobił prześwieżony Łys audba. A że pomieniony Syn Protestantki bardzo się źle ma y niebespieczny iest zdrowia y życia, bo prędko zaraz po obductiey zaraz ieszcze w sobotę na noc mowę zamknął y niegada opowiada to Sądowi żebrząc pokornie sprawiedliwości swietey z pomienionego Łysa ktoremu na dzisieyszy dzień Termin do Sądu dała. Która Protestatia do Akt zapisana y przyięta.

Sub Eodem Actu
Po uczynioney Protestaciey gdy się Sądy zaczęły stangwszy oblicznie Uczciwa Maryna Szotkowa PrzedMieszczka Krasnicka z Przytomnością Małzonka swego także y krewnych swoich do teyże Sprawy Interveniątych się Skarzyła się żałobliwie na Pozwanego Urzędnie na dzisieyszy Termin Jakuba Łysa PrzedMieszczanina Krasnickiego [ciąg dalszy na #599]""",
        "uwagi": "Początek jednej z najdrastyczniejszych spraw kryminalnych w księdze J21 (zakończonej wyrokiem śmierci na #601).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 599,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 302v",
        "data_rok": "1684",
        "data_szczegolowa": "3 XI 1684",
        "kategoria": "Sprawa kryminalna / Obdukcja lekarska",
        "osoby_i_podmioty": "Maryna Szotkowa, Jakub Łys, Jakub Gruszka (syn aktorki), Paweł Słomkowski (podwójci), Sebastian Batusiowic [Batuszowic?] (ławnik), dwaj cyrulicy",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Wyjaśnienie Jakuba Łysa, powtórna obdukcja pobitego czeladnika Jakuba Gruszki przez podwojskiego Pawła Słomkowskiego, ławnika Sebastiana Batusiowica i dwóch cyrulików (stwierdzenie śmiertelnej rany głowy i złamania krzyża) oraz nakaz uwięzienia Łysa (3 XI 1684).",
        "transkrypcja": """fol. 302v [3 XI 1684]

O poranienie y pobicie okrutne Syna Swego ktorego mu była na służbę dała Ktory Syn że się źle bardzo ma y bliski iest śmierci iako o tym Protestatią uczyniła Ządała Sądu aby Pozwani obwiniony Łys był do Więzienia Sekwestrowany dotąd puki Syn iey lubo zdrow będzie albo też Umrze. Pozwany Jakub Łys stanąwszy oblicznie odpowiedział temi słowy Iż lubom ia Syna Aktorki pobił iako Czeladnika swego za słuszną przyczyną alem go niebił tak bardzo iako udaie y niebędzie mu nic. Aktorka na to odpowiadaiąc prosiła aby powtornie Urzędni Osoby na obaczenie Syna iey Zesłane byli na ktorą Affektacią Deputowany Sławetny Paweł Słomkowski Podwoyci y Soberti [Sobestian] Batusiowic Ławnicy Przysięgli Krasniccy z Cyrolikami Dwiema, oglądawszy Syna Aktorki Chorego zeznali Iż Syn Aktorki pobity y poraniony bardzo się źle ma, y iusz trzeci dzień niegada y Cale iest niebespieczny Zdrowia y Życia. Coż wszystko Cyrolikow dwoch przyznali dokładaiąc tego że ta rana w Głowie Zadana iest śmiertelna także y w Krzyżu iest albo przydomani albo obukiem Krzyż stłuczony bo władzy w krzyżu niema y pod wątpliwością aby miał ten Młodzieniec pobity żyć. Sąd tedy Ninieyszy słysząc z Rellaciey osob Urzędowych y Cyrolikow dwoch wątpliwe życia pobitego Jakuba Gruszki Syna Aktorki A widząc iey słuszną affektatią Skazał Pozwanego Łysa na sekwestratią do Więzienia dotąd poki poraniony Syn Aktorki nie ozdrowieie Lubo też Umrze do Dalszey Sprawy y Sądu Co iest do Akt ninieyszych Zapisano.

Actum Crasnicii Coram Judicio Advocati et Scabinorum Juratorum Crasnicensium praesentibus Famatis Proconsule et Consulibus Crasnicensibus Judicio Compositio Necessario Banito et Legitime Celebrato Feria Sexta post Festum Omnium Sanctorum Proxima [3 XI] Millesimo Sexcentesimo Octuagesimo Quarto.""",
        "uwagi": "Ujawnienie nazwiska 15-letniego czeladnika: Jakub Gruszka; udział dwóch cyrulików kraśnickich w obdukcji sądowej.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 600,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 303r",
        "data_rok": "1684",
        "data_szczegolowa": "1684 (po 3 XI 1684)",
        "kategoria": "Sprawa kryminalna / Odesłanie do dziedzica",
        "osoby_i_podmioty": "Jakub Łys, Jakub Gruszka (zm. czeladnik), Maryna Szotkowa, Szymon Kościński (pisarz przysięgły), Jaśnie Wielmożne Państwo [Zamoyscy]",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Stwierdzenie zgonu czeladnika Jakuba Gruszki piątego dnia po pobiciu; uznanie Jakuba Łysa za zabójcę zasługującego na karę śmierci z odesłaniem wyroku do aprobaty Jaśnie Wielmożnego Państwa (ekstrakt pisarza Szymona Kościńskiego) oraz dopisek o nadejściu aprobaty pańskiej.",
        "transkrypcja": """fol. 303r [1684]

Okrutnie Czeladnika swego a Syna Aktorki bez wszelkiey Miłości... nierespektuiąc y na Lata iego młode Siekierą y obukiem bić y ranę mu śmiertelną w głowie tąż siekierą zadał w krzyż okrutnie porazył y okaleczył y wszystko ciało ztyranizował z ktorych ran y pobicia tenże Czeladnik a Syn Aktorki zaraz piątego dnia Umarł zkąd się wielka złość y zły Umysł obwinionego pokazał. Przeztoż za takowe Okrucieństwo, y Krwie niewinney rozlania aby obwiniony Jakub Łys iako Zaboyca według Prawa opisanego Śmiercią był Karani Sprawiedliwym Sądem Uznawa. Jednak stosuiąc się do dawnego Zwyczaiu ile w kryminalach zachowuiącego się Sprawę tę iako kryminalną y o Żywot Ludzki Actuiącą się do Zwierzchności Jaśnie Wielmożnego Państwa y większey Uwagi dla lepszey Informatiey Sądu Ninieyszego ze wszystkim Processem Sąd ninieyszy odsyła na ten czas iakowa Declaratio Panska nastąpi Decizia ostatnia stanie. A teraz obwiniony Jakub Łys w tymże Więzieniu Zatrzymany ma być, Termin zaś Deciziey tey Sprawy za obwieszczeniem od Urzędu Stronom iest naznaczony Co iest do Akt ninieyszych Zapisano.
Ex Actis Causarum Officii Advocatialis Crasnicensis extraditum.
Szymon Koscinski Notarius Juratus Crasnicensis.

[Dopisek po aprobacie pańskiej:]
A ponieważ Sąd ninieyszy nieskłaniaiąc się na ferowanie tak Surowego Dekretu przeciwko obwinionemu posyłał tę Sprawę wszystkę do Uwagi y rozsądku Jaśnie Wielmożnego Państwa gdzie stanęła approbatia Dekretu ninieyszego, tedy y teraz Zasiadłszy Sąd ninieyszy powtornie na pomienioną Sprawę stosuiąc się do Declaratiiy Aprobatiey Panskiej z godnemi Votami swemi przywodzi Dekret do Exekucyey aby obwiniony [ciąg dalszy na #601]""",
        "uwagi": "Wpis podpisany przez pisarza przysięgłego Szymona Kościńskiego.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 601,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 303v",
        "data_rok": "1684",
        "data_szczegolowa": "1684",
        "kategoria": "Wyrok śmierci / Egzekucja",
        "osoby_i_podmioty": "Jakub Łys (skazany na ścięcie), Jakub Gruszka (zm.), Maryna Szotkowa (matka)",
        "kwoty_podatki": "Zasługa za 5 lat służby",
        "opis_pozycji": "Ostateczny wyrok śmierci przez ścięcie na Jakubie Łysie z nakazem wykonania egzekucji w tym tygodniu oraz zasądzeniem na rzecz matki zabitego zaległej 5-letniej zasługi po porachowaniu.",
        "transkrypcja": """fol. 303v [1684]

Jakub Łys Ścięty Śmiercią był karani nakazuiąc ktorego Dekretu Exekutia w tym tygodniu ma być, do ktorego dnia Exekuciey zatrzymany ma być obwiniony w tym więzieniu.

Co się tyczy Zasługi Nieboszczyka Zabitego, ktorą Matka iego pretenduie sobie: Za lat pięć ieżeli się to iaśnie pokaże powinna ta zasługa Matce zabitego przez porachowania Mężowi [?]... oddana być ma. Co do Akt iest przyjęto y zapisano.""",
        "uwagi": "Ostatni z zachowanych wyroków śmierci w księdze J21.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 602,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 304r",
        "data_rok": "1685",
        "data_szczegolowa": "12 V 1685",
        "kategoria": "Proces majątkowy / Składki",
        "osoby_i_podmioty": "Jakub Wardęga, Stanisław Nawrocki, Jan Młodowski (wójt)",
        "kwoty_podatki": "26 złp (świnia), 15 złp (koń), 60 złp, 120 złp (konie)",
        "opis_pozycji": "Wznowienie w roku 1685 dawnego procesu Jakuba Wardęgi ze Stanisławem Nawrockim: skarga Wardęgi na gwałtowny sąd, zabraną świnię (26 złp), konia (15 złp) i konie na polu warte 120 złp; odroczenie sprawy przez sąd na 8 dni.",
        "transkrypcja": """fol. 304r [1685]

[Na górze karty dopisek: 1685]
niepłacił według Compromisu za Świnię y Konia y dlatego Konie z pola wyprzągł tedy to źle mowi. Gwałtowny to na mię y nagły Sąd był niewypuszczano mię, a żem mu za Świnię Złotych Dwadzieścia y Sześć położyć musiał, Za Konia Złotych Piętnaście. A że sobie pretendował iakieś nakłady na Złotych Sześcdziesiąt że to snąć co Panu Młodowskiemu dał dla tey Sprawy Tedy po tym naiechawszy na pole, Koni mi parę wziął, ktore przepadły u niego a to w tych nakładach Sam niewiem iakich. Et wnosi że ślepy był moy ieden niebrać mu ich było. Konie to były młode, piękne bo ich znali ludzie dobrze, za ktore miałbym był Złotych Sto dwadzieścia. Uporczywie się tedy y niedużni... nazwany Wardęga broni: z ktorego ia proszę nieodwłoczney Świętey Sprawiedliwości.

Duplicando pozwany wniósł to że ia przy Dekretach Pana Młodowskiego stawaiąc nie o tę Sprawę osądzoną y siła mi to kosztuie na Złotych Kilkadziesiąt, niech mię więcey Sławetny P. Nawrocki nie turbuie.

Sąd tedy Woytowski y Ławniczy Krasnicki niewdaiąc się w Disquisitianem tey Sprawy na dzisieyszy Termin przypadaiącey a Uważaiąc że to Sprawa de Novo emergenti: Jeśli Burmistrz za Składki ktore Exaktorowie de Consensu totius communitatis wybieraią y one na pospólne potrzeby obracaią y temerarios w oddaniu podatkow grabią ma być sądzony y płacić to powinien vel ut hanc causam ad octavam na ktorym Terminie ma oboy Urząd tak radziecki, Woytowski y Ławniczy Krasnicki na tę Sprawę zasięść y conuocowawszy oraz Starszych z Pospolstwa także Woytow Przedmieyskich y dziesiętnikow dla Informatiey iakosz wiadomości tego [ciąg dalszy na #603]""",
        "uwagi": "Ostatnia składka księgi (fol. 304r–305v) pochodzi z maja 1685 r. i dotyczy wznowienia wielkiego sporu Nawrockiego z Wardęgą.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 603,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 304v",
        "data_rok": "1685",
        "data_szczegolowa": "12 V 1685",
        "kategoria": "Proces przed sądem złożonym",
        "osoby_i_podmioty": "Stanisław Nawrocki (rajca dawny), Jakub Wardęga, Dudkowic (egzaktor)",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Posiedzenie sądu złożonego z 12 V 1685 r.: ponowne wniesienie przez Stanisława Nawrockiego sprawy przeciw Jakubowi Wardędze z przedłożeniem inkwizycji egzaktora Dudkowica i zeznań wójtów oraz dziesiętników przedmiejskich.",
        "transkrypcja": """fol. 304v [12 V 1685]

wszystkiego dla lepszego rozsądzenia tey Sprawy, na ten czas quod Juris aequitatis fuerit Decisio stanie. Stronom obiema afformando Terminum peremptorium decrevit. Decreti praesentis Vigore.
Quod Decretum ab Utraque parte susceptum.

Actum coram composito Officio Advocatiali Consulari et Scabinali Crasnicensi Jurato Feria Quarta post Dominicam Jubilate proxima Die Duodecima May Anno Domini 1685.

Na Terminie dzisieyszym ex Reictione przypadaiącym Sławetny Stanisław Nawrocki Rayca Dawny Krasnicki Sprawy ninieyszey Aktor ponowił Sprawę swoię Jakubowi Wardędze, według swoiey Propozycyey Originalney, do Urzędu ninieyszego intentowaną. Et według wspomnioney propozycyey, y dowodow na przeszłym Terminie przeciwko niemu wniesionych nieodwłoczney Sprawiedliwości.
Pozwany oczywiście stanąwszy referował się do swoich także obron Dekretu y Compromisu na przeszłym Terminie allegowanego petens ab impetitione Actoris libertatem.
Actor insuper produkowat Inquisicyey relatią Dudkowica Exaktora na ten czas będącego y innych. Także żądał Sądu aby Woytowie y Dziesiętnicy Przedmieyscy zeznali ktorzy tę świnię szacowali. Tedy ia żadnego konia niebrał. Tego żądał aby niektore Osoby zeznali ktorzy na ten Compromis zasiadali że on nigdy niepozwalał y frysztować go niechciał y iako się to z przymusem stało puszczaiąc tę [ciąg dalszy na #604]""",
        "uwagi": "Data 12 V 1685 r. (środa po niedzieli Jubilate).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 604,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 305r",
        "data_rok": "1685",
        "data_szczegolowa": "12 V 1685",
        "kategoria": "Wyrok sądu złożonego",
        "osoby_i_podmioty": "Stanisław Nawrocki, Jakub Wardęga, Krzysztof Troycak (wójt przedmiejski), Paweł Maciej (wójt przedmiejski), Matyjasz (wójt przedmiejski), Maciej Pilaszkowic (rajca), Paweł Słomkowski (rajca)",
        "kwoty_podatki": "8 złp (składki)",
        "opis_pozycji": "Uzasadnienie dekretu sądu złożonego z 12 V 1685 r.: zeznania wójtów przedmiejskich (Krzysztofa Troycaka, Pawła Macieja i Matyjasza) oraz rajców (Macieja Pilaszkowica i Pawła Słomkowskiego) o zaległych 8 złp składek Wardęgi, jego ucieczce do Dzierzkowic oraz o tym, że konie zabrali żołnierze Ordynata.",
        "transkrypcja": """fol. 305r [12 V 1685]

Sprawę na rozsądek Sądu ninieyszego.
Sąd tedy ninieyszy Woytowski y Ławniczy Krasnicki spolnie z Urzędem Radzieckim conuocowawszy do tey Sprawy y Starszych z Pospolstwa także y Woytow Przedmieyskich y Dziesiętnikow a przesłuchawszy pilnie Skargi Aktora y odpowiedzi Pozwanego y wszelkie kontrowersie Stron obodwoch Allegata et probata pro et contra illata. Także Inquisiciey Relatiey Woytow y Dziesiętnikow y niektorych Osob Urzędowych wiadomych tey Sprawy. Przesłuchawszy y wszystkie circumstancye zrozumiawszy takowy Dekret Uczynił. Ponieważ się to iaśnie pokazuie z Juramentu Exaktorow także z Relaciey Woytow Przedmieyskich Osobnych Krzysztofa Troycaka Pawła Macieia y Matyasza także że Jakub Wardęga Pozwany Został był winien Składek publicznych Złotych 8 gr... jeszcze przed ktorymi do Dzierzkowic uszedł. Swinie zatrzymanych przez Exaktorow w tych Składkach wykupić y odzyskać niechciał ani o nie dbał y te Swinie za Consensem Urzędowym totaxowane były y ciż Exaktorowie one na potrzeby na ten czas gwałtowne mieyskie przedać musieli a Citatus Wardęga przez czas niemały w Dzierzkowicach mieszkaiąc o to milczał y niedbał dopiero upatrzywszy czas sobie sposobny fraudulenter Aktora Stanisława Nawrockiego samże sobie winien będąc niewinnie Terminami y Sądami nienalezytemi aggrawował y iako Relatia Osob ninieyszych Sławetnych Urzędowych Osobliwie Pana Macieia Pilaszkowica Rayce y Pawła Słomkowskiego Podwoyskiego stanęła Że Aktor Stanisław Nawrocki na ten Compromis nie pozwalał protestował się: ciż sami Relatorowie na tenże Compromis niezwalali iako niesłuszny y odeszli. Do tego y to iaśnie pokazało się że koni Aktor Stanisław Nawrocki nigdy nie brał Wardędze: Ale żołnierze na ten czas Jaśnie Wielmożnego Pana Ordynata na ten czas y innym pobrali y te konie Pospolstwo tak Wardędze iako y Pyrzchowi [?] zapłaciło [ciąg dalszy na #605]""",
        "uwagi": "Cenna wzmianka o żołnierzach Ordynata Zamoyskiego zabierających konie mieszczanom i przedmieszczanom.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 605,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 305v",
        "data_rok": "1685",
        "data_szczegolowa": "12 V 1685",
        "kategoria": "Wyrok sądu złożonego",
        "osoby_i_podmioty": "Jakub Wardęga, Stanisław Nawrocki, Wojciech Zaleski [Zatorski?], Jan Młodowski (wójt)",
        "kwoty_podatki": "26 złp (świnia), 15 złp (koń), 70 złp (konie)",
        "opis_pozycji": "Zakończenie dekretu z 12 V 1685 r. i całej części rękopiśmiennej księgi J21: skasowanie kompromisu i nakaz zwrotu przez Jakuba Wardęgę na rzecz Stanisława Nawrockiego kwot 26 złp, 15 złp oraz 70 złp za konie wraz z karami sądowymi.",
        "transkrypcja": """fol. 305v [12 V 1685]

y iusz to temu lat kilkanaście minęło. Tedy Sąd zważywszy oczywiste słowa y porządek prawny... a stosuiąc się do przywileiow J. P. Jaśnie Wielmożnego Pana Naszego Miłościwego między tymże Wardęgą a Woyciechem Zaleskim [Zatorskim?]... przy nas w wszelkich takichże naganionych Sądach Pana Młodowskiego on skasował aby za tę świnię Wardęga nie słusznie zabraną płacił nakazał. Przez tedy wszystkich Racyi y dowodow Urząd ninieyszy winnych bydz tegoż Wardęgę naznaczył aby Pozwany Wardęga Aktorowi cokolwiek od niego za gwałtownym y nienależnym Sądem odebrał to iest Złotych dwadzieścia y Sześć za świnię y za Konia Złotych piętnaście oddał. Z osobna za Konie gwałtownie przez Pozwanego na polu Aktorowi w iakieyś nakładach wzięte ktore sobie Aktor szacuie Złotych Sto, ten Sąd reducendo ad taxam y stosuiąc się do Relacyey y Informacyey Osob wiary godnych ktorzy te Konie znali, za nie Pozwany Wardęga Aktorowi Nawrockiemu Złotych Siedmdziesiąt oddać nakazuie. Z osobna za Koszty, omieszkania, prace y nakłady od wzjęcia koni bez te czasy poniesione... Aktorowi złożyć...
[Koniec rękopisu Jednostki 21; dalsze wiersze na dole karty mocno przetarte]""",
        "uwagi": "Ostatnia zapisana karta księgi J21 (fol. 305v).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 606,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "Metryka końcowa",
        "data_rok": "1959",
        "data_szczegolowa": "4 XI 1959",
        "kategoria": "Metryka archiwalna",
        "osoby_i_podmioty": "Wojewódzkie Archiwum Państwowe w Lublinie",
        "kwoty_podatki": "Brak",
        "opis_pozycji": "Karta metryki końcowej mikrofilmu nr 110402 wykonanego 4 XI 1959 r. w Laboratorium Mikrofilmowym Archiwum Dokumentacji Mechanicznej dla tomu 10 Akt Miasta Kraśnika.",
        "transkrypcja": """WOJEWÓDZKIE
ARCHIWUM PAŃSTWOWE
LUBLIN

AKTA MIASTA: KRAŚNIKA
NR TOMU 10
NR MIKROFILMU 110402

LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ
Koniec

DN. 4 M-C 11 ROK 1959 r.""",
        "uwagi": "Zakończenie mikrofilmu Jednostki 21 (606/606 skanów).",
        "link_swa": SWA_LINK
    }
]

existing_ids = {s["nr_skanu"] for s in main_data}
for rec in new_records:
    assert rec["nr_skanu"] not in existing_ids, f"Duplikat skanu {rec['nr_skanu']}"
    main_data.append(rec)

main_data.sort(key=lambda x: x["nr_skanu"])
assert len(main_data) == 606, f"Oczekiwano 606 skanow, jest {len(main_data)}"

with open("main_data_j21_part24.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part24.json: {len(main_data)} skanow.")
