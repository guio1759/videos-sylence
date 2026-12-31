"""Voice direction, Lightoller film. LINES[beat] = list of L(voice, variants, rates, gaps, want, n, ...).
variants: same words, other punctuation (variants[0] sets the sentence boundaries). gaps = pause (s) after each sentence inside the piece.
want = (words/s without pauses, semitones from the voice's neutral, pitch range st). pre = air before the piece.
Character options: age (older: lower, darker, rougher), young (lighter head), shout 0..1, breath 0..1 (whisper), weak 0..1, lvl dB, cap = longest undirected pause."""
G='en-GB:'
N='Algenib'; LT=G+'Charon'; RO=G+'Orus'; BR=G+'Puck'; GE=G+'Zubenelgenubi'; WI=G+'Alnilam'; NV=G+'Schedar'; C1=G+'Umbriel'; C2=G+'Algieba'; S1=G+'Sadachbia'; SE='Alnilam'; PE=G+'Fenrir'
def L(v,vs,rates,gaps=(),want=(3.3,0,14),n=3,cap=.3,pre=.35,**k): return dict(voice=v,variants=vs if isinstance(vs,list) else [vs],rates=rates,gaps=list(gaps),want=want,n=n,cap=cap,pre=pre,**k)
B,M,S=[1.1,1.16],[1.04,1.1],[.94,1.0]      # narrator rates: brisk, medium, slow
def n(t,r=M,g=(),w=(3.4,0,15),**k): return L(N,t,r,g,w,**k)
def l12(t,r,g=(),w=(3,0,12),**k): return L(LT,t,r,g,w,**k)
def l40(t,r,g=(),w=(2.8,0,12),**k): return L(LT,t,r,g,w,age=1,**k)
RIGHT=l12(["Lean to the right.","Lean... to the right."],[.86,.92],(),(2.7,-.5,8),n=5,pre=.5,lvl=-1)
UP=l12(["Stand upright.","Stand... upright."],[.84,.9],(),(2.2,-.5,8),n=5,pre=.3,lvl=-1)
LEFT=l12(["Lean to the left.","Lean... to the left."],[.86,.92],(),(2.7,-.8,8),n=5,pre=.3,lvl=-1)
HOLD=["He can't hit you until his nose comes up.","He can't hit you, until his nose comes up."]
LINES={
# 1 cold open: close, urgent, never a trailer
's01b01':[n(["Charles Lightoller is underwater, pinned to the sinking Titanic.","Charles Lightoller is underwater... pinned to the sinking Titanic."],M,(),(3.1,0,15),n=5,pre=.3)],
's01b03':[n("If he gets loose, thirty men will live or die tonight, by what he tells them to do.",M,(),(3.5,0,15),n=4,pre=.2)],
's01b04':[n("And twenty eight years later, he'll do it again. In a war. On his own small yacht, with a hundred and thirty people aboard.",B,(.35,.35),(3.6,.7,17),n=4,pre=.3)],
's01b05':[n("Two boats. The same danger.",M,(.35,),(2.9,-.5,13),pre=.35), n(["If the men move, everybody drowns.","If the men move... everybody drowns."],S,(),(2.8,-1.5,10),n=5,pre=.5)],
# 2 boat deck: brisk
's02b01':[n("Twenty minutes earlier. Lightoller is thirty eight, the Titanic's second officer, loading lifeboats in a sweater he pulled on over his pyjamas.",B,(.4,),(3.8,.5,16),n=4,pre=.4)],
's02b02':[n("His rule is women and children only.",M,(),(3.4,0,14),pre=.35), n("He holds to it, even when seats go down empty.",M,(),(3.3,-.8,12),pre=.35)],
's02b03':[L(WI,["You go with her, Lightoller.","You go with her... Lightoller!"],[.94,1.02],(),(3.0,.3,11),n=10,pre=.35)],
's02b04':[l12(["Not damn likely.","Not damn likely!"],[1.0,1.08],(),(3.0,1.5,12),n=8,pre=.4)],
's02b05':[n(["He never called it courage. Just an impulse.","He never called it courage. Just... an impulse."],M,(.35,),(3.3,-.3,13),pre=.5)],
's02b06':[n("The last boats are tied to a roof.",[1.12,1.18],(),(3.9,.4,15),n=7,pre=.35), n("They push one off.",[1.12,1.18],(),(3.8,.2,13),n=8,pre=.25), n(["It lands upside down.","It lands... upside down."],M,(),(3.1,-.8,11),pre=.6)],
's02b07':[n(["Then the sea comes over the bridge, and he dives.","Then the sea comes over the bridge... and he dives."],M,(),(3.2,-.3,14),n=4,pre=.35)],
# 3 under water again
's03b01':[n(["The water is below freezing.","The water... is below freezing."],M,(),(3.2,-.5,12),n=6,pre=.7), n(["He says it felt like a thousand knives.","He says it felt... like a thousand knives."],S,(),(3.1,-.5,13),pre=.4)],
's03b02':[n(["Then the ship breathes in.","Then, the ship breathes in.","Then the ship... breathes in."],S,(),(2.8,-1,11),n=6,pre=.35), n("The sea is pouring down an air shaft, and it takes him along.",M,(),(3.5,.3,15),pre=.45)],
's03b03':[n("Under him, the shaft drops almost a hundred feet. All that's holding him is a sheet of wire.",M,(.45,),(3.4,-.5,13),n=4,pre=.35)],
's03b04':[l12(["It was against this grating that I was sucked by the water, and held there.","It was against this grating, that I was sucked by the water... and held there."],[.96,1.02],(),(3.0,-.5,10),n=5,pre=.5,cap=.4)],
's03b05':[n(["Then, somewhere deep in the ship, the air lets go.","Then... somewhere deep in the ship... the air lets go."],S,(),(2.9,-1,11),n=4,pre=.7,cap=.4)],
's03b07':[n("He comes up beside a boat. The one he pushed off the roof.",M,(.45,),(3.4,.3,14),n=4,pre=.8)],
's03b08':[n("Then a funnel falls. It misses him by inches.",B,(.35,),(3.6,.8,16),pre=.3), n("The wave throws the boat clear of the ship.",B,(),(3.6,.3,14),pre=.45)],
's03b10':[L(C1,["She's gone.","She's... gone."],[.8,.88],(),(1.9,-1.5,5),n=10,pre=.6,breath=.62,lvl=-3)],
# 4 the upturned boat: starlight, almost whispered
's04b01':[n(["About thirty men are crowded onto the bottom of an upturned boat.","About thirty men... are crowded onto the bottom of an upturned boat."],S,(),(3.1,-1.3,10),n=7,pre=.9,breath=.22,lvl=-1), n(["It's flat, it's wet, and it's slowly sinking under them.","It's flat... it's wet... and it's slowly sinking under them."],S,(),(2.8,-1.5,10),n=4,pre=.6,breath=.22,lvl=-1,cap=.4)],
's04b02':[n("Nobody's in charge. Then somebody recognises his voice.",S,(.6,),(3.0,-1,11),n=4,pre=.4,breath=.2,lvl=-1)],
's04b03':[L(C1,["We will all obey what the officer orders.","We will all obey... what the officer orders."],[.92,.98],(),(2.8,-.5,10),n=6,pre=.6,weak=.7,breath=.25,lvl=-1)],
's04b04':[l12(["How many are there of us on this boat?","How many are there of us... on this boat?"],[.92,.98],(),(3.2,-.5,10),n=6,pre=.7,lvl=-1)],
's04b05':[L(C2,["Thirty, sir.","Thirty... sir."],[.88,.95],(),(2.2,.5,8),n=8,pre=.7,weak=.5,breath=.2,lvl=-2)],
's04b06':[n(["A swell is coming.","A swell... is coming."],S,(),(2.6,-1,9),n=4,pre=.4,breath=.2,lvl=-1), n(["One wave from the side, and they all go in.","One wave, from the side... and they all go in."],[.9,.96],(),(3.0,-1,11),n=7,pre=.5,breath=.2,lvl=-1)],
's04b07':[l12(["Stand up. Two by two. Face the bow.","Stand up! Two by two. Face the bow."],[.9,.96],(.75,.8),(2.6,0,10),n=6,pre=.5,lvl=-.5)],
's04b08':[RIGHT],'s04b09':[UP],'s04b10':[LEFT],
's04b11':[n(["Thirty men, moving like one. In the dark. For hours.","Thirty men... moving like one. In the dark. For hours."],[.9,.96],(.6,.7),(2.7,-1.5,9),n=5,pre=.5,breath=.2,lvl=-1)],
's04b12':[n(["Not all of them last the night.","Not all of them... last the night."],[.84,.9],(),(2.7,-2,8),n=8,pre=.6,breath=.2,lvl=-1), n(["The rest close the gap, and keep leaning.","The rest close the gap... and keep leaning."],[.9,.96],(),(2.7,-1.3,10),n=4,pre=.9,breath=.2,lvl=-1,cap=.4)],
's04b13':[n("At dawn, he remembers the whistle in his pocket.",M,(),(3.2,.5,14),n=4,pre=.6)],
's04b15':[l12(["Come over and take us off!","COME OVER! And take us off!","Come over, and take us off!!"],[.95,1.02],(),(2.9,3,13),n=7,pre=.4,shout=.7)],
's04b16':[n(["Lightoller is the last man to step off.","Lightoller... is the last man to step off."],S,(),(3.0,-.8,12),n=8,pre=.7)],
# 5 desk: dry humour
's05b01':[n(["About fifteen hundred people died.","About fifteen hundred people... died."],S,(),(2.9,-1.3,10),n=6,pre=.7), n("Lightoller is the most senior officer still alive, so he's the one who has to answer.",B,(),(3.7,.2,15),n=4,pre=.6)],
's05b02':[L(SE,"Women and children first. Was that the captain's order, or the rule of the sea?",[1.0,1.06],(.45,),(3.3,.5,14),n=6,pre=.45)],
's05b03':[l12(["The rule of human nature.","The rule... of human nature."],[.9,.96],(),(2.6,-.5,9),n=7,pre=.75)],
's05b04':[n("He commands warships in the First World War.",[1.18,1.24],(),(4.6,.5,15),n=8,pre=.4), n("He's decorated twice.",[1.1,1.18],(),(3.4,0,13),n=8,pre=.2), n("And the company still never gives him a ship of his own.",B,(),(3.6,-.3,14),n=4,pre=.5)],
's05b05':[n("So he and his wife, Sylvia, buy one.",M,(),(3.3,.8,15),n=4,pre=.45), n("An old navy hull, lying in the mud. About forty pounds.",B,(.4,),(3.5,.3,15),n=4,pre=.45)],
's05b06':[n("They call her Sundowner. Australian slang for a tramp.",M,(.5,),(3.2,.8,15),n=5,pre=.5)],
# 6 family, loss, telephone
's06b01':[n("Their youngest son, Brian, joins the Air Force.",M,(),(3.4,.7,15),n=4,pre=.7), n("On visits home, he teaches his father how a fighter kills.",M,(),(3.5,0,14),n=4,pre=.4)],
's06b02':[L(BR,HOLD,[.98,1.04],(),(3.5,.5,14),n=6,pre=.5,young=.5), L(BR,["So you wait for that. Then you turn.","So... you wait for that. Then, you turn."],[.96,1.02],(.5,),(3.1,.3,13),n=6,pre=.4,young=.5)],
's06b03':[l40(["And if I turn too soon?","And... if I turn too soon?"],[.92,.98],(),(2.9,.5,12),n=8,pre=.5)],
's06b04':[L(BR,["Then he follows you, Dad.","Then... he follows you, Dad."],[.96,1.02],(),(3.0,1,14),n=8,pre=.5,young=.5)],
's06b05':[n("In September nineteen thirty nine, Britain goes to war.",M,(),(3.2,-.5,12),n=4,pre=.9), n(["The next day, Brian is killed on a bombing raid.","The next day... Brian is killed on a bombing raid."],[.9,.95],(),(2.8,-2,8),n=6,pre=.9,cap=.45)],
's06b06':[n("Nine months later, the telephone rings.",M,(),(3.2,0,13),n=4,pre=1.3), n("An army is trapped on the beaches of Dunkirk.",M,(),(3.3,0,14),n=4,pre=.45), n("The Navy wants his boat, and its own men to sail her.",M,(),(3.4,0,14),n=4,pre=.4)],
's06b07':[l40(["If anybody's going to take her over, my eldest son and I are.","If anybody's going to take her over... my eldest son and I are."],[.98,1.04],(),(3.3,0,11),n=7,pre=.55)],
# 7 out
's07b01':[n("June first, nineteen forty. Lightoller is sixty six.",M,(.45,),(3.3,.5,15),n=4,pre=.7), n("His crew is his son Roger, and a Sea Scout named Gerald. Eighteen years old.",B,(.35,),(3.6,.7,16),n=4,pre=.4)],
's07b02':[L(GE,["Have we got a gun, sir?","Have we got... a gun, sir?"],[.98,1.04],(),(3.4,1.5,13),n=7,pre=.6,young=1)],
's07b03':[l40(["Not even a tin hat.","Not even... a tin hat."],[.94,1.0],(),(3.0,-.3,10),n=8,pre=.65)],
's07b04':[n("Halfway across, a motor cruiser is on fire. Lightoller goes right alongside and takes off five men.",B,(.35,),(3.7,.5,16),n=4,pre=.4)],
's07b05':[n("They've just escaped from Dunkirk.",M,(),(3.3,0,14),pre=.4), n(["He has to tell them where he's going.","He has to tell them... where he's going."],S,(),(3.1,-.5,13),n=5,pre=.6)],
's07b06':[n(["The harbour, he says, is continuous, unmitigated hell.","The harbour, he says... is continuous, unmitigated, hell."],S,(),(2.9,-1,12),n=5,pre=.5)],
# 8 packing them in
's08b01':[L(NV,["How many can you take?","How many can you take?!"],[1.0,1.06],(),(3.4,3,13),n=6,pre=.6,shout=.45)],
's08b02':[l40(["Oh... about a hundred.","Oh, about a hundred."],[.92,.98],(),(2.6,.5,12),n=8,pre=.45,cap=.5)],
's08b03':[l40("I once had twenty one on board.",[.96,1.02],(),(3.4,-.8,9),n=5,pre=.5,lvl=-1.5,breath=.15), l40(["I didn't tell him that.","I didn't tell him... that."],[.96,1.02],(),(3.4,-.8,9),n=6,pre=.45,lvl=-1.5,breath=.15)],
's08b04':[n("Roger packs them in below. On the bunks. On the floor. In the bath.",B,(.35,.35,.45),(3.4,.5,15),n=5,pre=.4)],
's08b05':[l40(["How are you getting on?","How are you... getting on?","How are you getting on?!"],[.88,.95],(),(4.0,1,13),n=8,pre=.45,shout=.3)],
's08b06':[L(RO,["Oh, plenty of room yet!","Oh! Plenty of room yet!"],[1.0,1.06],(),(3.2,1.5,14),n=8,pre=.5)],
's08b07':[n("At seventy five, there isn't. So the rest have to lie on deck.",M,(.45,),(3.4,.2,14),n=4,pre=.4)],
's08b08':[l40("Lie down, and stay down.",[.94,1.0],(),(2.9,.5,10),n=6,pre=.5), l40(["Nobody moves.","Nobody... moves."],[.88,.94],(),(2.2,-.8,7),n=7,pre=.5)],
's08b09':[n("With every man, she takes longer to come back upright.",S,(),(3.2,-.5,12),n=4,pre=.6), n(["He has felt that before.","He has felt that... before."],[.9,.96],(),(2.8,-1.5,9),n=5,pre=.75)],
's08b10':[n("At a hundred and thirty, he lets go of the rope.",M,(),(3.3,0,13),n=4,pre=.4)],
# 9 the plane: urgency, short, each word clear
's09b01':[L(S1,["Look out for this bloke, Skipper!","LOOK OUT for this bloke, Skipper!"],[1.1,1.18],(),(3.6,3,14),n=7,pre=.45,shout=.75)],
's09b02':[n("A fighter, diving on them from behind.",B,(),(3.7,1.5,15),n=5,pre=.3), n("They have no gun, and they can't outrun it.",B,(),(3.9,1,14),n=5,pre=.25)],
's09b03':[L(RO,["Dad?","Dad!?","Dad?!"],[1.0,1.1],(),(2.6,3,8),n=9,pre=.45,shout=.25)],
's09b04':[l40(["Wait.","Wait...","Wait!"],[.84,.92],(),(1.8,-.5,5),n=9,pre=.45)],
's09b05':[L(BR,HOLD,[.9,.96],(),(3.2,-.5,10),n=6,pre=.35,young=.5,breath=.25,lvl=-2)],
's09b06':[l40(["Stand by...","Stand by."],[.88,.95],(),(2.4,0,7),n=8,pre=.4), l40(["stand by...","Stand by.","Stand... by."],[.86,.93],(),(2.3,1,7),n=8,pre=.8)],
's09b07':[l40(["Hard a-port!","Hard aport!","Hard, a-port!","HARD aport!"],[.98,1.06],(),(3.0,4,12),n=9,pre=.12,shout=1)],
's09b09':[n("It misses. It comes around again.",B,(.4,),(3.5,.8,15),n=5,pre=.3)],
's09b10':[l40(["Hard a-starboard!","Hard astarboard!","Hard, a-starboard!","HARD astarboard!"],[.98,1.06],(),(2.8,4,12),n=9,pre=.6,shout=1)],
's09b11':[n(["Three times. Then the pilot gives up.","Three times. Then... the pilot gives up."],M,(.6,),(3.0,-.3,13),n=5,pre=.4)],
's09b12':[n("Lightoller says they got across without losing a man,",M,(),(3.5,0,14),n=4,pre=.6), n("thanks to what Brian had taught him.",S,(),(3.0,-1,11),n=5,pre=.3)],
's09b13':[n(["One son was at the wheel.","One son... was at the wheel."],S,(),(2.8,-1,11),n=5,pre=.6), n(["The other had told him when to turn.","The other... had told him when to turn."],[.9,.95],(),(2.8,-1.8,9),n=6,pre=.75)],
# 10 mirror
's10b01':[n("Then, England. The men on deck see the harbour at Ramsgate.",M,(.6,),(3.1,.8,15),n=4,pre=.8), n("And they do what anybody would do.",S,(),(3.1,0,13),n=4,pre=.45)],
's10b02':[n(["They stand up.","They... stand up."],[.86,.92],(),(2.3,-1.5,8),n=7,pre=.6)],
's10b04':[n("A hundred and thirty people. And she starts to go over.",M,(.45,),(3.2,-.5,13),n=5,pre=.3)],
's10b05':[UP,dict(LEFT,pre=.55)],
's10b06':[L(RO,["Get down!","GET DOWN!","Get DOWN!!"],[1.05,1.15],(),(2.8,6,12),n=10,pre=.15,shout=1), L(RO,["Lie down, all of you!","LIE DOWN! All of you!","Lie DOWN, all of you!!"],[1.08,1.16],(),(3.4,5,12),n=8,pre=.28,shout=1)],
's10b07':[n("They drop.",S,(),(2.4,-.5,9),n=5,pre=.35), n(["She hangs there...","She... hangs there."],[.84,.9],(),(2.1,-1.5,7),n=7,pre=.6)],
's10b08':[n(["...and slowly, she comes back.","And slowly... she comes back."],[.84,.9],(),(2.3,-1.2,9),n=6,pre=.3,cap=.45)],
# 11 quay, truth, photographs
's11b01':[n("At the quay, a petty officer helps them off.",B,(),(3.6,.5,15),n=4,pre=.7), n("Ten. Fifty. A hundred. They keep coming.",M,(.45,.45,.45),(3.0,.8,15),n=5,pre=.4)],
's11b02':[L(PE,["God's truth, mate! Where did you put them?","God's truth, mate! Where DID you put them?"],[1.0,1.06],(.3,),(3.5,2.5,16),n=8,pre=.5,shout=.5)],
's11b03':[n("A hundred and twenty seven, brought home.",M,(),(3.2,0,13),n=4,pre=.5), n("He asks to go back for more. They tell him his boat is too slow.",B,(.4,),(3.6,0,14),n=4,pre=.5)],
's11b04':[n("People like to say he was making up for the Titanic. There's no record that he ever said so.",M,(.5,),(3.5,-.3,13),n=4,pre=.6)],
's11b05':[n("What we do know is that he'd been on a boat like that before.",M,(),(3.4,-.3,13),n=4,pre=.5), n(["And he knew what to tell them.","And he knew... what to tell them."],[.9,.95],(),(2.8,-1.5,9),n=6,pre=.6)],
's11b06':[n("Charles Lightoller died in nineteen fifty two.",M,(),(3.2,-1,11),n=4,pre=.7), n("Thirteen years later, his widow, Sylvia, took Sundowner back to Dunkirk.",M,(),(3.3,0,14),n=4,pre=.5), n("The boat is still here.",S,(),(2.8,-.3,12),n=5,pre=.55)],
's11b07':[n(["If you'd been on that deck, and you saw home...","If you'd been on that deck... and you saw home..."],S,(),(3.0,0,13),n=5,pre=.7,cap=.45), n(["would you have stayed down?","Would you... have stayed down?"],[.86,.92],(),(2.7,-.5,12),n=7,pre=.6)],
}
# beats are LOCKED to the picture: a re-recorded first piece must not move the second one. piece -> seconds from the start of the beat's speech
AT={'s02b06.1':2.36,'s02b06.2':3.7447,'s03b01.1':1.975,'s04b01.1':4.1867,'s05b04.2':3.575}
# takes chosen by hearing all of them (rare words): piece -> (text, rate, take)
PINS={'s02b03.0':('You go with her... Lightoller!',1.0,2),'s09b07.0':('Hard aport!',1.06,0),'s09b10.0':('Hard, a-starboard!',.98,4)}
if __name__=='__main__':
    import json,re
    Y={'1939':'nineteen thirty nine','1940':'nineteen forty','1952':'nineteen fifty two'}
    s=json.load(open('/home/claude/filme/story/script.json')); w=lambda t:re.findall(r"[a-z']+",re.sub(r'\d+',lambda m:Y[m[0]],t.lower().replace('a-','a'))); ch=0; ids=set()
    for b in (b for sc in s['scenes'] for b in sc['beats']):
        ids.add(b['id'])
        if b['text']:
            for k in (0,-1): assert sum((w(l['variants'][k]) for l in LINES[b['id']]),[])==w(b['text']),(b['id'],k)
            ch+=sum(len(v)*len(l['rates'])*l['n'] for l in LINES[b['id']] for v in l['variants'])
    assert not set(LINES)-ids; print('ok',len(LINES),'beats',sum(map(len,LINES.values())),'pieces, chars to synthesise',ch,'speakers ok')
