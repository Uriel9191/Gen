import json

with open("/home/ubuntu/workspace/Gen/main_data_j32_part9.json", "r", encoding="utf-8") as f:
    part9_records = json.load(f)

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990281"

part10_records = [
    {
        "nr_skanu": "226",
        "pagina": "113",
        "data_rok": "1748 (20–31 I)",
        "osoby_i_podmioty": "Łukasz Głowacki (Uczciwie Urodzony, pocztowy, aktor); Stanisław Wołabaj [Włabaj?] (pozwany z małżonką); Zofia Wołabajowa [Włabajowa?] (córka Stanisława, wzm.); Mortek Abramowicz (Niewierny, aktor); Wojciech Wilczyński (Sławetny, pozwany); Wojciech Łakowski (Uczciwy, pozwany); Saul Wigdorowicz (Niewierny, aktor)",
        "kategoria": "Wyrok pocztowego Głowackiego (4 zł) / Długi wymiarowe M. Abramowicza / Sprawa S. Wigdorowicza",
        "opis_sprawy": "Dokończenie wyroku Łukasza Głowackiego przeciw Stanisławowi Wołabajowi i jego żonie o utracone 3 talary bite przez 3 lata noszenia trunku (sąd nakazuje zapłacić 4 zł i przeprosić); wyrok Niewiernego Mortka Abramowicza przeciw Sławetnemu Wojciechowi Wilczyńskiemu (5 zł 18 gr) i Wojciechowi Łakowskiemu (16 zł 18 gr za półtora korca wymiaru); początek sprawy Saula Wigdorowicza przeciw Wojciechowi Łakowskiemu o 6 zł gotowych i 22 zł 24 gr za trunek.",
        "transkrypcja": """113.
W sprawie y Akcyi między Ucciwie Urodzonym Łukaszem Głowackim Pocztowym Aktorem sprawy A Pozwanym Stanisławem Wołabajem y Małżonką iego oto ratione pretensyi utraty a kosznuie się Aktor Córce Zofii Pozwanych według powieści Jego że stracił trzy talary bite przez lat trzy trunek nosząc w Dom Pozwanych czego Pozwani negują na to replikę takową dając że niebyt tylko trzy razy y to w żadnym sposobie na któren czas bywania nie przyznaie Aktorowi tylko Złotych trzy, o nowią żeśmy więcey tracili gdyż my posyłali także po trunek domowych rzeczy nierachuiąc Sąd między Stronami sprawy wyrozumiawszy a ponieważ Sąd nie maie słuszney informacyi ani dowodu co za utrata mogła bydz na co by Summnieniem albo tey stronie albo tey poprawić Zaczyn unikaiąc Obrazy Pana Boga Sąd nakazuie Pozwanym ażeby dali Pozwani Aktorowi Złotych Cztery y publicznie przy Sądzie Aktora przeprosili.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sanctae Agnetis Proxima Anno Dni 1748.
W sprawie y Akcyi między Niewiernym Mortkiem Abramowiczem Aktorem A Pozwanemi Sław: Woyciechem Wilczyńskim y Ucciwym Woyciechem Łakowskim oto ratione Wymiaru którego wzięli Pozwani u Aktora za któren wymiar został Wilczyński Zło: pięć y groszy 18 Woyciech Łakowski za półtora korca wymiaru Zło: szesnaście y gro: 18. Sąd między Stronami sprawy wyrozumiawszy nakazuie Woyciechowi Wilczyńskiemu ci quo że dawny wymiar to lat winien ma tedy oddać po niedzieli przyszłey w poniedziałek Zło: 5 gr: 18 Woyciechowi zaś Łakowskiemu Sąd nakazuie ażeby oddał po świętym Macieiu nazaiutrz.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Purificationis Beatissimae Mariae Virginis Proxima Anno Dni 1748.
W sprawie y Akcyi między Niewiernym Saulem Wigdorowiczem Aktorem A Pozwanym Ucciwym Woyciechem Łakowskim oto ratione kupnych pieniędzy gotowych złotych Zło: sześć a za trunek winny trapi na sumę...""",
        "kwoty_podatki": "4 zł (Głowacki); 5 zł 18 gr + 16 zł 18 gr (wymiary); 6 zł + 22 zł 24 gr (Wigdorowicz)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "227",
        "pagina": "113v",
        "data_rok": "1748 (31 I – 9 II)",
        "osoby_i_podmioty": "Saul Wigdorowicz (Niewierny, aktor); Wojciech Łakowski (Uczciwy, pozwany/obdukowany); Melchior Pasierb Wojciecha Wardęgi (obwiniony); Wojciech Wardęga (ojczym Melchiora, wzm.); Paweł Oszkap (zeznający, zabójca); Jankiel Manuszewicz (Niewierny, Arendarz Stróżski, zabity, wzm.); Chełfasz (Niewierny, Żyd, wzm.)",
        "kategoria": "Wyrok S. Wigdorowicza (28 zł 24 gr) / Obdukcja W. Łakowskiego / Egzamin Pawła Oszkapa (zabójstwo J. Manuszewicza)",
        "opis_sprawy": "Dokończenie wyroku Saula Wigdorowicza przeciw Wojciechowi Łakowskiemu (28 zł 24 gr, przysięga w bóżnicy na Rodale); obdukcja Wojciecha Łakowskiego pobitego przez Melchiora pasierba Wojciecha Wardęgi; początek egzaminu (zeznania) Pawła Oszkapa przed sądem o przyczynach zabójstwa Niewiernego Jankiela Manuszewicza arendarza stróżskiego (spór o gorzałkę, długi i miód u Żyda Chełfasza).",
        "transkrypcja": """113v.
Zło: dwadzieścia dwa y gro: 24 złotych dwa, za trunek tako wiele Pozwany pieniędzy neguje y powiada żem nie wybrał za czynię ledwo czterech Aktorowi Sąd między Stronami sprawy wyrozumiawszy nakazuie Pozwanemu ażeby od Aktu dzisieyszego za tydzień miał gotowych Złotych 28 groszy 24 Zło: 2 y do Urzędu oddane na stronę ma Aktor przysiądz w Bożnicy na Rodale według roty w Saxonie opisaney iako grosza szeląga jednego nie przyrachował tylko ich prawdziwie y słusznie bierze.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sanctae Agathae V. M. Proxima Anno Dni 1748.
Obductio Ucciwego Woyciecha Łakowskiego który takowe pokazał razy na głowie na lewey stronie raz tłuczony krwią zaszły szeroki na dwa członki na prawey stronie głowy drap na członek długi, po szyi po uszach y po karku drapów wielkich y małych czternaście na głowę Obduktant zatykawie od stłuczenia pięściami y na ręce prawey ułystkuie że iest uderzony opuchł a chrząstki, także y na piersi narzeka od bicia kolanami ku ziemi któremu pobiciu daie winę Melchiorowi Pasierbowi Woyciecha Wardęgi na które pobicie Obduktant ma świadectwo.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quinta post Festum Sanctae Agathae Virginis et Martyris Proxima Anno Dni 1748.
Przed Sąd będący przywołany Paweł Oszkap którego Sąd examinował z iakiey przyczyny zabił Niewiernego Jankla Manuszewicza Arendarza Stróżkiego y razem pobit tak tegoż Jakła iako y iego służącego Żydka. Co dobrowolnie takowe słowa wyznał, żem przyszedł do Arendy y wziąłem pół garnca gorzałki od nich gdyż na Chrzest Żony moiey niechciał dać, potym więc mówił...""",
        "kwoty_podatki": "28 zł 24 gr + 2 zł (S. Wigdorowicz)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "228",
        "pagina": "114",
        "data_rok": "1748 (8 II)",
        "osoby_i_podmioty": "Paweł Oszkap (zeznający, zabójca); Jankiel Manuszewicz (Arendarz Stróżski, zabity, wzm.); Chełfasz (Niewierny, Żyd, wzm.); Arendarzowa Stróżska (żona Jankiela, wzm.)",
        "kategoria": "Egzamin Pawła Oszkapa (ciąg dalszy zeznania o zabójstwie arendarza stróżskiego)",
        "opis_sprawy": "Ciąg dalszy szczegółowego zeznania Pawła Oszkapa o narastającym konflikcie rachunkowym z arendarzem stróżskim Jankielem Manuszewiczem i jego żoną (kwaterki gorzałki, dni kosy, korzec owsa, garnek miodu od Chełfasza za 8 zł, egzekucja na 2 zł, wzajemne wyzwiska).",
        "transkrypcja": """114.
Arendarzowi aby tę gorzałkę przelał na byk a On niechciał iey przelać, potym znowu kazał wziąć na mnie kwaterek dwie, potym wypiłem ia sam kwaterek pięć gorzałki a napisał mi Arendarz dziewięć, potym do czterech kwaterek przypisał mi iednę, potym nierachując ze mną postawił mi exekucyją iam poszedł do niego do rachunku koniecznie chciał aby mu oddać a iam na ten czas niemiał pieniędzy, y prosiłem mu się do żniwego y zatem mu obiecał kosić dzień ieden a On sobie napisał dwa dni kosić, y odrobiłem dwa dni kosy do tych koszenia należało mi się czworo naczynia a On mnie tylko iedno naczynie wytryił, potym dałem mu korzec owsa a o resztę prosiłem się, potym miałem garnek miodu, y nabyłem u Chełfasza Żyda pieniędzy y ten miód zawiosłem do tegoż Chełfasza za któren miód od niego wziąłem Złotych ośm, potym ociec tymże garnkiem wymierzał Arendarzowi beczkę miodu y On z tey racyi wziął gniew żem iedno tego garnka miodu nie zaniósł do niego a drugie że ociec tym garnkiem wymierzał w beczkę iemu, któren garnek Arendarzowi zdał się bydź drogi, y tak mówił ze zmoicy namowy że ia oyca namawiam. Potym była exekucyja po wsi ani nigdy nie stanęli tylko u mnie choć byli w niektórych chałupach y po Zło: 20 winni, potym poszedłem się prosić aby na exekucyją na noc zelżył a On mnie niechciał do mnie y gęby otworzyć, tylko się sama odezwała w szatach iż nie siedź y z nogami tom ia musiał exekucyi dawać trunek y masło kupować na wieczerzą y na śniadanie, to mnie więcey kosztowało niż trzy złote od sześciu złotych exekucyi y kosy potym poszedłem do Miasta y postarałem się o złotych dwa reszty y oddałem Arendarzowi, potym sprzeczaliśmy się z nim strony kosy y zaraz powiedziałem że się iuż więcey u ciebie borgować nie będę, sama Arendarka na ten czas zbeształa mnie y powiedziała mi iż ty one gorzałkę pijesz ale moią krew y kazała mi gdzie chcesz to się...""",
        "kwoty_podatki": "8 zł (miód); 20 zł (długi chłopów); 3 zł / 6 zł / 2 zł (egzekucja)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "229",
        "pagina": "114v",
        "data_rok": "1748 (8 II)",
        "osoby_i_podmioty": "Paweł Oszkap (zeznający, zabójca); Jankiel Manuszewicz (Arendarz Stróżski, zabity, wzm.); Pan Podstarości (wzm.); Szymek Kowal (wzm.); Ojciec Pawła Oszkapa (wzm.)",
        "kategoria": "Egzamin Pawła Oszkapa (zakończenie zeznania: opis okoliczności zabójstwa)",
        "opis_sprawy": "Zakończenie zeznania Pawła Oszkapa: opis odebrania mu gorzałki na chrzciny chorej żony przez arendarza przed ulicą, bezskutecznej skargi u Pana Podstarościego we dworze (gdzie złożył bity szóstak), próby nabycia kuli u Szymka Kowala oraz zasadzki w tarninie przy gościńcu i śmiertelnego strzału z fuzji do wracającego z miasta arendarza.",
        "transkrypcja": """114v.
borguy. Potym w dupas przyszedłem po piwo tak mi zaraz Arendarz wymawiał żeś się odszukał u mnie brać y iam się odzekał tobie dać, dopierosz wymawiał mi żałto gorzałki żeś brał w mieście, a iam nie brał, dopiero mnie straszył mówiąc zeznate ia ciebie kiedy złybies z gorzałką to ia się nie będę kontentował grzywnami ale tako będziesz zbity aż ci płatki polecą y iamo mu zaraz wymawiał tę exekucyją. Jako mi Żona zachorowała wziąłem gorzałki w mieście za grosz 10 y idący z miasta a On do Miasta iechał y spotkał mię zaraz przed ulicą y zaraz mię wziął tę gorzałkę, iam go prosił o nie niechciał dać wino poszedł na tyki, znowu trząsł tę białogłowę krowa nieśła dziecię od Chrztu, iako poszedł powtórnie prosiłem go aby mi wrócił gorzałkę y iako mi gorzałki nie oddasz to cię ubiję y potym klęknąłem y rzekłem te słowa iak się P. Boga boisz że cię zabiję, potym przyszedłem do izby y wyniosłem w pole rusznicę, wyniosłszy w pole rusznicę wróciłem się nazad z siekierą y kazał mi ociec iść do Dwora na skargę, iako też poszedłem do P. Podstarościego aby mi kazał sprawiedliwość uczynić co mi sprawiedliwości nie uczynił ale mi kazał czekać do jutra, położyłem Szostak bity y rzekłem że ia do jutra czekać nie będę, ale sobie dziś uczynię, potym we Dworze miałem zapaśną siekierę, potym poszedłem ze Dwora do Szymka Kowala nabywać kulę, ale mi nie dał, potym poszedłem y wziąłem z stodoły sukmanę y worek a Ociec wyszedł za mną iam Oyca nie słuchał poszedłem prosto w pole, y stanąłem w tarninie wedle gościńca stanąwszy wychędożyłem sobie fuzją y potym nabiłem fleyłuchem tego nie pamiętam bom był pijany ze tam mogło być które ziarno w tym fleyłuchu, niedługim czasem jedzie z Miasta Arendarz iam stanął przy gościńcu dopiero mu mówię odday mi tę gorzałkę a On nic nie mówił co y powtórnie rzekłem odday...""",
        "kwoty_podatki": "10 gr (gorzałka); 1 szóstak bity (opłata we dworze)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "230",
        "pagina": "115",
        "data_rok": "1748 (8 III)",
        "osoby_i_podmioty": "Pan Strzygowski (aktor); Jan Ćwiek (Uczciwy, pozwany i syn jego); Sebastyan Pawlicki (Uczciwy, obwiniony); Matyasz Pełka (pracowity z Wilkołaza, aktor); Wojciech Tokarczyk (Uczciwy, przedmieszczanin kraśnicki, pozwany); Walenty Tokarczyk (brat Wojciecha, nieboszczyk, wzm.); Kazimierz Pełka (brat Matyasza, wzm.); Stanisław Flisak (szwagier W. Tokarczyka, wzm.)",
        "kategoria": "Wyrok za zniewagę (Strzygowski vs Ćwiek) / Spór o 8 zł na pogrzeb i piłę tracką (Pełka vs Tokarczyk)",
        "opis_sprawy": "Wyrok w sprawie Pana Strzygowskiego przeciw Janowi Ćwiekowi (za zniewagę ze strony syna oraz Sebastyana Pawlickiego na gospodzie między pocztowymi — kara więzienia, przeprosin i 1 grzywny); wyrok pracowitego Matyasza Pełki z Wilkołaza przeciw Wojciechowi Tokarczykowi o 8 zł pożyczonych na pogrzeb Walentego Tokarczyka i piłę tracką używaną przez Kazimierza Pełkę i oddaną Stanisławowi Flisakowi (nakaz zapłaty 2 zł przez Tokarczyka i 4 zł od Flisaka).",
        "transkrypcja": """115.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Quadragesimae Reminiscere Proxima Anno Dni 1748.
W sprawie y Akcyi między Panem Strzygowskim Aktorem A Pozwanym Ucciwym Janem Ćwiekiem oto ratione zbesztania słowy Aktora syn pozwanego który iuż był napominany aby chatałowo z nikim nie czynił którego Pozwany powinien był do Sądu stawić ażeby był sam za siebie odpowiedział także żalił się Aktor na Ucciwego Sebastyana Pawlickiego także o zniewagę na gospodzie y wrażanie się między pocztowych. Sąd między Stronami sprawy wyrozumiawszy nakazuie ażeby za syna ponieważ go Sądowi nie stawił poszedł na więzienie w którym więzieniu maią siedzieć y z Zygą [Ligcem?] dzień ieden a po wyjściu z więzienia maią przy ludziach przeprosić, a że zaś był nieraz od Sądu napominany syn pozwanego ażeby skargi nie było na niego a iednak zachodzą skargi więc ma dać pozwany za syna Sądowi grzywnę iednę.
Sub Eodem Actu.
W sprawie y Akcyi między pracowitym Matyaszem Pełką ze Wsi Wilkołaza Aktorem A Pozwanym Ucciwym Woyciechem Tokarczykiem Przedmieszczaninem Kraśnickim oto ratione Złotych Ośmiu które pożyczył był Pozwany u Aktora na pogrzeb Walentego Tokarczyka Brata swego, pomieniony Pozwany miał piłę tracką kupioną za iego własne pieniądze za Złotych Ośm y gro: 18 którey używali z Kazimierzem Pełką Bratem Aktorowym któren podupadłszy pod czas złych czasów, tenże Aktor mówił do Pozwanego ażeby tę piłę dał Kazimierzowi Pełce Bratu iego za te Złotych ośm wyżey wyrażone, użaliwszy się Brata swego aby się mógł żywić z dziatkami swemi, a do tego na ten czas nie bawiłszy był Pozwany trackiey gdyż się innego rzemiosła uczył. Cora iego mówię Pozwany że za te Złotych Ośm dał piłę Bratu Aktorowemu, którą to piłę zysuł Brat Aktorów więcey niż złote potym niewiedząc iakim sposobem odebrał Aktor tę piłę od Kazimierza Brata swego, y dał ią Stanisławowi Flisakowi Szwagrowi Pozwanego Sąd między Stronami sprawy wyrozumiawszy nakazuie Woyciechowi Tokarczykowi aby dał Matyaszowi Pełce Złotych dwa u Brata swego za to co piłą mógł zniwaty czasz aby się upominał o Złotych ośm, do Stanisława Flisaka ma iść aby mu dał Zło: cztery gdyż przy nim leży.""",
        "kwoty_podatki": "1 grzywna (sądowi); 8 zł / 8 zł 18 gr -> 2 zł + 4 zł (piła tracka)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "231",
        "pagina": "115v",
        "data_rok": "1748 (13 III)",
        "osoby_i_podmioty": "Łukasz Głowacki (aktor); Tomasz Rachoń (Uczciwy, pozwany); Kolegiata Sandomierska (wzm.); Mortek Abramowicz (Niewierny, aktor); Wojciech Łakowski (Uczciwy, pozwany)",
        "kategoria": "Spór o niedoszłą sprzedaż pola (46 zł) / Długi wymiarowe M. Abramowicza",
        "opis_sprawy": "Wyrok Łukasza Głowackiego przeciw Tomaszowi Rachoniowi o zerwaną umowę kupna pola za 46 zł (pozwany sprzedał wołu i krowę w Szczebrzeszynie i zasiał pszenicę, aktor odjechał do Warszawy, po powrocie zerwał targ i zasiał owies — sąd karze obie strony grzywnami i nakazuje pozwanemu oddać 1 korzec owsa oraz 1 zł czynszu na decymę do Kolegiaty Sandomierskiej); początek sprawy Mortka Abramowicza przeciw Wojciechowi Łakowskiemu (dekret z 28 IV 1745).",
        "transkrypcja": """115v.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Dominicam Reminiscere Proxima Anno Dni 1748.
W sprawie y Akcyi między Łukaszem Głowackim Aktorem A Pozwanym Ucciwym Tomaszem Rachoniem oto ratione pola które miał Pozwany ztargować u Aktora za Złotych Czterdzieści Sześć a ten targ uczynili między sobą na polu przy którym targu nie było nikogo tylko sami dwa y zaraz Aktor kazał się Pozwanemu starać się o pieniądze aby mu ich dał na Jarmarku Szczebrzeskim na Święty Łukasz za które pieniądze przedał Pozwany Wołu y Krowę a Aktor odiechał do Warszawy na Kommendę, po odieździe Aktorowym uprawił Pozwany na polu Aktorowym stayko ćwierćnie na pszenicę y zasiał mniemaiąc że według umowy y targu pieniądze Aktor odbierze od Pozwanego, powróciwszy Aktor z Warszawy zrzucił się z targu że pieniędzy niechciał odbierać mówiąc żem ia żartował niemam do przedania, a oto stayko co zasiał pozwany, to nie obfetał Aktor Pozwanego ani pozywał że bez iego wiadomości zasiał, ale na Wiosnę nic nie mówiący Pozwanemu na iego własnym polu te stayko ćwierćnie na zimę pokładane, na Wiosnę złomione na jęczmień miało bydź uprawne, w to mignął Aktor nocnym sposobem zasiał owies. Późniey zboże tak owies iako y pszenicę Pozwany zebrał y zwiózł do swey stodoły bez wiadomości Aktora. Sąd między Stronami sprawy wyrozumiawszy ażeby obiedwie Strony popadły grzywny że sobie papadłe wiolencye poczyniły tylko że przekazał Aktor ażeby Wóyt Przedmieyski odebrał od pozwanego czynszu na Decymę do Kolegiaty Sandomierskiey Złoty ieden któren złoty dał Pozwany za Aktora do którego złotego Sąd nakazuie Pozwanemu ażeby dał Aktorowi korzec owsa ieden.
Sub Eodem Actu.
W sprawie y Akcyi między Niewiernym Mortkiem Abramowiczem Aktorem sprawy A Pozwanym Ucciwym Woyciechem Łakowskim stanął Dekret Sub Actu Feria Quarta ante Festum Sanctorum Philippi et Jacobi Apostolorum Proxima Anno Dni 1745 w którym Dekrecie pretensyi uznano Aktorowych do Pozwanego iako pieniędzmi gotowemi nabranych za siekierę y za...""",
        "kwoty_podatki": "46 zł (niedoszły targ pola); 1 zł (decyma do Kolegiaty Sandomierskiej); 1 korzec owsa",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "232",
        "pagina": "116",
        "data_rok": "1748 (13 III)",
        "osoby_i_podmioty": "Mortek Abramowicz (Niewierny, aktor); Wojciech Łakowski (Uczciwy, pozwany); Wójt Przedmiejski (świadek, wzm.); Eliasz Moskowicz (Niewierny, świadek, wzm.)",
        "kategoria": "Rozliczenie długów i miodu (M. Abramowicz vs W. Łakowski)",
        "opis_sprawy": "Ciąg dalszy rozliczenia między Mortkiem Abramowiczem a Wojciechem Łakowskim: komplanacja z 1745 r. na 12 zł 20 gr, 2 zł 3 gr na pogłówne (zeznanie wójta przedmiejskiego), 6 zł 7 gr długu i 16 zł 15 gr za wymiar (razem 37 zł 15 gr) zestawione z pretensją pozwanego o faskę miodu za 18 zł (świadek Eliasz Moskowicz) i garniec miodu za 8 zł (sąd szacuje miód po 4 zł = 20 zł).",
        "transkrypcja": """116.
trunek Złotych Siedmnaście y groszy 10 do których Pozwany nie przyznał y grosza iednego mówiąc żem niewinien, tedy Sąd nakazał aby Pozwany samowtór odprzysiągł się iako niewinien, któremu Dekretowi Pozwany zadosyć nie uczynił gdyż nie przysiągł, ale zamiast przysięgi uprosił sobie Pozwany dwóch Mężów wiary godnych na Komplanacyją ażeby mu Aktor ustąpił, co Aktor przy tych Mężach ustąpił od Złotych siedmnastu y groszy 10, Złotych Cztery y groszy 20, a bez przysięgi aby oddał Złotych dwanaście y groszy 20. Item Aktor po tymże Dekrecie dał pozwanemu na pogłowne Złotych dwa groszy 3, na co świadka postawił Wóyta Przedmieyskiego iako przy nim dał któren zeznał żem ia wziął na pogłowne Zło: 2 gr: 3. Item powiada Aktor żem dał Pozwanemu Złotych sześć nierazem y groszy siedm których Pozwany nie przyznaie. Co czyni Summy Dekretowey tych co Aktor ustąpił Zło: 21 gr: 0. Item żalił się Aktor na Pozwanego Sub Actu Feria Quarta post Festum Sanctae Agnetis Virginis et Martyris Proxima Anno Dni 1748 że mu winien za dawny wymiar półtora korca za któren wymiar według targu po czemu na ten czas był należy się Zło: 16 groszy 15 który wymiar Pozwany przyznał żem wziął półtora korca, za tenże wymiar miał Pozwany nakazano aby oddał Aktorowi nazaiutrz po Świętym Macieiu Apostole w Roku Teraźnieyszym. Wyrzuciwszy czyni tedy wszystkiego długu y z wymiarem Złotych 37 gr: 15. Pozwany zaś pretenduie sobie u Aktora faskę miodu którą dał Aktorowi w Roku 1745 tym Złotych Ośmnaście iako innym Żydom przedawał po Zło: 18 co Sąd dla lepszego dokumentu posyłał do Eliasza Moskowicza który był kupił tę faskę u Pozwanego ale tenże Eliasz Żyd zeznał że prawda dałem Zło: 18 ale ta faska była z góry miodu y nie była tako powontorzana iako teraz. Item w Roku 1747 w Jesieni dał Pozwany Aktorowi miodu garniec za któren garniec miodu pretenduie sobie Zło: ośm. Aktor zaś powiada że ta faska nie była pełna y nie była powontorzana. Sąd tedy uważając aby dłuższey sprzeczki nie było dla lepszego dokumentu kazał wymierzyć tę faskę po tey kryze iak z miodem wziął Aktor y garniec co wymierzyli iak w faśce tak y w garńcu garcy pięć, garniec zaś miodu Sąd rachuje po Zło: 4 iako inni ludzie przedaią według powieści kupców...""",
        "kwoty_podatki": "12 zł 20 gr; 2 zł 3 gr; 6 zł 7 gr; 16 zł 15 gr -> 37 zł 15 gr; 20 zł (miód)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "233",
        "pagina": "116v",
        "data_rok": "1748 (13 III – 11 IV)",
        "osoby_i_podmioty": "Mortek Abramowicz (Niewierny, aktor); Wojciech Łakowski (Uczciwy, pozwany); Jan Cielej (Uczciwy, pozwany); Abel Moskowicz (Niewierny, protestant); Litman Gutmanowicz (Niewierny, zięć Wechowej, obwiniony)",
        "kategoria": "Wyrok M. Abramowicza (13 zł 22 gr) / Spór M. Abramowicza z J. Cielejem (45 zł kapitału) / Protestacja o szynk wina",
        "opis_sprawy": "Dokończenie wyroku Mortka Abramowicza przeciw Wojciechowi Łakowskiemu (nakaz zapłaty 13 zł 22 gr i więzienie); wyrok Mortka Abramowicza przeciw Janowi Cielejowi o 18 zł 20 gr za wymiar przy okazanej karcie na 45 zł kapitału i 33 zł prowizji (nakaz zapłaty 18 zł 20 gr dziś lub więzienie i komplanacja o dług z karty); początek protestacji Abela Moskowicza przeciw Litmanowi Gutmanowiczowi.",
        "transkrypcja": """116v.
y przedawców Sąd za ten miód należy się Złotych Dwadzieścia temuż Pozwanemu należy się od Aktora od naprawy siekiery Złoty ieden Sąd między Stronami sprawy wyrozumiawszy lubo by się należało Pozwanemu aby oddał Aktorowi Złotych Szesnaście y groszy piętnaście, ale Sąd uważając na to że na Zło: 6 y groszy siedm nie masz słusznego dokumentu Więc unikając Obrazy Pana Boga to Zło: 6 y groszy siedm na pół rozcina ma tedy dać Pozwany Aktorowi Zło: 13 y groszy 22 po przeczytanym Dekrecie ma pozwany iść na więzienie z którego nie wyjdzie póki nie będzie oddano Aktorowi co iest Dekretem nakazano.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Reminiscere Proxima Anno Dni 1748.
W sprawie y Akcyi między Niewiernym Mortkiem Abramowiczem Aktorem sprawy A Pozwanym Ucciwym Janem Cielejem oto ratione Złotych przyznanych za wymiar Zło: 18/20 Item pokazał kartę Aktor na Pozwanego od lat 16 daną na Złotych 45 kapitału y na Złotych 33 prowizyi Pozwany powiada żem ia Aktorowi dawał przez te czasy to miodem to pieniędzmi to furami odwoziłem, Aktor zaś powiada co powiadasz że pod czas wziął po trosze miodu tom brał za prowizyją od kapitału Zło: 45 a pieniędzmi com brał tom dawał na te wymiary y na różne potrzeby pieniądze ode mnie brali. Sąd między Stronami sprawy wyrozumiawszy nakazuie aby Zło: 18 y gro: 20 za wymiar oddał dziś zaraz inquantum by nie oddał aby poszedł na więzienie iutro Aktora z którego nie wyjdzie póki nie odda. Ten zaś dług na który Aktor pokazał kartę na Pozwanego aby sobie Strony wzięli ludzi na komplanacyją aby ich pogodzili.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quinta ante Dominicam Paschae Proxima Anno Dni 1748.
Przed tymże Urzędem personaliter stanąwszy Niewierny Abel Moskowicz Solennie z Wielkim żalem protestował się przeciw Niewiernemu...""",
        "kwoty_podatki": "13 zł 22 gr (Łakowski); 18 zł 20 gr + 45 zł kapitału + 33 zł prowizji (Cielej)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "234",
        "pagina": "117",
        "data_rok": "1748 (11–24 IV)",
        "osoby_i_podmioty": "Abel Moskowicz (Niewierny, protestant); Litman Gutmanowicz (Niewierny, zięć Wechowej, obwiniony); Wechowa Arendarka Furomiecka [Turowiecka?] Wdowa (teściowa Litmana, wzm.); Jan Kępa (Uczciwy, przedmieszczanin kraśnicki, kwitujący); Jan Kępa (ojciec, nieboszczyk, wzm.); Adam Potokowicz (nieboszczyk, wzm.); Zofia Ćwiekowa (siostra Jana Kępy, wzm.); Franciszek Potokowicz (Sławetny, wykupujący)",
        "kategoria": "Protestacja o monopol szynku wina (500 grzywien) / Kwitacja Jana Kępy z niwki Potokowiczowskiej (32 zł 15 gr)",
        "opis_sprawy": "Dokończenie protestacji Abela Moskowicza przeciw Litmanowi Gutmanowiczowi zięciowi Wechowej Arendarki o szynkowanie wina w święta żydowskie wbrew konsensowi pańskiemu pod rygorem 500 grzywien; kwitacja Jana Kępy dla Franciszka Potokowicza z 32 zł 15 gr przy wykupie połowy niwki Potokowiczowskiej (zapisanej za 65 zł przez Adama Potokowicza Janowi Kępie i jego siostrze Zofii Ćwiekowej, podpis krzyżem '+'); początek wpisu z 24 IV 1748.",
        "transkrypcja": """117.
wiernemu Litmanowi Gutmanowiczowi Zięciowi Wechowej Arendarki Furomieckiey Wdowy który nie pamiętając na to że od Domu do Domu obchodząc y opowiadając Panowie z Pisarzem tym wszystkim którzy tylko w Mieście Kraśniku wino szynkowali oraz y Konsens o tymże czytali każdemu z Osobna JW Pana y Dobrodzieja naszego ażeby się nie ważyli pod rygorem Grzywien Pięćset na Skarb Pański dostać się mogących kto by miał winem szynkować tylko ieden Zapis na co pomieniony Litman Gutmanowicz nie uważając winem na Święta Żydowskie szynkuie. Oco iterum atque iterum Protestant protestował się.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Conductus Proxima Anno Dni 1748.
Przed Urzędem y Aktami Wóytowskiemi Ławniczemi Przysięgłemi Kraśnickiemi Osobiscie stanąwszy Ucciwy Jan Kępa Przedmieszczanin Kraśnicki zeznał y słowy wyraźliwemi wyznał że Nieboszczyk Jan Kępa ociec móy dał był na Niwkę Potokowiczowską pożyczanym sposobem do oddania pieniędzy Nieboszczykowi Adamowi Potokowiczowi Złotych sześćdziesiąt pięć, którą to pomienioną Niwkę Nieboszczyk Jan Kępa ociec nasz Testamentem podzielił mnie niżey wyrażonemu iednę połowę a drugą połowę Zofii Ćwiekowey siostrze moiey. Teraz tedy iako naturalny Sukcessor Sławetny Franciszek Potokowicz jako swoią własną Sukcessyją ode mnie wykupił od którego odebrałem do rąk moich rzetelnie odliczonych pieniędzy Złotych trzydzieści dwa y groszy piętnaście z których odebrania y rzetelnego odliczenia kwituję Czasy Wiecznemi. A że zaś na tę niwkę miałem kartę od Nieboszczyka Adama Potokowicza którą mi skradziono y innych tak wiele kart y innych rzeczy inquantum by ta karta miała się kiedy pojawić albo do rąk moich Sukcessorów dostać się to ta karta na tę Niwkę żadnego waloru nie powinna mieć gdyż się iuż stało zadosyć z tey Niwki od pomienionego Sław: Franciszka Potokowicza na co iako pisać nieumiejący swą ręką własną kładę Znak Krzyża Świętego Jan Kępa +.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Dominicam Conductus Proxima Anno Dni 1748.""",
        "kwoty_podatki": "500 grzywien (rygor konsensu); 65 zł -> 32 zł 15 gr (wykup połowy niwki)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "235",
        "pagina": "117v",
        "data_rok": "1748 (24 IV)",
        "osoby_i_podmioty": "Jan Biniaszowski (Uczciwy, aktor); Antoni Kępa (Uczciwy, pozwany z małżonką); Ewa Potokowiczowa Wdowa (Sławetna, aktorka); Agnieszka Insłowińska [Justowińska?] Wdowa (Uczciwa, pozwana); Józef Szymkowski (Imć Ksiądz, Przeor Konwentu Kraśnickiego, odbiorca); Stanisław (nieboszczyk mąż E. Potokowiczowej, wzm.); Adam (nieboszczyk mąż E. Potokowiczowej, wzm.); Marcin Ćwiek (Uczciwy, zbywca); Zofia Ćwiekowa (żona Marcina, zbywczyni)",
        "kategoria": "Dylacja (Biniaszowski vs Kępa) / Wyrok o 18 zł 22 gr na Msze św. / Zapis M. i Z. Ćwieków",
        "opis_sprawy": "Dylacja w sprawie Jana Biniaszowskiego przeciw Antoniemu Kępie i ich małżonkom o pobicie na rynku; wyrok w sprawie Sławetnej Ewy Potokowiczowej Wdowy przeciw Agnieszce Insłowińskiej Wdowie o 37 zł długu (po odliczeniu 18 zł 8 gr wydatków w chorobie zostało 18 zł 22 gr, które pozwana ma oddać Przeorowi ks. Szymkowskiemu w trzech ratach na Msze św. za dusze zmarłych mężów aktorki Stanisława i Adama); początek zeznania Marcina i Zofii Ćwieków.",
        "transkrypcja": """117v.
W sprawie y Akcyi między Ucciwym Janem Biniaszowskim Aktorem A Pozwanym Ucciwym Antonim Kępą y ich Małżonkami iako Aktora tak y Pozwanego oto ratione pobicia Aktora na rynku, na co świadkowma iż którzy przy tym powadzeniu się byli sami iako Aktor tak y Pozwany na świadków zabieraią się. Zaczyn Sąd daie dylacyją do Piątku blisko przyszłego aby świadectwo stawili.
Sub Eodem Actu.
W sprawie y Akcyi między Sławetną Ewą Potokowiczową Wdową Aktorką A Pozwaną Ucciwą Agnieszką Insłowińską Wdową oto ratione winnego długu które została Pozwana Aktorce takowym sposobem naprzód od trzech wieprzków Zło: iedenaście. Item leżąc Aktorka w chorobie dała Pozwaney do schowania Złotych Dwadzieścia sześć czyni tak winnych iako y tych co dała Aktorka do schowania Zło: 37. Na te pomienione Zło: 37 wydała Pozwana na Aktorkę na różne rzeczy w chorobie leżącą Zło: pięć potym wzięła Aktorka od Pozwaney Złotych Dwanaście item wzięła tynfa iednego. Uczyni odebranych y wydanych pieniędzy Zło: ośmnaście gro: ośm, zostało winna Pozwana Aktorce Złotych ośmnaście y groszy dwadzieścia dwa Sąd między Stronami sprawy zważywszy nakazuie Pozwaney aby oddała do rąk IMci Xiędza Szymkowskiego Przeora Konwentu Kraśnickiego trzema ratami które odkazała Aktorka na Msze święte za dusze Nieboszczyków Stanisława y Adama Mężów swoich Zło: ośmnaście gro: 22 trzema ratami dwiema ratami po Złotych sześć a trzecia rata Zło: 6 y gro: 22, pierwsza rata na Święty Jan, druga rata na Święty Kilian trzecia rata na Wniebowzięcie Nayświętszey Panny Maryi, które to pieniądze Zło: 18 y gro: 22 aby na Termin wyżey wyrażony punktualnie oddawane były powtórnie Sąd Pozwaney nakazuie.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Marcin Ćwiek y Zofia Małżonka iego Przedmieszczanie Kraśniccy zdrowi na ciele y umyśle nie przymuszeni ani żadnym błędem uwiedzeni...""",
        "kwoty_podatki": "37 zł - 18 zł 8 gr = 18 zł 22 gr (na Msze św., raty: 6 zł, 6 zł, 6 zł 22 gr)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "236",
        "pagina": "118",
        "data_rok": "1748 (24–26 IV)",
        "osoby_i_podmioty": "Marcin Ćwiek (Uczciwy, zbywca); Zofia Ćwiekowa (żona Marcina, zbywczyni); Jan Kępa (nieboszczyk ojciec Zofii, wzm.); Jan Kępa (brat Zofii, wzm.); Maciej Łapka (sąsiad, wzm.); Michał (nabywca); Zofia (żona Michała, nabywczyni); Kazimierz Młynarski (Uczciwy, otrzymujący libertację); Katarzyna Russakowa Wdowa (Uczciwa, aktorka); Agnieszka Wardęzyna (Uczciwa, pozwana); Maciej Łyssak (Uczciwy, aktor); Kazimierzowa Łyssakowa Wdowa (macocha Macieja, pozwana)",
        "kategoria": "Sprzedaż kwatery Kępińskiej (20 zł) / Libertacja K. Młynarskiego (6 lat) / Spory spadkowe",
        "opis_sprawy": "Dokończenie sprzedaży kwatery pola zwanej Kępińską na Piasku przez Marcina i Zofię Ćwieków Michałowi i Zofii małżonkom za 20 zł (podpisy krzyżami '+'); udzielenie 6-letniej libertacji od podatków i szarwarków miejskich (z wyjątkiem podatków Rzeczypospolitej) Uczciwemu Kazimierzowi Młynarskiemu; nakazy wyboru sąsiadów w sprawach spadkowych Katarzyny Russakowej Wdowy przeciw Agnieszce Wardęzynie oraz Macieja Łyssaka przeciw macosze Kazimierzowej Łyssakowej Wdowie.",
        "transkrypcja": """118.
iarownie dobrowolnie zeznali y wyznali Iż Oni maiąc Testamentem legowaną od Nieboszczyka Jana Kępy Oycowską Kwaterę pola pomienioney Zofii Ćwiekowey zwaną Kępińską na Przedmieściu Piasku leżącą między miedzami z iedney Łapki z drugiey strony samego Jana Kępy którą kwaterę tenże pomieniony Nieboszczyk Jan Kępa Janowi Kępie Synowi swemu także Testamentem legował, będąc tedy potrzebni grosza pomienieni Ćwiekowie Małżonkowie załyną ią pomienionemu Michałowi i tegoż Zofii Małżonce y Ich Sukcessorom przedali za Summę Złotych Dwadzieścia Czasy Wiecznemi na siebie Prawa ani Własności do pomienioney kwatery Kępińskiey nie zostawią ale na pomienionych Kupców y ich Sukcessorów wiecznemi przepisuiąc ich do wolney Urzędney Intromissyi y spokoyney Possessyi submittuią się też pomienieni Przedawcy Kupców swoich od Wszelakiey Impertyi osób tak pobliższych iako y odległych iako potrzeba bronić y uwalniać raco taż się im stało zadosyć za tę kwaterę iako pisać nieumieiętni swemi rękami Znaki Krzyża Świętego położyli Marcin Ćwiek + Zofia Ćwiekowa +.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Kazimierz Młynarski żądał od pomienionego Urzędu ażeby mu była dana libertacyja od podatków y szarwarków. Zaczyn Urząd Oboyny tak Wóytowski Ławniczy y Radziecki stosuiąc się do dawnych Zwyczajów daie libertacyją do Roka Sześciu Niedziel od podatków Mieyskich, krom tych podatków które się należy do Rzeczy Pospolitey iako Pogłównego y innych broń Boże uchwalonych w Woiewództwie podatków.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Dominicam Conductus Proxima Anno Dni 1748.
W sprawie y Akcyi między Ucciwą Katarzyną Russakową Wdową Aktorką A Pozwaną Ucciwą Agnieszką Wardęzyną oto ratione Sukcessyi w Gruntach po Ich Rodzicach pozostałey Sąd między Stronami sprawy wyrozumiawszy nakazuie Stronom ażeby sobie wzięły po dwóch sąsiadów ażeby ci Miedzy niemi podział uczynili z któremi po uczynionym podziale maią stanąć do zeznania w Urzędzie.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Maciejem Łyssakiem Aktorem A Pozwaną Kazimierzową Łyssakową Macochą Wdową oto ratione Sukcessyi po Oycze pozostałey w tey sprawie Sąd nakazuie Stronom...""",
        "kwoty_podatki": "20 zł (kwatera Kępińska); 6 lat libertacji (K. Młynarski)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "237",
        "pagina": "118v",
        "data_rok": "1748 (26 IV)",
        "osoby_i_podmioty": "Maciej Łyssak (Uczciwy, aktor); Kazimierzowa Łyssakowa Wdowa (pozwana); Wawrzyniec Starobracik [Starobrat] (Uczciwy, pozwany); Stanisław Kilianek (Uczciwy, świadek z 1744, wzm.); Augustyn Piotrowczyk (Uczciwy, świadek z 1744, wzm.); Łukasz Starobrat (nieboszczyk, wzm.); Kazimierz Łyssak (nieboszczyk ojciec Macieja, wzm.); Katarzyna Russakowa Wdowa (Uczciwa, komplanująca); Agnieszka Wardęzyna (Uczciwa, siostra Katarzyny, komplanująca)",
        "kategoria": "Wyrok o ćwierć Starobratowską (46 zł 2 gr) / Początek komplanacji sióstr Russakowej i Wardęzyny",
        "opis_sprawy": "Dokończenie nakazu w sprawie Macieja Łyssaka z macochą; wyrok Macieja Łyssaka przeciw Wawrzyńcowi Starobracikowi o ćwierć pola Starobratowską (po matce aktora, siostrze nieboszczyka Łukasza Starobrata, mimo dekretu z 27 V 1744 r. na rzecz pozwanego — nakaz spłaty 46 zł 2 gr aktorowi w 3 niedziele); początek komplanacji sióstr Katarzyny Russakowej Wdowy (52 zł pretensji, uznane 39 zł 5 gr) i Agnieszki Wardęzyny (12 lat mieszkania w chałupie).",
        "transkrypcja": """118v.
ażeby sobie wzięli Sąsiadów po dwóch którzy ażeby ich pomiarkowali iż są wiadomi co mogło zostać.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Maciejem Łyssakiem Aktorem A Pozwanym Ucciwym Wawrzyńcem Starobracikiem oto ratione Ćwierci pola nazwaney Starobratowska którą ćwierć pola za zeznaniem Ucciwych Stanisława Kilianka y Augustyna Piotrowczyka Urząd Oboyny uznał bliskim Sukcessorem Wawrzyńca Starobracika y Dekretem przysądził Sub Actu Feria Quarta ante Festum Corporis Christi Proxima Anno Domini 1744 przez te czasy żaden nie odzywał się do tey ćwierci aż teraz Aktor odezwał się po swey Matce która była siostra rodzona Nieboszczyka Łukasza Starobrata Oyca Pozwanego Sąd między Stronami sprawy wyrozumiawszy a lubo by Aktor nie powinien tey ćwierci żadnego zpalunku mieć według Prawa iż przez tak długi czas nie upominał się ani Nieboszczyk Kazimierz Łyssak Ociec Aktorów do tego skarżąc się o Prawo Pozwany z Oyczymem swym krom omieszkania pretenduią co wydali przez Rok Zło: 46 = gro: 2 za które pieniądze kupił by inną ćwierć, iednak ażeby miał iaką pamiątkę z teyże ćwierci Sąd nakazuie Pozwanemu ażeby dał Aktorowi od Aktu dzisieyszego za Niedziel trzy Złotych ośm po którey odebraniu nie powinien się interessować do tey ćwierci ani Sukcessorowie iego.
Sub Eodem Actu.
Między Ucciwą Katarzyną Russakową Wdową z iedney y między Ucciwą Agnieszką Wardęzyną Siostrami rodzonemi z drugiey strony którym Dekretem nakazano ażeby sobie wzięli ludzi za przyjaciół ażeby ich w ich pretensyach do siebie maiących pogodzili oraz y w Gruntach komu grunt któremu należeć, których to pretensyi pokazała Katarzyna Russakowa Złotych pięćdziesiąt dwa przyznanych krom innych pretensyi których wynosiło na drugie pięćdziesiąt złotych, Agnieszka Wardęzyna pokazała pretensyi samych pieniężnych przyznanych Złotych Dwanaście y groszy 25 wytrąciwszy tedy Złotych 12 y gr: 25 z Złotych 52 ostaie się tychże przyznanych pretensyi Zło: 39 gr: 5. Zaś pomieniona Katarzyna Russakowa wniosła skargę że więcey...""",
        "kwoty_podatki": "46 zł 2 gr -> 8 zł (Starobracik); 52 zł - 12 zł 25 gr = 39 zł 5 gr (Russakowa vs Wardęzyna)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "238",
        "pagina": "119",
        "data_rok": "1748 (26 IV – 1 V)",
        "osoby_i_podmioty": "Katarzyna Russakowa Wdowa (komplanująca); Agnieszka Wardęzyna (komplanująca); Joachim Karabuł (komplanator); Mikołaj Biegay (komplanator); Jan Ćwiek (komplanator); Maciej Wilczyński (komplanator); Wojciech Tokarczyk (komplanator); Jan Kępa (komplanator); Antoni Tokarczyk (komplanator); Antoni Troyczak (komplanator); Maciej Łyssak (wzm.); Marcin Rymarczyk [Marcin Rymarz] (Uczciwy, komplanujący); Pawłowa Rymarzowa Wdowa [Gertruda Rymarzowa] (Uczciwa, komplanująca); Sebastyan Rymarz (nieboszczyk, wzm.)",
        "kategoria": "Dokończenie komplanacji Russakowej i Wardęzyny / Dekrety o sukcesję po Sebastyanie Rymarzu",
        "opis_sprawy": "Dokończenie komplanacji sióstr Katarzyny Russakowej Wdowy i Agnieszki Wardęzyny (Katarzyna pozostaje przy chałupie i niwce Kępińskiej, Agnieszka otrzymuje 1,5 ćwierci pola na Podlesiu, kwaterę na Piasku oraz 6 zł za nawóz i ustępuje z chałupy; podpisy krzyżem 8 komplanatorów i obu sióstr); wpisy dekretów z 26 IV i 1 V 1748 r. w sprawie sukcesji po Sebastyanie Rymarzu (chałupa, stodoła i ćwierć na Zarzeczu) między Marcinem Rymarczykiem a Pawłową Rymarzową Wdową.",
        "transkrypcja": """119.
Chałupie siedzi pomieniona Agnieszka Wardężyna od Lat dwunastu które opuścili z Mężem swoim przez te lata. Tedyż niżey wyrażeni na podpisach swoich Komplanatorowie Stron Obudwóch kontrowersyi przesłuchawszy Sądem swoim komplanatorskim nakazuią a ponieważ ma pomieniona Katarzyna Russakowa przyznanych pretensyi Zło: 39 gr: 5 do tego że tey iest Chałupa z Mężem iey nieboszczykiem postawiona na Niwce nazwanej którą po rodzicach w którey Agnieszka z mężem swym mieszkali y opuścili tedyż w im spłacunku z teyże Niwki teyże Katarzynie Russakowey przy swoim długu bliższą czynią Sukcessorkę do teyże Niwki wiecznemi czasy do którey Niwki nie ma się interessować Agnieszka Wardężyna ani Sukcessorowie iey, Agnieszce zaś Ciż Komplanatorowie przysądzili półtorey ćwierci pola które pole leżące na Podlesiu a kwaterę na Przedmieściu Piasku do tych półtora ćwierci za nawóz aby dała Katarzyna Russakowa Agnieszce Wardęzyney Zło: sześć a po odebraniu Złotych sześciu ażeby z chałupy ustąpiła. Inne zaś pretensye które kolwiek miały do siebie to wszystkie umarzaią na co iako pisać nieumiejące Znaki krzyża świętego położyli Katarzyna Russakowa + Agnieszka Wardężyna + Joachim Karabuł + Mikołay Biegay + Jan Ćwiek + Maciey Wilczyński + Woyciech Tokarczyk + Jan Kępa + Antoni Tokarczyk + Antoni Troyczak +.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Dominicam Misericordiae Proxima Anno Dni 1748.
Z Dekretu nakazanego Sub Actu Feria Sexta post Dominicam Conductus Proxima Anno Dni 1748 Ucciwemu Maciejowi Łyssakowi aby... Marcinowi Rymarczykowi ażeby sobie wziął Ludzi z swoiey Strony także y Ucciwey Pawłowey Rymarzowey Wdowie na zgodę o Sukcessyi po Oycu swoim Sebastyanie Rymarzu po którym zostały pobudynki y stodoła.
Z Dekretu nakazanego Sub Actu Feria Sexta post Dominicam Oculi Proxima Anno Dni 1748 ażeby sobie wziął Ludzi Ucciwy Marcin Rymarczyk y Ucciwa Pawłowa Rymarzowa Wdowa którey Sukcessyi iest Sukcessyw było takować ćwierć pola na Przedmieściu Zarzeczu...""",
        "kwoty_podatki": "6 zł (za nawóz)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "239",
        "pagina": "119v",
        "data_rok": "1748 (1 V)",
        "osoby_i_podmioty": "Sebastyan Rymarz (nieboszczyk, wzm.); Paweł Rymarz (nieboszczyk syn Sebastyana, wzm.); Bartłomiej Rymarz (nieboszczyk syn Sebastyana, wzm.); Marcin Rymarczyk [Marcin Rymarz] (syn Sebastyana, komplanujący); Gertruda Rymarzowa [Pawłowa Rymarzowa Wdowa] (wdowa po Pawle, komplanująca); Jan Cielej (nabywca ćwierci, wzm.); Tomasz Młynarczyk (dzierżawca kwatery, wzm.); Mikołaj Biegay (Sławetny, komplanator); Antoni Tokarz (komplanator); Bartłomiej Rzadkowski (Uczciwy, komplanator); Jan Kępa (Uczciwy, komplanator)",
        "kategoria": "Komplanacja spadkowa po Sebastyanie Rymarzu (15 zł)",
        "opis_sprawy": "Dokończenie komplanacji w sprawie spadku po Sebastyanie Rymarzu (ojcu Pawła, Bartłomieja i Marcina): ponieważ wdowa po Pawle Rymarzu (Gertruda Rymarzowa) sprzedała już ćwierć pola Janowi Cielejowi, a na spłatę 90 zł rzekomych długów nie ma karty, komplanatorzy przyznają pozostałą kwaterę pola (sianą przez Tomasza Młynarczyka) Marcinowi Rymarzowi z dopłatą 15 zł od Gertrudy; podpisy krzyżami i 4 komplanatorów (Mikołaj Biegay, Antoni Tokarz, Bartłomiej Rzadkowski, Jan Kępa).",
        "transkrypcja": """119v.
na teyże ćwierci była Chałupa Stodoła Chlew zabrodły y półkopie, do którey ćwierci był Sukcessorem Nieboszczyk Sebastyan Rymarczyk między bracią swą młodszą których przed nim było dwóch Paweł y Bartłomiej a trzeci tenże Sebastyan, na teyże ćwierci według powieści pomienioney Pawłowey Rymarzowey powtórnego Małżeństwa Pawła Rymarza Małżonki która powiedziała przed niżey wyrażonemi Ludźmi na tę komplanacyją zasiadaiącemi że móy Nieboszczyk płacił dług Złotych dziewięćdziesiąt które zostały były winne na teyże ćwierci y pobudynkach ale któren dług żadney karty niemaią iako ich wypłacał, a tę ćwierć sobie y pobudynki poprzedawał za żywota swego, także nim umierał miał Testamentem legować na swoie dzieci powtórnego Małżeństwa, Teraz tedy dosiągłszy pomieniony Marcin Rymarz wiedząc z ludzi że Jego Nieboszczyk miał mieć ćwierć pola y pobudynki za które pobudynki gdyż to był iuż pognity a co lepsze do swego domu zabrał iednak za zgnitki wziął Zło: 24 a teraz po śmierci Męża swego taż Pawłowa Rymarzowa przedała ćwierć Janowi Cieleiowi a kwatera pola ieszcze iest. A ponieważ na ten dług żadnego dokumentu nie pokazano y nic wypłat iey Nieboszczyk Mąż Zaczyn pomienionemu Marcinowi Rymarzowi przysądzamy kwaterę pola którą teraz zasiewa Tomasz Młynarczyk a według Testamentu Męża swego aby wypłaciła z tey ćwierci którą przedała do teyże kwatery temuż aby dodała złotych piętnaście z teyże ćwierci którą przedała za drzewo które Mąż Nieboszczyk poprzedał na co iako się maią kontentować podpisali się Znakami krzyża świętego Gertruda Rymarzowa + Marcin Rymarz + na teyże komplanacyi byli z Strony Marcina Rymarza Sławetny Mikołay Biegay Antoni Tokarz z Strony zaś Gertrudy Rymarzowey Wdowy byli Ucciwi Bartłomiej Rzadkowski y Jan Kępa.""",
        "kwoty_podatki": "90 zł (nieudokumentowany dług); 24 zł (zgnitki); 15 zł (dopłata Gertrudy)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "240",
        "pagina": "120",
        "data_rok": "1748 (2–6 V)",
        "osoby_i_podmioty": "Mikołaj Biegay (Sławetny, komplanator); Józef Jazdzyk (Sławetny, komplanator); Augustyn Piotrowczyk (Uczciwy, komplanator); Bartłomiej Rzadkowski (Uczciwy, komplanator); Marcin Koza (Uczciwy, komplanator); Teresa Łyssakowa Wdowa (Uczciwa, komplanująca); Kazimierz Łyssak (zmarły mąż Teresy, wzm.); Maciej Łyssak (Uczciwy, pasierb Teresy, komplanujący); Maryanna Łyssakowa (żona Macieja, komplanująca)",
        "kategoria": "Ugoda macochy Teresy Łyssakowej z pasierbem Maciejem Łyssakiem (ogród na Podzamczu)",
        "opis_sprawy": "Ugoda przed 5 komplanatorami między Teresą Łyssakową Wdową po Kazimierzu Łyssaku a jej pasierbem Maciejem Łyssakiem i jego żoną Maryanną: ponieważ Teresa pozostała w ubóstwie z czworgiem dzieci, zamiast budowy nowej stodoły oddaje pasierbowi ogród Kępiński na Podzamczu nad Skotami i jałowicę; podpisy krzyżami '+'; początek wpisu z 6 V 1748 r.",
        "transkrypcja": """120.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quinta ante Dominicam Jubilate Proxima Anno Dni 1748.
Przed tymże Urzędem stanąwszy Sławetni Mikołay Biegay Józef Jazdzyk y Ucciwi Augustyn Piotrowczyk Bartłomiej Rzadkowski Marcin Koza Przedmieszczanie Kraśniccy którzy byli zaproszeni od Ucciwey Teresy Łyssakowey Wdowy niegdy zmarłego Kazimierza Łyssaka powtórnego Małżeństwa Małżonki y Ucciwego Macieja Łyssaka Pasierba iey Ciż pomienieni komplanatorowie takową Ugodę między niemi uczynili ażeby pomieniona Teresa Łyssakowa dała pomienionemu Maciejowi Łyssakowi pasierbowi swemu stodołę niedayno zapołu którą zbudowała z Nieboszczykiem Mężem swym a oycem tegoż Pasierba do tego jałowicę na czwarty Rok. Taż pomieniona Teresa Łyssakowa Wdowa czuiąc się bydź w ubóstwie z Czworgiem dziatek że do tego nie przyidzie aby mogła inną Stodołę zbudować. Zaczyn za tę Stodołę przy wyżey pomienionych komplanatorach deklarowała dać zamiast tey Stodoły aby się ogrodem kontentował któren iest na Podzamczu nad Skotami, którym Ogrodem y Jałowicą deklarował się kontentować którego to Ogroda mocen będzie z swemi Sukcessorami wiecznemi czasy zażywać y iuż się nie powinni będą do tego Ogroda powtórnego Małżeństwa dzieci interessować Na co iako się tym Ogrodem y Jałowicą kontentowali iako pisać nieumiejętni swemi rękami Znaki krzyża świętego położyli także y na to iako nie maią interessować się do tey chałupy ani do pobudynku żadnego które są na tey ćwierci Maciey Łyssak + Maryanna Łyssakowa + także ja na to krzyż kładę iakom to dobrowolnie Ogród pomieniony Kępiński dała y Jałowicę Teresa Łyssakowa +.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Dominicam Jubilate Proxima Anno Dni 1748.""",
        "kwoty_podatki": "brak (ogród Kępiński na Podzamczu i jałowica)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "241",
        "pagina": "120v",
        "data_rok": "1748 (6 V)",
        "osoby_i_podmioty": "Zofia Dubajowa Wdowa (Uczciwa, dzieląca majątek); Sebastyan Dubaj (syn Zofii, spadkobierca); Józef Dubaj (syn Zofii, spadkobierca); Mikołaj Biegay (Sławetny, sąsiad); Józef Jazdzyk (Sławetny, sąsiad); Bartłomiej Rzadkowski (Uczciwy, sąsiad); Jędrzej Rymarz (sąsiad, wzm.); Antoni Krzewski (Pan, pocztowy Imć Pana Załęskiego, obdukowany); Pan Załęski (Imć Pan, wzm.)",
        "kategoria": "Dział majątku Zofii Dubajowej z synami (120 zł) / Początek obdukcji pocztowego A. Krzewskiego",
        "opis_sprawy": "Dział majątku i pustanku Dubajowskiego dokonany przez sąsiadów (M. Biegaja, J. Jazdzyka, B. Rzadkowskiego) dla Zofii Dubajowej Wdowy i jej synów Sebastyana (120 zł z chałupy, 1/3 pustanku od miedzy Jędrzeja Rymarza, stajko oziminy i kopaniny kapustnej) oraz Józefa (pług z matką, kosa, brona); podpisy krzyżami '+'; początek obdukcji pobitego Antoniego Krzewskiego pocztowego Imć Pana Załęskiego.",
        "transkrypcja": """120v.
Na Instancyją Ucciwey Zofii Dubajowey Wdowy y Sebastyana Dubaja Syna iey byli zaproszeni Sąsiedzi Sławetni Mikołay Biegay Józef Jazdzyk y Ucciwy Bartłomiej Rzadkowski na wydzielenie gruntu w pustanku Dubajowskim tudzież y w statkach którzy takowy podział uczynili, naprzód pomienioney Zofii Dubajowey uznali aby trzymała do Węża Józefia y do Żytorki dwie Części pustanku y w Domostwie ze wszystkiemi pobudynkami aby siedziała z temi dwogiema dziećmi dożywotnie y troyga bydła to iest krowy sama aby używała a wołów pary aby nie broniła przez lato pomienionemu Sebastyanowi zorać y wiesc y Dworską powinność odprawić, pod Jesień zprzedawszy te woły aby z tych pieniędzy trzy części pomieniona Zofia Dubajowa wzięła a czwartą część Sebastyanowi. Temuż Sebastyanowi naznaczyli trzecią część pustanku od miedzy Jędrzeia Rymarza do tego Ciątku tego rocznego wozem aby ustąpić robili póki się nie ziedzi a potym ma wziąć Sebastyan z tego wozu posladek a Józef przodek, bronę lepszą Józefowi a poślednieyszą Sebastyanowi, kosę y siekierę Józefowi a rwańce dway Sebastyanowi, beczkę z dwóch beczek kapustnych Sebastyanowi, z Chałupy aby Sebastyan wziął Zło: dwadzieścia y sto, Stodoła zaś ma bydz wolna do używania iako matce ze dwoygiem dzieci tak y Sebastyanowi do czasu pewnego którą maią iak matka tak y Sebastyan swoim kosztem aby okrywali. Pług z Matką Józefowi, A ieżeli zaś Pan Bóg powoła z tego świata pomienioną Matkę powinny się te troie dzieci na pogrzeb Matki swoiey zasobnie złożyć. Ia iako na to wydzielenie pozwoliłam iako pisać nieumiejąca kładę Znak krzyża św: Zofia Dubajowa + także y ia co mi naznaczono kontentuię się kładę krzyż Sebastyan Dubaj +. Duboy żyta ozimego na ten Rok zasianego stay Marci dwoie Sebastyanowi iedno staie.
Sub Eodem Actu.
Obductio Pana Antoniego Krzewskiego Pocztowego IM Pana Załęskiego który takowe pokazał rany na Jagodzie prawey raz krwią...""",
        "kwoty_podatki": "120 zł (z chałupy dla Sebastyana Dubaja)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "242",
        "pagina": "121",
        "data_rok": "1748 (6–7 V)",
        "osoby_i_podmioty": "Antoni Krzewski (Pan, pocztowy, obdukowany); Wojciech Ćwiek (syn Jana Ćwieka, obwiniony); Jan Ćwiek (ojciec Wojciecha, obwiniony); Maciej Fruga (Uczciwy, protestant); Maciej Latoszowicz (Sławetny, obwiniony); Wojciech Buś (Uczciwy, protestant z małżonką)",
        "kategoria": "Obdukcja A. Krzewskiego / Protestacja M. Frugi przeciw M. Latoszowiczowi / Protestacja W. Busia przeciw J. Ćwiekowi",
        "opis_sprawy": "Dokończenie obdukcji pocztowego Antoniego Krzewskiego pobitego przez Wojciecha Ćwieka (syna Jana Ćwieka) i innych; protestacja Macieja Frugi przeciw Sławetnemu Maciejowi Latoszowiczowi o znieważenie ('złodzieju kościelny parchy'), rozdarcie żupana i uderzenie w policzek; protestacja Wojciecha Busia przeciw teściowi Janowi Ćwiekowi o publiczne lżenie swojej córki (żony Busia) słowami o chodzeniu po ogrodach w nocy i wyjściu za 'psa Szydłowca'.",
        "transkrypcja": """121.
zaszły na członek, na rogu głowy na lewey skroni raz krwią zaszły na członek długi y szeroki, na głowie drapów y na policzku ośm, oko prawe sinie y krwią zaszłe y na głowę Obduktant ułystkuie co go za czuprynę wodzili któremu pobiciu daie winę Woyciechowi Ćwiekowi Jana Ćwieka Synowi y innym którzy byli z nim.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia post Dominicam Jubilate Proxima Anno Domini 1748.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Maciey Fruga Solennie z Wielkim żalem protestował przeciw Sławetnemu Maciejowi Latoszowiczowi który zapomniawszy boiaźni Bożey y miłości bliźniego idącego po drodze do domu protestanta słowy nieucciwemi zbeształ ty złodzieiu kościelny parchy wygiałdany na policzku prawym zadał y żupanik dwie dziury rozstawił y z podszewką powyździecał y w policzek raz ieden protestanta uderzył Oco iterum atque iterum protestant protestował się na co ma świadectwo.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Woyciech Buś Solennie z Wielkim żalem protestował się przeciw Ucciwemu Janowi Ćwiece oto iż na Małżonkę protestantową Córkę swoią Jana Ćwieka wołał publicznie ty frycynerko wygiełdani co po ludzkich Ogrodach po nocy chodzisz tłuczyta byś ty była gdybyś była nie poszła za tego psa Szydłowca y innemi słowami besztaty na co świadectwo protestant ma Oco iterum atque iterum protestant protestował się że iego Małżonkę besztaty bez dania okazyi.""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "243",
        "pagina": "121v",
        "data_rok": "1748 (16 V)",
        "osoby_i_podmioty": "Jan Woytowicz (wędrowny czeladnik szewski z Bełżyc, sprawca); Maciej Woytowicz (mieszczanin bełżycki, ojciec Jana); Antoni Zatorszewski (Imć Pan, Administrator W. Pana Woronicza); Pan Woronicz (Wielmożny Imć, Stolnik Bracławski, Dzierżawca wsi Popkowic, wzm.); Wojciech Potokowicz (Sławetny, poręczyciel); Antoni Szulciński (Sławetny, poręczyciel); Jan Przecławski (Uczciwy, poręczyciel); Maciej Bryczek (Uczciwy, poręczyciel)",
        "kategoria": "Postrzelenie poddanej z Popkowic na jarmarku / Poręczenie za czeladnika J. Woytowicza",
        "opis_sprawy": "Relacja z wypadku na jarmarku w Kraśniku 13 V 1748 r.: wędrowny czeladnik szewski Jan Woytowicz rodem z Bełżyc, próbując rusznicy przyniesionej z Rzeczycy Księżej, postrzelił w plecy poddaną ze wsi Popkowic W. Imć Pana Woronicza Stolnika Bracławskiego; za pozwoleniem administratora Antoniego Zatorszewskiego czterej mieszczanie kraśniccy (Wojciech Potokowicz, Antoni Szulciński, Jan Przecławski, Maciej Bryczek) na prośbę ojca Macieja Woytowicza poręczają za czeladnika z więzienia (podpisy krzyżami '+').",
        "transkrypcja": """121v.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quinta ante Dominicam Rogationum Proxima Anno Domini 1748.
Stanąwszy się Kazus w Kraśniku pod czas Jarmarku w dzień 13 Miesiąca Maja w Roku Teraźnieyszym że przyniósł Człowiek Strzelbę do przedania z Rzeczyce Księżej, do którego Człowieka przyszedłszy Szewskiego Rzemiosła Wędrowny Czeladnik Jan Woytowicz rodem z Miasta Bełżyc który robił u Magistra w Kraśniku przez kilkanaście Niedziel y wziąwszy rusznicę tenże Czeladnik tego nie można wiedzieć iakim sposobem próbując tey rusznice ze Ognia dał y postrzelił w plecy poddaną ze wsi Popkowic WIMci Pana Woronicza za które postrzelenie był poimany y osadzony do więzienia w Kraśniku tegoż samego dnia. Na tenże sam Jarmark przyszedł y Ociec tegoż Jana Woytowicza Maciej Woytowicz Mieszczanin Bełżycki to widząc że się stanął takowy Casus chcąc tedy aby mógł Syna swego wywinkować z więzienia y uprosił sobie Ludzi Kraśnickich Mieszczanów Czterech Sławetnych za pozwoleniem IM Pana Antoniego Zatorszewskiego Administratora W. Pana Woronicza Stolnika Bracławskiego Dzierżawcy Wsi Popkowic, to iest Sławetnego Woyciecha Potokowicza, Antoniego Szulcińskiego, Jana Przecławskiego, Macieia Bryczka którzy będąc z Wielką Obligacyją tak od pomienionego Macieia Woytowicza iako y od Syna iego proszeni aby go wyręczyli tedyż wyżey pomienieni stanąwszy Oblicznie przed Urzędem każdy z Osoby swoiey mówi że my tegoż Jana Woytowicza wyręczamy z więzienia y powinni będziemy za naypierwszą rekwizycyją stawić tegoż Czeladnika do Sądu każdego. A ieżeli byś my zaś nie stawili to to wszystko cokolwiek on zawinił my będziemy powinni odpowiedzieć y iścić y uomywać naszey Obligacyi zadosyć uczynić deklaruiąc na co iako pisać nie umiejętni swemi rękami Znaki krzyża Świętego kładziemy Woyciech Potokowicz + Antoni Szulciński + Jan Przecławski + Maciey Bryczek +.""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "244",
        "pagina": "122",
        "data_rok": "1748 (16 V)",
        "osoby_i_podmioty": "Maciej Woytowicz (mieszczanin bełżycki, obligujący); Jadwiga Woytowiczowa (żona Macieja, obligująca); Jan Woytowicz (czeladnik szewski, syn Macieja); Wojciech Potokowicz (Sławetny, poręczyciel); Antoni Szulciński (Sławetny, poręczyciel); Jan Przecławski (Uczciwy, poręczyciel); Maciej Bryczek (Uczciwy, poręczyciel); Pan Woronicz (Stolnik Bracławski, wzm.); Cyrulik (podpis hebrajski, leczący postrzeloną)",
        "kategoria": "Obligacja Woytowiczów z Bełżyc / Skrypt cyrulika żydowskiego na leczenie postrzelonej (54 zł)",
        "opis_sprawy": "Obligacja Macieja i Jadwigi Woytowiczów z Bełżyc dla 4 poręczycieli kraśnickich z zabezpieczeniem na majątku w razie niewywiązania się (podpisy krzyżami '+'); wpis skryptu cyrulika żydowskiego (kontynuacja i podpis hebrajski na #245), który podjął się wygojenia do gruntu postrzelonej poddanej W. Imć Pana Woronicza za 54 zł.",
        "transkrypcja": """122.
Sub Eodem Actu.
Niżej na podpisie wyrażeni Stanąwszy Osobiscie stanąwszy przed Urzędem Oboynym przysięgłym Kraśnickim znamy skryptem naszym że my uprosili Sławetnych Woyciecha Potokowicza, Antoniego Szulcińskiego, Jana Przecławskiego, Macieia Bryczka Mieszczan Kraśnickich ażeby Syna naszego Jana Woytowicza z więzienia wyręczyli który siedział za postrzelenie białogłowy poddankę WIMci Pana Woronicza Stolnika Bracławskiego ze wsi Popkowic z tą obligacyją że my niżey wyrażeni powinni będziemy stawić Syna swego do Sądu każdego y na nasze obliguiemy że wyżey pomienieni Panowie rękoimani nic a nic grosza swego nie powinni tracić, ale my cokolwiek będzie przysądzono nie tylko day Boże aby ta białogłowa żyła, ale y broń Boże choć by pomarła w tymże kazusie to my powinni będziemy za wszystko odpowiadać y wszystkie koszta płacić. A gdybyśmy zaś zadosyć niechcieli uczynić naszey obligacyi to nas wolno będzie o Sąd prosić w czyiey Jurysdykcyi iesteśmy y wolno nas będzie gdzie kolwiek w Bełżycach lub w mieście naszym lub na drodze y na każdym mieyscu grabić y do tąd trzymać póki tego co będzie na nay wyłożono y koszta wszelkie zapłacić. Na co iako pisać nieumiejętni swemi rękami własnemi Znaki krzyża Świętego kładziemy Maciey Woytowicz + Jadwiga Woytowiczowa +.
Sub Eodem Actu.
Niżej na podpisie wyrażony znayduię tym skryptem moim żem się podiął goić postrzeloną kobietę poddaną WIM Pana Woronicza Stolnika Bracławskiego którey powinienem iako naylepiey ile możności y starania mojego małego prawdziwego wykurować do gruntu y broń Boże żeby się rana miała odnowić gdyż tego teraz nie można wiedzieć ieżeli głusu iakiego albo śrutu niemasz między kościami, to powinien będę póty goić póki niewygoię za które wygoienie zgodziłem się z Ucciwym Maciejem Woytowiczem Mieszczaninem Bełżyckim Złotych Pięćdziesiąt cztery...""",
        "kwoty_podatki": "54 zł (honorarium cyrulika za leczenie)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "245",
        "pagina": "122v",
        "data_rok": "1748 (16–29 V)",
        "osoby_i_podmioty": "Cyrulik (podpis hebrajski, leczący postrzeloną); Maciej Woytowicz (mieszczanin bełżycki, płatnik); Pan Grabowski (Żołnierz Skarbowy, aktor); Saul Wigdorowicz (Niewierny, aktor); Jadwiga Tokarczykowa Wdowa (Uczciwa, pozwana); Mortek (wzm.); Pan Krzewski (pocztowy, aktor); Marcin Ćwiek (ojciec pozwanych, wzm.); Wojciech Ćwiek (syn Jana Ćwieka, pozwany); Jan Ćwiek (ojciec Wojciecha, wzm.); Maciej Latoszowicz (pozwany)",
        "kategoria": "Kontrakt cyrulika (podpis hebrajski, 27 zł + 27 zł + 6 zł) / Wyrok za naplucie w twarz / Sprawa P. Krzewskiego",
        "opis_sprawy": "Dokończenie skryptu cyrulika żydowskiego (27 zł zaliczki, 27 zł po wygojeniu oraz 6 zł na wikt dla postrzelonej od Macieja Woytowicza, podpis hebrajski); wyrok w sprawie żołnierza skarbowego Pana Grabowskiego i Niewiernego Saula Wigdorowicza przeciw Jadwidze Tokarczykowej Wdowie o zniewagę i dwukrotne naplucie w twarz Saulowi (w domu i u Mortka — 3 grzywny i dzień więzienia za kłódką); początek wyroku w sprawie pocztowego Krzewskiego przeciw synom Marcina Ćwieka, synowi Jana Ćwieka i Maciejowi Latoszowiczowi.",
        "transkrypcja": """122v.
na co moią własną ręką podpisuię się przy tym kontrakcie wziąłem połowę pieniędzy Zło: dwadzieścia siedm drugą zaś połowę mam wziąć iak wygoię.
Także pomieniony Maciey Woytowicz dał teyże kobiecie na wikt Zło: sześć [podpis hebrajski].
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Pentecostes Proxima Anno Dni 1748.
W sprawie y Akcyi między Panem Grabowskim Żołnierzem Skarbowym Aktorem y Niewiernym Saulem Wigdorowiczem A Pozwaną Ucciwą Jadwigą Tokarczykową Wdową oto ratione znieważenia Żołnierza Skarbowego rożnemi nieucciwemi słowami, Saulowi zaś Wigdorowiczowi o naplucie w twarz po dwa razy raz w domu a drugi raz u Mortka które naplucie widziało ludzi wiele iako się y sama pozwana przyznała do iednego razu a iest niegodziwa rzecz pluć na człowieka. Sąd między Stronami sprawy wyrozumiawszy nakazuie ażeby pozwana za sfalowanie Pana Żołnierza dała mu grzywnę iednę y za plunie w twarz Saulowi ażeby także grzywnę dała Sądowi grzywnę y więzienia za kłódką aby dzień siedziała z którego nie wyjdzie póki nie uspokoi Aktorów y Sądu a po wyjściu z więzienia ażeby przeprosiła Aktorów.
Sub Eodem Actu.
W sprawie y Akcyi między Panem Krzewskim Pocztowym Aktorem sprawy A Pozwanemi Synami dwiema Marcina Ćwieka y Woyciechem Ćwiekiem Jana Ćwieka synem y Maciejem Latoszowiczem ratione pobicia Aktora na gospodzie iako tego Obdukcyja zapisana świadczy. Sąd między Stronami sprawy wyrozumiawszy y Inkwizycyje przesłuchawszy z których Sąd żadnego dokumentu słusznego nie mógł powziąć ani z Stron które sobie przy Sądzie w oczy wymawiali, ale rożne nie przyznane między niemi były mowy a z tey racyi Sąd uważaiąc że na ten czas obie dwie...""",
        "kwoty_podatki": "27 zł + 27 zł + 6 zł (leczenie i wikt); 3 grzywny (Tokarczykowa)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "246",
        "pagina": "123",
        "data_rok": "1748 (29–30 V)",
        "osoby_i_podmioty": "Pan Krzewski (pocztowy, aktor); Wojciech Ćwiek (syn Jana Ćwieka, pozwany); Maciej Latoszowicz (pozwany); Marcin Ćwiek (ojciec pozwanych, wzm.); Wojciech Ćwiek (syn Marcina Ćwieka, pozwany); Maciej Ćwiek (syn Marcina Ćwieka, pozwany); Imć Pan Kapitan (wzm.); Pan Załęski (Imć Pan, wzm.); Hendrel Leyzorowicz (Niewierny, Arendarz Pański, manifestant); Abel Moskowicz (Niewierny, obwiniony)",
        "kategoria": "Wyrok za bójkę z pocztowym Krzewskim / Manifestacja Arendarza H. Leyzorowicza przeciw A. Moskowiczowi",
        "opis_sprawy": "Dokończenie wyroku w sprawie pocztowego Krzewskiego (po 1 grzywnie dla aktora i sądowi od Wojciecha Ćwieka, Macieja Latoszowicza oraz synów Marcina Ćwieka Wojciecha i Macieja, więzienie, przeprosiny przed Imć Panem Kapitanem i P. Załęskim, wadium 5 grzywien i 3 dni w kłódce na nocne hałasy przedmieszczan); początek manifestacji Arendarza Pańskiego Hendrela Leyzorowicza przeciw Ablowi Moskowiczowi o najście żołnierzy na sklep z gorzałką i winem.",
        "transkrypcja": """123.
strony pijane były że zacząwszy od mroku blisko dnia pili. Jednakże uważając że bity płacze na którego powinni byli skarżyć się przed Komendą a nie bić chociaż by naywiększe dawał okazyie za które pobicie Aktorowi ponieważ się naywiększa okazyia wszczęła z Woyciecha Ćwieka że gorzałką Aktorową częstował o którą gorzałkę się między niemi wszczęła okazya ma dać Aktorowi grzywnę iednę Sądowi grzywnę Maciey Latoszowicz także grzywnę iednę Aktorowi, Sądowi drugą grzywnę, Marcina Ćwieka synowie Woyciech y Maciey Ćwiekowie maią dać Aktorowi grzywnę iednę Sądowi grzywnę iednę. Po przeczytanym Dekrecie maią iść na więzienie z którego nie będą wypuszczeni póki nie uspokoją tak Aktora iak y Sąd. A że zaś iuż nieraz ale często skarg do Sądu zachodzi od Komendy rekwizycyia nie tylko na wyżey pomienionych Ćwieków a Osobliwie na stronę Woyciecha Ćwieka zabiegaiąc tedy Sąd dalszym intrigom aby po gospodach nie działy się Zaczyn Sąd zakłada na tych którzy zwykli po nocy hałasy czynić a ile na Przedmieszczanów gdyby dał z którego swawoli hałas stanie grzywien pięć per medium parti et Judicio dostać się maiących y w więzieniu trzy dni za kłódką siedzieć. Tym zaś wyżey wyrażonym po oddaniu grzywien Sąd nakazuie aby deprekacyją inprimis IM Panu Kapitanowi IM Panu Załęskiemu uczynili a potym y Aktora przeprosili.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta ante Pentecostes Proxima Anno Dni 1748.
Przed tymże Urzędem y Aktami Wy. Z. przysięgłemi Kraśnickiemi personaliter stanąwszy Niewierny Hendrel Leyzorowicz Arendarz Pański Solennie z Wielkim żalem Manifestował się przeciw Ablowi Moskowiczowi Iż nakupił gorzałki beczkami a kto szynkuie gorzałki nie wymierzał przy Arendarzach y nie płacił od niey Kwitowego także y wino kupaie okrętami y szynkuie a Arendarzom się nie opowiada że przywiezie ani płaci od niego. Potym porozumiawszy się Arendarze w czwartym kwartale...""",
        "kwoty_podatki": "grzywny (Ćwiekowie, Latoszowicz); 5 grzywien (wadium na nocne hałasy)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "247",
        "pagina": "123v",
        "data_rok": "1748 (30 V – 5 VI)",
        "osoby_i_podmioty": "Hendrel Leyzorowicz (Niewierny, Arendarz Pański, manifestant); Abel Moskowicz (Niewierny, obwiniony z żoną); Adam Moskowicz (Niewierny, protestant); Kicia Moskowiczówna (córka Adama, protestantka); Dawid Michałowicz (Niewierny, obwiniony); Imć Pan Komisarz (wzm.); Łukasz Pełka (Uczciwy, protestant); Jan Ćwiek (przekreślone, wzm.); Marcin Ćwiek (obwiniony); Wojciech Ćwiek (syn Marcina, obwiniony); Matyasz Kawka (obwiniony); Maciej Latoszowicz (obwiniony)",
        "kategoria": "Dokończenie manifestacji H. Leyzorowicza / Spór o budowę okna (Moskowicz vs Michałowicz) / Protestacja Ł. Pełki",
        "opis_sprawy": "Dokończenie manifestacji Arendarza Pańskiego Hendrela Leyzorowicza przeciw Ablowi Moskowiczowi i jego żonie o złamanie kłódki i zlekceważenie zamknięcia sklepu przez żołnierzy; protestacja Adama Moskowicza i córki jego Kici przeciw Dawidowi Michałowiczowi o wybicie okna na plac Kici mimo zakazu W. Imć Pana Komisarza; początek protestacji Łukasza Pełki przeciw Marcinowi Ćwiekowi, synowi jego Wojciechowi, Matyaszowi Kawce i Maciejowi Latoszowiczowi.",
        "transkrypcja": """123v.
posłali do niego Żołnierzy którzy przydani do Arendy ieżeli ma libertacyją od JW IMci Dobrodzieia ażeby nie płacił do Arendy zamiast pokazania libertacyi począł znieważać Arendarzów y samego Żołnierza w tym uczyniwszy Żołnierz relacyją przed Manifestantami kazali Sklep zamknąć kłódką swoią wiedząc o tym że niema libertacyi a nie płacił do Arendy tylko ma Prawo od JW IMci Dobrodzieia ażeby wino tylko w Kraśniku sam szynkował tenże Abel z żoną. Ci wziąwszy siekierę od chłopa kłódkę odbili y popsowali y doręki co mogli wymyślić słów nieucciwych wołali przy Żołnierzu na Arendarzów y przeklinali Oco iterum atque iterum Manifestant manifestował się.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Pentecostes Proxima A. Dni 1748.
Przed tymże Urzędem y Aktami Ninieyszemi Wy. Z. przysięgłemi Kraśnickiemi personaliter stanąwszy Niewierny Adam Moskowicz y Kicia Córka iego Solennie z Wielkim żalem protestowali się przeciw Niewiernemu Dawidowi Michałowiczowi który nie opowiedziawszy ani pozwolenia żadnego niemaiąc okno na plac Kici z swego budynku kazał wybudować przez które według rozkazu Wielmożnego IMci Pana Kommissarza pomieniona Kicia swego budynku nie będzie mogła zarówno zimnemi domami budować Oco iterum atque iterum Protestanci protestuią się.
Sub Eodem Actu.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Pentecostes Proxima Anno Dni 1748.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Łukasz Pełka Solennie z Wielkim żalem protestował się przeciw Ucciwym Marcinowi Ćwiece y Woyciechowi Synowi jego y przeciw Matyaszowi Kawce y Maciejowi Latoszowiczowi...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "248",
        "pagina": "124",
        "data_rok": "1748 (5 VI)",
        "osoby_i_podmioty": "Łukasz Pełka (Uczciwy, protestant); Marcin Ćwiek (obwiniony); Wojciech Ćwiek (syn Marcina, obwiniony); Matyasz Kawka (obwiniony); Maciej Latoszowicz (Sławetny, Cechmistrz Kunsztu Płócienniczego); Jędrzejowa Rzadkowska (Uczciwa, siostra Ł. Pełki, obita); Wojciech Pełka (syn Łucyi Młynarki Grzebiennej, obdukowany); Łucya Młynarka Grzebienna (matka Wojciecha, instygatorka); Antoni Potokowicz (Sławetny, Ławnik, obdukujący); Andrzej Sadowski (Pisarz, obdukujący); Bracia Cechu Płócienniczego (obwinieni)",
        "kategoria": "Pobicie Ł. Pełki i jego siostry / Obdukcja W. Pełki / Złożenie cechmistrza M. Latoszowicza przez Cech Płócienniczy",
        "opis_sprawy": "Dokończenie protestacji Łukasza Pełki o przeciągnięcie przez próg i pobicie oraz uderzenie w policzek do krwi jego siostry Jędrzejowej Rzadkowskiej przez Wojciecha Ćwieka syna Marcina; obdukcja pobitego Wojciecha Pełki (syna Łucyi Młynarki Grzebiennej) przez ławników Macieja Latoszowicza i Antoniego Potokowicza oraz pisarza Andrzeja Sadowskiego; sprawa Sławetnego Macieja Latoszowicza Cechmistrza Kunsztu Płócienniczego przeciw wszystkim braciom cechu, którzy samowolnie bez urzędu złożyli go z cechmistrzostwa.",
        "transkrypcja": """124.
którzy zapomniawszy boiaźni Bożey y miłości bliźniego protestanta za czuprynę w tłuczyli drapów na szyi cztery uczynili y na krzyż protestanta ułystkało że go przez próg przetągnęli przy którym biciu gdy Ucciwa Jędrzejowa Rzadkowska iako Brata swego rodzonego pomienionego protestanta broniąc za którym tychże pomienionych upraszała aby mu dali pokój Woyciech Ćwiek syn Marcina Ćwieki dał iey policzek aż się krwią oblała Oco iterum atque iterum protestanci protestuią się.
Sub Eodem Actu.
Na Instancyją Ucciwey Łucyi Młynarki Grzebienney byli na Wizyi obitego Woyciecha pierwszego Małżeństwa Pełki Syna iey Sławetni Mężowie Maciey Latoszowicz Antoni Potokowicz Ławnicy Andrzej Sadowski Pisarz którzy będąc z Urzędu Oboynego zesłani widzieli takowe razy piersi napuchłe od bicia y gniecenia ku ziemi kolanami na uchu y na policzku lewym drapów trzy, na głowę y na krzyż ułystkuie od włóczenia za czuprynę y o ziemię uderzenia.
Sub Eodem Actu.
W sprawie y Akcyi między Sławetnym Maciejem Latoszowiczem Wszystkie Cechmistrzem Kunsztu Płócienniczego z iedney strony, z drugiey zaś strony Wszystkich Braci tegoż Cechu iż Panowie Bracia niemaiąc słuszney racyi do zrucenia z cechmistrzostwa pomienionego Macieia Latoszowicza ani się opowiedzieli Urzędowi tylko sami między sobą zniósłszy się bez bytności w domu pomienionego Macieia Latoszowicza Cechmistrza u którego w domu iego tegoż Cechu Prawa są. Czego byli nie powinni czynić bez Praw aby wiedział Pan Cechmistrz iako się też w Prawach co zamyka. A ponieważ tego nie uczynili tylko swoią ufnością bez żadney racyi Cechmistrza zrucili...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "249",
        "pagina": "124v",
        "data_rok": "1748 (5–7 VI)",
        "osoby_i_podmioty": "Maciej Latoszowicz (Cechmistrz Kunsztu Płócienniczego); Bracia Cechu Płócienniczego (pozostali); Kazimierz Trzciński (Szlachetnie Urodzony, kwitujący); Kisiel Lewkowicz (Niewierny, obywatel kraśnicki, skwitowany); Janowa Ćwiekowa (Uczciwa, aktorka z córką); Wojciech Buś (Uczciwy, pozwany z małżonką)",
        "kategoria": "Sprawa Cechu Płócienniczego / Kwitacja szlachcica K. Trzcińskiego dla K. Lewkowicza (32 zł) / Dylacja Ćwiekowej z Busiem",
        "opis_sprawy": "Dokończenie sprawy Macieja Latoszowicza z Cechem Płócienniczym (nakaz przedłożenia wszystkich zarzutów na piśmie); kwitacja Kazimierza Trzcińskiego dla Niewiernego Kisiela Lewkowicza na 32 zł (20 zł gotówką, 12 zł na Wniebowzięcie NMP) z tytułu zagubionego membranu na kilkadziesiąt złotych (podpis krzyżem '+'); dylacja w sprawie Janowej Ćwiekowej i córki jej przeciw Wojciechowi Busiowi i małżonce o słowa nieuczciwe.",
        "transkrypcja": """124v.
z wielką iego konfuzyją że ludzie y inne Cechy rozumieć będą iaki zły występek w Cechu uczynił Zaczyn Sąd nakazuie ażeby Panowie Bracia tegoż Cechu pokazali wszystkie pretensye piśmem pokazane także y pomieniony Maciey Latoszowicz miał swoie wszystkie ekskuzy że iest czy winien czyli nie winien z rury które państwo maią dnia jutrzeyszego przed Urzędem produkować.
Sub Eodem Actu.
Niżey na podpisie wyrażony zeznaję skryptem moim że ia Szlachcie Własney Sumki pożyczanym sposobem u mnie nabytey u Niewiernego Kisiela Lewkowicza Obywatela Kraśnickiego na kilkadziesiąt Złotych miałem Membran od tegoż Kisiela Lewkowicza y że zaś ten Membran zawieruszył się że go niemam do pokazania onemu. Zaczyn z tymże Kisielem Lewkowiczem dobrowolnie zgodziłem się na Złotych Trzydzieści dwa co mi zaraz wyliczył y odebrałem do rąk moich Zło: Dwadzieścia Złotych Dwanaście deklaruie oddać w tymże Roku na Wniebowzięcie Nayświętszey Panny Maryi Na co iako pisać nieumiejący swą ręką własną kładę Znak Krzyża Świętego Kazimierz Trzciński +. Tamten zaś Membran inquantum by się miał pokazać w czyich rękach nie powinien mieć żadnego waloru y iest nullitatis.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Pentecostes Proxima Anno Dni 1748.
W sprawie y Akcyi między Ucciwą Janową Ćwiekową y Córką iey Aktorkami A Pozwanym Ucciwym Woyciechem Busiem y Małżonką ratione słów nie Ucciwych zadanych tak tey stronie iako też y drugiey stronie a lubo do Sądu się strony przypozywały do Sądu ale swoich słów zapieraią się. Więc Stronom daie Sąd do środy przyszłey dylacyją aby Strony stawiły świadectwo na dzień wyżey wyrażony y sami pod temi Terminami aby bez Pozwu stanęli.""",
        "kwoty_podatki": "kilkadziesiąt zł -> 32 zł (20 zł + 12 zł, K. Trzciński)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "250",
        "pagina": "125",
        "data_rok": "1748 (7 VI)",
        "osoby_i_podmioty": "Wojciech Buś (Uczciwy, protestant z małżonką); Janowa Ćwiekowa (Uczciwa, obwiniona); Antoni Latoszowicz (Uczciwy, instygator); Maciej Latoszowicz (syn Antoniego, instygator); Wojciech Michorek (Uczciwy z Urzędowa, świadek); Mortek Żyd (wzm.); Wojciech Pełka (syn Łucyi Młynarki, uczestnik bójki); Wojciech Ćwiek (syn Marcina Ćwieka, uczestnik bójki); Matyasz Kawka (uczestnik bójki); Maciej Kawka (rozjemca, wzm.); Tomasz Młynarczyk (Uczciwy, świadek/rozjemca); Mikołaj Nowak (rozjemca, wzm.)",
        "kategoria": "Protestacja W. Busia o rzucanie kamieniem / Inkwizycja A. i M. Latoszowiczów (bójka u Mortka Żyda)",
        "opis_sprawy": "Protestacja Wojciecha Busia z małżonką przeciw Janowej Ćwiekowej o usiłowanie rzucenia w niego kamieniem w sieni i na dworze; inkwizycja na instancję Antoniego Latoszowicza i syna jego Macieja w sprawie bójki u Mortka Żyda z udziałem Wojciecha Pełki (syna Łucyi Młynarki), Wojciecha Ćwieka (syna Marcina) i Matyasza Kawki: zeznania Wojciecha Michorka z Urzędowa oraz Tomasza Młynarczyka (wzm. rozjemcy Maciej Kawka i Mikołaj Nowak).",
        "transkrypcja": """125.
Sub Eodem Actu.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Woyciech Buś y z Małżonką swoią Solennie z Wielkim żalem protestowali się przeciw Ucciwey Janowey Ćwiekowey która będąc na ustępie kamieniem w sieni raz y drugi raz na dworze kamieniem chciała dać Protestantowi Oco iterum atque iterum Protestant protestuie się.
Sub Eodem Actu.
Na Instancyją U. Antoniego Latoszowicza y Macieia Syna iego wysłuchana była Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Ucciwy Woyciech Michorek zeznał że nas przyszło kilku z Urzędowa y wleźliśmy piwa się napić na gospodę do Mortka Żyda tam zastaliśmy Syna Łucyi Młynarki Woyciecha Pełkę y Syna Antoniego Latoszowicza y Woyciecha Ćwieka syna Marcina Ćwieki y Matyasza Kawkę, pijąc piwo z sobą tego niewiem który z nich kazał dać półkwaterek gorzałki którą wypił Woyciech Pełka potym rzekł mu Maciey Latoszowicz pożyczyłem ci a teraz odday mi go a ten odpowiedział że go niemam, potym rzekł na odwód Maciey Latoszowicz że ia się nie pytam oto kiedym ia ci dał dorski żytem nim stratałeś to ten odpowiedział że ia za twóy nos będę złodzieiem y za tymi słowami skoczywszy Woyciech Pełka chciał mu dać w gębę ten się uchylił y nie potrafił w gębę uderzyć, a Maciey Latoszowicz skoczywszy do niego uderzył w gębę, a tenże Pełka Macieia Latoszowicza za czuprynę a Maciey Kawka skoczywszy do nich chcący rozerwać obadwa upadli na ziemię, z Młynarczykiem z Mikołaiem Nowakiem rozerwali ich, Maciey Latoszowicz uciekł do sieni a Pełka został w Izbie bo go nie puścili potym chciał y oknem wybieć ale go y tam nie puszczali potym się im wydarł do sieni y tam go bili alem nie widział iak się w sieni bili.
Sub Eodem Actu.
Ucciwy Tomasz Młynarczyk zeznał żem Woyciecha Pełkę w Izbie trzymał tużem potym wydobywszy się mnie pobiegł do sieni, iam nie zaraz po nim przyszedłszy im do sieni y zastałem bijących się Woyciecha Pełkę na spodzie a Macieia Latoszowicza na wierzchu Mikołay Nowak ze mną razem wyszedł, y pochwycił Macieia Latoszowicza ściągnął go z Woyciecha...""",
        "kwoty_podatki": "brak",
        "link_swa": SWA_LINK
    }
]

all_records = part9_records + part10_records
with open("/home/ubuntu/workspace/Gen/main_data_j32_part10.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j32_part10.json: {len(all_records)} rekordów (part9={len(part9_records)}, part10={len(part10_records)})")
