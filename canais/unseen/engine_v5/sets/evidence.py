# evidence stills (1080p), props sheet excluded (sheet.py), top maps, timing table
import sys,json,time,os;sys.path.insert(0,'/home/claude/filme/sets');import hint
from PIL import Image,ImageDraw,ImageFont
O='/home/claude/filme/sets/evidence/';os.makedirs(O,exist_ok=True)
SEW="c.setPose('sew',{on:'sitGround'})"
E={
'nome_porch_sept1921_dusk':"nome_porch:sept1921_dusk:master|ada_nome@ada_step@c.setPose('sew',{on:'sit',seat:.36});;bennett_small@bennett_back@S.mount(c,.54)",
'nome_porch_sept1921_morning':"nome_porch:sept1921_morning:goodbye|ada_nome@goodbye_ada@c.setPose('button',{on:'kneel',target:[0,.55,.42]}).setEmotion('sad',.8);;bennett_small@goodbye_ben",
'nome_porch_sept1921_morning_road':"nome_porch:sept1921_morning:empty_road|ada_nome@road_mid@c.setPose('suitcase');js",
'nome_porch_sept1923_morning':"nome_porch:sept1923_morning:master|bennett_taller@ada_step@c.setPose('sit',{seat:.36});;js=const o=S.P.get('slipperL');0",
'beach_autumn1921':"beach_camp:autumn1921:money_shore|ada_island@ada_shore@S.mount(c,-.22)",
'beach_autumn1921_mountains':"beach_camp:autumn1921:arrival_wide|knight_strong@hauler1@c.setPose('haulUp');;crawford_parka@hauler2;;ada_island@ada_suitcase",
'beach_autumn1921_snow':"beach_camp:autumn1921_snow:tied|ada_island@flag_tied",
'beach_summer1922':"beach_camp:summer1922:log_row|ada_island@log5@c.setPose('sitLog',{seat:.30});;crawford_parka@log2@c.setPose('sit',{seat:.30});;maurer@log3@c.setPose('sit',{seat:.30});;vic@log_vic@c.lift=.30;c.setPose('sit')",
'beach_summer1922_timelapse':"beach_camp:summer1922:log_row|js=S.timelapse(.93);;ada_island@log5@c.setPose('sitLog',{seat:.30})",
'beach_winter_dusk':"beach_camp:winter_dusk:departure|knight_strong@knight_pole;;ada_island@watch_ada",
'beach_gale':"beach_camp:gale:departure|ada_island@watch_ada",
'beach_may_midnight_sun':"beach_camp:may_midnight_sun:midnight|ada_island@puddle@c.rifle(S.P.get('rifle'),{fore:.27,butt:.30});c.setPose('rifleHold');;vic@puddle@c.place(-.9,3.4,2.4).setPose('sit')",
'beach_june_morning':"beach_camp:june_morning:cold_open_profile|ada_island@second_snow_sit@c.rifle(S.P.get('rifle'),{fore:.27,butt:.30});c.setPose('rifleLap',{on:'sitGround'})",
'beach_july_august':"beach_camp:july_august:platform|js=0;;ada_island@platform_top@S.mount(c,2.77);;vic@platform_top@c.lift=2.77;c.place(4.4,-8.0,.6).setPose('sit')",
'beach_fog_dawn':"beach_camp:fog_dawn:fog_ship|ada_island@rescue_ada@S.mount(c,S.groundY(1.6,9.6))",
'beach_fog_dawn_rescue':"beach_camp:fog_dawn:rescue|ada_island@rescue_ada@S.mount(c,S.groundY(1.6,9.6));;master@master@S.mount(c,S.groundY(1.4,11.3))",
'tent_first_winter':"tent:first_winter:party|crawford_parka@party1;;ada_island@party2;;maurer@party3",
'tent_winter_sick_nursing':"tent:winter_sick:nursing|ada_indoor@ada_stove_sit@"+SEW+";;knight_weak@knight_bed@c.setPose('lieBack',{h:.45,raise:.3})",
'tent_winter_sick_diary':"tent:winter_sick:diary|ada_indoor@ada_stove_sit@S.setFireGain(.45);c.place(-.62,-.45,2.6).setPose('writeLap',{on:'sitGround'})",
'tent_winter_dawn':"tent:winter_dawn:door_view|ada_island@door_look_out",
'tent_june_light':"tent:june_light:bed_low|js=S.setFlap(1);;ada_island@door_in@c.hold('R',S.P.get('goose'),{pos:[0,.02,0]});c.setPose('raiseR')",
'tent_june_light_goodbye':"tent:june_light:goodbye|ada_indoor@bedside@c.setPose('cup',{on:'kneelBoth',up:.2}).setEmotion('sad',.8);;knight_dying@knight_bed@c.setPose('lieBack',{h:.45,raise:.3})",
'tent_second_tent_june_bear':"tent:second_tent_june:bear_shadow|ada_indoor@ada_bed@c.setPose('lieSide',{h:.385,side:'L'});;bear@bear@c.setPose('stand');c.group.scale.setScalar(1.4)",
'tent_second_tent_june_typing':"tent:second_tent_june:typing|ada_indoor@typing@c.setPose('type',{on:'heels',table:.49});S.ps.typewriter.userData.setTyped(40)",
'tent_second_tent_august':"tent:second_tent_august:sewing|ada_indoor@sew_seat@"+SEW,
'tent_second_tent_dawn':"tent:second_tent_dawn:stove|ada_indoor@stove_side@c.setPose('stir',{y:.5})",
'snowfield_winter_dusk':"snowfield:winter_dusk:money|ada_island@kneel3@c.setPose('heels')",
'snowfield_winter_dusk_trap':"snowfield:winter_dusk:trap_top",
'snowfield_morning':"snowfield:morning:fox|fox@fox_far",
'snowfield_july':"snowfield:july:july_wide|ada_island@run_start",
'desk_london1923':"desk:london1923:letter_wide",
'desk_london1923_words':"desk:london1923:letter_words|js=S.D.letter.userData.setRing(1)",
'desk_papers1924':"desk:papers1924:papers_top",
'desk_papers1924_reading':"desk:papers1924:ada_reading|ada_nome@ada_chair@c.setPose('sit',{seat:.46}).setEmotion('worried',.7)",
'desk_photo_print':"desk:photo_print:photo"}
sel=sys.argv[1:] or list(E);T=json.load(open(O+'timing.json')) if os.path.exists(O+'timing.json') else {}
names=[k for k in E if any(k.startswith(x) for x in sel)];it=iter(names)
def each(i,im,ms,tr):
    k=next(it);im.save(O+k+'.jpg',quality=94);T[k]=[round(ms),tr];json.dump(T,open(O+'timing.json','w'),indent=0);print(k,round(ms),tr//1000,'k',flush=True)
hint.run([E[k].replace(';js','') if E[k].endswith(';js') else E[k] for k in names],1920,1080,2,'/tmp/claude-0/ev.jpg',each=each)
