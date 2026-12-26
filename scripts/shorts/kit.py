"""kit.py film : writes the upload kit with the real chapter times of the finished film"""
import sys; sys.path.insert(0, '/tmp/bf/k')
import titles as Q
AI = "Animation और आवाज़ें AI की मदद से बनाई गई हैं।"
K = {}
K["machine"] = dict(name="Time machine", head="THE TIME MACHINE OF 25 CRORE",
 warn="IMPORTANT, ON UPLOAD DAY\nThe court has not decided this case. Before you upload, ask me to check once if there is a verdict.\n",
 titles=["अंदर 65 के, बाहर 25 के? ₹25 करोड़ की ‘टाइम मशीन’ का राज़ | सच्ची घटना", "बूढ़ों को जवान करने वाली मशीन… Welder ने हाथ फेरा और बोला: ये तो मेरी है!", "₹25 करोड़ की ‘विदेशी’ मशीन पर देसी टाँका! सच कैसे खुला? | सच्ची घटना", "Enter At 65, Exit At 25? The ₹25 Crore ‘Time Machine’ | True Story"],
 desc="एक मशीन। अंदर जाएगा 60 साल का आदमी... और बाहर निकलेगा 25 साल का!\nक़ीमत 25 करोड़ रुपये। कहते थे, सीधे विदेश से आई है। पूरा मोहल्ला पैसे लेकर तैयार था। पर एक रात एक welder ने उस मशीन पर हाथ फेरा... और उसका हाथ रुक गया। ये टाँका... ये तो मेरा है!",
 ch=[(1, "60 अंदर, 25 बाहर"), (7, "गली में आई मशीन"), (16, "पहली बैठक मुफ़्त"), (23, "तारे वाला welder"), (33, "दो फ़ोटो, दो कंगन"), (39, "आधी रात की दस्तक"), (50, "चार महीने पहले"), (54, "किसी ने नहीं सुना"), (62, "महा-पैकेज वाला दिन"), (71, "वो एक सवाल"), (80, "35 साल किसके साथ?"), (88, "असली कहानी")],
 q="मशीन सच्ची होती, तो आप किस उम्र में लौटते? Comment में बस एक number लिखो।",
 note="ज़रूरी बात: यह कहानी October 2024 के कानपुर के एक मामले की ख़बरों से प्रेरित है। ये आरोप हैं, अदालत का फ़ैसला अभी बाक़ी है, और आरोपी ने सारे आरोपों से इनकार किया है। बिरजू, सेठ जी, सावित्री, Golu, प्रोफ़ेसर यंग और तारे वाला निशान हमारी कल्पना हैं। कोई मशीन उम्र नहीं घटाती। सेहत की बात हो, तो डॉक्टर से पूछिए।",
 src="Business Standard, Aaj Tak, The Federal, DNA, Amrit Vichar (2024-2025)", tags="time machine scam hindi, टाइम मशीन सच्ची घटना, jawan banane wali machine, बूढ़े को जवान बनाने वाली मशीन, kanpur time machine, age reversal machine, clever con story hindi, nakli machine, welder ki kahani, 2d animation story hindi, sachchi ghatna, hindi kahani animation, kissa files, किस्सा फ़ाइल्स",
 hash="#TimeMachine #SacchiGhatna #KissaFiles", left="Petrol", pin="मशीन सच्ची होती, तो आप किस उम्र में लौटते? ⏳ बस एक number लिखो। देखते हैं सबसे ज़्यादा लोग किस उम्र में जाना चाहते हैं!")
K["ticket"] = dict(name="Station", head="REAL TRAIN TICKETS UNDER A TREE", warn="",
 titles=["पेड़ के नीचे बिकते थे असली Train Ticket! गाँव को हर महीने ₹40,000 क्यों चाहिए थे?", "जेब में पास, फिर भी Ticket ख़रीदते थे! इस गाँव का ₹40,000 वाला राज़ | सच्ची घटना", "Checker ने लिखा: गाँव झूठ बोल रहा है… फिर उसने ख़ुद Ticket ख़रीदा | सच्ची घटना", "Real Train Tickets Sold Under a Tree! Why Did This Village Need ₹40,000 a Month?"],
 desc="एक पेड़। पेड़ के नीचे लकड़ी का एक बक्सा। और उस बक्से में असली train के ticket!\nलोगों की जेब में महीने का पास था, फिर भी वो ticket ख़रीदते थे। Checker को लगा, ये पूरा घोटाला है। पर जब उस बक्से का राज़ खुला... तो उसकी आँखें भर आईं।",
 ch=[(1, "पेड़ के नीचे ticket"), (6, "22 साल का checker"), (20, "सेठ जी और चीनी के दाने"), (26, "जिस दिन train रुक गई"), (39, "गाँव काम पर लगा"), (43, "पहला चोर, पहला महीना"), (48, "महीने की आख़िरी तारीख़"), (55, "सौ लालटेन"), (67, "काले coat वाला हाथ"), (73, "पाँच साल, फिर सन्नाटा"), (80, "नया स्टेशन"), (86, "असली कहानी")],
 q="अपने स्टेशन के लिए महीने के एक रुपये साठ पैसे... आप देते? Comment में लिखो: हाँ या ना।",
 note="ज़रूरी बात: यह कहानी राजस्थान के सीकर ज़िले के रशीदपुरा खोरी स्टेशन की सच्ची घटना से प्रेरित है। स्टेशन का बंद होना, 2009 की ₹40,000 महीने वाली शर्त और गाँव का चंदा ख़बरों में दर्ज हैं। पेड़ के नीचे बक्से वाली बात एक अख़बार की ख़बर से है। गोलू, सेठ जी, वर्मा जी, शंभू और लालटेन वाली रात हमारी कल्पना हैं। Train में हमेशा ticket लेकर चलिए।",
 src="Patrika, NewsBytes, Free Press Journal, The Better India (2017-2026)", tags="railway station story hindi, indian railways story, train ticket story, गाँव का रेलवे स्टेशन, village railway station, rashidpura khori, sikar rajasthan, anokha railway station, gaon ki kahani, village story hindi, ekta ki kahani, 2d animation story hindi, sacchi ghatna, kissa files, किस्सा फ़ाइल्स",
 hash="#RailwayStation #SacchiGhatna #KissaFiles", left="House", pin="महीने के ₹1.60 में अपना स्टेशन बचाना हो... आप देते? 🚉 हाँ या ना लिखो। और अपने स्टेशन का नाम भी!")
K["truck"] = dict(name="Truck", head="THE 74-WHEEL TRUCK THAT TOOK ONE YEAR", warn="",
 titles=["एक हफ़्ते का सफ़र, लगा पूरा 1 साल! 74 पहियों वाले Truck पर लदा क्या था?", "पैदल आदमी भी पहले पहुँच जाता! 74 पहियों वाले Truck को 1 साल क्यों लगा?", "70 टन की मशीन, 377 दिन और एक नन्हा जूता | सच्ची घटना", "This 74-Wheel Truck Took 1 Year to Arrive! What Was It Carrying? | True Story"],
 desc="July 2019। 74 पहियों वाला एक truck अपने सफ़र पर निकला। आम truck ये रास्ता एक हफ़्ते में पूरा कर लेता है। इसे लगा... पूरा एक साल!\nतार उठाए गए। पेड़ हटाए गए। दीवारें तक तोड़ी गईं। लोग पूछते थे, rocket ले जा रहे हो क्या? पर driver के शीशे पर लटका था एक नन्हा सा जूता... और इस सफ़र की असली कहानी उसी जूते में छुपी थी।",
 ch=[(1, "एक हफ़्ता, एक साल"), (6, "कछुए ने काम लिया"), (15, "नन्हा जूता"), (21, "30 लोग पैदल"), (34, "150 टन और कमज़ोर पुल"), (40, "March 2020"), (45, "आधा खुला shutter"), (51, "सिर्फ़ रात में"), (61, "जिस पुल से सब डरते थे"), (69, "चादर के नीचे क्या था"), (77, "पाँच क़दम"), (84, "असली कहानी")],
 q="एक साल घर से दूर रहने वाली ये नौकरी... आप करते? Comment में लिखो: हाँ या ना।",
 note="ज़रूरी बात: यह कहानी 2019-2020 की एक सच्ची घटना से प्रेरित है। महाराष्ट्र से तिरुवनंतपुरम के अंतरिक्ष केंद्र तक 74 पहियों वाली गाड़ी का एक साल का सफ़र ख़बरों में दर्ज है। वज़न और रफ़्तार अलग-अलग ख़बरों में थोड़े अलग हैं। रघु, मुनिया, Golu, ढाबे वाले चाचा और नन्हा जूता हमारी कल्पना हैं।",
 src="The News Minute, NewsBytes, ETV Bharat / ANI (2020)", tags="74 wheel truck, 74 पहियों वाला truck, 1 saal ka safar, truck driver story hindi, truck ki kahani, giant machine transport, heavy transport india, autoclave, space centre machine, engineering story hindi, papa beti story, emotional story hindi, 2d animation story hindi, sacchi ghatna, kissa files, किस्सा फ़ाइल्स",
 hash="#TruckDriver #SacchiGhatna #KissaFiles", left="Station", pin="एक साल घर से दूर रहने वाली ये नौकरी आप करते? 🚛 हाँ या ना। अगर आपके घर में कोई driver है, तो उनका नाम लिखो, हम सबको सलाम!")
K["note"] = dict(name="Twenty rupees", head="THE TWENTY RUPEE NOTE", warn="",
 titles=["भूखे लड़के को ढाबे वाले ने थमाए ₹20… 28 साल बाद लौटा हिसाब! | सच्ची घटना", "पर्स गिरा ही नहीं था… तो वो ₹20 का नोट किसका था? | सच्ची घटना", "वो हर दिसंबर अनजान लोगों को नोट देकर ग़ायब हो जाता था… 26 साल बाद खुला राज़", "He Lied About Losing His Wallet. 28 Years Later, He Came Back to Pay | True Story"],
 desc="दिसंबर की एक ठंडी रात। एक अनजान आदमी आता है, आपके हाथ में सौ का नोट रखता है... और ग़ायब।\nना नाम। ना पता। हर साल, हर दिसंबर। Police को भी उसका नाम पता था, पर किसी ने बताया नहीं। क्योंकि ये राज़ शुरू हुआ था एक ढाबे के फ़र्श पर गिरे, बीस रुपये के एक नोट से...",
 ch=[(1, "दिसंबर का अनजान आदमी"), (6, "भीड़ और inspector"), (17, "दो दिन से भूखा"), (24, "Purse खोने का नाटक"), (29, "फ़र्श से उठा नोट"), (39, "ऊपर और फिर नीचे"), (49, "अठारह रुपये"), (59, "बिना नाम का आदमी"), (65, "ढाबे की आख़िरी रात"), (72, "पूरे 500 गुना"), (79, "कहानी ख़त्म नहीं हुई"), (84, "असली कहानी")],
 q="कभी किसी अनजान ने आपकी मदद की है? Comment में लिखो: हाँ या ना।",
 note="ज़रूरी बात: यह America की एक सच्ची घटना से प्रेरित है, जिसे हमने हिंदुस्तानी किरदारों में सुनाया है। 1971 का बीस dollar का नोट, purse खोने का बहाना, 26 साल तक नाम छुपाकर मदद, और 28 साल बाद की मुलाक़ात ख़बरों और किताब में दर्ज हैं। Golu, काका, रुपये, कॉपी, नीलामी और वापस मिला नोट हमारी कल्पना हैं।",
 src="NBC News, Good News Network, Wikipedia", tags="ढाबे वाले की कहानी, 28 साल बाद, दिल छू लेने वाली कहानी, सच्ची घटना, सच्ची कहानी, secret santa story hindi, 20 dollar note true story, emotional story in hindi, heart touching story hindi, mystery story hindi, 2d animation story hindi, hindi kahani, insaniyat ki kahani, kissa files, किस्सा फ़ाइल्स",
 hash="#Insaniyat #SacchiGhatna #KissaFiles", left="Truck", pin="कभी किसी अनजान ने आपकी मदद की है? 🙏 हाँ या ना। और हो सके तो एक line में बताओ, क्या हुआ था।")
K["train"] = dict(name="Train job", head="THE JOB OF COUNTING TRAINS", warn="IMPORTANT, ON UPLOAD DAY\nThis case is still in court. Before you upload, ask me to check once if there is a verdict.\n",
 titles=["Railway की नौकरी लगी… काम? दिन भर Train गिनो! 1 महीने बाद खुला राज़ | सच्ची घटना", "28 नौजवान रोज़ 8 घंटे Train गिनते रहे… नौकरी थी ही नहीं! | सच्ची घटना", "लाखों देकर मिली वो नौकरी… जो किसी दफ़्तर में थी ही नहीं | सच्ची घटना", "Their Railway Job Was To Count Trains… The Job Was Fake! | True Story"],
 desc="एक बहुत बड़ा railway station। 28 नौजवान। सफ़ेद shirt। गले में ID card। और हाथ में... एक कॉपी।\nइनकी नौकरी थी train गिनना! कौन सी आई, कौन सी गई, कितने डिब्बे। रोज़ आठ घंटे। इस नौकरी के लिए हर घर ने लाखों रुपये दिए थे। फिर एक दिन एक बूढ़े कुली ने बस एक सवाल पूछा... और 28 घरों की नींद उड़ गई।",
 ch=[(1, "28 नौजवान, 28 कॉपी"), (7, "चलता-फिरता timetable"), (14, "फ़ौजी दादा"), (19, "तीन phone वाले साहब"), (25, "नौकरी का पहला दिन"), (31, "पंखा सच में था"), (35, "लिफ़ाफ़े वाला दिन"), (43, "कुली का सवाल"), (51, "खिड़की number चार"), (58, "दो रास्ते"), (64, "सबूत क्या है?"), (71, "घर वापसी"), (80, "असली कहानी")],
 q="आपके किसी जानने वाले से नौकरी के नाम पर ठगी हुई है? Comment में लिखो: हाँ या ना।",
 note="ज़रूरी बात: यह कहानी June-July 2022 की एक सच्ची घटना से प्रेरित है, जो police में दर्ज शिकायत और ख़बरों में दर्ज है। मामला अभी अदालत में है। सूरज, Golu, भीमा, साहब, फ़ौजी दादा का किरदार और गाड़ी के number वाली कॉपी हमारी कल्पना हैं।\n\nयाद रखिए: सरकारी नौकरी बिकती नहीं, और ख़रीदना भी ग़लत है। असली भर्ती की ख़बर सरकारी website पर होती है। जो बिना परीक्षा पैसे माँगे, वही ठग है। Online ठगी हो जाए, तो तुरंत 1930 पर call कीजिए।",
 src="Outlook India / PTI, Udayavani / PTI, Delhi High Court orders (2022-2025)", tags="train ginne ki naukri, railway job scam, रेलवे नौकरी ठगी, sarkari naukri fraud, fake job letter, fake appointment letter, नौकरी के नाम पर ठगी, job scam story hindi, railway station story hindi, berojgar yuva kahani, 2d animation story hindi, sacchi ghatna, hindi kahani animation, kissa files, किस्सा फ़ाइल्स",
 hash="#JobScam #SacchiGhatna #KissaFiles", left="Scammer", pin="आपके किसी जानने वाले से नौकरी के नाम पर ठगी हुई है? 🚂 हाँ या ना। ये video उस दोस्त को ज़रूर भेजो जो नौकरी ढूँढ रहा है!")


def text(film, start, endcard, dur):
    k = K[film]; f = lambda s: f"{int(s) // 60}:{int(s) % 60:02d}"; L = "-" * 42
    assert all(len(t) <= 100 for t in k["titles"]), [len(t) for t in k["titles"]]; assert len(k["tags"]) <= 500, len(k["tags"])
    h = f"KISSA FILES – {k['head']} – UPLOAD KIT"; T = [0] + [max(0, start(n) - .3) for n, _ in k["ch"][1:]]; assert all(b - a >= 10 for a, b in zip(T, T[1:])), [round(b - a, 1) for a, b in zip(T, T[1:])]
    ch = "\n".join(f"{f(a)} {s}" for a, (_, s) in zip(T, k["ch"]))
    return f"""{h}
{'=' * len(h)}
{chr(10) + k['warn'] if k['warn'] else ''}
{Q.head(k['name'])}

2) DESCRIPTION (copy everything between the lines)
{L}
{k['desc']}

{ch}

आप बताओ: {k['q']}

{k['note']}

जानकारी के स्रोत: {k['src']}

{AI}

{k['hash']}
{L}


3) TAGS (copy)

{k['tags']}


4) SETTINGS

Thumbnail: thumbnail 1
AI use / Altered content: YES
Made for kids: NO
Category: Entertainment
Language: Hindi
End screen: starts at {f(endcard + .5)}, until the end ({f(dur)})
   Left box = your {Q.LEFT[k['name']]} video (Choose specific video)
   Right box = Best for viewer
   Add Subscribe in the bottom middle


5) PINNED COMMENT (post it first, then pin it)

{k['pin']}


{Q.short(k['name'])}
"""


if __name__ == "__main__":
    import env
    film = sys.argv[1]; g = env.load(film); VO = g['VO']; t = text(film, lambda n: VO.span[n][0], g['SHOTS'][-1][0], g['END'])
    p = f"/home/claude/Kissa Files - {K[film]['name']} upload kit.txt"; open(p, 'w').write(t); print(p, len(t)); print(t[:2600] if len(sys.argv) > 2 else '')
