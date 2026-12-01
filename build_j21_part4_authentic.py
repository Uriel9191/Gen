# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part3.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 75, f"Oczekiwano 75 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (76, "fol. 36v (28v / 36v)", "1672",
     "Wizja szkody J. Sascewicza przeciw K. Baszkowskiemu o zajęcie koni; dekret S. Nawrocki vs M. Bielaszkowic (wyznaczenie kompromisarzów)",
     "Jan Sascewicz [Sascewic?], Kazimierz Baszkowski [Baszkowic?], Wojciech Kurowicz, Paweł Czarowicz [Szarowicz?], Stanisław Nawrocki, Matyjasz Bielaszkowic",
     "13 gr",
     "Urządowa wizja szkody i protestacja Jana Sascewicza przedmieszczanina kraśnickiego przeciw Kazimierzowi Baszkowskiemu o bezprawne zajęcie i przetrzymywanie koni (deputowani ławnicy Wojciech Kurowicz i Paweł Czarowicz [Szarowicz?]); sesja 8 III 1672 r.: dekret w sprawie Stanisława Nawrockiego przeciw Matyjaszowi Bielaszkowicowi nakazujący wyznaczenie po dwóch kompromisarzów do ostatecznej ugody.",
     """[fol. 36v]
Visio damni officiosa ex instantia Ioannis Sascewicz [Sascewic?] cum protestatione contra Casimirum Baszkowski [Baszkowic?].
Przyszedłszy do Urzędu ninieyszego Woyta y Ławn[ików] Przysięgłych Krasn[ickich] Slawny Jan Sascewicz Przedm[ieszczanin] Krasn[icki] oświadczył się dworowi swemu P[anu] Kazimierzowi Baszkowskiemu Mieszcz[aninowi] Krasn[ickiemu], iż mu konie zaiąwszy iuz to dzień trzeci w swoim ogied [ogrodzie?] niedzę [nędzy?] y pomorzywszy, y konie niesłusznie, bo żadney na te konie miał co wypisać, y lubo mu Sąd nakazał Koniów puscić z ludzi do Szkody wziąwszy pomarkowawszy, tedy ani Koni na Kontempt Sądu wypuscić y wypuścić nie chce, ani do widzenia tey szkody poniechać. Biorąc to wszytko za porę, a na szkodę wielką protestuta. A dla lepszey Verificatiey, że mu niesłusznie te konie zaiął, żądał Visiey na te szkodę tego dnia: na ktorego affectatią deputowani byli Slawetni Woyciech Kurowicz y Paweł Czarowicz [Szarowicz?] Ławn[icy] Krasniccy.

Actum coram Iudicio Advocati Feria 6ta ipso die 8 Martii [lub S. Martii / ad Nives Festo?] 1672.
Inter Fam[atum] Stanislaum Nawrocki actorem et Hon[estum] Matziam Bielaszkowic Citatum.
Ponieważ to deductum est Iudicio, iż według Dekretu między stronami sub Actu F[eria] 4ta post Festum S. Ioannis in anno prox[ime] pr[aeterito] A[nno] 1671 ferowanego nie stawał dostateczny Compromis y żadna satisfactia tey [sprawie?] nie iest y in obsequendo p[rae]fato Decreto nakazuie: aby dnia Jutrzeyszego rano zaciągnęli sobie po dwu Compromissarzow rozdaiąc strony, ktorzy cokolwiek wynaydą na tey stronie powinni przestać y dość uczynić pod Winami na..."""),

    (77, "fol. 37r (29 / 37)", "1672",
     "Dokończenie dekretu Nawrockiego (13 gr); dekret W. Kordaczka vs P. Madyj; obdukcja M. Sopelki",
     "Stanisław Nawrocki, Matyjasz Bielaszkowic, Wojciech Kordaczek [Kordaszek?], Piotr Madyj [Madey?], Marcin Sopelka, Jan Janowskowic [Janaszkowicz?] (wójt)",
     "13 gr",
     "Dokończenie dekretu w sprawie Nawrockiego vs Bielaszkowic (wpis 13 groszy dla wójta na szkołę); uwolnienie pozwanego Piotra Madyja [Madey?] w sporze z Wojciechem Kordaczkiem [Kordaszkiem?]; tytuł obdukcji Marcina Sopelki z ramienia wójta kraśnickiego z 1672 r. (reszta karty pusta).",
     """[fol. 37r]
[...] takie zawłoke powinni y oddanych [zł 2?] w r... Woyta na tey szkole groszy 13 y takey sprawie... [Coram et off[ici]um Susy].

Inter Albertum Kordaczek [Kordaszek?] actorem et Petrum Madyj [Madey?] Citt[atum].
Na terminie dzisieyszym stanąwszy oblicznie pozwany słuchał opowiedzi y pretensiey swoiey, prosiey wykonania według Dekretu ferowanego. Jako Wola N... nie pubiał gouernać, ani za... ani Dzieci... ani żadna rdzawa rzecz... niemasz to... Końca przysięgę dopuscił. Alter pozwany proinde ab impetitione Actoris liber pronunciatur... [coram et atum].

Obductio Martini Sopelka.
Z ramienia Sław[etnego] P. Woyta Janowskowica [Janaszkowicza?] Wyżey Sędz[i]e... Krasnic[ki] 1672."""),

    (78, "fol. 37v (29v / 37v)", "1672",
     "Sesja przed św. Marcinem/Maciejem 1672 r.: J. Szedzibachowicz vs Kowalik o kurę; zeznania S. Karczczyka i K. Saczka przeciw M. Sopelce (kradzież butów na jarmarkach)",
     "Jan Szedzibachowicz [Szedzibachorem?], Kowalik [Kowalek?], Marcin Sopelka, Sebastian Karczczyk [Kaszczyk?] (cechmistrz), Łukasz Błażek [Błażej?] Kołodziejczyk, Kasper Saczek [Sacek?], Wronka (z Wielkiego)",
     "3 pary butów",
     "Sesja sądowa przed św. Marcinem/Maciejem 1672 r.: dylacja na świadków w sprawie Jana Szedzibachowicza przeciw Kowalikowi o zabranie kury; zeznania pod przysięgą cechmistrza Sebastiana Karczczyka [Kaszczyka?] oraz przedmieszczanina Kaspra Saczka [Sacka?] przeciw Marcinowi Sopelce o kradzież trzech par butów z wozu Łukasza Błażeja Kołodziejczyka na jarmarku w Bychawie oraz kradzież u Żyda w kościele, skąd go Żydówka odbiła.",
     """[fol. 37v]
1672. Actum F[e]ria 2da ante Festum S. Martini Episcopi [lub Matthiae?].
Inter Ioannem Szedzibachowicz [Szedzibachorem?] actorem et Kowalika [Kowalka?] Citatum.
Pozwany powinien nieznany aby miał Kurę Aktorowi wziąć. Panowie Aktor zas zabierał a nie świadki Sąd ma go... pozwala dylatiey do Sądow na stawienie Swiadectwa, na ten czas decisa sia stanie y o nieboszczowanie terazniejsze... [peremptorium Suscep].

Testimonium ex p[ro]duct[ione] in... contra Martinum Sopelka.
1mus [Testis] Sebastianus Karczczyk [Kaszczyk?] Cechm[istrz?] aburaty sub iuramento zeznawa... że temu lat dwie, siedzałem na Jarmark z botami z Łukaszem Błażkiem [Błażejem?] Kołodzieyczykiem, iedał też za nami Marcin Sopelka wieczorem, tam zgoła niepostrzegłszy iako z Woza wykradł trzy pary botow, ktore boty nalezliśmy u niego w Wozie, o co go P. Błażey uderzył Obuchem, a boty od niego wziął iako swoie. Co iest zapisano.
2dus Testis Sław[etny] Kasper Saczek [Sacek?] Przedmieszcz[anin] Krasn[icki] przysięgły pod przysięgą zeznał, że to może być lat trzy na S. Bartłomiey święto w Bychawie na Jarmarku, zginęły dwie od Woza Wronce [Wronie?] z Wielkiego [B...], 2 boty..., ukradł był te sław[ny] Sopelka y pobił go o te dla... bili się o to chłopi, ktorzy tam byli, y tegoż też wiedza że tenże Sopelka w Kościele [w Kościele bożym?] u Żyda, ale tego Żydowka z ręku odbiła, nie wziął im tam na ten czas. [Suscep]."""),

    (79, "fol. 38r (30 / 38)", "1672",
     "Wyrok J. Szedzibachowicz vs Kowalek; płótno na kaplicę różańcową; zawieszenie sądów z powodu uciążliwości żołnierskich; Moszko Żyd vs G. Wolak",
     "Jan Szedzibachowicz [Szedzibachorem?], Kowalek [Kowalik?], Kędraski [Kędra?], Moszko (Żyd), Grzegorz Wolak, Wawrzyniec Zając",
     "2 złp",
     "Wyrok nakazujący przysięgę w sprawie Jana Szedzibachowicza przeciw Kowalkowi o kurę, paciorki i wożenie siana; nakaz oddania płótna na kaplicę różańcową (Przełożony Różańca vs Kędraski); zapiska o zawieszeniu sądów z powodu codziennych uciążliwości ze strony żołnierzy (ob quotidianas incommodas a militibus); sesja przed św. Tomaszem Apostołem: wyrok w sprawie Żyda Moszka przeciw Grzegorzowi Wolakowi o 2 złp długu za pożyczony garnek (wzmiankowany Wawrzyniec Zając).",
     """[fol. 38r]
Inter Ioannem Szedzibachorem [Szedzibachowicz?] actorem et Kowalka Citatum.
Terminus hodierno ex vi dillationis incidentis Deto iniunctas. Aby pozwany przysięgł że nie wziął ani Kura Aktorowego nie brał, ani Paciorkow, y w porządku liber pronunciabitur. Co się tycze Konopczy, że iey Siano woził Aktor Sąd nakazał Koniowi Aktorowi za ten groszy... Czerwone, ktore wziął pozwany za woz... a... Sąd w badawstwie... [Suscep].

Inter Praes[idem?]... Rosarum actorem et Kędra... [Kędraski?] Citatum.
Sąd nakazał aby Płotno na Kap[licę?] dwie według ostatniey Woli Małżonki swey dał, aż na Boże... [Suscep].

Causae et Actiones Vacabantur ob quotidianas incommodas a militibus.

Actum F[e]ria 2da ante Festum S. Thomae Ap[osto]li p[ro]x[im]a.
Inter Moszko Iudaeum actorem et Gregorium Wolak Citatum.
Iż pozwany nie był sam na ten czas kiedy Kotas pożyczała Małżonka iego, zaciągował y Wawrzyniec Zaiąc, przed Sądem zeznał na się. Iż się pozwany nie podeymował Panowi Żydowi płacić, tylko Aktorowi, tedy Sąd nakazał przysięgą... tego Garca, ktory Aktorowi pożyczył pod czas Kiermasza [?] Wolak pozwanego... Żydowi powinien pozwany Aktorowi zapłacić zł dwa mięszego [mniejszego?], pod Winą y nieosiągniem zakładami. [Suscep]."""),

    (80, "fol. 38v (30v / 38v)", "1672",
     "Sz. Więzikowic vs M. Starybracik, M. Stadnicki i Bartoszek (szkoda w zbożu przez bydło sąsiadów)",
     "Szymon Więzikowic, Marcin Starybracik [Starybrat?], Marcin Stadnicki, Bartoszek, Kazimierz, Tokarz [Pokrzew?], Makiewski",
     "-",
     "Dylacja oraz dekret z piątku po św. Tomaszu Apostole w procesie Szymona Więzikowica przeciw Marcinowi Starybracikowi, Marcinowi Stadnickiemu, Bartoszkowi i wszystkim sąsiadom (od Tokarzów aż do Makiewskiego) o szkodę w zbożu poczynioną przez bydło, nakazujący wspólną ugodę przy udziale dwóch ławników z wizji lokalnej.",
     """[fol. 38v]
Inter H[onestum] Simonem Więzikowic actorem et Martinum Starybracik [Starybrat?] Citatum.
Dnia iednego iest ukrainie pozwany... dillatione do Piątku bliskiego przyisłego, na przypozwanie tych, ktorzy Aktorowi szkodę w Zbożu poczynili nie tracąc... [Suscep].

Actum F[e]ria 6ta post Festum S. Thomae Ap[osto]li.
Inter Simonem Więzikowic Actorem et Martinum Starybracik, et Martinum Stadnicki, et Bartoszek, aliosq[ue] Citatos Vicinos omnes.
Na ninieyszey sprawie... strony iedna y druga wyznawszy: Ponieważ iasna iest szkoda tak w Zbożu iako y w Zbożu Aktora poczyniona, a to wszystko przez bydło pozwaney, czego się sami nie prą. Stosuiąc się do słuszney iusticiey, nakazał Dekretem, aby wespół zeszedszy z sobą dali Bog święta, widząc P. Kazimierza, aby pogodzili Aktora o szkodę w Zbożu uczynioną, przy bytności tych dwuch PPn. Ławnikow ktorzy na Visią tey szkody wychodzili y widzieli iey, a luboby ktory na termin do tego pogodzenia Aktora nie stawił się Sąmsiad począwszy od Tokarzow [Pokrzew?] aż do Makiewskiego, tedy cokolwiek na niego włożą, tedy to powinien corriger y Aktorowi dość uczynić pod Winą y Warunkiem. Ktory dekret zapisany iest y przyjęty."""),

    (81, "fol. 39r (31 / 39)", "1672",
     "Proces o podpalenie: Ch. Sado vs Agnieszka z Wiśniówki / Łazenkowska (wyrok śmierci przez ścięcie i spalenie na stosie); M. Sitarski vs T. Paichowic; A. Tokarz",
     "Chryzostom [Krzysztof] Sado [Sadowski?], Agnieszka Łazenkowska z Wiśniówki [z Korony?], Jan Balaj, Marcin Sitarski, Tomasz Paichowic, Dorota Okropowczanka [Okropowa?], Wojciech Tokarz",
     "-",
     "Sesja sądu wójtowsko-ławniczego w Kraśniku 1672 r.: dylacja w sprawie Marcina Sitarskiego przeciw Tomaszowi Paichowicowi, dylacje Doroty Okropowej oraz Wojciecha Tokarza (o czapeczki fioletową i zieloną), przysięga Tomasza Paichowica; sesja ze środy po niedzieli Septuagesima 1672 r.: wyrok gardłowy w procesie Chryzostoma [Krzysztofa] Sado przeciw Agnieszce z Wiśniówki [Łazenkowskiej] o umyślne podpalenie całego domu (zeznającej namowę Jana Balaja) — skazana na ścięcie mieczem i spalenie ciała na stosie (capite plectatur et post in rogo igne concremetur).",
     """[fol. 39r]
1672. Actum Crasnicy coram Iudicio Advocat[i] et Scabinorum Rasnicen[sium] praesentibus Spectabilibus ac...
Inter Martinum [lub Machnam?] Sitarski Actorem... Proconsules et Thomam Paichowic [Paychowicz?] Citt[atum].
In termino hodierno ad iustum standum in die hodierna incidente ex promissione et Actor protulit Dilationem producendi testes... [Suscep].

Diligentia Dorotheae Okropowczanka [Okropowa?] cum assistentia Patroni vel tutoris.
Ex Off[ici]o et Actu prou[t] suae... Dorothea Okropowa iuxta opowiedzenie... [Suscep].

Diligentia Alberti Tokarz et Consortis eius.
In termino hodierno ex Decreto ad iustum standum assignato coram Off[ici]o praesenti Advo[cati] et Scabinali comparuerunt... zeznał gotow sprawie Actorom... strony Czapeczki Fioletowey y Zieloney... [Suscep].

Iuramentum Hon[esti] Thomae Paichowic.
In termino hodierno ex Decreto praesenti in cuius hodierni nakazey Terminie...

Actum Crasnicy cora[m] Iudicio Advocat[i] et Scabinali Rasnicen[si] Feria 4ta post Dominicam Septuagesima[m] proxima Anno Dni 1672.
Inter Fam[atum] Crisostomu[m] Szado [Sado / Sadowski?] Actorem et Agnetem de Wiszniowka [Korona?] Inculpatam.
In termino hodierno ex limitatione adveniendi atq[ue] sprawie y oskarżeniu ex incendii Actoris per Inculpatam: Actor powtarzał z żalem swoy, ktory srogiey straty... przez nią z gaiowey y sorio prosił o S. Sprawiedliwość, że tak zapaliła cały ze wszytkim dom y go... iakoz iako y iey sprawie pokazał się na obwinioney takze teraz nie oboie... prosił o S. Sprawiedliwość. Iudicium vero compositum Advocat[i] et Scab[inorum] Iudicii Rasn[icensis] auditis allegationibus et probatis partium, że... na pierwszym terminie takze ze stara sama z siebie ten uczynek oznaymiła... in facie Iudicii, fassa est że ex suggestione Ioannis Balai [Balaia?] fecit... Iudicium praesens compositum Advocat[i] et Scab[inorum] Crasn[icensium] uważywszy okrucieństwo... nakazało na gardło: ...capite plectatur, et post in rogo igne concremetur."""),

    (82, "fol. 39v (31v / 39v)", "1672",
     "Zatwierdzenie wyroku przez Sąd Komisarski Księcia; egzekucja i ostatnie zeznania (confessata) Agnieszki Łazenkowskiej na Koronie",
     "Agnieszka Łazenkowska [Łazękowska?] z Korony, Krzysztof Sado, Jan Balaj, Prokonsul kraśnicki, Wójt kraśnicki",
     "-",
     "Dekret Sądu Komisarskiego Najjaśniejszego Księcia zatwierdzający wyrok śmierci (ścięcie i spalenie) na Agnieszkę Łazenkowską za podpalenie domu Krzysztofa Sado i nakazujący przesłuchanie jej na miejscu kaźni w sprawie wspólnictwa Jana Balaja; sesja z piątku przed niedzielą Sexagesima 1672 r. w obecności burmistrza: ostateczne zeznanie skazanej (confessata) przed ścięciem na Koronie, potwierdzające namowę i groźby ze strony Jana Balaja.",
     """[fol. 39v]
Iudicium Commissionale Serenissimi Ducis in Urzędow [lub Crasnicy?]...
Dno nobili Serenissimo... ex parte inquisitionis... pro Scorta Inculpata Agnete Łazenkowska [Łazękowska?] incendii Domus et bonis, in ea iudicio... pro acceptione totius... Actoris ex Sadowo suburbano... propter Contemptum... quoniam latuit ex... ante Iudicium... Confessata eius, incendii praefati Rea et convicta est: Ideo in tam gravi crimine poena quoq[ue] talis criminibus... prout consuetudine demerita nempe ut igne cremetur adiudicat; ea tamen ex fragilitate sexus et conditione nominando iuxta personas condescendendo Serenissimo commiseratione petit, ut ante supplicium capite plectatur, et post in rogum igne comburendum corpus eius imponatur. Quoniam vero eadem Inculpata firmiter et ante et in ipso Iudicio asseruit, se ad tantum Crimen per quendam Ioannem Balai sive malevolum... factis et cohortationibus condemnatum, inductam et precibus et pollicitis fuisse; ideo ante decollationem praefatae Agnetis inculpatae Officium cum Advocato et Scabinis... inquirere exeat in ipso loco supplicii iuxta assertionem suam praedictam, de inductione ad incendium per Balai revocaret an non, quae in morte sua confirmata assertione, edicto Balaj... ex Civitate si aliquando copia eius haberi poterit, ut perpetuo infamem capiendam esse, et executionem... decrevit; pro executione vero eius Decreti contra Agnetem ad Officium Advocatiale remittit Iudicium.

Actum Crasnicy cora[m] Off[ici]o Advocat[i] et Scab[inorum] Iur[atorum] Crasn[icensium] in praesentia Spectabilis ac Famati Proconsulis Rasn[icensis] videlicet Iudicio ordinario necessario et legitime bannito Feria 6ta ante Dominicam Sexagesimam proxima Anno Dni 1672.
In termino hodierno ad executionem Decreti ut die hodierno incidentis et proponentis Agnetis Łazenkowska na Koronie inculpatae ratione incendii Actoris Hon[esti] Christophori Sado anteoff[ici]i Crasnicensis qui p[rae]s[e]ns coram Iudicio praesenti composito Advocatiali et Scabinali Crasn. comparens...
In termino hodierno ad executionem Decreti... pytana była ad Officium... zeznała... o tymże Balaju... że ten Balaj namawiał i karał, aby dom zapaliła... zeznała... in facie Officii compositi banniti confessa est."""),

    (83, "fol. 40r (32 / 40)", "1672",
     "Relacja wykonania wyroku na A. Łazenkowskiej; sesja 1672 r.: B. Kołodziejczyk vs Paweł tkacz (piwo); J. Czałowski vs B. Grudzień i J. Zięba; B. Grudzień vs W. Szafankowic i J. Strzelecki",
     "Agnieszka Łazenkowska, Błażej Kołodziejczyk, Maryna karczmarka, Paweł (tkacz), Anna (żona Pawła), Jan Czałowski, Bartłomiej Grudzień, Jan Zięba, Wojciech Szafankowic, Jan Strzelecki [Strzelewski?], Szafan (burmistrz)",
     "-",
     "Relacja ławników o realnym wykonaniu wyroku śmierci na Agnieszce Łazenkowskiej; sesja ze środy po III niedzieli Wielkiego Postu 1672 r.: zeznanie karczmarki Maryny w sprawie Błażeja Kołodziejczyka o piwo (dylacja z Pawłem tkaczem i żoną Anną), protestacja i dylacja Jana Czałowskiego przeciw Bartłomiejowi Grudniowi i Janowi Ziębie; sesja z piątku przed niedzielą Laetare 1672 r.: skarga Bartosza Grudnia przeciw Wojciechowi Szafankowicowi i Janowi Strzeleckiemu o pobicie (wzmiankowany Szafan burmistrz).",
     """[fol. 40r]
[...] ad Decretum... Serenissimi Ducis... ad executionem demandat[um]...
Iam rea executioni demandata ad executionem exequendam Dni Scabini qui rebus a loco supplicii... plene Decretum contra ream latum executum esse realiter relatione consubstantiali ad Officium est relata. Quod annotatum et solidatum.

Actum Feria 4ta post Dnicam tertiam Quadragesimae prox[ima] Anno 1672.
Testimonium pro parte Fam[ati] Blasii Kołodziey ratione cereuisii et sueto ablatis.
1ma [Testis] Maryna karczmarka ad instantiam Fam. Blasii Kołodz. Scab[ini] Crasn. officiose agitata et examinata... zeznała jako w Błażejowej karczmie tego piwa nie toczyła ani dolewała... Susceptum et solidatum.
Inter Blasium Kołodziey actorem et Paulum textorem cum Anna consorte sua cittatos. Dilatio.
Fam[atus] Ioannes Czałowski protest[atur] contra Barthol[omaeum] Grudzień et Ioannem Zięba [lis suo?].
Item Ioannes Czałowski actorem et Bartos[ium] Grudzień ac Ioannem Zięba citatos. Dilatio.

Actum Feria 6ta ante Dnicam Laetare Quadragesimalem prox[ima] Anno 1672.
Inter Bartos[ium] Grudzień Act[orem] et Albertum Szafankowic [Szafankowicz?] ac Ioannem Strzelecki [Strzelewski?] citatos.
In causa et actione... Aktor skarżył się o pobicie na osobie swoiey przez pozwanego... Szafan Burmistrz na ten czas... Dilatio ad producendum testes."""),

    (84, "fol. 40v (32v / 40v)", "1672",
     "Zeznania A. Gorajskiego o bójce u J. Strzelewskiego; M. Chaja vs T. Paichowic (18 złp) i P. Kołodziej (30 złp); Kalik vs A. Peruk; B. Kołodziej vs P. tkacz; P. Czarowicz vs G. Czobernik",
     "Jan Strzelewski [Strzelecki?], Aleksander Gorajski [Goraiski?], Maciej, Bartosz Balcerowic [Balcerek?], Kazimierz, Organista, Wójtowa, Marek Chaja (Żyd), Tomasz Paichowic, Kalik [Kalis?], Adam Peruk [Peruck?], Błażej Kołodziej, Paweł (tkacz), Anna, Piotr Kołodziej, Paweł Czarowicz [Szarowicz?], Grzegorz Czobernik [Czołownik?]",
     "18 złp, 15 złp, 3 złp, 5 złp, 2 złp, 30 złp, 20 złp, 8 złp, 7 złp",
     "Zeznanie Aleksandra Gorajskiego w sprawie pobicia u Jana Strzelewskiego (szczegółowy opis bójki w sieni i izbie z udziałem Bartosza Balcerka, Macieja, Kaźmierza, Organisty i Wójtowej); pięć wyroków pieniężnych: Żyd Marek Chaja vs Tomasz Paichowic (o 18 złp, do spłaty 3 złp), Kalik vs Adam Peruk (o 5 złp za tatarak, do zapłaty 2 złp), Błażej Kołodziej vs Paweł tkacz i Anna, Marek Chaja vs Piotr Kołodziej (o 30 złp, do spłaty 20 złp), Paweł Czarowicz vs Grzegorz Czobernik (o 8 złp za piwo, do zapłaty 7 złp).",
     """[fol. 40v]
Testimonium pro parte Ioannis Strzelewski ratione verberionis.
Hon[estus] Alexan[der] Gorajski [Goraiski?] testis... zeznał że będąc w domu u Strzelewskiego, gdy przyszli Maciej i Bartosz Balcerowic [Balcerek?], z Kaźmierzem y P. Organistą, wszczęła się zwada w sieni i izbie przy P. Wójtowej, gdzie bili się kijami i żerdziami [...] Susceptum et conotatum.

Inter Marek Chaia [Chaja?] actorem et Thomam Paichowic Citt[atum].
Na terminie dzisieyszym... o dług złp 18, po odliczeniu złp 15 pozostaje złp 3, Sąd nakazał oddać intra triduum.

Inter Kalik [Kalis?] actorem et Adamum Peruk [Peruck?] Citt[atum].
Skarżył się aktor na pozwanego o złp 5 za tatarak [zł 2?]... Sąd nakazał oddać złp 2 intra triduum.

Inter H[onestum] Blasium Kołodziey actorem et Paulum textorem et Annam consortem eius citatos.
In termino hodierno ex dilatione... o beczkę piwa i szklenicę... Susceptum et solidatum.

Inter Marek Chaia [Chaja?] Actorem et Petrum Kołodziey Citt[atum].
Skarżył się aktor na pozwanego o złp 30 pożyczone od lat na winnicę... Sąd nakazał oddać złp 20.

Inter Paulum Szarowicz [Czarowicz?] Actorem et Gregorium Czobernik [Czołownik?] Citt[atum].
Skarżył się aktor o złp 8 za piwo... Sąd nakazał zapłacić złp 7."""),

    (85, "fol. 41r (33 / 41)", "1672",
     "Sesja po niedzieli Laetare 1672 r.: zeznania M. Borzuchowskiego, K. Kocińskiego i J. Żorówki o bójce u P. Organisty i B. Szafankowica",
     "Baltazar Szafankowic, Jan Strzelewski, Marcin Borzuchowski [Boruchowski?], Kazimierz Kociński, Paweł Kociński, Jan Szczurkowic, Balcerowski, Matys Zieliński, Jakub Żorówka [Zorowka?], Paweł Żorówka",
     "-",
     "Sesja sądu wójtowsko-ławniczego z poniedziałku po niedzieli Laetare 1672 r.: trzy obszerne zeznania świadków (Marcin Borzuchowski, młodzieniec Kazimierz syn Pawła Kocińskiego oraz Jakub syn Pawła Żorówki) na rzecz Baltazara Szafankowica i Jana Strzelewskiego w sprawie głośnej bójki pod domem Organisty i Matysa Zielińskiego po pogrzebie u Balcerowskiego, z udziałem Jana Szczurkowica i Balcera.",
     """[fol. 41r]
Actum cora[m] Off[ici]o Advocat[i] et Scabinali Crasn[icensi] Feria 2da post Dominicam Laetare Quadragesimalem proxima Anno D. 1672.
Testimonium pro parte Balthasari Szafankowic et Ioannis Strzelewski Crasnicensis ratione verberum.
1mus Martinus Borzuchowski [Boruchowski?]... zeznał, że gdy szli Balthasar Szafankowic, Jan Strzelewski, Balcer i Jan Szczurkowic przez ulicę, wszczęła się zwada i bójka [...] Susceptum et conotatum.
2dus Ingenuus adolescens Casimirus Hon[esti] Pauli Kociński filius... zeznał, że byli na pogrzebie u P. Balcerowskiego z Szczurkowicami, potem przyszli Balcer Szafankowic i Szczurkowic, aż przyszło do zwady przy drzwiach u P. Organisty i Matysa Zielińskiego [...] Susceptum et solidatum.
3tius Testis Iacobus filius Pauli Żorówki [Zorowki?]... zeznał o bójce pod domem P. Organisty i Szczurkowica, jak Balcer i Kaźmierz się szarpali [...] Susceptum et conotatum."""),

    (86, "fol. 41v (33v / 41v)", "1672",
     "Relacja rajcy M. Dubińskiego dla B. Szafankowica oraz zeznanie W. Zielenki dla J. Strzelewskiego w sprawie bójki u Wójta",
     "Mikołaj Dubiński [Dubitowski?] (rajca), Baltazar Szafankowic, Bartosz Grudzień, Paichowic (syn), Wójt, Organista [Jan Strzelewski], Wojciech Zielenka [Zielonka?]",
     "-",
     "Relacja rajcy Mikołaja Dubińskiego [Dubitowskiego?] na rzecz Baltazara Szafankowica o nocnym zajściu i kłótni z Bartoszem Grudniem, synem Paichowica i Organistą w domu Wójta; zeznanie przysięgłego Wojciecha Zielenki [Zielonki?] dla organisty Jana Strzelewskiego o powrocie do miasta i starciu z synami Bartoszowymi.",
     """[fol. 41v]
Relatio Famati Nicolai Dubiński [Dubitowski?] Consulis ex p[ar]te Balthasaris Szafankowic.
Gdyż źle miał odmawiać z P. Bartoszem Grudniem, poszedł też P. Balcer Szafankowic, aby drogę skrócił, y był w tym Aktorze... Zaprosił z sobą syna Paichowica w dom P. Woyta na powidzenie... Potym w nocy przyszli P. Balcer z P. Organistą wesele do nas, y zaraz dawali nam okazya zwady... P. Organista uderzył... rzekł do mnie: zatniy ciało Syn Paichowicow... Pobiegł P. Balcer z Obuchem me bił y daley nie bił.

Testimonium pro parte Ioannis Strzelewski Organ[istae].
Albertus Zielenka [Zielonka?] iuratus ad Off[iciu]m pr[aese]ns... zeznał, że gdy się wracał z P. Balcerem do miasta... Panowie P. Balcer prosił abysmy z nim wrócili... przyszliśmy do P. Wójta, gdzie byli Synowie Bartoszowi... tylko Syna Barc[a] ktory trzymał za rąbki uciekaiąc... [Susceptum]."""),

    (87, "fol. 42r (34 / 42)", "1672",
     "Zeznania S. Łapickiego, Jana i K. Wieliczki dla B. Grudnia o cięciu szablą i biciu kijem; A. Peruk vs H. Kozulicha; P. Gmarowicz vs T. Taiczyk; zeznanie Z. Piotruszyny",
     "Bartłomiej Grudzień, Stanisław Łapicki [Łapiński?], Katarzyna Wieliczka, Baltazar Szafankowic, Jan Strzelewski (organista), Adam Peruk, Jadwiga Kozulicha [Kozulowa?], Tomasz Paichowic, Maciej Dudzica, Paweł Gmarowicz, Tomasz Taiczyk, Zofia Piotruszyna, Szczurkowic",
     "-",
     "Trzy zeznania świadków dla Bartłomieja Grudnia (Stanisław Łapicki lat ok. 18, świadek Jan oraz służebnica Wójtowej Katarzyna Wieliczka) o napaści Baltazara Szafankowica z szablą i Organisty z kijem brzozowym na syna Bartosza; wyrok w sprawie Adama Peruka przeciw Jadwidze Kozulisze o wybite okno i obelgi; kontumacje Tomasza Paichowica i Pawła Gmarowica; sesja przed Narodzeniem NMP: zeznanie wdowy Zofii Piotruszyny o bójce u P. Wójtowej.",
     """[fol. 42r]
Testimonium pro parte Bartholomaei Grudzień Civis Crasnicen[sis] ratione verberationis filii sui.
1mus [Testis] Ingenuus Stanislaus Łapicki [Łapiński?]... habens annos competentes plus minus annos 18... opisuje zajście pod domem Wójtowej, bójkę, w której P. Balcer ciął szablą, P. Organista bił kijem brzozowym, syn Bartosza oberwał.
2dus Testis [Jan]... zeznał: potwierdza bójkę, w której P. Balcer uderzył obuszkiem, potem uciekali.
3tius Testis Catharina Wieliczka pospolita służebnica Paniey Woytowey... zeznała jako naoczna służebnica o wtargnięciu P. Balcera z synem i P. Organisty z szablą i kijem.

Inter Adamum Peruk Actorem et Hedvigim Kozulicha [Kozulowa?] Citt[atam].
O wybite okno i słowne obelgi... Sąd nakazał przeprosić i pokryć koszty.

Contumax Thomas Paichowic ex p[ar]te Mathei Dudzi[ca?].
Inter Cromotore[m] Smi. Rosarii Famatum Paulum Gmarowicz Actorem et Thomam Taiczik [Taiczyk?] Citt[atum]. Contumax Paulus Gmarowicz.

Actum F[e]ria 4ta ante Festum Nativitatis B[ea]tae V[irginis] Mariae.
Testimonium ex p[ar]te Bartholomaei Grudzień.
Hon[esta] Zophia Piotruszyna Vidua sługa H. P. Woytowey... zeznała o bójce, w której brali udział P. Balcer, P. Organista, Szczurkowice, Paichowicow i Syn Bartoszow."""),

    (88, "fol. 42v (34v / 42v)", "1672",
     "Zeznanie T. Szklarza o szarpaninie z szablą i obuchem w izbie Wójtowej; dylacja w sprawie B. Grudnia i syna Jana vs B. Szafankowic i J. Strzelewski",
     "Wojciech Szafankowic, Baltazar Szafankowic, Jan Strzelewski (organista), Jakub (sługa), Tomasz Szklarz, Bartłomiej Grudzień, Jan Grudzień",
     "-",
     "Dokończenie relacji o bójce w izbie P. Wójtowej (dobycie szabli przez Wojciecha Szafankowica, wybicie zębów, przewrócenie stołu przez Organistę i użycie obucha od sługi Jakuba); zeznanie Tomasza Szklarza potwierdzające szarpaninę między synem Bartoszowym a Balcerem Szafankowicem i Organistą; dylacja na inkwizycję w procesie Bartłomieja i Jana Grudniów przeciw Baltazarowi Szafankowicowi i Janowi Strzeleckiemu/Strzelewskiemu.",
     """[fol. 42v]
[...] uderzył w zęby Bartoszowego syna, a zatem uciąwszy sobą obadwa, a Woyciech Szafankowic dobywszy ranił na Izbę szablą Bartoszowego syna, a Szczurkowi dobył nań szablę y wydał nań w zęby. P. Organista zaciągnął Bartoszowego syna za czuprynę y obadwa się... a P. Organistę wykręcił z ręki Bartoszowego syna, przeciągnął go P. Organista za czuprynę przez stoł, a Woyciech Szafankowic wydarszy kij brzozowy... a woda się taki szarpanie tłukli się po ziemi, P. Balcer zaś wydarł od Jakuba sługi na ten czas przysłany Obuch y bili z Woyciechem obadwa...

Hon[estus] Thomas Sklarz pod przysięgą takowe swiadectwo zeznał: Kiedy się zwadzili między sobą syn Bartoszow z P. Balcerem Szafankowicem, nie byłem z początku tylko wszedłszy do Izby zdybałem iuz P. Organistę wodzącego się z synem Bartoszowym za czuprynę, tak się obadwa szarpali, a P. Balcer wywoławszy... przeciągnął za nim P. Organista przez stoł za czuprynę syna Bartoszowego, a P. Balcer dostawszy od sługi Obucha uderzył syna Bartoszowego...

Inter Bartholomaeum Grudzień et Filium eius Ioannem actores ac Fam[atum] Balthasarum Szafankowic ac Ioannem Strzelewski Citatos.
Dilatio ad producendam inquisitionem."""),

    (89, "fol. 43r (35 / 43)", "1671",
     "Sesja adwentowa XII 1671 r.: P. Kwiatek w sprawie S. Nawrockiego vs M. Ratuszny (3 złp); A. Pieniążek vs P. Dziorzek (16 złp); A. Zielenkowski vs P. Tonkowski; limitacja sądów na 1672 r.",
     "Adam Świętosławski, Stanisław Nawrocki, Piotr Kwiatek, Matyjasz Ratuszny [Bielaszkowic], Wojciech Zielenkowski, Paweł Tonkowski, Andrzej Pieniążek, Piotr Dziorzek [Dziorek?], Jan Polak",
     "3 złp, 16 złp",
     "Karta z końca 1671 r. (poniedziałek po III niedzieli Adwentu 1671 r.): zeznanie Piotra Kwiatka o zwrocie 3 złp nakładów prawnych przez Matyjasza Ratusznego dla Stanisława Nawrockiego; sprawa Wojciecha Zielenkowskiego przeciw Pawłowi Tonkowskiemu (dopuszczenie przysięgi); pozew Andrzeja Pieniążka przeciw Piotrowi Dziorzkowi o 16 złp (z 1656 r.); protestacja Matyjasza Ratusznego przeciw S. Nawrockiemu; limitacja sądów z powodu świąt Bożego Narodzenia do środy po Trzech Królach 1672 r.",
     """[fol. 43r]
Actum feria secunda post Dominicam Tertiam Adventus Dni prox[im]a Anno Domini Millesimo Sexcentesimo Septuagesimo Primo [1671].
Adam Swiętosławski. Testimonium ex p[ar]te Stanislai Nawrocki.
Przed Urzędem Woitowskim y Ławniczym Krasniczym p[rae]s[e]n[te] Comparens St. Petrus Kwiatek... nakłady prawne oddał Matyiasz Ratuszny zł 3, na cześć nie uważał y nie dowiedział...
Testimonium ex p[ar]te Alberti Zielenkowski contra Paulum Tonkowski.
In termino hodierno ex prorogatione termini incidenti w sprawie tey między stronami o konia...
Inter Andr[eam] Pieniążek Actorem et Petrum Dziorzek [Dziorek?] Citt[atum].
O dług zł 16 [1656 -> 1671]...
Anno 1672 ventura Iudicia suscep[ta]: Mathias Ratuszny contra Stanisl. Nawrocki, protestacja przeciw Matyjaszowi Ratusznemu o niezapłacone koszta i sprawę z Janem Polakiem.
Albert[us] Zielenkowski legis fat[us] Paulo Tonkowski indulget iuramentum.
Limitantur Actiones ad imminentia Solennia Festa Nativitatis Christi Dni ad Feria[m] 4tam prox[im]e venturam post Solenne Festum Sanctorum Regum in Anno Dni prox[im]e venturo 1672."""),

    (90, "fol. 43v (35v / 43v)", "1672",
     "Sesja po Trzech Królach 1672 r.: litkup (mercipotus) kupna domu przez W. Kurowica od szl. S. S. Skarbka opiekuna dzieci A. Kapkowskiego (70 złp)",
     "Jan Sadowic [Janaszkowicz?] (wójt), Stanisław Sebastian Skarbek (szlachetny), Zuzanna z Łaszczów [Wierowicha?], Antoni Kapkowski (zm.), Anna Kapkowska (siostra), Wawrzyniec Zając, Wojciech Kurowic",
     "70 złp, 25 złp, 10 złp",
     "Sesja we wtorek po Trzech Królach 1672 r. w domu wójta kraśnickiego Jana Sadowica przy obecności ławników: szlachetny pan Stanisław Sebastian Skarbek wraz z małżonką Zuzanną z Łaszczów jako opiekun pozostałych dziatek śp. Antoniego Kapkowskiego i siostry Anny sprzedaje dom z placem i gruntami (nabyty dawniej od Wawrzyńca Zająca) Wojciechowi Kurowicowi za 70 złp (z czego 25 złp już zapłacono, a 10 złp przypada do wyrównania) na spłatę długów po Antonim Kapkowskim.",
     """[fol. 43v]
Actum Crasnicy feria tertia post Festum Epiphanias prox[ima] Anno Dni 1672.
Mercipotus F. Alberti Kurowic.
W domu Sławetnego P. Jana Sadowica Woyta Krasnickiego przy bytności Sądowey y Ławnikow przysięgłych...
Przyidąc Szl. Wielmożny Pan Stanisław Sebastian Skarbek z iedney strony a Zuzanna z Łaszczow Wdowica [Wierowicha?] Małżonka iego z drugiey strony, zeznali przed Urzędem ninieyszym: Iż sprzedał P. Stan. Skarbek iako opiekun pozostałych dziatek śp. Antoniego Kapkowskiego y Katarzyny Szwagra swego, Anny Siostry Rodzoney... dom z placem po Wawrzyńcu Zaiącu kupiony Wojciechowi Kurowicowi y sukcessorom iego za złp 70, z ktorych 25 złp już odebrał, a 10 złp jeszcze należy na spłacenie długów po Antonim Kapkowskim, dając mu moc intromisji i wieczną posesję tego domu z placem."""),

    (91, "fol. 44r (36 / 44)", "1672",
     "Sesja w oktawę Trzech Króli 1672 r.: A. Pieniążek vs W. Dziorzek; G. Stryjowski vs P. Brudowski; J. Zięba vs A. Składnik; zeznania A. Winiączka i K. Bączka o pożarze i Żydzie Moszku",
     "Andrzej Pieniążek, Wojciech Dziorzek [Dziorek?], Grzegorz Stryjowski, Paweł Brudowski [Brudowicz?], Matwiejka Poznańska, Stanisław Kowal, Jakub Zięba, Andrzej Składnik [Sładnik?], Paweł Czarowicz, Piotr Dziorzek, Paweł Storkow [Szorkow?], Stanisław Szczurkowic, Błażej Kołodziejczyk, Andrzej Winiączek [Winiącek?], Moszko (Żyd), Bartosz, Krzysztof Bączek",
     "1 złp",
     "Sesja ze środy w oktawę Trzech Króli 1672 r.: dylacja i protestacja Andrzeja Pieniążka przeciw Wojciechowi Dziorzkowi; dekret w sprawie Grzegorza Stryjowskiego przeciw Pawłowi Brudowskiemu (wzmiankowani Matwiejka Poznańska i Stanisław Kowal); sprawa Jakuba Zięby przeciw Andrzejowi Składnikowi o dług za piwo; piątek: zeznanie Pawła Storkowa dla Piotra Dziorzka, kontumacja Stanisława Szczurkowica oraz zeznania Andrzeja Winiączka i Krzysztofa Bączka na rzecz Błażeja Kołodziejczyka o pożarze w kominie u Bartosza podczas wizyty Żyda Moszka po gorzałkę.",
     """[fol. 44r]
Actum Crasnicy cora[m] Off[ici]o Advocat[i] et Scabinali Feria 4ta infra Epiphania[m] Dni Anno Dni 1672.
Inter Andream Pieniążek Actore[m] et Albertum Dziorzek [Dziorek?] Citt[atum]. Dilatio na 2 tygodnie. Andreas Pieniążek contra Albertum Dziorzek prot[estatur].

Inter Gregorium Stryjowski [Stryowski?] et Consortem eius actores et Paulum Brudowski [Brudowicz?] Consortem[que] eius Citatos.
W sprawie o pobicie i kradzież między małżonkami (Matwiejka Poznańska, Stanisław Kowal), Sąd nakazał zapłatę zł 1 na wójta i ławników oraz expensa prawne.

Inter Iacobum Zięba Actorem et Andream Składnik [Sładnik?] et Consortem eius Citt[atos].
Sprawa o dług za piwo przeniesiona do Urzędu Wójtowskiego przy bytności Sław. Pawła Czarowicza.

Actum feria sexta.
Testimonium ex p[ar]te Petri Dziorzek [Dziorek?]. Ad instantiam Petri Dziorzek zeznawał Paulus Storkow [Szorkow?] o budowę stodoły przez Andrzeja.
Contumax Stanislaus Szczurkowic.

Depositiones Testium ex p[ar]te Blasii Kołodzieyczyk.
1mus Testis Andreas Winiączek [Winiącek?] iuratus... opisuje przybycie Żyda Moszka po gorzałkę, pożar w kominie i wybicie węgła w domu Bartosza oraz rolę Błażeja w gaszeniu ognia.
2dus Testis Krzystof Bączek... potwierdza wybuch ognia w kominie i gaszenie przez Błażeja i sąsiadów."""),

    (92, "fol. 44v (36v / 44v)", "1672",
     "Sesje z I 1672 r.: W. Kanaszek vs A. Wiączek; T. Taiczyk vs M. Stanicki; obdukcja ran B. Kozetowej; protestacja mieszczan przeciw J. Zakowiczowi; obdukcja B. i J. Grudniów",
     "Wojciech Kanaszek [Kanasiek?], Andrzej Wiączek, Tomasz Taiczyk, Marcin Stanicki, Berta Kozetowa Szewcówna, Józef Abraski [Atraski?], Grzegorz Stryjowski, Tomasz Paichowic, Paweł Tonkowski, Kazimierz Stolarz, Jan Zakowicz [Zaikowicz?], Markowicz [Omarkowicz?], Bartłomiej Grudzień, Jan Grudzień, Balcer Szafankowic, Jan Strzelewski (organista)",
     "-",
     "Sesja przed św. Sebastianem i Fabianem 1672 r.: sprawa Wojciecha Kanaszka przeciw Andrzejowi Wiączkowi o niesłuszne pomówienie o złodziejstwo; dylacja Tomasza Taiczyka przeciw Marcinowi Stanickiemu; obdukcja ran i poszarpanej sukni Berty Kozetowej Szewcówny zadanych przez Józefa Abraskiego; sesja przed św. Agnieszki 1672 r.: protestacja mieszczan (G. Stryjowskiego, T. Paichowica, P. Tonkowskiego, K. Stolarza) przeciw Janowi Zakowiczowi o najście domu Markowicza; sesja po Nawróceniu św. Pawła: obdukcja ran Bartłomieja i Jana Grudniów zadanych przez Balcera Szafankowica i Organistę.",
     """[fol. 44v]
Actum feria 2da ante festum SS. Sebastiani et Fabiani prox[ima] 1672.
Inter Albertum Kanaszek [Kanasiek?] Actorem et Andream Wiączek et consortem eius Actores et Citt[atos].
O niesłuszne zadanie złodziejstwa przez Andrzeja Wiączka i żonę Wojciechowi Kanaszkowi, odłożono na dowód świadków.

Inter Thomam Taiczyk Actorem et Martinum Stanicki Citt[atum].
O odwołanie się do dekretu; dylacja do następnego terminu.

Vulnera Berti Kozetowei [Kozetowey?] Szewcunki [Szewcowny?].
Ad instantiam Berti Josephi Abraski [Atraski?]... rany na piersi, poszarpana suknia i ręce pokrwawione; suscept[um] et annotat[um].

Actum Feria quinta ante festum S. Agnetis V[irginis] et Mar[tyris] prox[ima] Anno 1672.
Coram Off[ici]o praesenti Advocat[i] et Scabinali Crasnicen[si] stanęli Gregorius Stryjowski, Thomas Paichowic, Paulus Tonkowski, Casimirus Stolarz (cives Crasnicenses) i protestowali przeciw P. Janowi Zakowiczowi o najechanie na dom P. Omarkowicza [Markowicza?] przy stojących żołnierzach.

Actum Feria 3tia post Festum Conversionis S. Pauli prox[ima] Anno 1672.
Ad instantiam Bartholomaei Grudzień et Ioannis Grudzień... obdukcja ran na twarzy, oku lewym, policzku i ręce zadanych przez Balcera Szafankowica i P. Organistę oraz ich sługę."""),

    (93, "fol. 45r (37 / 45)", "1672",
     "Sesje z I 1672 r.: G. Stryjowski i in. vs Ł. Pacanowski; W. Ławiński vs W. Żydek; A. Kruk z Budzynia vs M. Pimarzyk; T. Zając vs G. Kalwanka (60 złp); zeznania M. Świderskiego, M. Tłoka i P. Tonkowskiego",
     "Grzegorz Stryjowski, Paweł Storkow [Szorkow?], Tomasz Paichowic, Kazimierz Stolarz, Łukasz Pacanowski [Zacanowski?], Wojciech Ławiński [Łazowski?], Wawrzyniec Żydek, Andrzej Pieniążek, Antoni Kruk [Nuk?] (z Budzynia), Marcin Pimarzyk [Limarzyk?], Tomasz Zając, Grzegorz Kalwanka [Kalwanek?], Jan Zaikowicz, Piotr Dziorzek, Maciej Świderski, Maciej Tłok [Sotek?], Paweł Tonkowski",
     "60 złp",
     "Sesja po św. Agnieszce 1672 r.: proces Grzegorza Stryjowskiego, Pawła Storkowa, Tomasza Paichowica i Kazimierza Stolarza przeciw Łukaszowi Pacanowskiemu; szl. Wojciech Ławiński vs Wawrzyniec Żydek o zabranie pieniędzy; Antoni Kruk z Budzynia vs Marcin Pimarzyk; Tomasz Zając vs Grzegorz Kalwanka o 60 złp za zboże; sesja w Nawrócenie św. Pawła 1672 r.: zeznania Macieja Świderskiego, Macieja Tłoka i Pawła Tonkowskiego na rzecz Łukasza Pacanowskiego o bójce w karczmie.",
     """[fol. 45r]
Actum feria 6ta post festum S. Agnetis V[irginis] et Martyris prox[ima] Anno 1672.
Inter Honestos Greg[orium] Stryjowski et Paulum Storkow [Szorkow?] et Thomam Paichowic, Casimirum Stolarz Actores et Lucam Pacanowski [Zacanowski?] Citt[atum]. Sprawa o pobicie i obelgi.
Inter Alb[ertum] Ławiński [Łazowski?] Nobil[em] Actorem et Laurentium Żydek Citt[atum]. O zabranie pieniędzy. Contumax Andr. Pieniążek; Laur. Żydekowic prot[estatur] contra Alb. Ławiński.
Item Ant[oni] Nuk [Kruk?] Actore de Budzyń et Martinum Pimarzyk [Limarzyk?] Citt[atum]. O konia i dług.
Inter Thomam Zając Actorem et Gregorium Kalwanka [Kalwanek?] Citt[atum]. O zł 60 za zboże i konsens P. Jana Zaikowicza.
Contumax Andr. Pieniążek ex p[ar]te Petri Dziorzek 2da vice.

Actum Feria 2da ipso die festi S. Pauli Conversionis prox[ima] Anno 1672.
Testimonia ex p[ar]te Lucae Pacanowski [Zacanowski?].
1mus Math[ias] Świderski: zeznaje o spotkaniu Paichowica z Pacanowskim w karczmie i bójce.
2dus Math[ias] Tłok [Sotek?]: zeznaje o awanturze przy stole między Paichowicem a Pacanowskim, gdzie byli też P. Organista i Storkow.
3tius Paulus Tonkowski: zeznaje o starciu Pacanowskiego z Paichowicem i Stolarzem, z udziałem Stryjowskiego i Zięby."""),

    (94, "fol. 45v (37v / 45v)", "1672",
     "Zeznania S. Zięby i J. Kłocha dla Ł. Pacanowskiego (wybicie zębów); zeznanie H. Olchowiaka dla młynarza Zięty; M. Stryjowski vs W. Siennicki; M. Cukielka vs Sz. Więzik",
     "Łukasz Pacanowski, Andrzej Pieniążek, Stanisław Zięba, Jan Kłoch [Kłos?], Tomasz Paichowic, Kazimierz Stolarz, Grzegorz Stryjowski, Paweł Tonkowski, Zięta [Zęta?] (młynarz), Olchowiak [Olech?], Maciej Stryjowski, Wojciech Siennicki [Siniak?], Maciej Cukielka [Kukielka?], Szymon Więzik",
     "-",
     "Dokończenie zeznań świadków na rzecz Łukasza Pacanowskiego (4. świadek Stanisław Zięba oraz 5. świadek Jan Kłoch [Kłos?]) o krwawej bójce w izbie z Paichowicem, Stolarzem i Stryjowskim oraz wybiciu zębów; zeznanie Olchowiaka dla młynarza Zięty o kradzieży; dylacje w sprawach Macieja Stryjowskiego przeciw Wojciechowi Siennickiemu oraz Macieja Cukielki przeciw Szymonowi Więzikowi.",
     """[fol. 45v]
[...] Lucas Pacanowski contra Andream Pieniążek.
4tus Testis H[onestus] Stan[islaus] Zięba: szczegółowy opis bójki w izbie między Łukaszem Pacanowskim a Paichowicem, Stolarzem, Stryjowskim (wybicie zębów, uderzenie w głowę, szarpanie za włosy, interwencja P. Tonkowskiego).
5tus Testis Fam[atus] [Jan?] Kłoch [Kłos?]: potwierdza bójkę, wybicie zębów i obelgi.
Inter [Bartosz?] Actorem et Lucam Pacanowski Citt[atum]. Dilatio na inkwizycję.

Testimonium pro parte Molitoris Zęta [Zięta?].
H[onestus] Olchowiak [Olech?]... zeznaje o kradzieży z młyna i koniu/zbożu.

Inter H[onestum] Mathiam Stryjowski Actorem et Woyt[ech] Siennicki [Siniak?] et Consortem eius Citt[atos]. Dilatio.
Inter Mathiam Cukierka [Kukielka?] et consortem eius et H[onestum] Simonem Więzik Citt[atos]. Dilatio na świadków."""),

    (95, "fol. 46r (38 / 46)", "1672",
     "Sesja po Nawróceniu św. Pawła 1672 r.: Antoni z Budzynia vs Rimanik (2 złp); P. Dziorzek vs A. Pieniążek; zeznania Z. Baluchowej i W. Bielaskiego dla M. Cukielki; zeznania M. Kleszczyka i G. Dziewięckiego dla Sz. Więzikowica",
     "Antoni (z Budzynia), Rimanik [Rymarczyk?], Piotr Dziorzek, Andrzej Pieniążek, Stanisław Piotrowic [Piotrowski?], Zofia (z Budzynia), Matyska Kudelkowic, Maciej Cukielka [Kukielka?], Maryna Cukielkowa, Zofia Baluchowa, Walenty Bielaski [Belaski?], Szymon Więzikowic, Maciej Kleszczyk [Kleszcz?], Grzegorz Dziewięcki [Dziewiątka?], Wojciech Kowal",
     "2 złp",
     "Wyrok przeciw Rimanikowi na 2 złp na rzecz Antoniego z Budzynia; termin dla Piotra Dziorzka przeciw Andrzejowi Pieniążkowi; skarga S. Piotrowica przeciw Zofii i Kudelkowicowi o pobicie na Budzyniu; sesja z czwartku po Nawróceniu św. Pawła 1672 r.: zeznania Zofii Baluchowej i Walentego Bielaskiego dla Macieja Cukielki i jego żony Maryny o kłótni sąsiedzkiej o cebrzyk; zeznania Macieja Kleszczyka, Grzegorza Dziewięckiego i Wojciecha Kowala dla Szymona Więzikowica w sprawie o krowę i zniewagę.",
     """[fol. 46r]
Inter Ant[oni] de Budzyń Act[orem] et Rimanik [Rymarczyk?] Citt[atum]. O dług zł 2, Sąd nakazał zapłacić z kosztami.
Inter Petrum Dziorzek Actorem et Andr[eam] Pieniążek Citt[atum]. Wyznaczenie terminu na produkcję świadków.
Skarga St. Piotrowica [Piotrowskiego?] przeciw J. Zofii z Budzynia et Kudelkowi [Kudelkowicowi?] Matyska Citt[atis] o pobicie na Budzyniu.

Actum Feria 5ta post Festum Conversionis S. Pauli prox[ima] 1672.
Testimonia pro parte Mathiae Cukielka [Kukielka?] et Consortis uxoris.
1ma [Testis] Zofia Baluchowa... zeznaje o kłótni Maryny (żony Cukielki) z Matronką i obelgach w domu.
2dus Testis H[onestus] Valentinus Belaski [Bielaski?]: potwierdza kłótnię w obecności Szymona Więzika, Zofii Baluchowej i Szymona z Budzynia o cebrzyk i zniewagi.

Testimonia pro parte Fam[ati] Simonis Więzikowic.
1mus Math[ias] Kleszczyk [Kleszcz?]: o sprawie z Budzynia, krowie i długu.
2dus Testis Grzegorz Dziewięcki [Dziewiątka?]: o kłótni z Matyjaszem i kradzieży/zniewadze. Dilatio concessa ad feria[m] 6tam prox[ime] venturam.
Testimonia ex p[ar]te Simonis Więzikowic: H[onestus] Albertus [Kowal?] o krowie i złodziejstwie."""),

    (96, "fol. 46v (38v / 46v)", "1672",
     "Zeznania G. Zaziębły, Żyda M. Chai, Grotka i M. Hankowskiej dla B. Kołodziejczyka o pożarze i pomówieniu przez Balajową; G. Zaziębło vs Stoparka (8 złp); M. Dubielowic i W. Piekarz vs Sz. Więzikowicz",
     "Samuel Cyrunias [Cyruniak?] (Żyd), Maciej Strykowski, Błażej Kołodziejczyk (ławnik), Grzegorz Zaziębło, Marek Chaja (Żyd), Marianna Hankowska [Hanczowska?], Balajowa, Stoparka (wdowa), Bartłomiej Kołodziejczyk, Rodzonek, Majerowa, Michał Dubielowic (rajca), Walenty Piekarz, Szymon Więzikowicz, Maciej Dzieżyk, Wawrzyniec Żydek, Wojciech Ławiński, Andrzej Pieniążek",
     "8 złp",
     "Sprawa niewiernego Samuela Cyruniasa z instancji Macieja Strykowskiego; zeznania 4 świadków (Grzegorza Zaziębły, Żyda Marka Chai, świadka Grotka i Marianny Hankowskiej) na rzecz ławnika Błażeja Kołodziejczyka o pożarze z komina u Bartosza, gaszeniu ognia przez Żydów i chrześcijan oraz oszczerczym okrzyku Balajowej; sprawa Grzegorza Zaziębły przeciw wdowie Stoparce o 8 złp; zeznanie Bartłomieja Kołodziejczyka w sprawie Rodzonka vs Majerowa; protestacja rajcy Michała Dubielowica i Walentego Piekarza przeciw Szymonowi Więzikowiczowi.",
     """[fol. 46v]
Perfidus Samuel Cyrunias [Cyruniak?] ex instantia Mathiae Strykowski...
Testimonium pro parte F. Blasii Kołodzieyczyk Scab[ini] Iur[ati] Crasn[icensis] ratione incendii.
3tius Testis H[onestus] Greg[orius] Zaziębło: opisuje pożar u Bartosza (jak wyszedł dym i ogień, jak Błażej z sąsiadami i P. Wójtem ratowali dom Bartosza od spłonięcia).
4tus Testis Perfid[us] Iudaeus Marcus Chaia: zeznał, że gdy wybuchł ogień u Bartosza z komina, wszyscy Żydzi i chrześcijanie biegli z wodą, a P. Błażej i Bartosz gasili.
5tus Testis [Czekot / Grot?]: potwierdza ratowanie domu Bartosza i udział P. Błażeja.
6tus Testis Marianna Hankowska [Hanczowska?]: potwierdza, że w kominie u Bartosza wybuchł ogień, wołali Błażeja, a Balajowa powiedziała: zapaliło się u Błażeja!

Inter Blasium Kołodzieyczyk actorem et Balaiowam Citt[atam]. Dilatio na produkcję świadków.
Inter Greg[orium] Zaziębło actorem et Stoparka vidua[m] Citt[atam]. O dług zł 8, Sąd nakazał zapłacić z kosztami.
H[onestus] Barth[olomaeus] Kołodzieyczyk ex instantia Rodzonek Coniugis: zeznaje o kłótni z Majerową.
Protestat[io] F. Michael Dubielowic Consul ex p[ar]te Valentini Piekarz.
Inter Valentinum Piekarz et Michaelem Dubielowic Actores et Simonem Więzikowicz Citt[atum]. O dzierżawę/kram.
H[onestus] Mathyas Dzieżyk [Dziezik?].
Contumax Laurentius Żydek ex p[ar]te Alb[erti] Ławiński. Protest[atio] idem con[tra] Andr. Pieniążek."""),

    (97, "fol. 47r (39 / 47)", "1672",
     "Obdukcja ran Z. Majerowskiej; sesja przed Oczyszczeniem NMP 1672 r.: zeznanie Z. Zielińskiej dla P. Dziorzka; W. Sitarski vs M. Sitarski; M. Paichowic vs Sz. Więzikowic; W. Piekarz i M. Dubielowic vs Sz. Więzikowic (20 złp)",
     "Zuzanna Majerowska, Piotr Bąk [Bac?], Jan Orzeł, Rodzonkowa, Zofia Zielińska, Piotr Dziorzek, Andrzej Pieniążek, Walenty Sitarski, Maciej Sitarski, Maciej Paichowicz, Szymon Więzikowic, Maryna Więzikowa, Maciej Cukielka, Walenty Piekarz, Michał Dubielowic",
     "20 złp",
     "Obdukcja ran i zadrapań na twarzy i czole Zuzanny Majerowskiej zadanych przez Rodzonkową (dokonana przez Piotra Bąka i Jana Orła); sesja z piątku przed Oczyszczeniem NMP 1672 r.: zeznanie Zofii Zielińskiej dla Piotra Dziorzka; sprawa Walentego Sitarskiego przeciw Maciejowi Sitarskiemu; proces Macieja Paichowicza przeciw Szymonowi Więzikowicowi i Marynie o obelgi sąsiedzkie; sprawa Macieja Cukielki przeciw Sz. Więzikowicowi; sprawa Walentego Piekarza i rajcy Michała Dubielowica przeciw Sz. Więzikowicowi o 20 złp długu i poręki.",
     """[fol. 47r]
Sub eod[em] Act[o]: Zuzanna Majerowska ad D. Off[iciu]m deducit [Petri Bac et Ioannis Orzeł]: obdukcja ran i zadrapań na twarzy, czole i głowie Zuzanny Majerowskiej zadanych przez Rodzonkową.

Actum Feria 6ta ante Festum Purificationis B[ea]tae V[irginis] Mariae prox[ima] [1672].
Testimonium ex p[ar]te Petri Dziorzek: Zofia Zielińska zeznaje o Andrzeju Pieniążku i Piotrze Dziorzku.
Inter Valent[inum] Sitarski Actorem et Math[iam] Sitarski... Citt[atum]. O szkodę i niesłuszne pomówienie.
Inter Math[iam] Paichowicza Actorem et Fam[atum] Simonem Więzikowic et Marinam Consortem eius Citt[atos]. Sprawa o obelgi i zniesławienie między sąsiadami.
Inter H[onestum] Math[iam] Cukielka [Kukielka?] et Consortem eius Actores et Simonem Więzikowic Citt[atum]. O zniewagę i wyzywanie.
Inter H[onestum] Valentinum Piekarz [Klocek?] et Fam[atum] Michaelem Dubielowic Actores et Simonem Więzikowic Citt[atum]. O dług zł 20 i porękę za P. Dubielowica i Matyjasza."""),

    (98, "fol. 47v (39v / 47v)", "1672",
     "P. Dziorzek vs A. Pieniążek (4 złp); P. Zaikowic vs S. Litanek; B. Rodzonek vs S. Majerowski; zeznania K. Copelkowej, M. Turka, Zapalskiego i J. Słonia dla B. Kołodziejczyka o pożarze i Balajowej",
     "Piotr Dziorzek, Andrzej Pieniążek, Paweł Zaikowic [Zaikowski?], Sebastian Litanek [Litanik?], Bartłomiej Rodzonek, Stanisław Majerowski, Zuzanna Majerowska, Borowiowa, Wojciech Kondusek [Kondrasek?], Krystyna Copelkowa [Sopelkowa?], Marcin Copełka [Sopelka?], Błażej Kołodziejczyk, Balajowa, Maciej Turek, Zapalski, Jakub Słoń",
     "4 złp",
     "Wyrok dla Piotra Dziorzka przeciw Andrzejowi Pieniążkowi na 4 złp i zwrot kosztów prawnych; dylacje w sprawach szl. Pawła Zaikowica przeciw Sebastianowi Litankowi o zboże oraz Bartłomieja Rodzonka przeciw Stanisławowi i Zuzannie Majerowskim o pobicie; uwolnienie Wojciecha Konduska w sporze z Borowiową; cztery zeznania świadków (Krystyna żona Marcina Copelki, Maciej Turek, Zapalski i Jakub Słoń) na rzecz Błażeja Kołodziejczyka o ratowaniu domu Bartosza i oszczerstwach Balajowej.",
     """[fol. 47v]
Inter H[onestum] Petrum Dziorzek Actorem et Andr[eam] Pieniążek cum consorte sua Citt[atos].
Dylacja i wyrok o expensa (koszty sądowe) oraz flor 4.

Inter Nob[ilem] P[aulum] Zaikowic [Zaikowski?] Actorem et Seb[astianum] Litanek [Litanik?] Citt[atum]. O zabrane zboże, dylacja na inkwizycję.
Inter Bart[olomaeum] Rodzonek cum Consorte actores et Stan[islaum] Majerowski cum Zuzanna Coniuge Citt[atos]. O pobicie Rodzonka przez Majerowską, dylacja na inkwizycję.
Inter Borowiową Actricem et Albertum Kondusek [Kondrasek?] Citt[atum]. Uwolnienie pozwanego od pretensji.

Testimonium pro parte Blasii Kołodzieyczyk et Consortis eius.
H[onesta] Christina Martini Copelka [Sopelka?] uxor... zeznaje w sprawie o zniesławienie (ratione deffamationis), że słyszała jak Balajowa pomawiała Błażeja i jego żonę o podpalenie.
Inter Balajowam Actricem et Blasium Kołodzieyczyk. Dilatio do poniedziałku.

Testimonium ex p[ar]te Blasii Kołodzieyczyk ratione incendii.
H[onestus] Matys Turek: zeznaje, że kiedy ogień się pokazał w domu Bartosza, ratowali go, a o Błażeju nic złego nie słyszał.
H[onestus] Zapalski: zeznaje, że słyszał od Balajowej jak krzyczała na ulicy, że Błażej miał podpalić.
H[onestus] Iacobus Słoń: potwierdza ratowanie domu Bartosza z Błażejem."""),

    (99, "fol. 48r (40 / 48)", "1672",
     "Zeznania o pożarze dla B. Grudnia i B. Kołodziejczyka (w tym Żyd Moszek Skolnik pod przysięgą Mojżeszową); zeznania dla Rodzonka; przysięga P. Dziorzka; K. Kurowa vs Balajowa (6 złp)",
     "Ignacy Ładnorek [Ładniak?] (cieśla), Ładnorkowa, Zofia Gniła, Bartłomiej Grudzień, Paweł Czepek, Moszek Skolnik (Żyd), Błażej Kołodziejczyk, Balajowa, Dorota Debedajka [Biedajka?], Krzysztof Kłopot, Wojciech Szafankowic, Dorota Marzanna Piskorzowa, Piotr Dziorzek, Andrzej Pieniążek, Zaricowa, Stolarzowa, Katarzyna Kurowa [Kurowska?]",
     "6 złp",
     "Zeznania cieśli Ignacego Ładnorka, Ładnorkowej i Zofii Gniłej w sprawie pożaru z komina u Bartosza Grudnia; sesja z poniedziałku przed Oczyszczeniem NMP 1672 r.: zeznania Pawła Czepka oraz Żyda Moszka Skolnika (sub lege Mosaica) przeciw Balajowej o pomówienie Błażeja Kołodziejczyka o podpalenie; zeznania Doroty Debedajki i Krzysztofa Kłopota w sprawie pobicia Rodzonków; przysięga szl. Piotra Dziorzka przeciw Andrzejowi Pieniążkowi; sprawa Zaricowej przeciw wdowie Stolarzowej oraz Katarzyny Kurowej przeciw Balajowej o 6 złp.",
     """[fol. 48r]
Testimonium ex Parte Barthol[omaei] Grudzień ratione incendii.
H[onestus] Ign[atius] Ładnorek [Ładniak?] lignifaber... zeznał, że jako cieśla widział ogień z komina Bartosza, ale nie wie kto zapalił.
H[onesta] Ładnorkowa: potwierdza pod przysięgą, że ogień wyszedł z komina Bartosza.
H[onesta] Zofia Gniła: zeznała o pożarze, więcej nie wie.

Actum Feria 2da ante Festum Purificationis B[eatae] V[irginis] Mariae [1672].
Testimonium ex p[ar]te Blasii Kołodzieyczyk contra Balajową ratione incendii.
H[onestus] Paulus Czepek: zeznał, że gdy u Bartosza w kominie się zapaliło, Błażej z sąsiadami ratował.
2dus Testis Perfid[us] Moszek Skolnik sub lege Mosaica: zeznał pod przysięgą żydowską, że gdy przechodził obok, Balajowa mówiła do Błażejowej: każdy sobie palić może... żebyś była spaliła dom!

Testimonia ex p[ar]te Rodzonek ratione verberationis.
H[onesta] Debedayka [Biedajka?] Dorota Coniux: zeznaje o kłótni i pobiciu między Rodzonkową a Majerową.
H[onestus] Krysztof Kłopot: zeznaje o kłótni Bartosza z Błażejem i ratowaniu w czasie pożaru.
Fam[atus] Alb[ertus] Szafankowic... obdukcja i relacja w sprawie Błażeja Kołodziejczyka oraz Dorota Marzanna Piskorzowa o Balajowej.
Iuramentum Nob[ilis] Petri Dziorzek przeciw Andrzejowi Pieniążkowi.
Inter Zaricowam Actricem et Stolarzową Viduam Citt[atam]. O dług i garnki/srebro.
H[onesta] Katarzyna Kurowa [Kurowska?] contra Balajową: o dług i zapłatę zł 6 przez Błażeja."""),

    (100, "fol. 48v (40v / 48v)", "1672",
     "T. Taiczyk vs S. Kilianek (rejestr radziecki); P. Łapka vs B. Ryniewicz; manifestacja Żyda Lejzora vs mieszczanin janowski (90 złp); sesja po Oczyszczeniu NMP 1672 r. (M. Dubielowic vs A. Zdeb o wieprza)",
     "Maciej Rodzonek, Stanisław Majerowski, Zuzanna Majerowska, Tomasz Taiczyk, Sebastian Kilianek, Paweł Łapka, Bartłomiej Ryniewicz, Błażej Kołodziejczyk, Stanisław Balajowski [Balajowic?], Lejzor (Żyd), Ber Bel (Żyd), Jan Orzeł (ławnik), Andrzej Pieniążek, Tomasz Opatowski, Michał Dubielowic (rajca), Adam Zdeb, Bartosz Kępka [Kępa?], Bartłomiej Turek alias Grochowski, Paweł Skorkowski",
     "90 złp, 24 złp",
     "Dylacje w sprawach Macieja Rodzonka vs Stanisław i Zuzanna Majerowscy oraz Błażeja Kołodziejczyka vs Stanisław Balajowski; proces Tomasza Taiczyka przeciw Sebastianowi Kiliankowi o zbieranie zboża i podatków z konsensu Rady i niezapisanie w rejestrze radzieckim; sprawa szl. Pawła Łapki przeciw Bartłomiejowi Ryniewiczowi o zastawiony grunt; manifestacja Żyda Lejzora przeciw mieszczaninowi janowskiemu o 90 złp w obecności Bera Bela i ławnika Jana Orła (z wyliczeniem na marginesie); sesja ze środy po Oczyszczeniu NMP 1672 r.: rozliczenie 24 złp Andrzeja Pieniążka z Tomaszem Opatowskim, sprawa rajcy Michała Dubielowica przeciw Adamowi Zdebowi o zaginionego wieprza oraz kontumacje w sprawie pożaru.",
     """[fol. 48v]
Inter Math[iam] Rodzonek cum Consorte actores et Stan[islaum] Majerowski cum Zuzanna Coniuge Citt[atos]. Dilatio na inkwizycję.
Inter Thomam Taiczyk Actorem et Seb[astianum] Kilianek Citt[atum]. Sprawa o zbieranie zboża i podatków z konsensu Rady i brak wpisu w rejestrze radzieckim.
Inter Nob[ilem] P[aulum] Łapka Actorem et Bart[olomaeum] Ryniewicz Citt[atum]. O zastawiony grunt i zagon.
Item F[amatus] Blasius Kołodzieyczyk cum Consorte actores et Stan[islaus] Balajowski [Balajowic?] cum Consorte Citt[ati]. Dilatio na dowód z powodu obelg.

Manifestatio Leizur Iudaei cum Cive Ianoviensi.
Leizur Iudaeus przed urzędem protestuje przeciw mieszczaninowi janowskiemu w obecności Bera Bela i Ioannis Orzeł ławnika o sumę zł 90 [wyliczenie: 12, 90, 67, 72, 24].

Actum Feria quarta post Festum Purificationis B[ea]tae M[ariae] prox[ima] Anno 1672.
Inter Math[iam] Rodzonek cum Consorte eius Actores et Stanislaum Majerowski cum Zuzanna Coniuge eius Citt[atos]. Dilatio.
Item Andr[eas] Pieniążek Actorem et Thomam Opatowski Citt[atum]. Uwolnienie pozwanego z racji rozliczenia zł 24.
Inter F[amatum] Michaelem Dubielowic Consulem Actorem et Adamum Zdeb Citt[atum]. O zginionego wieprza z podworca, dilatio na świadków.
Testimonia Manifestatio Bartosza Kępka [Kępa?] contra Mathiam.
Contumax Bartłomiej Turek alias Grochowski ex p[ar]te F. Blasii Kołodzieyczyk.
Contumaces Żydek et Walowa, Paweł Skorkowski ex p[ar]te Bartosza Grudnia ratione incendii.""")
]

for nr, pag, rok, opis, osoby, kwoty, regest, trans in raw_scans:
    if any(x in opis.lower() for x in ["dekret", "wyrok", "sąd", "proces", "bójk", "pobic", "podpal", "egzekuc", "świadk"]):
        kat = "Sądownictwo i Sprawy Karne"
    elif any(x in opis.lower() for x in ["litkup", "kupn", "dług", "złp", "podat", "rejestr"]):
        kat = "Gospodarka, Obrót i Podatki"
    else:
        kat = "Akta Miejskie i Rodzinne"

    main_data.append({
        "nr_skanu": nr,
        "strona_pagina": pag,
        "data_rok": rok,
        "kategoria": kat,
        "opis_pozycji": opis,
        "osoby_podmioty": osoby,
        "kwoty_miary": kwoty,
        "regest": regest,
        "transkrypcja": trans,
        "link_swa": LINK_SWA,
        "sygnatura": SYGN
    })

assert len(main_data) == 100, f"Blad: oczekiwano 100 skanow, jest {len(main_data)}"

with open("main_data_j21_part4.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part4.json: {len(main_data)} skanow.")
