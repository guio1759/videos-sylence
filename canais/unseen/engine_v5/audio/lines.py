"""Voice direction. id: variants (same words, other punctuation), rates, gaps = pause (s) after each sentence inside the beat,
want = (speech wps, f0 offset in semitones from the voice's neutral, f0 range st), dsp = breath 0..1 / weak 0..1, lvl = dB offset, pre = air before the line."""
N,A,K,C='Algenib','Leda','Algieba','Achird'
def L(v,vs,rates,gaps=(),want=(2.9,0,14),n=2,**k): return dict(voice=v,variants=vs if isinstance(vs,list) else [vs],rates=rates,gaps=list(gaps),want=want,n=n,**k)
LINES={
# --- 1 cold open: intimate, almost whispered; not a documentary
's01b01':[L(N,["June, 1923. An Arctic island, north of Siberia.","June... 1923. An Arctic island, north of Siberia."],[.88,.93],[.55],(2.2,-1.5,10),pre=2.0),
          L(N,["Something is breathing... outside this woman's tent.","Something... is breathing, outside this woman's tent."],[.84,.9],[],(2.2,-2,9),n=3,breath=.5,lvl=-1.5,pre=1.2)],
's01b03':[L(A,["If I shoot the mother, and only wound her, she will get me.","If I shoot the mother... and only wound her... she will get me!"],[1.0,1.08],[],(3.4,-1,10),n=3,breath=.5,lvl=-1,pre=.35),
          L(A,["If I shoot the cub, she will be angry, and eat me up.","If I shoot the cub... she will be angry! And eat me up."],[1.0,1.08],[.3],(3.3,-1,11),n=3,breath=.5,lvl=-1,pre=.7)],
's01b05':[L(N,"Her name is Ada Blackjack. She's a seamstress. Four explorers brought her here to sew their clothes.",[.95,1.0],[.45,.35],(2.7,0,15),n=3,pre=.3)],
's01b06':[L(N,["All four are gone. And the rifle belonged to a man who wrote... that she couldn't be trusted with it.","All four are gone. And the rifle belonged to a man, who wrote that she couldn't be trusted with it."],[.93,.98],[.7],(2.8,-.5,14),n=3,pre=.2)],
's01b07':[L(N,["So how is the seamstress the one who's still alive?","So... how is the seamstress, the one who's still alive?"],[.9,.95],[],(2.7,.5,17),n=3,pre=.3)],
# --- 2 Nome: warm
's02b01':[L(N,"Two years earlier. Nome, Alaska. Ada is twenty three, Iñupiat, and she sews furs for the miners.",[.93,1.0],[.3,.55],(2.7,.5,15),n=3,pre=1.6)],
's02b02':[L(N,"Her little boy, Bennett, has tuberculosis. She can't pay for treatment, so he lives here, in a children's home.",[.92,.97],[.6],(2.6,-.5,12),n=3,pre=.5)],
's02b03':[L(C,["Fifty dollars a month. We need someone to sew for us. Fur coats. Boots.","Fifty dollars a month! We need someone to sew for us. Fur coats... boots."],[1.03,1.1],[.4,.3,.3],(3.0,1,15),n=3,pre=.4)],
's02b04':[L(A,["The other families are coming too?","The other families? Are coming too?"],[.8,.86],[],(3.0,-1,10),n=4,pre=.7)],
's02b05':[L(C,["They said they would.","They... said they would."],[.86,.93],[],(3.6,0,9),n=4,pre=.35)],
's02b06':[L(N,"Allan Crawford is twenty, and he's leading an expedition to an island where nobody lives.",[.97,1.0],[],(2.9,.5,16),n=3,pre=.6),
          L(N,"On sailing day, no other family shows up.",[.93,.97],[],(2.7,-.5,11),n=3,pre=1.0),
          L(N,"Ada nearly walks away. But that money could take Bennett to a real hospital.",[.86,.9],[1.0],(2.8,-.5,13),n=3,pre=.9)],
's02b07':[L(A,["Be good. I will come back for you.","Be good... I will come back, for you."],[.88,.93],[1.0],(2.8,-1,9),n=5,breath=.18,pre=1.6)],
# --- 3 landing
's03b01':[L(A,["The land looked very large to me. I thought at first that I would turn back.","The land looked... very large to me. I thought, at first, that I would turn back."],[.94,1.0],[.55],(2.8,-.5,12),n=3,pre=2.0),
          L(A,"But I decided it wouldn't be fair to the boys.",[.86,.92],[],(3.0,0,13),n=3,pre=.65)],
's03b02':[L(N,"The explorers want to claim this island for Britain. A ship will come for them next summer.",[.98,1.03],[.45],(2.9,.5,16),n=3,pre=.5)],
's03b03':[L(N,"Ada's job is to keep four men from freezing. But she's homesick, and terrified of polar bears. Some days she can't work at all.",[.95,1.0],[.5,.55],(2.8,-.3,14),n=3,pre=.6)],
's03b04':[L(K,["The seamstress refused to patch a pair of boots today.","The seamstress refused, to patch a pair of boots today."],[.86,.92],[],(2.9,0,9),n=3,pre=.9),
          L(K,"So I tied her to the flagpole until she promised to repair them.",[.82,.88],[],(2.9,-.5,9),n=3,pre=.55)],
's03b05':[L(N,"That's Lorne Knight. Remember the flagpole.",[.92,.96],[.55],(2.5,-1,11),n=3,pre=1.2),
          L(N,["Before this is over, he's going to need her.","Before this is over... he's going to need her."],[.9,.95],[],(2.6,-1.5,12),n=3,pre=.65)],
# --- 4 waiting
's04b01':[L(N,"The next summer, they watch the sea every day. A ship does set out. The ice turns it back.",[.95,1.0],[.55,.5],(2.8,0,14),n=3,pre=1.6),
          L(N,"Nobody on the island knows that.",[.77,.81],[],(2.4,-1.5,9),n=3,pre=.75)],
's04b02':[L(A,["That Christmas, I wondered where I would be, if I lived until next Christmas.","That Christmas, I wondered where I would be... if I lived, until next Christmas."],[.92,.97],[],(2.7,-.5,11),n=4,pre=1.5)],
's04b03':[L(N,"In January, Crawford goes for help. Siberia is a hundred miles away, across a frozen sea. Knight has already tried, and come back sick.",[.97,1.0],[.4,.6],(2.8,0,14),n=3,pre=.8)],
's04b04':[L(C,["We'll be back. With a ship.","We'll be back! With a ship."],[.86,.92],[.4],(3.2,1.5,13),n=5,pre=1.2)],
's04b05':[L(K,["They're off. A nice, clear day.","They're off! A nice, clear day."],[.88,.94],[.45],(2.8,1.5,13),n=5,pre=1.2)],
's04b06':[L(N,"The next day, a storm hits. It blows for three days.",[.9,.95],[.8],(2.5,-1,10),n=3,pre=2.2),
          L(N,["Crawford, Maurer and Galle were never seen again.","Crawford, Maurer, and Galle... were never seen again."],[.87,.92],[],(2.3,-2,8),n=4,pre=1.3)],
# --- 5 trap
's05b02':[L(A,["You stay in bed. I can chop the wood.","You stay in bed! I can chop the wood."],[1.0,1.06],[.5],(3.1,1,13),n=4,pre=1.2)],
's05b03':[L(N,"It's probably scurvy. He needs fresh meat. There's one rifle. This is what he writes about it.",[.84,.89],[.45,.5,.7],(2.7,-.5,13),n=3,pre=.5)],
's05b04':[L(K,["The woman cannot be trusted with my rifle.","The woman... cannot be trusted, with my rifle."],[.9,.95],[],(2.6,-.3,9),n=4,weak=.3,breath=.1,pre=.6),
          L(K,["She is easily excited, and knows nothing about a gun.","She is easily excited... and knows nothing, about a gun."],[.9,.95],[],(2.6,-.6,9),n=4,weak=.3,breath=.1,pre=.75)],
's05b05':[L(N,"So she goes out to the fox traps with a snow knife. Day after day, every trap is empty.",[.88,.93],[.9],(2.7,-.7,11),n=3,pre=1.0)],
's05b06':[L(N,"Then one day, she looks at the snow. There are tracks all around the trap.",[.86,.9],[.7],(2.7,.5,16),n=3,pre=1.2),
          L(N,["The fox was here. It walked right over it.","The fox was here. It walked... right over it."],[.84,.88],[.6],(2.6,1,18),n=3,pre=.8)],
's05b07':[L(A,["I covered them too much.","I covered them... too much."],[.9,.96],[],(2.6,-1.5,8),n=6,pre=2.2)],
's05b08':[L(N,["In the morning, there's a white fox. It's the first one she's ever caught.","In the morning... there's a white fox. It's the first one she's ever caught."],[.94,.98],[.6],(2.7,1,17),n=3,pre=1.6),
          L(N,["She eats the head, and gives the rest to Knight.","She eats the head... and gives the rest, to Knight."],[.93,.97],[],(2.7,-.5,11),n=3,pre=1.6)],
# --- 6 nursing
's06b01':[L(N,"Every night she heats sand, pours it into a bag, and puts it against his feet to keep him warm.",[.8,.85],[],(2.5,-1,11),n=4,pre=1.2)],
's06b02':[L(N,"He's in pain, he can't get up, and he takes it out on her.",[.85,.9],[],(2.9,-.5,12),n=3,pre=.8),
          L(N,"In April he throws a book at her.",[.84,.88],[],(2.8,-1,10),n=3,pre=.7),
          L(N,"For the second time.",[.86,.92],[],(2.4,-2,7),n=5,pre=1.25)],
's06b04':[L(A,["It is hard for a woman to take four men's place.","It is hard... for a woman, to take four men's place."],[.88,.94],[],(2.5,-2,8),n=5,pre=1.4)],
's06b05':[L(N,["If she dies, she writes, her sister should raise Bennett.","If she dies... she writes... her sister should raise Bennett."],[.88,.93],[],(2.5,-1.5,9),n=4,pre=.9)],
's06b06':[L(A,["I said to myself, I must stay alive.","I said to myself... I must stay alive."],[.88,.93],[],(2.6,-2,8),n=4,breath=.25,pre=1.2),
          L(A,["I will live.","I... will live."],[.88,.94],[],(2.4,-1,7),n=6,pre=1.6)],
# --- 7 rifle / goose
's07b02':[L(A,["I shot better than I thought I would do.","I shot better, than I thought I would do!"],[.82,.88],[],(3.1,1.5,15),n=5,pre=.5)],
's07b03':[L(A,["Look what I got!","Look what I got!!","Look! What I got!"],[.88,.95],[],(3.6,4,14),n=5,pre=1.0)],
's07b04':[L(K,["What is that? A seagull?","What is that... a seagull?"],[.88,.93],[.45],(2.6,0,12),n=5,weak=.5,breath=.24,pre=.9)],
's07b05':[L(A,["No. It is a white goose. And one seagull egg.","No! It is a white goose. And, one seagull egg."],[.93,.98],[.4,.9],(2.6,0,12),n=5,pre=.35)],
's07b06':[L(K,["Is it fresh?","Is it... fresh?"],[.88,.93],[],(2.8,0,10),n=6,weak=.5,breath=.24,pre=.6)],
's07b07':[L(A,["It was warm when I found it.","It was warm, when I found it."],[.93,.98],[],(3.0,-1,8),n=6,pre=.5)],
# --- 8 goodbye
's08b01':[L(N,"It isn't enough.",[.86,.9],[],(2.2,-2,8),n=5,pre=1.8),
          L(N,"By late June, she has to hold up his head so he can drink. In his diary, she's nearly always \"the woman\".",[.92,.95],[.8],(2.7,-1,11),n=4,pre=.9)],
's08b02':[L(K,["What is the matter... Ada?","What is... the matter, Ada?"],[.8,.86],[],(2.0,-.5,9),n=6,weak=.8,breath=.42,lvl=-1.5,pre=1.8)],
's08b03':[L(A,["I think, you are going to leave me.","I think you are going... to leave me."],[.78,.84],[],(2.2,0,12),n=6,breath=.22,lvl=-1,pre=1.4)],
's08b04':[L(K,["Try... and get along some way.","Try and get along... some way."],[.76,.8],[],(2.0,-.8,8),n=5,weak=.9,breath=.45,lvl=-1.5,pre=1.5),
          L(K,["Until the boat comes.","Until... the boat comes."],[.78,.84],[],(1.9,-1.2,7),n=5,weak=.9,breath=.48,lvl=-2,pre=1.3)],
's08b05':[L(N,["In the morning, he's gone.","In the morning... he's gone."],[.76,.8],[],(2.0,-2.5,6),n=6,breath=.15,pre=2.2)],
's08b06':[L(A,["I don't know what time he died.","I don't know... what time he died."],[.78,.84],[],(2.5,-1.5,7),n=5,pre=1.8),
          L(A,["Anyway, I write the date.","Anyway... I write the date."],[.86,.92],[],(2.4,-1.5,7),n=5,pre=1.0)],
# --- 9 alone
's09b01':[L(N,["Five days later, the bears come. You've seen that part.","Five days later... the bears come. You've seen that part."],[1.0,1.04],[.6],(2.9,.5,15),n=4,pre=1.4)],
's09b02':[L(N,"In early July, she shoots a seal.",[1.0,1.03],[],(3.0,.7,15),n=3,pre=.4),
          L(N,["She's walking out to fetch it when she sees a yellow ball, coming towards her.","She's walking out to fetch it, when she sees... a yellow ball, coming towards her."],[.97,1.0],[],(2.8,1,18),n=4,pre=.45)],
's09b03':[L(A,["I am glad it is not me polar bear eats.","I am glad... it is not me, polar bear eats."],[.96,1.02],[],(2.9,0,12),n=6,breath=.15,pre=2.6)],
's09b04':[L(N,"She cuts a calendar out of typing paper.",[1.0,1.03],[],(3.0,.5,15),n=3,pre=.4),
          L(N,"She sews a boat out of canvas.",[1.0,1.03],[],(3.0,.5,15),n=3,pre=.75),
          L(N,["Then a better one.","Then... a better one."],[.95,1.0],[],(2.8,1,15),n=4,pre=1.0),
          L(N,"She sets up the camera, and takes her own picture.",[.97,1.0],[],(2.9,1,16),n=3,pre=.8)],
's09b05':[L(N,"On the first of August, a man in London writes to The Times.",[.96,1.0],[],(2.9,-.5,12),n=3,pre=1.0),
          L(N,"He needs money for a ship, to save \"these lonely men\".",[.93,.97],[],(2.7,-.5,12),n=4,pre=.55)],
's09b06':[L(N,"There are no men left to save.",[.86,.9],[],(2.3,-2,8),n=5,pre=1.5),
          L(N,"On that same day, Ada is sewing beads onto a pair of slippers.",[.9,.94],[],(2.5,-1,11),n=4,pre=1.1),
          L(N,["They're for Bennett.","They're... for Bennett."],[.86,.9],[],(2.2,-1.5,9),n=5,pre=1.0)],
# --- 10 rescue
's10b01':[L(N,"August nineteenth. Fog.",[.9,.94],[.6],(2.0,-1.5,9),n=4,pre=1.8),
          L(N,["She's making supper when she hears something.","She's making supper... when she hears something."],[.92,.96],[],(2.6,-.7,12),n=3,pre=.8)],
's10b02':[L(A,["A duck.","A... duck."],[.86,.92],[],(2.0,-2,6),n=8,pre=3.4)],
's10b03':[L(N,"She goes to sleep.",[.9,.94],[],(2.5,-1.5,8),n=4,pre=.7),
          L(N,["At six in the morning, she hears it again.","At six in the morning... she hears it, again."],[.97,1.0],[],(2.9,.5,15),n=4,pre=1.3)],
's10b05':[L(A,["There are no more.","There are... no more."],[.86,.92],[],(2.4,-1.5,7),n=5,pre=1.6),
          L(A,["I am the only one left.","I am... the only one left."],[.86,.92],[],(2.4,-1.5,8),n=5,pre=.95)],
's10b06':[L(N,"She asks where Crawford is, and the others.",[.93,.97],[],(2.7,-.5,12),n=3,pre=.9),
          L(N,["All this time, she's believed they made it.","All this time... she's believed they made it."],[.88,.92],[],(2.4,-1.5,10),n=4,pre=1.0)],
's10b07':[L(A,["And Bennett?","And... Bennett?"],[.88,.94],[],(2.0,0,10),n=6,breath=.2,pre=1.4),
          L(A,["How is my little boy?","How... is my little boy?"],[.86,.92],[],(2.5,0,11),n=6,breath=.3,pre=.9)],
's10b08':[L(N,["He's fine, they tell her.","He's fine... they tell her."],[.9,.94],[],(2.4,.3,12),n=6,pre=1.5)],
# --- 11 after
's11b01':[L(N,"Later, Harold Noice, who led the rescue, told the papers she hadn't taken proper care of Knight.",[.96,1.0],[],(2.8,-.7,12),n=4,pre=1.2)],
's11b02':[L(A,["I did all I know how to do.","I did all... I know how to do."],[.88,.94],[],(2.6,-1.5,8),n=6,pre=1.6)],
's11b03':[L(N,"Knight's own father answered him. He wrote, \"Ada Blackjack was a real heroine.\"",[.94,.98],[.45],(2.6,0,14),n=4,pre=.8),
          L(N,"And Knight's mother gave her Lorne's Bible.",[.9,.94],[],(2.5,-1,11),n=4,pre=1.0)],
's11b04':[L(N,"So how did the seamstress outlive the explorers?",[.95,.98],[],(2.8,.5,16),n=4,pre=.5),
          L(N,["When a trap didn't work, she looked, and set it again.","When a trap didn't work, she looked, and set it... again."],[.88,.94],[],(2.8,0,13),n=5,pre=.9),
          L(N,"When she couldn't shoot, she practiced.",[.95,.98],[],(2.7,0,13),n=3,pre=.65),
          L(N,"And somebody was waiting for her.",[.88,.92],[],(2.5,-1,10),n=5,pre=.95)],
# --- 12 porch
's12b01':[L(N,"But first, there was a porch in Nome.",[.92,.96],[],(2.6,.5,14),n=5,pre=1.8)],
's12b03':[L(N,"Nobody wrote down whether the slippers fit.",[.9,.95],[],(2.6,.5,14),n=5,pre=1.0)],
's12b04':[L(N,"With her pay, she took him to a hospital in Seattle. She lived to be eighty five.",[.92,.95],[.8],(2.6,-.5,12),n=4,pre=1.6),
          L(N,"She's buried next to her son.",[.87,.91],[],(2.3,-1.5,9),n=5,pre=1.0)],
's12b05':[L(N,"He tied her to a flagpole. She nursed him for months.",[.97,1.0],[.6],(2.8,0,14),n=4,pre=1.0),
          L(N,["Would you? Yes, or no?","Would you... yes, or no?"],[.95,.98],[.6],(2.6,1,16),n=5,pre=.75)],
}
# ---- pass 2: tempo. Information moves briskly, so that the slow lines really feel slow. (total had come out at 10:51)
OVER={'s01b01':1.0,'s10b02':2.1,'s04b06':1.3,'s08b05':1.2,'s08b02':1.1,'s08b04':1.0,'s09b03':1.7,'s02b07':1.0,'s05b07':1.2,'s10b07':.9,'s03b05':.7,'s09b06':.9}
def _f(x): return round(x,3)
for _b,_ls in LINES.items():
    for _i,_l in enumerate(_ls):
        _p=_l.get('pre',.4); _l['pre']=OVER.get(_b,_f(min(_p,.35+.3*max(0,_p-.35)))) if _i==0 else _f(_p*.78 if _p>.5 else _p*.9)
        _l['gaps']=[_f(g*.88) if g>.45 else g for g in _l['gaps']]
        _k=(1.21 if min(_l['rates'])>=.92 else 1.13 if min(_l['rates'])>=.84 else 1.04) if _l['voice']==N else 1.05 if _b in('s03b01','s04b02','s03b04','s07b05','s07b02') else 1.0
        _l['rates']=[_f(r*_k) for r in _l['rates']]; _w=_l['want']; _l['want']=(_w[0]*_k,_w[1],_w[2])
        _l['cap']=.42 if min(_l['rates'])<.93 else .26
        if _b in('s08b03','s08b02','s08b04'): _l['cap']=.65
if __name__=='__main__':
    import json,re
    s=json.load(open('/home/claude/filme/story/script.json')); w=lambda t:re.findall(r"[a-zñ0-9']+",t.lower())
    ch=0
    for sc in s['scenes']:
        for b in sc['beats']:
            if b['text']:
                assert b['id'] in LINES,b['id']
                for k in (0,-1): assert sum((w(l['variants'][k]) for l in LINES[b['id']]),[])==w(b['text']),(b['id'],k)
                ch+=sum(len(v)*len(l['rates'])*l['n'] for l in LINES[b['id']] for v in l['variants'])
    print('ok',len(LINES),'chars',ch)
