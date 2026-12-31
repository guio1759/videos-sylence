"""Narration of the eight Lightoller shorts. n = new narration, f = film line (whole beat of the film, dB)."""
import sys; sys.path[:0]=['/home/claude/filme/audio']
from lines import L,N
R=[1.14,1.2]
def n(t,g=(),r=None,w=(3.7,1,16),k=4,pre=.22,alt=None): return dict(k='n',pre=pre,L=L(N,[t]+(alt or []),r or R,g,w,n=k,cap=.22))
def f(b,pre=.3,db=0,cont=False): return dict(k='f',beat=b,pre=pre,db=db,cont=cont)
H=dict(k=8,w=(3.5,1.5,15),pre=.1)            # hook: starts at once
def end(t="The full film is on the channel."): return n(t,r=[1.08,1.14],w=(3.4,.5,13),pre=.4)
S={
's1':dict(title='He Dodged a Fighter 3 Times With 130 People and No Gun',hook=['A FIGHTER','AND NO GUN'],question='WAIT OR TURN NOW?',slot='2027-01-01 21:00',items=[
 n("A fighter is diving on this man, and he has no gun.",**H), n("It's June first, nineteen forty. Charles Lightoller is sixty six, and he's bringing a hundred and thirty people home from Dunkirk on his own yacht.",(.25,)),
 n("He can't outrun it. All he has is something his son Brian, an Air Force pilot, once showed him.",(.25,)), f('s09b05',pre=.35,db=1), n("So he waits.",r=[1.02,1.08],w=(3.0,-.5,10),pre=.35), f('s09b06',pre=.35,cont=True), f('s09b07',pre=.45,cont=True),
 n("It misses. It comes around again. Three times.",(.25,.3),pre=.45), n("Brian never knew. He had been killed nine months earlier, the day after Britain went to war.",(.3,),r=[1.04,1.1],w=(3.3,-1,12),pre=.45), end("See how they got home, in the full film on the channel.")]),
's2':dict(title='He Had 30 Men on an Upturned Boat, and a Wave Was Coming',hook=['IF THEY MOVE','THEY DROWN'],question='LEAN LEFT OR RIGHT?',slot='2027-01-02 13:00',items=[
 n("Thirty men are standing on a sinking boat. If they move the wrong way, they all drown.",(.22,),**H), n("It's April, nineteen twelve. The Titanic is gone. This boat landed upside down, and they're standing on the bottom of it, in the dark.",(.25,.25)),
 n("Nobody's in charge. Then somebody recognises a voice. It's Charles Lightoller, the ship's second officer.",(.28,.25)), n("And a swell is coming.",w=(3.3,-.5,12),pre=.35),
 f('s04b07',pre=.35,cont=True), f('s04b08',pre=.4,cont=True), f('s04b09',pre=.5,cont=True), f('s04b10',pre=.5,cont=True),
 n("Two by two, thirty men lean like one.",pre=.45), n("Twenty eight years later, he'll have to do it again. In a war. With a hundred and thirty people aboard.",(.22,.22),pre=.35), end()]),
's3':dict(title='He Was Pinned to the Titanic Above a 100-Foot Shaft',hook=['PINNED','TO THE TITANIC'],question='HOLD ON OR LET GO?',slot='2027-01-02 21:00',items=[
 n("This man is underwater, pinned to the sinking Titanic.",**H), n("He's Charles Lightoller, the second officer. He was loading lifeboats until the sea came over the bridge.",(.25,)),
 n("Now the water is pouring down an air shaft, and it has pulled him onto the wire that covers it."), n("Under that wire is a drop of almost a hundred feet.",w=(3.5,-.5,13),pre=.35), f('s03b04',pre=.45), n("He told that to the United States Senate, under oath.",pre=.4),
 n("The water is below freezing. He can't push himself off. And the ship is still going down.",(.28,.28),pre=.35), n("Then, somewhere below him, the air lets go.",r=[1.04,1.1],w=(3.2,-.5,12),pre=.45), end("What came up that shaft is in the full film on the channel.")]),
's4':dict(title='He Fit 130 People on a Boat That Never Held Over 21',hook=['ONE TOO MANY','AND SHE ROLLS'],question='HOW MANY WOULD YOU TAKE?',slot='2027-01-03 13:00',items=[
 n("If this man takes too many soldiers, his boat rolls over.",**H), n("It's June, nineteen forty. Charles Lightoller has brought his own yacht to Dunkirk, and he's right beside a Navy destroyer.",(.25,)),
 f('s08b01',pre=.35,cont=True), f('s08b02',pre=.35,cont=True), n("And then, very quietly:",pre=.35), f('s08b03',pre=.25,db=1,cont=True), n("So his son packs them in. On the bunks. On the floor. In the bath.",(.22,.18,.18),pre=.4), f('s08b05',pre=.35), f('s08b06',pre=.35,cont=True),
 n("At seventy five, there isn't. The rest lie on deck, until there are a hundred and thirty people aboard.",(.25,),pre=.4), n("And there's still a fighter waiting on the way home.",pre=.3), end()]),
's5':dict(title='They Saw Home, Stood Up, and Nearly Sank 130 People',hook=['THEY STOOD UP','TOO SOON'],question='WOULD YOU STAY DOWN?',slot='2027-01-03 21:00',items=[
 n("A hundred and thirty people are about to drown, because they're happy.",**H), n("It's June, nineteen forty. They've been lifted out of Dunkirk, and packed onto one man's yacht.",(.25,)), n("He gave them one rule."), f('s08b08',pre=.3), n("They lie down. Nobody moves.",pre=.4),
 n("Then they see England.",w=(3.4,1,14),pre=.4), n("And they stand up.",r=[1.02,1.08],w=(2.9,-1,10),pre=.4), n("The deck tilts. The boat starts to go over.",(.25,),pre=.45), f('s10b06',pre=.25,cont=True), n("The skipper has felt this before. In nineteen twelve, he spent a night on an upturned boat, with about thirty men, after the Titanic sank.",(.28,),pre=.45), end("See if she comes back, in the full film on the channel.")]),
's6':dict(title='He Refused to Leave the Titanic in 3 Words',hook=['ORDERED OFF','THE TITANIC'],question='GO OR STAY?',slot='2027-01-04 13:00',items=[
 n("The Titanic is sinking, and this man is told to save himself.",**H), f('s02b03',pre=.3,cont=True), f('s02b04',pre=.35,cont=True), n("Charles Lightoller, the second officer, jumps back on deck.",pre=.4), n("He never called it courage. He said it was pure impulse.",(.25,)),
 n("The last boats are tied to a roof. They push one off, and it lands upside down.",(.25,),pre=.35), n("Then the sea comes over the bridge. So he dives.",(.35,),w=(3.4,-.3,13),pre=.35), n("The water is below freezing. And the ship pulls him under, and holds him there.",(.3,),pre=.4),
 n("He will be the last man off that upturned boat. But first, he has to reach it.",(.28,),pre=.35), end()]),
's7':dict(title='He Was 66, Had No Gun, and Sailed Into Dunkirk',hook=['66 YEARS OLD','NO GUN'],question='WOULD YOU GO?',slot='2027-01-04 21:00',items=[
 n("This man is sixty six, he has no gun, and he's sailing into Dunkirk.",**H), n("The Navy wanted his boat, and its own men to sail her.",pre=.25), f('s06b07',pre=.35,cont=True), n("So Charles Lightoller goes himself, with his son Roger, and a Sea Scout who's eighteen.",k=10),
 f('s07b02',pre=.4,cont=True), f('s07b03',pre=.4,cont=True), n("Ahead of them is a harbour he'll call unmitigated hell.",pre=.4), n("This isn't his first disaster at sea. Twenty eight years earlier, he was the second officer of the Titanic.",(.25,),pre=.35),
 n("His yacht has never carried more than twenty one people. Today, she'll bring home a hundred and twenty seven.",(.3,),pre=.35), end("How they fit, and how they got back, is in the full film on the channel.")]),
's8':dict(title='5 Men Escaped Dunkirk. He Had to Take Them Back',hook=['SAVED','THEN TAKEN BACK'],question='TELL THEM OR NOT?',slot='2027-01-05 13:00',items=[
 n("Five men are on a burning boat, and the man who saves them has bad news.",**H), n("It's June first, nineteen forty, in the English Channel. These men have just escaped from Dunkirk.",(.25,)), n("Charles Lightoller is sixty six. He brings his yacht right alongside the fire, and takes all five of them off.",(.25,)),
 n("They're safe. Then he has to tell them where he's going.",(.35,),pre=.35), n("Dunkirk.",r=[.98,1.04],w=(2.0,-1.5,8),k=7,pre=.6), n("Later, that burning boat blows up. His keeps going, into a harbour full of smoke.",(.28,),pre=.5), n("He loads soldiers until there are a hundred and thirty people aboard. He has no gun. And on the way home, a fighter finds them.",(.25,.25),pre=.35), n("Those five men have to get out of Dunkirk twice.",w=(3.4,-.5,13),pre=.4), end("See if they make it, in the full film on the channel.")]),
}
if __name__=='__main__':
    for k,s in S.items(): print(k,len(s['title']),s['slot'],s['title'],sum(len(q['L']['variants'][0].split()) for q in s['items'] if q['k']=='n'),'words + film'); assert len(s['title'])<=60
