"""Three titles for every film, each one made for the thumbnail with the same number; and the day it goes out."""
T = {
"Aeroplane": ("He Bought a ₹75 Lakh Aeroplane... It Got Stuck Under a Bridge! | Kissa Files",
  "सिर्फ़ 1 इंच से फँसा ₹75 लाख का हवाई जहाज़! सुबह 6 बजे तक नहीं निकला तो… | Kissa Files",
  "घर गिरवी रखकर ₹75 लाख का हवाई जहाज़ ख़रीदा… और वो पुल के नीचे फँस गया! | Business Story"),
"Beaver": ("Why 76 Beavers Were Given Parachutes in 1948 | True Story",
  "अमेरिका ने आसमान से गिराए 76 जानवर, पैराशूट बाँधकर! वजह हैरान कर देगी | सच्ची घटना",
  "जंगल में सड़क नहीं थी, तो 76 जानवरों को मिला पैराशूट! | सच्ची घटना"),
"Petrol": ("He Made Petrol From Water… Until They Weighed His Stick | True Story",
  "बाल्टी भर पानी से पेट्रोल! वैज्ञानिक भी चकराए… राज़ था एक डंडे में | सच्ची घटना",
  "वह हर बार अपना ही डंडा क्यों माँगता था? | पानी से पेट्रोल का सच"),
"Scammer": ("The Scammer Wanted ₹16,000... He Paid ₹10,000 And Cried! | True Story",
  "ठग ने 16,000 माँगे... और ख़ुद 10,000 लुटाकर रो पड़ा! | सच्ची घटना",
  "नकली अफ़सर ने ग़लत लड़के को फ़ोन कर दिया... फिर जो हुआ! | सच्ची घटना"),
"Lottery": ("He Won ₹25 Crore… and Had to Leave His Own Home in 5 Days | True Story",
  "₹25 करोड़ जीते… और 5 दिन में अपना ही घर छोड़ना पड़ा! | सच्ची घटना",
  "जीते ₹25 करोड़, खाते में ₹0… और दरवाज़े पर 300 लोग! | सच्ची घटना"),
"House": ("The House That Walked 10 Feet a Day! Farmer vs Expressway | True Story",
  "₹1.5 करोड़ का घर Expressway के रास्ते में… किसान ने तोड़ा नहीं, चला दिया! | सच्ची घटना",
  "रोज़ 10 फीट चलता था ये घर! किसान ने दो मंज़िला मकान चलाया कैसे? | सच्ची घटना"),
"Time machine": ("Enter At 60, Exit At 25? The ₹25 Crore ‘Time Machine’ | True Story",
  "अंदर 60 के, बाहर 25 के? ₹25 करोड़ की ‘टाइम मशीन’ का राज़ | सच्ची घटना",
  "बूढ़ों को जवान करने वाली मशीन… Welder ने हाथ फेरा और बोला: ये तो मेरी है!"),
"Station": ("Real Train Tickets Sold Under a Tree! Why Did This Village Need ₹40,000 a Month?",
  "जेब में पास, फिर भी Ticket ख़रीदते थे! इस गाँव का ₹40,000 वाला राज़ | सच्ची घटना",
  "पेड़ के नीचे बिकते थे असली Train Ticket! गाँव को हर महीने ₹40,000 क्यों चाहिए थे?"),
"Truck": ("This 74-Wheel Truck Took 1 Year to Arrive! What Was It Carrying? | True Story",
  "एक हफ़्ते का सफ़र, लगा पूरा 1 साल! 74 पहियों वाले Truck पर लदा क्या था?",
  "पैदल आदमी भी पहले पहुँच जाता! 74 पहियों वाले Truck को 1 साल क्यों लगा?"),
"Twenty rupees": ("He Lied About Losing His Wallet. 28 Years Later, He Came Back to Pay | True Story",
  "भूखे लड़के को ढाबे वाले ने थमाए ₹20… 28 साल बाद लौटा हिसाब! | सच्ची घटना",
  "पर्स गिरा ही नहीं था… तो वो ₹20 का नोट किसका था? | सच्ची घटना"),
"Train job": ("Their Railway Job Was To Count Trains… The Job Was Fake! | True Story",
  "28 नौजवान रोज़ 8 घंटे Train गिनते रहे… नौकरी थी ही नहीं! | सच्ची घटना",
  "Railway की नौकरी लगी… काम? दिन भर Train गिनो! 1 महीने बाद खुला राज़ | सच्ची घटना"),
}
DAY = {"Aeroplane": "Saturday 26 December", "Beaver": "Sunday 27 December", "Petrol": "Tuesday 29 December", "Twenty rupees": "Thursday 31 December", "Lottery": "Saturday 2 January", "Train job": "Sunday 3 January",
       "Scammer": "Tuesday 5 January", "House": "Thursday 7 January", "Time machine": "Saturday 9 January", "Station": "Sunday 10 January", "Truck": "Tuesday 12 January"}
LEFT = {"Aeroplane": "Ambassador", "Beaver": "Aeroplane", "Petrol": "Beaver", "Twenty rupees": "Petrol", "Lottery": "Twenty rupees", "Train job": "Lottery", "Scammer": "Train job", "House": "Scammer", "Time machine": "Petrol", "Station": "House", "Truck": "Station"}


def head(n):
    a, b, c = T[n]; assert all(len(x) <= 100 for x in T[n]), [len(x) for x in T[n]]
    return f"""PLANNED DAY: {DAY[n]}, 7 PM


1) TITLES (each title has its own thumbnail)

TITLE 1, with thumbnail 1 (use these two when you upload):
{a}

TITLE 2, with thumbnail 2:
{b}

TITLE 3, with thumbnail 3:
{c}

How to use all three for more views (on a computer, after the video is live):
YouTube Studio > Content > this video > Thumbnail > Experiments > Dynamic thumbnails.
Add the three pairs, then press Done. YouTube shows each viewer the pair that works best.
If "Experiments" is missing: Settings > Channel > Feature eligibility > Advanced features. Verify once.
"""


SHORT = {
"Aeroplane": "₹75 Lakh Aeroplane Stuck Under a Bridge by 1 Inch! ✈️ #shorts",
"Beaver": "76 Live Animals Dropped From the Sky in 1948! 🪂 #shorts",
"Petrol": "He Made Petrol From a Bucket of Water?! ⛽ #shorts",
"Scammer": "He Scammed the Scammer! The Thief Cried 😭 #shorts",
"Lottery": "Won ₹25 Crore... Then Had to Leave His Own Home! 😱 #shorts",
"House": "This House Walked 10 Feet Every Day! 🏠 #shorts",
"Time machine": "Go In at 60, Come Out at 25?! The ₹25 Crore Machine ⏳ #shorts",
"Station": "Real Train Tickets Sold Under a Tree! 🚉 #shorts",
"Truck": "This Truck Took 1 Full Year to Arrive! 🚛 #shorts",
"Twenty rupees": "He Came Back After 28 Years to Return ₹20! 🙏 #shorts",
"Train job": "Their Job Was to Count Trains. It Was Fake! 🚂 #shorts",
}


def short(n):
    import datetime as D
    d = D.datetime.strptime(DAY[n].split(' ', 1)[1] + (' 2027' if 'January' in DAY[n] else ' 2026'), '%d %B %Y') + D.timedelta(1)
    assert len(SHORT[n]) <= 100
    return f"""6) SHORT (the vertical clip: Kissa Files - {n} SHORT)

Upload it the next day: {d.strftime('%A')} {d.day} {d.strftime('%B')}, 1 PM. The full video must be live first.

Title:
{SHORT[n]}

Description:
पूरी कहानी channel पर है। #KissaFiles #HindiStory

AI use / Altered content: YES. Made for kids: NO.
Then add the link to the full video:
YouTube Studio > Content > Shorts > this short > Related video > choose the full video > Save.
(No "Related video"? Then it still works, only without the link.)
"""
