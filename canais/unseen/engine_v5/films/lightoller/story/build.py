import json
N,L1,L4='narrator','light12','light40'
S=[]
def sc(id,set,state,desc,beats):
    out=[]
    for i,b in enumerate(beats,1):
        d=dict(id=f'{id}b{i:02d}',kind=b[0],speaker=b[1],text=b[2],action=b[3],hold=b[4] if len(b)>4 else .4)
        if len(b)>5: d.update(b[5])
        out.append(d)
    S.append(dict(id=id,set=set,state=state,desc=desc,beats=out))
n=lambda t,a,h=.35,**k:('narration',N,t,a,h,k)
q=lambda s,t,a,h=.5,**k:('line',s,t,a,h,k)
z=lambda a,h,**k:('silent',None,None,a,h,k)
sc('s01','deep','pinned','COLD OPEN. Underwater, blue-black, the last ship lights still glow. Terror, then a promise.',[
 n("Charles Lightoller is underwater, pinned to the sinking Titanic.","First frame: his face, eyes open, bubbles, his back flat against a steel grating, water rushing past him into the shaft."),
 z("He pushes with both arms. Nothing. Hair, sweater and lifebelt stream toward the grating. Lights flicker.",2.2),
 n("If he gets loose, thirty men will live or die tonight by what he tells them to do.","Close on eyes; a stream of silver bubbles climbs past his cheek."),
 n("And twenty eight years later, he'll do it again. In a war. On his own small yacht, with a hundred and thirty people aboard.","Hard cut to 1940 day: the packed deck of Sundowner from above, helmets everywhere, the old Lightoller at the wheelhouse.",.3,set_override='yacht',state_override='channel_home'),
 n("Two boats. The same danger. If the men move, everybody drowns.","Match cut: 1912 hull with standing men / 1940 deck heeling. Then black, small title.",1.6)])
sc('s02','boatdeck','night','Titanic boat deck, about 2 a.m., list and slope growing. Brisk, cold light from portholes and lamps.',[
 n("Twenty minutes earlier. Lightoller is thirty eight, the Titanic's second officer, loading lifeboats in a sweater he pulled on over his pyjamas.","He hands a woman (seen from behind) over the gap; whistle in his teeth; pyjama collar visible.",.3),
 n("His rule is women and children only. He holds to it, even when seats go down empty.","The boat goes down on its falls; we see empty benches; he sees them too.",.5),
 q('wilde',"You go with her, Lightoller.","Chief Officer Wilde, greatcoat and cap, hand on his shoulder, nods at the last boat.",.4),
 q(L1,"Not damn likely.","He has one foot in the boat. He jumps back on deck. Half a smile, gone at once.",.6),
 n("He never called it courage. Just an impulse.","He is already looking up at the roof.",.3),
 n("The last boats are tied to a roof. They push one off. It lands upside down.","Two men shove Collapsible B off the officers' quarters; it slides and slaps over.",.7),
 n("Then the sea comes over the bridge, and he dives.","Green water climbs the deck to his shoes. He looks at the sea, breathes in, dives.",.9)])
sc('s03','deep','pinned','Return to the cold open, now we know where he is.',[
 n("The water is below freezing. He says it felt like a thousand knives.","Impact, white bubbles, his face tightens.",.4),
 n("Then the ship breathes in. The sea is pouring down an air shaft, and it takes him along.","The current turns him and slams him on the grating.",.4),
 n("Under him, the shaft drops almost a hundred feet. All that's holding him is a sheet of wire.","Camera inside the shaft looking up: his silhouette on the mesh, the black drop below. The wire bends.",.7),
 q(L1,"It was against this grating that I was sucked by the water, and held there.","Voice over, sworn testimony. His hand lets go of the wire: he is close to giving up.",.5,offscreen=True),
 n("Then, somewhere deep in the ship, the air lets go.","A glow and a rumble rise in the shaft.",.3),
 z("A wall of bubbles hits him from below and throws him up through the dark.",2.4),
 n("He comes up beside a boat. The one he pushed off the roof.","He breaks the surface, gasps, hand slaps wet planks.",.5,set_override='nightsea',state_override='sinking'),
 n("Then a funnel falls. It misses him by inches. The wave throws the boat clear of the ship.","The huge funnel leans, sparks, comes down; the wave lifts hull and men.",.8,set_override='nightsea',state_override='sinking'),
 z("The lights go out. The stern stands against the stars and slides down. Silence.",3.6,set_override='nightsea',state_override='lights_out'),
 q('crew1',"She's gone.","Barely a whisper, a stoker's face lit by stars.",1.2,set_override='nightsea',state_override='lights_out')])
sc('s04','nightsea','starlight','The upturned boat. Sea like glass, no moon, thousands of stars and their reflections. The centre of the film.',[
 n("About thirty men are crowded onto the bottom of an upturned boat. It's flat, it's wet, and it's slowly sinking under them.","High shot: a tiny dark raft of men in a sky of stars. Then feet on planks, water over the soles.",.5),
 n("Nobody's in charge. Then somebody recognises his voice.","Faces turn toward Lightoller, who is climbing to the front.",.3),
 q('crew1',"We will all obey what the officer orders.","A stoker, teeth chattering, to the others.",.4),
 q(L1,"How many are there of us on this boat?","Quiet, practical.",.3),
 q('crew2',"Thirty, sir.","From the back.",.6),
 n("A swell is coming. One wave from the side, and they all go in.","He feels it through his feet before he sees the stars bend in the water.",.4),
 q(L1,"Stand up. Two by two. Face the bow.","They get up, holding each other's shoulders.",.5),
 q(L1,"Lean to the right.","The hull tilts left; thirty bodies lean right together.",1.3),
 q(L1,"Stand upright.","They come back.",1.1),
 q(L1,"Lean to the left.","Again. It works. He breathes out.",1.4),
 n("Thirty men, moving like one. In the dark. For hours.","Wide, slow orbit; stars turn; the lean repeats like breathing.",.6),
 n("Not all of them last the night. The rest close the gap, and keep leaning.","A place in the line is empty. A man steps forward into it and takes the next shoulder.",1.0),
 n("At dawn, he remembers the whistle in his pocket.","Pink light on frost in his hair. Stiff fingers find the whistle.",.4,state_override='dawn'),
 z("He blows. Far away, a lifeboat turns.",1.8,state_override='dawn'),
 q(L1,"Come over and take us off!","Hoarse shout.",.5,state_override='dawn'),
 n("Lightoller is the last man to step off.","He makes sure the hull is empty, looks at it once, steps across.",1.0,state_override='dawn')])
sc('s05','desk','photos1912','A desk: real photographs and papers, hands, lamp. Time passes. Dry humour.',[
 n("About fifteen hundred people died. Lightoller is the most senior officer still alive, so he's the one who has to answer.","Real photo of Lightoller 1912 slides in, then a real Titanic photo.",.4),
 q('senator',"Women and children first. Was that the captain's order, or the rule of the sea?","Over the witness table (or over the photograph).",.4,offscreen=True),
 q(L1,"The rule of human nature.","Witness Lightoller in a dark suit, tired, exact.",.8,set_override='home',state_override='inquiry'),
 n("He commands warships in the First World War. He's decorated twice. And the company still never gives him a ship of his own.","Two medals laid on the table beside a White Star envelope.",.4),
 n("So he and his wife, Sylvia, buy one. An old navy hull, lying in the mud. About forty pounds.","Yacht as a wreck on the mud: Sylvia knocks on the wood, looks at him: 'this one'.",.5,set_override='yacht',state_override='mud'),
 n("They call her Sundowner. Australian slang for a tramp.","Same frame dissolves: painted, afloat, evening sun, both on deck.",.9,set_override='yacht',state_override='evening')])
sc('s06','yacht','evening','Family, warm; then the empty chair; then the telephone.',[
 n("Their youngest son, Brian, joins the Air Force. On visits home, he teaches his father how a fighter kills.","On deck, tea mugs. Brian, 21, RAF tunic open, uses his flat hand as an aeroplane, a mug as the boat.",.4),
 q('brian',"He can't hit you until his nose comes up. So you wait for that. Then you turn.","The hand dives at the mug, tips up at the last moment.",.4),
 q(L4,"And if I turn too soon?","Amused, but he is listening.",.3),
 q('brian',"Then he follows you, Dad.","He grins, taps the mug aside with one finger.",.8),
 n("In September 1939, Britain goes to war. The next day, Brian is killed on a bombing raid.","Same table, same light gone grey. One mug. Lightoller sets the second mug down where it was.",1.4,state_override='grey'),
 n("Nine months later, the telephone rings. An army is trapped on the beaches of Dunkirk. The Navy wants his boat, and its own men to sail her.","Hall at home, telephone, Brian's framed photograph beside it. He listens.",.4,set_override='home',state_override='telephone'),
 q(L4,"If anybody's going to take her over, my eldest son and I are.","Into the phone, flat, final. He hangs up. Looks at the photograph.",.9,set_override='home',state_override='telephone')])
sc('s07','yacht','channel_out','The Channel, hazy bright morning, black smoke on the horizon ahead. Light touch, growing dread.',[
 n("June first, 1940. Lightoller is sixty six. His crew is his son Roger, and a Sea Scout named Gerald. Eighteen years old.","Roger at the wheel; Gerald coils a rope badly; Lightoller fills his pipe.",.4),
 q('gerald',"Have we got a gun, sir?","Looks at the empty deck.",.4),
 q(L4,"Not even a tin hat.","Lights his pipe.",.7),
 n("Halfway across, a motor cruiser is on fire. Lightoller goes right alongside and takes off five men.","Burning cruiser, heat shimmer, a hand reaches across the gap.",.4),
 n("They've just escaped from Dunkirk. He has to tell them where he's going.","Five men wrapped in relief. Lightoller points with the pipe: the smoke. Their faces.",1.3),
 n("The harbour, he says, is continuous, unmitigated hell.","Through smoke: wrecks, a pier far overhead, a grey destroyer.",.8,state_override='harbour')])
sc('s08','yacht','harbour','Alongside the destroyer HMS Worcester: a grey steel wall, soldiers climbing down. Suspense by counting. Comedy inside dread.',[
 q('navy',"How many can you take?","Naval officer leans over the destroyer's rail, megaphone voice.",.3),
 q(L4,"Oh... about a hundred.","He says it a little too easily. Gerald turns and stares at him.",.5),
 q(L4,"I once had twenty one on board. I didn't tell him that.","Low, to Gerald (documented remark, 1950).",.8),
 n("Roger packs them in below. On the bunks. On the floor. In the bath.","Cutaway of the hull: the cabin fills man by man, helmets, knees, a soldier sitting in the bathtub.",.4,set_override='cabin',state_override='filling'),
 q(L4,"How are you getting on?","Down the hatch. Label: 50.",.3),
 q('roger',"Oh, plenty of room yet!","Squeezed flat between two soldiers.",.7,set_override='cabin',state_override='full'),
 n("At seventy five, there isn't. So the rest have to lie on deck.","Legs, boots, helmets; Gerald steps between them.",.3),
 q(L4,"Lie down, and stay down. Nobody moves.","Now he isn't joking.",.5),
 n("With every man, she takes longer to come back upright. He has felt that before.","Close: his shoes feel the deck roll. Flash: wet planks, bare stars, 1912.",.9),
 n("At a hundred and thirty, he lets go of the rope.","The rope drops in the water. The packed boat slides out from the shadow of the steel wall.",.9)])
sc('s09','yacht','channel_home','The climax. One plane, one boat, one lesson. Every second readable.',[
 q('soldier1',"Look out for this bloke, Skipper!","A soldier on his back points straight up.",.3),
 n("A fighter, diving on them from behind. They have no gun, and they can't outrun it.","The dot in the sun grows wings.",.3),
 q('roger',"Dad?","Hands white on the wheel, wants to turn.",.3),
 q(L4,"Wait.","He watches the nose of the plane, nothing else.",1.2),
 q('brian',"He can't hit you until his nose comes up.","Voice only, quiet, like at the table. Lightoller's flat hand moves unconsciously like Brian's.",.4,offscreen=True),
 q(L4,"Stand by... stand by...","The plane fills the wheelhouse window frame.",1.0),
 q(L4,"Hard a-port!","The nose lifts.",.2),
 z("Roger spins the wheel. The boat heels, bullets stitch a white line of water exactly where she was. The plane roars over the wheelhouse.",3.4),
 n("It misses. It comes around again.","Everyone looks up; hands over helmets.",.3),
 q(L4,"Hard a-starboard!","Other way. Second white line.",1.8),
 n("Three times. Then the pilot gives up.","The plane shrinks. Nobody cheers. Somebody laughs, half crying.",1.0),
 n("Lightoller says they got across without losing a man, thanks to what Brian had taught him.","He looks at Roger's back at the wheel, then at the empty place beside him.",.7),
 n("One son was at the wheel. The other had told him when to turn.","He lays his flat hand on the wheelhouse roof, palm down, like a landed plane.",2.0)])
sc('s10','yacht','ramsgate','Mirror of scene 4. Evening gold, home in sight. The danger is joy.',[
 n("Then, England. The men on deck see the harbour at Ramsgate. And they do what anybody would do.","Faces lift one by one, helmets tilt back, gold light on dirty cheeks.",.5),
 n("They stand up.","All at once, laughing, waving.",.9),
 z("The deck tilts. Mugs slide. The rail goes under. Lightoller feels it in his feet: the same roll.",2.4),
 n("A hundred and thirty people. And she starts to go over.","The horizon tips. Match cut to the 1912 hull.",.3),
 q(L1,"Stand upright. Lean to the left.","Echo from 1912, two seconds of starlight.",.3,set_override='nightsea',state_override='starlight',offscreen=True),
 q('roger',"Get down! Lie down, all of you!","A roar out of the wheelhouse.",.4),
 n("They drop. She hangs there...","Everybody flat. The boat stays on her side. Water along the rail. Nobody breathes.",1.8),
 n("...and slowly, she comes back.","The horizon levels. Lightoller breathes out exactly as in 1912.",1.3)])
sc('s11','yacht','quay','Release, joke, then the quiet truth and the real photographs.',[
 n("At the quay, a petty officer helps them off. Ten. Fifty. A hundred. They keep coming.","Men climb out of the hatch, one more, one more. The petty officer's face.",.5),
 q('petty',"God's truth, mate! Where did you put them?","Cap pushed back.",1.2),
 n("A hundred and twenty seven, brought home. He asks to go back for more. They tell him his boat is too slow.","He is already coiling the rope to go. The look when he hears no.",.6),
 n("People like to say he was making up for the Titanic. There's no record that he ever said so.","He sits alone on the hatch, empty deck, takes out an old whistle, or just his hands.",.8),
 n("What we do know is that he'd been on a boat like that before. And he knew what to tell them.","Slow dissolve 1940 deck to 1912 hull, same framing, same man.",1.0),
 n("Charles Lightoller died in 1952. Thirteen years later, his widow, Sylvia, took Sundowner back to Dunkirk. The boat is still here.","Real photographs: Lightoller; Sundowner today.",.9,set_override='desk',state_override='photos1940'),
 n("If you'd been on that deck, and you saw home... would you have stayed down?","Return to the soldier on his back, looking at us, starting to lift his head. Then end card.",3.5)])
json.dump(dict(title="He Survived the Titanic. Then He Sailed Into Dunkirk.",end_card="Based on Charles Lightoller's testimony (1912), memoir (1935) and talks (1942, 1950). Dialogue adapted; some lines and gestures dramatised. AI voices.",scenes=S),open('/home/claude/filme/story/script.json','w'),indent=1,ensure_ascii=False)
W=sum(len(b['text'].split()) for s in S for b in s['beats'] if b['text']);print(W,'words',sum(len(s['beats']) for s in S),'beats')
