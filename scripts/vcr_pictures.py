import json
sb=json.load(open('storyboards/07-vcr-full.json')); S=sb['scenes']
CM="a lean 35-year-old Indian man with slicked-back oily hair, a thin pencil moustache, a gold chain and a shiny dark red shirt, a thick coil of black cable on his shoulder"
SH="a tall man who is only a pure black silhouette with a hat and a coil of black cable on his shoulder"
X={
4:["A thick brown case file folder tied with red string lying on a dark wooden desk under a single green desk lamp, a magnifying glass, a black video cassette and loose blank photographs around it, detective thriller mood, no lettering",
   "A detective's evidence board on a dark wall: plain sketches of a film reel, a police cap, a shiny disc and a black question-mark shaped coil of cable, joined by red strings to one video cassette in the centre, a hand pinning the last string, no lettering"],
5:["A 1982 Indian middle-class living room, a big family gathered around a brand new wooden colour television showing a colourful blurred stadium of athletes, everyone amazed with wide eyes, warm light",
   "A bored 1980s Indian family sitting on a sofa in front of a television that shows only a farmer standing in a field, the father yawning, the child sleeping upside down, funny scene"],
6:["A huge pushing crowd outside a grand 1980s Indian single-screen cinema hall in the evening, people climbing over each other at a tiny ticket window, no signs or lettering",
   "A sly man in a corner beside a 1980s cinema wall secretly fanning out many plain tickets to a worried Indian father who holds two children by the hand and checks his thin wallet, evening light"],
7:["{hero} proudly unveiling a big shiny silver video cassette recorder on his shop counter by pulling away a red cloth, golden light bursting from the machine, a crowd of amazed neighbours looking in",
   "Extreme close view of a hand pushing a black video cassette into the glowing slot of a silver 1980s video cassette recorder, small green lights, dramatic light",
   "An Indian man standing in front of a luxury electronics shop window, a silver video cassette recorder on a velvet pedestal inside, he turns out his empty trouser pockets, sad and funny, night"],
8:["{hero} in his video shop having a bright idea, one finger raised, eyes shining behind his glasses, a light bulb hanging just above him glowing strongly, shelves of plain video cassettes behind him",
   "Close view of a shop counter: a silver video cassette recorder with a stack of old Indian rupee notes being counted by hand beside it, a plain open account register and a pen, warm lamp light"],
9:["1980s Indian neighbours of all ages dropping coins and small notes into a steel bowl held by an excited boy in a lane, laughing, evening light",
   "Four strong young Indian men carrying a big heavy television set on their shoulders like a procession through a 1980s lane at dusk, children dancing in front, festive",
   "Late night in an Indian courtyard at 4 am, neighbours watching a glowing television, half of them fallen asleep on each other's shoulders, others with red wide-open eyes holding tea glasses, funny scene, blue light"],
10:["{hero} riding a bicycle like a film star down a 1980s Indian lane with a stack of video cassettes on the carrier, people bowing with folded hands and a woman offering him a garland, golden light, heroic low angle",
    "{hero} sitting like a king on a wooden chair at a street tea stall, five men eagerly offering him glasses of tea at the same time, he smiles proudly, funny scene"],
11:["A 1980s television screen seen close, the picture full of slanting white noise lines and wavy distortion, faces of annoyed children lit blue in the foreground seen from behind",
    "A serious old Indian uncle in a white vest giving a mighty slap to the top of a silver video cassette recorder under a television, sparks of light flying, the whole family watching with hope, funny heroic scene"],
12:["A busy 1980s Indian market street at night packed with many small video rental shops side by side, all glowing, customers everywhere, cassettes stacked to the ceiling, blank signboards without lettering",
    "Inside a crowded small 1980s video parlour, rows of men on wooden benches watching one television at the front, smoke in the light beam, seen from the back",
    "{hero} laughing with joy at his counter, throwing rupee notes in the air, while behind the shop window a dark figure in a white suit watches him angrily, dramatic light"],
13:["A fat angry 1980s Indian film producer in a white suit and tinted sunglasses with a thick moustache, sitting behind a big desk, crushing a black video cassette in his fist, film reels behind him, red dramatic light",
    "{hero} nervously hiding a big carton of plain black video cassettes under his shop counter while a customer looks the other way, thriller light"],
14:["A secret dark room at night with a wall of twenty video cassette recorders all running and connected by wires, a man in shadow collecting freshly copied plain cassettes, green lights, thriller mood",
    "Two masked thieves in a film laboratory at night lifting round metal film cans from a shelf, torch beam, thriller mood",
    "Thieves on a moving motorcycle at night grabbing round metal film cans from the open back of a delivery truck on an Indian road, action scene"],
15:["A worried 1980s Indian film producer in a silk night gown secretly locking a round metal film can inside a wooden trunk in his bedroom at midnight, looking over his shoulder, candle light, funny thriller scene",
    "The same worried rich man in a silk night gown sleeping on top of a locked wooden trunk hugging it tightly, a stick in his hand, moonlight, funny scene"],
16:["{hero} alone at night in his shop, looking guilty at a black video cassette in his hands, half his face in shadow, one hanging lamp",
    "A long line of ordinary 1980s Indian people walking happily one behind another in fog, the first ones not noticing that the path ends at a cliff, symbolic, seen from the side"],
17:["A huge empty 1980s Indian cinema hall, hundreds of empty red seats, one lonely old man sitting in the middle, the projector beam above him, sad mood",
    "A sad cinema owner sitting on the steps of his empty grand cinema hall counting a few coins, a stray dog beside him, evening"],
18:["Angry film industry men in white suits leading a group with sticks to pull down the shutter of a small video shop in a 1980s Indian lane, people running, dramatic",
    "{hero} peeking out with a cheeky smile from under his half-open shop shutter early in the morning, one eye closed, an empty lane, funny scene"],
19:["A dark smoky small 1980s video parlour at night, rows of men on benches with faces lit by a television, all of them suddenly turning their frightened faces toward a closed door on the right",
    "A closed old wooden door seen from inside a dark room, light glowing around its edges and the big shadows of two policemen under it, dust falling from the door frame, thriller mood"],
20:["1980s Indian policemen in khaki bursting through a wooden door into a dark video parlour, torches shining, men jumping out of windows and over benches, action scene, motion",
    "1980s Indian policemen carrying away television sets, video recorders and a big sack of cassettes to an old blue police van in a narrow Bombay lane at night, people watching from windows"],
21:["{hero} standing sadly behind the iron bars of a small police lock-up, holding the bars, his glasses crooked, a dim bulb, blue night light",
    "A closed small Indian shop shutter with a big new padlock and a red wax seal, a small boy sitting on the step with his chin in his hands, empty lane, sad blue evening"],
22:["{hero} relaxing at a street tea stall the next morning, one leg over the other, sipping tea with a big smile, a policeman passing behind him slapping his own forehead, sunny funny scene",
    "A revolving door between a police station and a street, {hero} walking out happily while waving, a tired policeman leaning on the door, funny symbolic scene"],
23:["A giant shiny silver compact disc standing upright on a stage like a villain, rainbow light rays shooting from it, small old video cassettes trembling in front of it, dramatic",
    "Close view of an Indian man's hand holding a shiny compact disc between two fingers, his amazed face reflected in rainbow colours, 1990s room behind"],
24:["A small old Mumbai video library shop with warm light, a kind elderly Indian shopkeeper standing at the counter, one wall of old black cassettes on the left and one wall of shiny discs on the right, rain outside",
    "Three scenes in one wide picture of the same small shop counter ageing from left to right: with black video cassettes, then with silver discs, then with a modern flat computer, the same shopkeeper growing older"],
25:["A wooden courtroom, a giant shiny compact disc sitting in the witness box like an accused person, a judge raising his hand to let it go, funny symbolic scene, no emblems",
    "{hero} standing in his nearly empty shop among full shelves, looking at the empty street outside through the open shutter, long shadows, lonely mood"],
26:["{hero} bending over a thick old account register under a lamp at night, turning pages, his finger stopping suddenly, eyes wide behind his glasses, thriller mood",
    "Close view of an old open account register with rows of unreadable faded handwriting scribbles, one line on every page circled in red ink, a finger pointing at it, magnifying glass, lamp light"],
27:["An empty dark interrogation room, one hanging lamp over a chair, "+SH+" sitting calmly on the chair, smoke, thriller mood",
    "{hero} happily serving tea in his shop to "+SH+", who holds one plain black video cassette, warm light on Raju, cold blue light behind the stranger"],
28:["Close view of "+SH+" putting money on a shop counter, only his hand with a gold ring visible in the light, {hero} smiling and handing over a cassette in the background",
    "{hero} lying awake in bed at night, thinking hard, above him a large thought cloud with a mountain of hundreds of video cassettes and one single man's black silhouette in front of it"],
30:["{hero} secretly following "+SH+" through a narrow wet Indian lane at night, hiding behind a wall corner, long shadows, street lamp, thriller mood",
    "Looking up a dark spiral staircase of an old Indian building at night, a black silhouette with a cable coil climbing far above, {hero} creeping up below with one hand on the rail, thriller mood",
    "{hero}'s face very close, one eye looking through a narrow crack of an old wooden door, a line of blue flickering light falling across his glasses and shocked face, dark all around"],
31:["A tiny secret room under a roof, one silver video cassette recorder glowing on a table with a thick black cable coming out of it and running up through a hole in the ceiling, blue light, mysterious, nobody in the room",
    "Night view over the rooftops of a big 1980s Indian neighbourhood, black cables running from one small rooftop room to hundreds of homes like a giant spider web, every window glowing with the same blue television light, dramatic"],
32:["Dramatic reveal: "+CM+", stepping out of black shadow into a red light with an evil proud grin, both arms open, cables hanging all around him",
    CM[0].upper()+CM[1:]+", sitting on a throne made of old television sets on a rooftop at night, cables running from his hands to all the houses, money flying toward him, villain mood"],
33:["A wall of a small 1990s cable control room, one operator seen from behind in front of three small televisions and three video recorders, stacks of plain cassettes, cables everywhere, night",
    CM[0].upper()+CM[1:]+", returning a stack of plain black video cassettes to a shop counter with a sly wink, {hero} behind the counter looking at him in shock"],
34:["A giant satellite shining in space above India at night seen from far above the clouds, colourful light beams falling down on thousands of small rooftop dish antennas, no map lines or borders",
    "A happy 1990s Indian family in their own living room changing channels with a remote control, colourful light from the television on their faces, outside the window {hero}'s small shop stands dark and empty",
    "{hero}, older with some grey hair, sitting alone on the step of his closed dusty shop in the evening holding one old cassette, people walking past without looking"],
35:["A big 1990s Indian film studio completely stopped: covered cameras, switched-off lights, an empty director's chair, workers sitting on the ground with folded arms, sad light",
    "A large peaceful protest march of 1990s Indian film workers walking down a wide Mumbai street with raised fists and plain blank banners, seen from slightly above"],
36:["The last silver video cassette recorder moving alone on a long conveyor belt in a dark factory in Japan, two workers in blue uniforms bowing to it, a single spotlight, sad respectful mood",
    "An old video cassette recorder lying in the rain on a scrap heap of old televisions and tapes at dusk, one tiny green light on it just going out, sad mood"],
37:["A friendly handshake between {hero} and "+SH+", but the shadow on the wall behind them shows the stranger holding a big hook, symbolic thriller light",
    "A comfortable Indian family lying on a sofa choosing a film with a remote while a heavy video recorder gathers dust in the corner, warm light",
    "An older {hero} with some grey hair, wise and smiling, sitting at a tea stall and explaining something with one raised finger to three young shopkeepers who listen carefully, morning light"],
38:[CM[0].upper()+CM[1:]+", sitting proudly in his control room full of cables, suddenly turning in fear toward a door where a strong white light shines through the gap, thriller mood",
    "A dark hand holding a glowing modern smartphone in front of a wall of old cables, the cables near the light falling apart and burning away, red and blue light, thriller mood, plain blank screen"],
}
tot=0; pics={}
for i,sh in X.items():
    S[i]['shots']=sh
    for k,p in enumerate(sh): pics[f"{i}.{k}"]=p.replace("{hero}'s face","{hero}, his face"); tot+=1
def lab(i,**k): S[i]['label'].update(k)
S[17]['narration']=S[17]['narration'].replace("30 percent तक गिर गई","30 percent गिर गई")
sb['hero_sheet']='assets/hero/raju.png'
json.dump(sb,open('storyboards/07-vcr-full.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(hero=sb['hero'],hero_sheet=sb['hero_sheet'],pictures=pics),open('storyboards/fixes/07-vcr-full.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(sb,scenes=S[4:]),open('storyboards/07-vcr-rest.json','w'),ensure_ascii=False,indent=1)
print(tot,"pictures"); [print(i,x['label']['title'],len(x['shots'])) for i,x in enumerate(S)]
import sys; sys.path.insert(0,'.'); import spoken
for i,x in enumerate(S): spoken.say(x['narration'])
