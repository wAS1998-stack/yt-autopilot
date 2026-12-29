"""Turns a caption line into the exact words the Hindi voice should say: numbers in Hindi words, English words in Hindi letters."""
import re

PHRASES = [(r"BS 4", "बी एस फ़ोर"), (r"Mark 1\b", "मार्क वन"), (r"Mark 2\b", "मार्क टू"), (r"Mark 3\b", "मार्क थ्री"), (r"Mark 4\b", "मार्क फ़ोर"),
           (r"Mark 10\b", "मार्क टेन"), (r"Series 3\b", "सीरीज़ थ्री"), (r"Hindustan 10\b", "हिंदुस्तान टेन"), (r"Maruti 800\b", "मारुति एट हंड्रेड"),
           (r"B\. M\. Birla", "बी एम बिड़ला"), (r"\b1 April\b", "एक अप्रैल"), (r"1980 और 90 के दशक", "अस्सी और नब्बे के दशक"),
           (r"1980 के दशक", "अस्सी के दशक"), (r"1950 के दशक", "पचास के दशक"), (r"\b1800 cc\b", "अठारह सौ सी सी"), (r"\b800 cc\b", "आठ सौ सी सी"),
           (r"\bAC\b", "ए सी")]
U = ("शून्य एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस इक्कीस बाईस तेईस चौबीस पच्चीस छब्बीस "
     "सत्ताईस अट्ठाईस उनतीस तीस इकतीस बत्तीस तैंतीस चौंतीस पैंतीस छत्तीस सैंतीस अड़तीस उनतालीस चालीस इकतालीस बयालीस तैंतालीस चवालीस पैंतालीस "
     "छियालीस सैंतालीस अड़तालीस उनचास पचास इक्यावन बावन तिरपन चौवन पचपन छप्पन सत्तावन अट्ठावन उनसठ साठ इकसठ बासठ तिरसठ चौंसठ पैंसठ छियासठ "
     "सड़सठ अड़सठ उनहत्तर सत्तर इकहत्तर बहत्तर तिहत्तर चौहत्तर पचहत्तर छिहत्तर सतहत्तर अठहत्तर उन्यासी अस्सी इक्यासी बयासी तिरासी चौरासी पचासी "
     "छियासी सत्तासी अट्ठासी नवासी नब्बे इक्यानवे बानवे तिरानवे चौरानवे पचानवे छियानवे सत्तानवे अट्ठानवे निन्यानवे").split()
WORDS = dict(a.split("=") for a in """live=लाइव hotel=होटल hotels=होटलों Serial=सीरियल cricket=क्रिकेट Cricket=क्रिकेट remote=रिमोट November=नवंबर Picture=पिक्चर picture=पिक्चर Bill=बिल bill=बिल fees=फ़ीस Subscribe=सब्सक्राइब January=जनवरी Bablu=बबलू Guddu=गुड्डू serial=सीरियल match=मैच over=ओवर Sharma=शर्मा digital=डिजिटल box=बॉक्स ball=बॉल run=रन recharge=रिचार्ज Recharge=रिचार्ज Mobile=मोबाइल internet=इंटरनेट Internet=इंटरनेट glass=गिलास broadband=ब्रॉडबैंड smart=स्मार्ट signal=सिग्नल Chinese=चाइनीज़ mobile=मोबाइल game=गेम plastic=प्लास्टिक passport=पासपोर्ट border=बॉर्डर Noida=नोएडा Sonipat=सोनीपत Bengaluru=बेंगलुरु petrol=पेट्रोल Petrol=पेट्रोल scooter=स्कूटर Kick=किक kick=किक pump=पंप agency=एजेंसी Agency=एजेंसी college=कॉलेज College=कॉलेज Lab=लैब gram=ग्राम test=टेस्ट Test=टेस्ट form=फ़ॉर्म assistant=असिस्टेंट September=सितंबर October=अक्टूबर IIT=आई-आई-टी Madras=मद्रास CBI=सी-बी-आई chemical=केमिकल dollar=डॉलर suitcase=सूटकेस tube=ट्यूब Tube=ट्यूब idea=आइडिया Idea=आइडिया department=डिपार्टमेंट handle=हैंडल team=टीम Team=टीम Idaho=आइडाहो Geronimo=जेरोनिमो expressway=एक्सप्रेसवे Expressway=एक्सप्रेसवे radio=रेडियो tractor=ट्रैक्टर tent=टेंट steel=स्टील machine=मशीन torch=टॉर्च pencil=पेंसिल Pinky=पिंकी trained=ट्रेंड America=अमेरिका office=ऑफ़िस telephone=टेलीफ़ोन Kolkata=कोलकाता Howrah=हावड़ा Bridge=ब्रिज Bhola=भोला bhaiya=भैया Ambassador=एंबेसडर taxi=टैक्सी school=स्कूल India=इंडिया
King=किंग cars=कार्स company=कंपनी crore=करोड़ Kissa=किस्सा Files=फ़ाइल्स file=फ़ाइल Britain=ब्रिटेन Morris=मॉरिस Motors=मोटर्स Hindustan=हिंदुस्तान plant=प्लांट
Gujarat=गुजरात Port=पोर्ट Okha=ओखा West=वेस्ट Bengal=बंगाल Uttarpara=उत्तरपाड़ा Landmaster=लैंडमास्टर Oxford=ऑक्सफ़ोर्ड body=बॉडी sofa=सोफ़ा seat=सीट tank=टैंक
mechanic=मैकेनिक companies=कंपनियाँ car=कार waiting=वेटिंग rival=राइवल Premier=प्रीमियर Padmini=पद्मिनी phone=फ़ोन order=ऑर्डर stand=स्टैंड Amby=ऐंबी set=सेट
number=नंबर version=वर्ज़न Mark=मार्क grill=ग्रिल lights=लाइट्स dashboard=डैशबोर्ड line=लाइन mileage=माइलेज quality=क्वालिटी garage=गैराज December=दिसंबर
lucky=लकी draw=ड्रॉ Harpal=हरपाल Singh=सिंह Maruti=मारुति modern=मॉडर्न design=डिज़ाइन technology=टेक्नोलॉजी front=फ़्रंट wheel=व्हील drive=ड्राइव engine=इंजन
booking=बुकिंग black=ब्लैक market=मार्केट percent=परसेंट factory=फ़ैक्ट्री Nova=नोवा Japan=जापान Isuzu=इसुज़ु horsepower=हॉर्सपावर gear=गियर model=मॉडल
features=फ़ीचर्स power=पावर steering=स्टीयरिंग choice=चॉइस option=ऑप्शन Classic=क्लासिक Grand=ग्रैंड Avigo=एविगो Fullbore=फ़ुलबोर heater=हीटर belt=बेल्ट
diesel=डीज़ल show=शो Top=टॉप Gear=गियर March=मार्च May=मई production=प्रोडक्शन February=फ़रवरी trademark=ट्रेडमार्क France=फ़्रांस Peugeot=पूज़ो
monopoly=मोनोपॉली career=करियर Internet=इंटरनेट video=वीडियो official=ऑफ़िशियल launch=लॉन्च comment=कमेंट Sunday=संडे subscribe=सब्सक्राइब
Raju=राजू VCR=वी-सी-आर CD=सी-डी DVD=डी-वी-डी TV=टी-वी Shutter=शटर shutter=शटर cassette=कैसेट Cassette=कैसेट cassettes=कैसेट्स Film=फ़िल्म film=फ़िल्म films=फ़िल्में
Police=पुलिस police=पुलिस Suspect=सस्पेक्ट suspect=सस्पेक्ट Asian=एशियन Games=गेम्स channel=चैनल Doordarshan=दूरदर्शन cinema=सिनेमा hall=हॉल Hall=हॉल ticket=टिकट
button=बटन hero=हीरो parlour=पार्लर library=लाइब्रेरी study=स्टडी release=रिलीज़ copy=कॉपी report=रिपोर्ट lab=लैब projection=प्रोजेक्शन room=रूम delivery=डिलीवरी
truck=ट्रक print=प्रिंट producer=प्रोड्यूसर Bombay=बॉम्बे Mumbai=मुंबई research=रिसर्च license=लाइसेंस satellite=सैटेलाइट July=जुलाई August=अगस्त Funai=फ़ुनाई screen=स्क्रीन
train=ट्रेन Train=ट्रेन checker=चेकर master=मास्टर time=टाइम platform=प्लेटफ़ॉर्म Platform=प्लेटफ़ॉर्म timetable=टाइम-टेबल Bus=बस bus=बस coat=कोट double=डबल Torch=टॉर्च torch=टॉर्च autoclave=ऑटोक्लेव cooker=कुकर pressure=प्रेशर depot=डिपो helper=हेल्पर highway=हाईवे lockdown=लॉकडाउन overtake=ओवरटेक racing=रेसिंग Rocket=रॉकेट rocket=रॉकेट mask=मास्क discount=डिस्काउंट Oxygen=ऑक्सीजन oxygen=ऑक्सीजन Tank=टैंक certificate=सर्टिफ़िकेट code=कोड School=स्कूल school=स्कूल admission=एडमिशन Welding=वेल्डिंग welding=वेल्डिंग center=सेंटर chargesheet=चार्जशीट uncle=अंकल picture=पिक्चर engineer=इंजीनियर register=रजिस्टर second=सेकंड Bollywood=बॉलीवुड Shooting=शूटिंग
Unlimited=अनलिमिटेड unlimited=अनलिमिटेड Golu=गोलू plate=प्लेट restaurant=रेस्टोरेंट kitchen=किचन bill=बिल buffet=बुफ़े Buffet=बुफ़े plane=प्लेन airline=एयरलाइन
road=रोड table=टेबल staff=स्टाफ़ gas=गैस manager=मैनेजर puncture=पंचर Puncture=पंचर retired=रिटायर्ड Engine=इंजन seats=सीटों meter=मीटर trailer=ट्रेलर board=बोर्ड Driver=ड्राइवर driver=ड्राइवर
Truck=ट्रक jam=जाम Jam=जाम inspector=इंस्पेक्टर Inspector=इंस्पेक्टर buses=बसें Crane=क्रेन crane=क्रेन Airport=एयरपोर्ट airport=एयरपोर्ट canteen=कैंटीन Line=लाइन photo=फ़ोटो bank=बैंक
notice=नोटिस Boarding=बोर्डिंग boarding=बोर्डिंग pass=पास China=चीन
Case=केस case=केस Acting=एक्टिंग call=कॉल Call=कॉल Pintu=पिंटू jacket=जैकेट boss=बॉस Boss=बॉस investment=इन्वेस्टमेंट minute=मिनट Phone=फ़ोन message=मैसेज loan=लोन calculator=कैलकुलेटर
record=रिकॉर्ड recording=रिकॉर्डिंग Ticket=टिकट ticket=टिकट gate=गेट Kanpur=कानपुर cyber=साइबर Comment=कमेंट hacker=हैकर Line=लाइन auto=ऑटो Auto=ऑटो diary=डायरी Diary=डायरी Cook=कुक lottery=लॉटरी Lottery=लॉटरी zero=ज़ीरो Mukesh=मुकेश Selfie=सेल्फ़ी camera=कैमरा tax=टैक्स Tax=टैक्स operation=ऑपरेशन business=बिज़नेस
bench=बेंच purse=पर्स Purse=पर्स Company=कंपनी Office=ऑफ़िस sweater=स्वेटर diner=डाइनर training=ट्रेनिंग Training=ट्रेनिंग joining=जॉइनिंग Joining=जॉइनिंग letter=लेटर card=कार्ड Certificate=सर्टिफ़िकेट blazer=ब्लेज़र Blazer=ब्लेज़र medal=मेडल medals=मेडल commission=कमीशन medical=मेडिकल Medical=मेडिकल control=कंट्रोल computer=कंप्यूटर salute=सैल्यूट Court=कोर्ट High=हाई court=कोर्ट website=वेबसाइट spelling=स्पेलिंग late=लेट railway=रेलवे Railway=रेलवे Railways=रेलवेज़ Welcome=वेलकम welcome=वेलकम to=टू shirt=शर्ट Shirt=शर्ट ID=आई-डी June=जून Bridge=ब्रिज system=सिस्टम Doctor=डॉक्टर doctor=डॉक्टर exam=एग्ज़ाम Number=नंबर switch=स्विच off=ऑफ़ Welcome=वेलकम AC=ए-सी
station=स्टेशन Station=स्टेशन godown=गोदाम Godown=गोदाम cake=केक September=सितंबर Kerala=केरल""".split())


def number(n):
    if n >= 100000:
        return number(n // 100000) + " लाख" + (" " + number(n % 100000) if n % 100000 else "")
    if n < 100:
        return U[n]
    if n < 1000:
        return U[n // 100] + " सौ" + (" " + U[n % 100] if n % 100 else "")
    if 1100 <= n < 2000:
        return U[n // 100] + " सौ" + (" " + U[n % 100] if n % 100 else "")
    return U[n // 1000] + " हज़ार" + (" " + number(n % 1000) if n % 1000 else "")


def say(text):
    for a, b in PHRASES:
        text = re.sub(a, b, text)
    text = re.sub(r"\d[\d,]*\d|\d", lambda m: number(int(m[0].replace(",", ""))), text)
    left = [w for w in re.findall(r"[A-Za-z]+", text) if w not in WORDS]
    if left:
        print("  not in the spoken word list, left as written:", sorted(set(left)))
    return re.sub(r"[A-Za-z]+", lambda m: WORDS.get(m[0], m[0]), text)
