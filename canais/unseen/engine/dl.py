import json,re,time,urllib.request,urllib.parse,html,sys
sys.path.insert(0,'.'); from cget import get, UA
L={"face":"Shroud_of_Turin_001.jpg","facepn":"Turin_shroud_positive_and_negative_displaying_original_color_information_708_x_465_pixels_94_KB.jpg",
"full":"Shroudofturin.jpg","fullneg":"Full_length_negatives_of_the_shroud_of_Turin.jpg","pia1898":"Secundo_Pia_Turinske_platno_1898.jpg","pia":"Secondo-Pia.jpg",
"poster":"Shroud_of_Turin_1898_poster.jpg","badge":"Shroud_of_Lirey_Pilgrim_Badge.jpg","badge2":"Shroud_Pilgim_Badge_discovered_19th_Century_.png","charny":"Geoffroi_de_Charny.png",
"clement":"GiacMaster_Clement_VII.jpg","chambery":"Château_de_Chambéry_(2014).JPG","guarini":"Guarini_sindone.jpg","cupola":"Chapel_of_Holy_Shroud_Cupola.jpg",
"cappella":"Cappella_della_Sindone_(dicembre_2018).jpg","duomo":"DuomoTorino.jpg","duomo2":"Duomo_di_Torino_2.JPG","plasch":"Turin_plasch.jpg","chretien":"Un_chrétien_devant_le_saint_suaire.jpg",
"ams":"1_MV_accelerator_mass_spectrometer.jpg","seq":"Illumina_HiSeq_2500.jpg","flow":"Illumina_NovaSeq_6000_flow_cell.jpg","columbus":"Portrait_of_a_Man,_Said_to_be_Christopher_Columbus.jpg",
"coral":"Corallium_rubrum_(Linnaeus,_1758)_11.jpg","coral2":"Red_coral_gemstone.jpg","peanut":"Peanuts_(Arachis_hypogaea)_-_in_shell,_shell_cracked_open,_shelled,_peeled.jpg",
"maize":"GreenCorn.JPG","carrot":"Vegetable-Carrot-Bundle-wStalks.jpg","potato":"Patates.jpg","tomato":"Tomato_je.jpg","cat":"Cat_August_2010-4.jpg","mtdna":"Mitochondrial_DNA_lg.jpg",
"linen":"Linen_cloth.jpg","fire":"Fire_inside_an_abandoned_convent_in_Massueville,_Quebec,_Canada.jpg","replica":"Replica_Sábana_Santa.jpg","duomo3":"Duomo_of_Turin_from_gardens.jpg","colmap":"Atlantic_Ocean,_Toscanelli,_1474.jpg"}
cred={}
try: cred=json.load(open("img/creditos.json"))
except: pass
for k,f in L.items():
    if k in cred: continue
    ext=".png" if f.lower().endswith(".png") else ".jpg"
    u=get(f,f"img/{k}{ext}",1280); 
    if not u: print("FAIL",k); continue
    time.sleep(1.5)
    try:
        h=urllib.request.urlopen(urllib.request.Request("https://en.wikipedia.org/wiki/File:"+urllib.parse.quote(f),headers={"User-Agent":UA}),timeout=60).read().decode("utf8","ignore")
    except Exception as e: h=""; print("nopage",k,e)
    lic=re.findall(r'class="licensetpl_short[^"]*"[^>]*>(.*?)</span>',h)
    lic=html.unescape(re.sub("<.*?>","",lic[0])).strip() if lic else ("Public domain" if re.search(r'[Pp]ublic domain',h) else "?")
    m=re.search(r'id="fileinfotpl_aut".*?<td[^>]*>(.*?)</td>',h,re.S); au=html.unescape(re.sub(r"<.*?>","",m.group(1))).strip() if m else "?"
    au=re.sub(r"\s+"," ",au)[:50]
    cred[k]={"file":f,"license":lic,"author":au,"credit":f"{au} / Wikimedia Commons, {lic}"}
    print(k,"|",au,"|",lic); time.sleep(1.5)
    json.dump(cred,open("img/creditos.json","w"),indent=1,ensure_ascii=False)
