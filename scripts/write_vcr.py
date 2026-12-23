import json
HERO="Raju, a cheerful slim 35-year-old Indian video shop owner with wavy side-parted black hair, large square black-framed glasses, a neat moustache, wearing a bright orange half-sleeve shirt with a pen in the pocket and brown bell-bottom trousers"
S=[]
def s(n,title,sub="",ch=None,kick=None,stat=None,shots=()):
    d=dict(type="image",label=dict(title=title,sub=sub),shots=list(shots),narration=n)
    if ch: d["chapter"]=ch
    if kick: d["kick"]=kick
    if stat: d["stat"]=stat
    S.append(d)
s("एक बंद दुकान। Shutter पर, सालों पुराना ताला। और अंदर, धूल में दबी, हज़ारों cassettes।","एक बंद दुकान","मालिक ग़ायब",shots=[
 "A small closed Indian street shop at night in light rain, its old rusty rolling metal shutter pulled down with one big padlock, a single flickering yellow street lamp, wet empty lane, mysterious thriller mood, the padlock in the middle, no signs or lettering",
 "Inside a dark abandoned video rental shop, tall shelves on both sides packed with hundreds of dusty black video cassettes with plain blank spines, cobwebs, one old video cassette recorder on the counter, a single beam of light through a hole in the shutter, thriller mood"])
s("ये दुकान थी, Raju भैया की। VCR वाले Raju भैया! जिनके आते ही, पूरा मोहल्ला, रात भर जागता था।","RAJU भैया","VCR वाले",shots=[
 "{hero} walking proudly down a 1980s Indian lane carrying a big silver video cassette recorder in both arms, excited children running and jumping around him, neighbours waving from balconies, warm golden evening",
 "A 1980s Indian courtyard at night, about thirty neighbours of all ages sitting on the ground and on cots, all watching one small glowing television set on a wooden table, faces lit blue by the screen, children laughing, strings of small bulbs, seen from behind the television"])
s("1980 के दशक के आख़िर तक, India में ऐसे 90 हज़ार ठिकाने थे। फिर, सब ग़ायब! तो सवाल है, VCR वाले को किसने मारा?","किसने मारा?","VCR वाले को",kick="twist",stat=dict(value=90000,label="video दुकानें और parlour"),shots=[
 "Overhead view of a 1980s Indian town at night, hundreds of tiny shops glowing with warm yellow light along winding lanes, but half of the town is falling into complete darkness as the lights go out one after another, dramatic",
 "A crime scene inside a dark shop: an old video cassette recorder lying broken on the floor inside a white chalk outline, tape pulled out like ribbon, small plain yellow evidence markers around it, a detective's torch beam falling on it, no numbers or lettering"])
s("शक, चार लोगों पर है। Film वाले। Police। CD। और चौथा वो, जिसे Raju भैया ने, अपने ही हाथों से, हथियार दिया था।","4 SUSPECTS","असली क़ातिल कौन?",shots=[
 "Four mysterious suspects standing in a police line-up against a plain wall in dramatic shadow: a fat film producer in a white suit holding a film reel, a 1980s Indian policeman with a wooden stick, a man wearing a giant shiny silver compact disc as a mask, and a tall man completely hidden in black shadow with a coil of black cable on his shoulder",
 "{hero} smiling innocently and handing one black video cassette across his shop counter to a stranger who is only a dark silhouette with a thick coil of black cable on his shoulder, red light behind the stranger, thriller mood"])
s("नमस्ते! ये है Kissa Files, और आज खुलेगी, एक क़त्ल की file। पर याद रखिए, मरा कोई इंसान नहीं। मरा है, एक पूरा धंधा। और हर शक के साथ, एक सुराग़ मिलेगा। देखते हैं, क़ातिल को, आप पहले पकड़ते हैं, या मैं।","FILE 02","VCR वाला")
s("पहले समझिए, Raju भैया इतने बड़े आदमी कैसे बने। 1982, Asian Games, और India में पहली बार, रंगीन TV। पर दिक़्क़त ये थी, कि channel एक ही था, Doordarshan। वो जो दिखाए, जब दिखाए, वही देखना पड़ता था।","1982","रंगीन TV आया",ch="मोहल्ले का राजा")
s("और cinema hall? उसके लिए line, black की ticket, और पूरे परिवार का ख़र्चा। यानी लोग film के लिए तरस रहे थे, और दिखाने वाला, कोई नहीं था।","एक ही CHANNEL","भूख बहुत, film कम")
s("तभी Raju भैया लाए, एक भारी सा, चाँदी के रंग का डब्बा। VCR! Cassette डालो, button दबाओ, और घर ही cinema hall। पर ये डब्बा इतना महँगा था, कि ख़रीदना, हर किसी के बस का नहीं था।","VCR","जादू का डब्बा")
s("यहीं Raju भैया का दिमाग़ चला। ख़रीद नहीं सकते? किराए पर ले जाओ! लोग याद करते हैं, VCR का एक दिन का किराया, क़रीब 200 से 250 रुपये था। और cassette का, अलग।","₹200-250","एक दिन का किराया",stat=dict(value=250,prefix="₹",label="VCR, एक दिन",))
s("अब ज़रा सोचिए। पूरा मोहल्ला चंदा करता था, 2 रुपये, 5 रुपये। शाम को TV आँगन में आता, और फिर एक रात में, तीन-तीन films! क्योंकि किराया पूरे दिन का था, तो नींद की छुट्टी।","3 FILMS, 1 रात","चंदा करके")
s("Raju भैया की इज़्ज़त, किसी hero से कम नहीं थी। शादी हो, जन्मदिन हो, या छुट्टी का दिन, सबसे पहले एक ही नाम याद आता था। नई film चाहिए? तो Raju भैया को, चाय पिलानी पड़ेगी।","मोहल्ले का HERO","चाय पहले, cassette बाद में")
s("याद है वो आवाज़? खर्र, और screen पर, टेढ़ी-मेढ़ी सफ़ेद लकीरें। फिर कोई एक uncle उठते, VCR पर हल्का सा हाथ मारते, और picture, एकदम साफ़! उस हाथ में जो जादू था, वो आज के किसी engineer में नहीं।","सफ़ेद लकीरें","और uncle का जादुई हाथ")
s("और ये सिर्फ़ एक मोहल्ले की बात नहीं थी। एक study के मुताबिक़, 80 के दशक के आख़िर तक, देश में क़रीब 60 हज़ार video parlour थे, और 30 हज़ार cassette library। धंधा, आसमान पर था। और ठीक यहीं, पहला दुश्मन जागा।","60,000 + 30,000","parlour और library",stat=dict(value=90000,label="कुल ठिकाने"))
s("Suspect number एक। Film वाले। इनके पास मारने की वजह, सबसे बड़ी थी। क्योंकि Raju भैया की दुकान में, एक ऐसा राज़ था, जो कोई ग्राहक पूछता नहीं था।","SUSPECT 1","Film वाले",ch="Suspect 1: Film वाले")
s("राज़ ये, कि ज़्यादातर cassettes, नक़ली थीं। Film release हुई नहीं, कि कुछ ही दिनों में उसकी copy बाज़ार में। 1985 की एक report बताती है, कि चोर, lab से, projection room से, यहाँ तक कि delivery के truck से भी, film के print उड़ा लेते थे।","नक़ली CASSETTE","release के कुछ ही दिन बाद")
s("डर इतना था, कि एक बड़े producer ने, अपनी नई film का print, अपने ही घर में, एक डब्बे में छुपाकर रखा था। सोचिए, अपनी ही film को, चोरों से छुपाना पड़ रहा था!","डब्बे में बंद PRINT","अपने ही घर में")
s("और Raju भैया? उन्हें भी पता था, कि ये ग़लत है। पर जब पूरा शहर एक ही line में खड़ा हो, तो कोई नहीं पूछता, कि line, जा कहाँ रही है। यही उनकी, पहली ग़लती थी।","पहली ग़लती","सब जानते थे, सब चुप थे")
s("और नुक़सान? उसी report के मुताबिक़, 1981 के बाद, cinema की कमाई, 30 percent तक गिर गई। Hall ख़ाली, और Raju भैया का आँगन, हाउसफुल।","कमाई 30% गिरी","1981 से 1985",stat=dict(value=30,suffix="%",label="cinema की कमाई गिरी",tone="bad"))
s("तो क्या क़ातिल, film वाले हैं? उन्होंने छापे डलवाए, दुकानें बंद करवाईं। पर सुराग़ देखिए। बंद हुई दुकान, कुछ ही दिनों में, फिर खुल जाती थी। यानी film वालों ने, वार तो किया, पर Raju भैया, बच गए।","सुराग़ नंबर 1","दुकान फिर खुल गई",kick="twist")
s("Suspect number दो। Police। रात के 11 बजे, video parlour में film चल रही है। अंधेरा, धुआँ, और अचानक, दरवाज़े पर ज़ोर की दस्तक।","SUSPECT 2","Police",ch="Suspect 2: Police")
s("ठक! ठक! ठक! Police अंदर, लोग बाहर। 1984 में, Bombay के छोटे-छोटे parlour पर, एक के बाद एक छापे पड़े। Police, cassette ही नहीं, TV तक उठा ले गई।","1984, BOMBAY","छापे पर छापा")
s("Raju भैया भी पकड़े गए। दुकान पर ताला। मोहल्ले में सन्नाटा। सबको लगा, अब खेल ख़त्म।","दुकान पर ताला","खेल ख़त्म?")
s("पर अगले ही दिन, Raju भैया, चाय पीते हुए वापस! क्योंकि ज़मानत बहुत मामूली थी। उस दौर में film वालों की, यही शिकायत थी, कि पकड़ो आज, और छूट जाएँ कल। तो police भी, क़ातिल नहीं।","अगले दिन वापस","मामूली ज़मानत",kick="twist")
s("Suspect number तीन। CD। चमकदार, पतली, सस्ती। और ज़्यादातर लोग आज भी यही मानते हैं, कि VCR वाले को, CD ने मारा। आप भी, यही सोच रहे थे ना?","SUSPECT 3","CD",ch="Suspect 3: CD")
s("पर यहाँ एक गवाह है। Mumbai की एक असली video library, जो 1988 में खुली। जब cassette गई, तो उसने CD रख ली, फिर DVD। और वो दुकान, 30 साल से भी ज़्यादा चली!","गवाह: एक दुकान","1988 से, 30 साल+",stat=dict(value=30,suffix=" साल+",label="CD के साथ भी चली"))
s("मतलब, CD ने मशीन को मारा, धंधे को नहीं। जो CD रख सकता था, वो बच सकता था। तो फिर, इतने सारे Raju भैया, CD के आने से पहले ही, कमज़ोर कैसे पड़ गए?","CD बेगुनाह?","धंधा पहले ही कमज़ोर था",kick="twist")
s("Raju भैया ने, पुराना register खोला। 1985 में, एक दिन के 60 ग्राहक। कुछ साल बाद, 40। फिर 20। फिर 5। पर एक नाम ऐसा था, जो हर पन्ने पर, रोज़, लिखा था। एक ही नाम। एक ही आदमी।","पुराना REGISTER","हर पन्ने पर एक ही नाम",kick="twist")
s("अब तीनों suspect, बाहर। और कमरे में, सिर्फ़ एक आदमी बचा है। वो, जो रोज़ Raju भैया की दुकान पर आता था। मुस्कुराता था, चाय पीता था, और एक cassette, किराए पर ले जाता था।","चौथा आदमी","रोज़ का ग्राहक",ch="चौथा आदमी")
s("Raju भैया को लगा, ग्राहक पक्का है। रोज़ आता है, पैसे टाइम पर देता है। पर उन्होंने कभी, ये नहीं पूछा, कि भाई, तू अकेला आदमी, रोज़ इतनी films देखता कैसे है?","एक सवाल","जो कभी पूछा नहीं")
s("यहाँ video रोकिए मत, बस एक second सोचिए। Film वाले नहीं, police नहीं, CD भी पूरी तरह नहीं। सारे सुराग़, आपके सामने हैं। तार का वो गुच्छा याद है? अपना जवाब, अभी comment में लिख दीजिए।","आपका जवाब?","क़ातिल कौन है")
s("एक रात, Raju भैया ने उसका पीछा किया। वो आदमी एक इमारत में घुसा। सीढ़ियाँ चढ़ा। छत के पास, एक छोटा सा कमरा। Raju भैया ने, दरवाज़े की दरार से, अंदर झाँका।","पीछा","एक छोटा सा कमरा")
s("अंदर एक VCR था। उसमें, Raju भैया की ही cassette। और उस VCR से निकल रही थी, एक काली तार। जो छत से होकर, सैकड़ों घरों में, जा रही थी।","काली तार","सैकड़ों घरों तक",kick="twist")
s("क़ातिल था, केबल वाला! एक cassette, एक VCR, और पूरा इलाक़ा, एक साथ film देख रहा था। Raju भैया को मिला, एक cassette का किराया। और केबल वाले को, हर घर से, हर महीने, पैसे।","केबल वाला!","क़ातिल मिल गया",kick="twist")
s("ये सिर्फ़ कहानी नहीं है। एक research बताती है, कि ज़्यादातर केबल वाले, रोज़ दो से तीन films दिखाते थे, लगभग सब, बिना license के। और films आती कहाँ से थीं? अक्सर, video library से ही, किराए पर!","2-3 FILMS रोज़","library की ही cassette")
s("फिर 1991 के बाद आए, satellite channel। अब न चंदा, न line, न VCR उठाकर लाने की झंझट। 90 के दशक के बीच तक, क़रीब डेढ़ करोड़ घरों में, केबल पहुँच चुका था। और Raju भैया के shutter पर, धूल जमने लगी।","1.5 करोड़ घर","केबल पहुँच गया",stat=dict(value=1.5,suffix=" करोड़",label="केबल वाले घर"))
s("Film वाले भी समझ गए, कि असली शिकारी कौन है। August 1997 में, Bollywood ने, केबल पर चलने वाली नक़ली films के ख़िलाफ़, पूरा काम रोक दिया। Shooting बंद, hall बंद। पर तब तक, Raju भैया की दुकान, बहुत पीछे छूट चुकी थी।","AUGUST 1997","Bollywood ने काम रोका")
s("और आख़िरी साँस? July 2016। Japan की Funai, जो दुनिया की आख़िरी VCR company थी, उसने भी मशीन बनाना, बंद कर दिया। एक ज़माने में, वो साल के डेढ़ करोड़ VCR बेचती थी।","JULY 2016","आख़िरी VCR",stat=dict(value=2016,label="VCR बनना बंद"))
s("तो इस file से, तीन सबक़। पहला, आपका सबसे बड़ा दुश्मन, अक्सर आपका सबसे अच्छा ग्राहक बनकर आता है। दूसरा, लोग मशीन नहीं, सहूलियत ख़रीदते हैं। और तीसरा, जो रोज़ आता है, उससे पूछिए ज़रूर, कि वो इसका, करता क्या है।","3 सबक़","जो Raju भैया सीख गए",ch="3 सबक़")
s("पर रुकिए। कहानी यहाँ ख़त्म नहीं होती। क्योंकि कुछ साल बाद, उसी केबल वाले के दरवाज़े पर भी, एक दस्तक हुई। और इस बार, शिकार, वो ख़ुद था। उसे किसने मारा? अगली file में।","अगला शिकार","केबल वाला",kick="twist")
s("तब तक comment में लिखिए, आपके मोहल्ले में, VCR पर देखी पहली film कौन सी थी? और Kissa Files को subscribe कर लीजिए। क्योंकि अगला क़त्ल, हो चुका है।","आपकी पहली FILM?","comment में लिखिए")
full=dict(title="VCR वाले को किसने मारा? | 90,000 दुकानें कैसे ग़ायब हुईं | Business Case Study",
 hero=HERO,hero_name="Raju भैया",sources=["https://www.cmu.edu/entertainment-analytics/documents/impact-of-piracy-on-sales-and-creativity/piracy-and-new-product-creation.pdf","https://www.upi.com/Archives/1985/09/13/Video-pirates-threaten-worlds-largest-film-industry/7123495432000/","https://deepblue.lib.umich.edu/bitstream/handle/2027.42/153515/padmachi_1.pdf","https://homegrown.co.in/homegrown-explore/reliving-the-era-gone-by-as-mumbai-bids-farewell-to-one-of-its-last-video-libraries","https://sunil-mishra.com/2022/01/30/growing-up-in-india-of-the-80s-and-90s-part-ii-adverts-devices-sports-festivals/","https://phys.org/news/2016-07-era-vcr-factory-line.pdf"],scenes=S)
json.dump(full,open("storyboards/07-vcr-full.json","w"),ensure_ascii=False,indent=1)
sm=dict(full,scenes=S[:4]); json.dump(sm,open("storyboards/07-vcr-sample.json","w"),ensure_ascii=False,indent=1)
pics={f"{i}.{k}":p for i,x in enumerate(S[:4]) for k,p in enumerate(x["shots"])}
json.dump(dict(hero=HERO,pictures=pics),open("storyboards/fixes/07-vcr-sample.json","w"),ensure_ascii=False,indent=1)
import sys; sys.path.insert(0,'.'); import spoken
print(len(S),"scenes"); tot=0
for x in S: tot+=len(spoken.say(x["narration"]))
print(tot,"spoken chars")
o=json.load(open("storyboards/done/06-ambassador-full.json")); print(sum(len(spoken.say(x["narration"])) for x in o["scenes"]),"for 602 s")
for x in S[:4]: print(spoken.say(x["narration"]))
