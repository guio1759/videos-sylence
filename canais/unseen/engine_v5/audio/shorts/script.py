"""Narration of the six shorts (review/pacote.md). n = new narration, f = film take (beat, first word, last word+1, dB)."""
import sys; sys.path[:0]=['/home/claude/filme/audio']
from lines import L,N
R=[1.14,1.2]
def n(t,g=(),r=None,w=(3.7,1,16),k=4,pre=.22,alt=None): return dict(k='n',pre=pre,L=L(N,[t]+(alt or []),r or R,g,w,n=k,cap=.22))
def f(b,a=0,z=None,pre=.3,db=0,cont=False): return dict(k='f',beat=b,a=a,z=z,pre=pre,db=db,cont=cont)
S={
's1':dict(title='He Tied Her to a Flagpole Over a Pair of Boots',hook=['HE TIED HER','TO A FLAGPOLE'],question='HELP HIM OR LEAVE HIM?',slot='2026-12-29 21:00',items=[
 n("This man tied her to a flagpole.",k=8,w=(3.4,2,15),pre=.1), n("Over a pair of boots. We know, because he wrote it down.",(.3,)),
 f('s03b04',pre=.35), n("His name was Lorne Knight. She was Ada Blackjack, a young mother, hired to sew for four explorers in the Arctic.",(.25,),pre=.4),
 n("Fourteen months later, Knight was dangerously sick. The other three men had left across the ice for help.",(.28,),pre=.35),
 n("Someone had to chop the wood, find food, and keep him alive. Only one person was left.",(.4,),pre=.28), n("The full story is on the channel.",r=[1.08,1.14],w=(3.4,.5,13),pre=.4)]),
's2':dict(title='The Fox Walked Right Over Her Trap',hook=['EVERY TRAP','WAS EMPTY'],question='BAD TRAP OR BAD SETTING?',slot='2026-12-30 13:00',items=[
 n("Every trap was empty. Day after day.",(.25,),k=8,w=(3.3,2,15),pre=.1), n("It was February, 1923, on an Arctic island, and a sick man needed fresh meat."), n("There was one rifle. He wrote that she couldn't be trusted with it.",(.3,)),
 n("So Ada Blackjack, a seamstress, went out with a snow knife."), n("Then one day, she looked at the snow. Tracks. All around the trap.",(.35,.25),pre=.35), n("The fox had been here. It had walked right over it.",(.28,),w=(3.4,2,17)),
 n("So why didn't the trap close?",w=(3.5,2,15),pre=.35), n("Ada worked it out on her knees. It was something she had done herself.",(.3,),pre=.35), n("See what she changed, in the full film on the channel.",r=[1.08,1.14],w=(3.4,.5,13),pre=.4)]),
's3':dict(title='Two Polar Bears Were Outside Her Tent',hook=['SOMETHING IS','BREATHING'],question='MOTHER, CUB, OR NEITHER?',slot='2026-12-30 21:00',items=[
 n("Something is breathing outside this woman's tent.",r=[1.05,1.12],k=8,w=(3.2,0,14),pre=.1), n("It's June, 1923. She's on an Arctic island with one cat and one rifle, and nobody left to call.",(.25,)),
 n("She lifts the flap one finger's width. It's a polar bear. And behind her, a cub.",(.45,.35),w=(3.4,.5,15)), f('s01b03',cont=True,pre=.4,db=1.5), n("Those are Ada Blackjack's own words. She was hired to sew.",(.25,),pre=.4), n("A month ago, she was still practicing on tin cans. Now she steps outside.",(.35,)),
 n("What she did next is in the full film on the channel.",r=[1.08,1.14],w=(3.4,.5,13),pre=.4)]),
's4':dict(title='3 Men Walked Onto the Ice to Get Help',hook=["WE'LL BE BACK",'WITH A SHIP'],question='GO OR STAY?',slot='2026-12-31 13:00',items=[
 f('s04b04',cont=True,pre=.12), n("That was the promise. It was January 28, 1923, on an Arctic island.",(.25,),pre=.4), n("The last ship sent to them had been turned back by the ice."), n("So three men took a sled and set out for Siberia, a hundred miles away across a frozen sea."),
 n("The man who stayed behind wrote:",pre=.3), f('s04b05',pre=.2), n("The next day, a storm hit. It blew for three days.",(.3,),pre=.5,w=(3.4,0,13)), n("Allan Crawford, Fred Maurer and Milton Galle were never seen again.",r=[1.04,1.1],w=(3.2,-1,11),pre=.4), n("And the woman they left behind believed they had made it.",w=(3.4,-.5,12),pre=.45), n("The full story is on the channel.",r=[1.08,1.14],w=(3.4,.5,13),pre=.4)]),
's5':dict(title='A Dying Man\'s Message: "Until the Boat Comes"',hook=['HE CALLED HER','THE WOMAN'],question='FORGIVE OR NEVER?',slot='2026-12-31 21:00',items=[
 n("In his diary, she was nearly always \"the woman\".",k=8,w=(3.4,1,15),pre=.1), n("Lorne Knight had tied her to a flagpole. He threw a book at her. Twice.",(.25,.3)), n("He wrote that she couldn't be trusted with his rifle."), n("Now it was June, 1923, and she had to hold up his head so he could drink.",w=(3.4,-.5,12),pre=.35), n("Then he looked at her, and used her name.",r=[1.04,1.1],w=(3.2,-.5,12)),
 f('s08b02',cont=True,pre=.45,db=2), f('s08b03',cont=True,pre=.35,db=1.5), f('s08b04',cont=True,pre=.45,db=2), n("There was no boat in sight.",r=[1.02,1.08],w=(3.0,-1,10),pre=.45), n("How Ada Blackjack got along is in the full film on the channel.",r=[1.08,1.14],w=(3.4,.5,13),pre=.4)]),
's6':dict(title='The Letter to Save "These Lonely Men"',hook=['SAVE THESE','LONELY MEN'],question='LUCKY OR BRAVE?',slot='2027-01-01 13:00',items=[
 n("On August 1, 1923, a man in London wrote to The Times.",k=8,w=(3.4,1.5,15),pre=.1), n("He needed money for a ship, to save \"these lonely men\". Four explorers, stranded on an Arctic island.",(.28,)), n("But three of them had walked out onto the ice in January. They were never seen again.",(.25,)), n("The fourth died in June.",w=(3.2,-.5,11)), n("There were no men left to save.",r=[1.04,1.1],w=(3.1,-.5,12),pre=.35), n("There was a woman. Ada Blackjack, the seamstress they had hired.",(.3,),pre=.4),
 n("And on that same day, she was sewing beads onto a pair of slippers for her little boy.",r=[1.05,1.12],w=(3.3,-.5,12),pre=.35), n("Would the ship still come for her?",w=(3.3,1.5,15),pre=.4), n("The full story is on the channel.",r=[1.08,1.14],w=(3.4,.5,13),pre=.4)]),
}
# "Now she steps outside" etc: nothing in the wording was changed from pacote.md
