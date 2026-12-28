# CC0 downloads from polyhaven.com (textures, models, HDRIs)
import json,urllib.request,os,sys
def get(u):
    r=urllib.request.Request(u,headers={'User-Agent':'set-builder/1.0'});return urllib.request.urlopen(r,timeout=120).read()
def save(u,p):
    if os.path.exists(p):return
    os.makedirs(os.path.dirname(p) or '.',exist_ok=True);open(p,'wb').write(get(u))
TEX={'snow_02':2,'snow_field_aerial':1,'snow_floor':1,'ganges_river_pebbles':2,'large_pebbles':1,'coast_sand_rocks_02':2,'brown_mud_rocks_01':1,'gravelly_sand':1,'weathered_planks':2,'white_planks_clean':1,'weathered_plank_siding':2,'rough_wood':1,'wood_planks_grey':1,'brown_planks_03':1,'raw_plank_wall':1,'wood_table_worn':2,'wood_table_large':1,'bark_brown_02':1,'hessian_230':1,'rough_linen':1,'rusty_metal_02':1,'rusty_metal_04':1,'metal_plate_02':1,'brown_leather':1,'curly_teddy_natural':1,'wool_boucle':1,'rock_boulder_dry':1,'aerial_ground_rock':1,'rocks_ground_02':1,'muddy_tracks':1,'withered_grass':1,'wood_peeling_paint_weathered':1,'damp_beach_sand_02':1,'medieval_wood':1}
MOD=['barrel_stove','vintage_binocular','vintage_suitcase','hatchet','wooden_axe','wooden_crate_01','wooden_crate_02','wooden_barrels_01','wine_barrel_01','Camera_01','dead_tree_trunk','dead_tree_trunk_02','boulder_01','namaqualand_boulder_02','namaqualand_boulder_05','coast_rocks_01','vintage_oil_lamp','handsaw_wood','book_encyclopedia_set_01','brass_pan_01','pot_enamel_01','wooden_bucket_01','wooden_ladder','ship_pinnace','wooden_table_02','old_military_crate','wicker_basket_01','cement_bag','wooden_stool_01','dead_quiver_branch_01','bark_debris_01','stone_01','can_rusted','wooden_spoon','wooden_bowl_01','brass_pot_01','modular_wooden_pier','sand_rocks_small_01','Lantern_01','oil_tin','namaqualand_stones_01','bolt_action_rifle_7_62','WoodenTable_01']
HD=['kloppenheim_06_puresky','kloofendal_48d_partly_cloudy_puresky','kloofendal_overcast_puresky','qwantani_dusk_2_puresky','qwantani_dawn_puresky','belfast_sunset_puresky','kloofendal_28d_misty_puresky','snow_field_puresky','snow_field_2_puresky','industrial_sunset_02_puresky','qwantani_moonrise_puresky','overcast_soil_puresky','syferfontein_1d_clear_puresky','qwantani_sunset_puresky','kloppenheim_02_puresky','evening_road_01_puresky','kloofendal_misty_morning_puresky','wasteland_clouds_puresky','table_mountain_2_puresky','venice_sunrise']
for t,r in TEX.items():
    try:
        f=json.loads(get(f'https://api.polyhaven.com/files/{t}'))
        for m,s in(('Diffuse','diff'),('nor_gl','nor'),('arm','arm'),('Displacement','disp')):
            if m in f:save(f[m][f'{r}k']['jpg']['url'],f'tex/{t}_{s}.jpg')
        print('T',t,flush=True)
    except Exception as e:print('ERR',t,e)
for m in MOD:
    try:
        g=json.loads(get(f'https://api.polyhaven.com/files/{m}'))['gltf']['1k']['gltf'];save(g['url'],f'models/{m}/{m}.gltf')
        for k,v in g['include'].items():save(v['url'],f'models/{m}/{k}')
        print('M',m,flush=True)
    except Exception as e:print('ERR',m,e)
for h in HD:
    try:save(json.loads(get(f'https://api.polyhaven.com/files/{h}'))['hdri']['2k']['hdr']['url'],f'hdri/{h}.hdr');print('H',h,flush=True)
    except Exception as e:print('ERR',h,e)
