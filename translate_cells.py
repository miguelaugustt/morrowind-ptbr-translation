# -*- coding: utf-8 -*-
import json, re, os
from collections import Counter

BASE = r"C:\Users\Pichau\AppData\Local\Temp\opencode\morrowind_tr"
survivors = json.load(open(os.path.join(BASE, "cell_survivors.json"), encoding="utf-8"))

OVERRIDE = {
    "Clutter Warehouse - Everything Must Go!": "Armazém de Tralhas - Tudo Deve Ir!",
    "Big Head's Shack": "Cabana de Cabeça Grande",
    "Itar the Gentle's House": "Casa de Itar, o Gentil",
    "Bronrod the Roarer's House": "Casa de Bronrod, o Rugidor",
    "Erna the Quiet's House": "Casa de Erna, o Silencioso",
    "Geilir the Mumbling's Dwelling": "Moradia de Geilir, o Murmurante",
    "Ulfgar the Unending's Dwelling": "Moradia de Ulfgar, o Infindável",
    "Verethi and Dralor": "Verethi e Dralor",
    "Fair Helas": "Belo Helas",
    "Ministry of Truth, Holding Cells": "Ministério da Verdade, Celas de Detenção",
    "Ministry of Truth, Prison Keep": "Ministério da Verdade, Torre de Menagem da Prisão",
    "Vivec, Library of Vivec": "Vivec, Biblioteca de Vivec",
    "Vivec, Telvanni Upper Storage": "Vivec, Depósito Superior de Telvanni",
    "Ebonheart, Grand Council Chambers Tower": "Ebonheart, Torre das Câmaras do Grande Conselho",
    "Ebonheart, Imperial Guard Garrison": "Ebonheart, Guarnição da Guarda Imperial",
    "Vivec, Curio Manor": "Vivec, Mansão da Curiosidade",
    "Mournhold, Craftsmen's Hall": "Mournhold, Salão dos Artesãos",
    "Suran, Suran Slave Market": "Suran, Mercado de Escravos de Suran",
    "Tel Vos, Barracks and Armory": "Tel Vos, Quartel e Arsenal",
    "Solstheim, Chamber of Song": "Solstheim, Câmara da Canção",
    "Solstheim, Halls of Penumbra": "Solstheim, Salões da Penumbra",
    "Solstheim, Caves of Fjalding": "Solstheim, Cavernas de Fjalding",
    "Skaal village, Snedbrir the Smith": "Vila de Skaal, Snedbrir, o Ferreiro",
    "Molag Mar, Saetring the Nord: Smith": "Molag Mar, Saetring, o Nórdico: Ferreiro",
    "Molag Mar, Armigers Stronghold": "Molag Mar, Fortaleza dos Armígeros",
    "Small Farmhouse": "Fazenda Pequena",
    "Mournhold Temple: Reception Area": "Templo de Mournhold: Área de Recepção",
    "Mournhold, Magic Shop": "Mournhold, Loja de Magia",
    "Mournhold, Royal Palace: Imperial Cult Services": "Mournhold, Palácio Real: Serviços do Culto Imperial",
    "Old Mournhold: Residential Ruins": "Velha Mournhold: Ruínas Residenciais",
    "Old Mournhold: Temple Sewers East": "Velha Mournhold: Esgotos do Templo Leste",
    "Old Mournhold: Temple Sewers West": "Velha Mournhold: Esgotos do Templo Oeste",
    "Sotha Sil, Inner Flooded Halls": "Sotha Sil, Salões Internos Inundados",
    "Maelkashishi, Shrine, Forgotten Galleries": "Maelkashishi, Santuário, Galerias Esquecidas",
    "Raven Rock, Abandoned Mine Shaft": "Rocha do Corvo, Poço Abandonado da Mina",
    "Raven Rock": "Rocha do Corvo",
    "Solstheim, Tombs of Skaalara": "Solstheim, Túmulos de Skaalara",
    "Vor Lair, Chambers of Alta Vor": "Covil de Vor, Câmaras de Alta Vor",
    "Old Mournhold": "Velha Mournhold",
    "Tel Aruhn, Plot and Plaster": "Tel Aruhn, Terreno e Gesso",
    "Norenen-dur, The Wailingdelve": "Norenen-dur, O Wailingdelve",
    "Balmora, The Razor Hole": "Balmora, O Buraco da Navalha",
    "Vivec, The Lizard's Head": "Vivec, A Cabeça do Lagarto",
    "Tel Mora, The Covenant": "Tel Mora, O Pacto",
    "Norenen-dur, The Grand Stair": "Norenen-dur, A Grande Escada",
    "Molag Mar, The Pilgrim's Rest": "Molag Mar, O Descanso do Peregrino",
    "Skaal Village, The Blodskaal's House": "Vila Skaal, A Casa de Blodskaal",
    "Suran, Desele's House of Earthly Delights": "Suran, Casa dos Prazeres Terrenos de Desele",
    "Seyda Neen, Census and Excise Warehouse": "Seyda Neen, Armazém do Censo e da Alfândega",
    "Solstheim, Cave of Hidden Music": "Solstheim, Caverna da Música Oculta",
    "Arkngthand, Deep Ore Passage": "Arkngthand, Passagem do Minério Profundo",
    "Arkngthand, Cells of Hollow Hand": "Arkngthand, Celas da Mão Oca",
    "Arkngthand, Hall of Centrifuge": "Arkngthand, Salão da Centrífuga",
    "Vivec, Hall of Justice Secret Library": "Vivec, Biblioteca Secreta do Salão da Justiça",
    "Ald-ruhn, Venim Manor Right Wing": "Ald-ruhn, Ala Direita da Mansão Venim",
    "Balmora, Western Guard Tower North": "Balmora, Torre da Guarda Ocidental Norte",
    "Balmora, Western Guard Tower South": "Balmora, Torre da Guarda Ocidental Sul",
    "Dubdilla, Uncharted Caverns, Lower": "Dubdilla, Cavernas Não Mapeadas, Inferior",
    "Gnisis, Lower Eggmine": "Gnisis, Mina de Ovos Inferior",
    "Tel Uvirith, Tower Lower": "Tel Uvirith, Torre Inferior",
    "Tel Uvirith, Tower Upper": "Tel Uvirith, Torre Superior",
    "Vivec, St. Delyn Glassworker's Hall": "Vivec, Salão do Vidreiro de São Delyn",
    "Vivec, St. Delyn Potter's Hall": "Vivec, Salão do Oleiro de São Delyn",
    "Vivec, Telvanni Upper Storage": "Vivec, Depósito Superior Telvanni",
    "Solstheim, Mortrag Glacier: Inner Ring": "Solstheim, Geleira de Mortrag: Anel Interno",
    "Solstheim, Mortrag Glacier: Outer Ring": "Solstheim, Geleira de Mortrag: Anel Externo",
    "Solstheim, Mortrag Glacier: Huntsman's Hall": "Solstheim, Geleira de Mortrag: Salão do Caçador",
    "Balmora, Nalcarya of White Haven: Fine Alchemist": "Balmora, Nalcarya de Porto Branco: Alquimista",
    "Tower of Tel Fyr, Onyx Hall": "Torre de Tel Fyr, Salão de Ônix",
    "Balmora, South Wall Cornerclub": "Balmora, Clube de Esquina da Muralha Sul",
    "Bal Fell, East Wing": "Bal Fell, Ala Leste",
    "Bal Fell, West Wing": "Bal Fell, Ala Oeste",
    "Caldera, Slave Shack One": "Caldera, Cabana de Escravos Um",
    "Caldera, Slave Shack Two": "Caldera, Cabana de Escravos Dois",
    "Mournhold Temple: Hall of Ministry": "Templo de Mournhold: Salão do Ministério",
    "Norenen-dur, Basilica of Divine Whispers": "Norenen-dur, Basílica dos Sussurros Divinos",
    "Norenen-dur, Citadel of Myn Dhrur": "Norenen-dur, Cidadela de Myn Dhrur",
    "Old Mournhold: Abandoned Passageway": "Velha Mournhold: Passagem Abandonada",
    "Old Mournhold: Forgotten Sewer": "Velha Mournhold: Esgoto Esquecido",
    "Old Mournhold: Gedna Relvel's Tomb": "Velha Mournhold: Tumba de Gedna Relvel",
    "Old Mournhold: Tears of Amun-Shae": "Velha Mournhold: Lágrimas de Amun-Shae",
    "Shrine of Azura": "Santuário de Azura",
    "Vivec, Palace of Vivec": "Vivec, Palácio de Vivec",
    "Solstheim, Castle Karstaag, Caverns of Karstaag": "Solstheim, Castelo Karstaag, Cavernas de Karstaag",
    "Kogoruhn, Dome of Pollock's Eve": "Kogoruhn, Cúpula da Noite de Pollock",
    "Kogoruhn, Dome of Urso": "Kogoruhn, Cúpula de Urso",
    "Kogoruhn, Hall of Maki": "Kogoruhn, Salão de Maki",
    "Kogoruhn, Hall of Phisto": "Kogoruhn, Salão de Phisto",
    "Kogoruhn, Temple of Fey": "Kogoruhn, Templo de Fey",
    "Kogoruhn, Vault of Aerode": "Kogoruhn, Cofre de Aerode",
    "Nchuleftingth, Test of Pattern": "Nchuleftingth, Teste do Padrão",
    "Bamz-Amschend, Hall of Wails": "Bamz-Amschend, Salão dos Lamentos",
    "Bamz-Amschend, Hall of Winds": "Bamz-Amschend, Salão dos Ventos",
    "Bamz-Amschend, Passage of Whispers": "Bamz-Amschend, Passagem dos Sussurros",
    "Mournhold, Museum of Artifacts": "Mournhold, Museu dos Artefatos",
    "Sotha Sil, Chamber of Sohleh": "Sotha Sil, Câmara de Sohleh",
    "Sotha Sil, Dome of Kasia": "Sotha Sil, Cúpula de Kasia",
    "Sotha Sil, Dome of Udok": "Sotha Sil, Cúpula de Udok",
    "Sotha Sil, Hall of Delirium": "Sotha Sil, Salão do Delírio",
    "Sotha Sil, Hall of Mileitho": "Sotha Sil, Salão de Mileitho",
    "Sotha Sil, Hall of Sallaemu": "Sotha Sil, Salão de Sallaemu",
    "Sotha Sil, Hall of Theuda": "Sotha Sil, Salão de Theuda",
    "Tureynulal, Bladder of Clovis": "Tureynulal, Bexiga de Clovis",
    "Tureynulal, Eye of Duggan": "Tureynulal, Olho de Duggan",
    "Tureynulal, Eye of Thom Wye": "Tureynulal, Olho de Thom Wye",
    "Vemynal, Hall of Torque": "Vemynal, Salão de Torque",
    "Ghostgate, Tower of Dawn": "Ghostgate, Torre do Amanhecer",
    "Ghostgate, Tower of Dawn Lower Level": "Ghostgate, Torre do Amanhecer, Nível Inferior",
    "Ghostgate, Tower of Dusk": "Ghostgate, Torre do Crepúsculo",
    "Ghostgate, Tower of Dusk Lower Level": "Ghostgate, Torre do Crepúsculo, Nível Inferior",
    "Ashalmawia, Shrine, Sunken Vaults": "Ashalmawia, Santuário, Cofres Afundados",
    "Ashimanu Egg Mine, Queen's Lair": "Ashimanu, Mina de Ovos, Covil da Rainha",
    "Shulk Egg Mine, Queen's Lair": "Shulk, Mina de Ovos, Covil da Rainha",
    "Pudai Egg Mine, Queen's Lair": "Pudai, Mina de Ovos, Covil da Rainha",
}

# lexical atoms: multiword English -> (pt, gender)
ATOMS = {
 "egg mine":("Mina de Ovos","f"),"eggmine":("Mina de Ovos","f"),
 "ancestral tomb":("Tumba Ancestral","f"),
 "lower levels":("Níveis Inferiores","m"),"upper levels":("Níveis Superiores","m"),
 "lower level":("Nível Inferior","m"),"upper level":("Nível Superior","m"),
 "bottom level":("Nível de Fundo","m"),"top level":("Nível Superior","m"),
 "lower tower":("Torre Inferior","f"),"upper tower":("Torre Superior","f"),
 "upper hall":("Salão Superior","m"),"great hall":("Grande Salão","m"),
 "lower waistworks":("Obras Inferiores da Cintura","f"),"upper waistworks":("Obras Superiores da Cintura","f"),
 "waistworks":("Obras da Cintura","f"),"underworks":("Subterrâneos","m"),
 "guard quarters":("Aposentos da Guarda","m"),"guards' quarters":("Aposentos dos Guardas","m"),
 "private quarters":("Aposentos Privados","m"),"general quarters":("Aposentos do General","m"),
 "living quarters":("Aposentos de Moradia","m"),"slave quarters":("Aposentos dos Escravos","m"),
 "canon quarters":("Aposentos do Cônego","m"),
 "council house":("Casa do Conselho","f"),"council hall":("Salão do Conselho","m"),
 "council chambers":("Câmaras do Conselho","f"),"council manor":("Mansão do Conselho","f"),
 "cave dwelling":("Moradia em Caverna","f"),
 "guard tower":("Torre da Guarda","f"),"watch tower":("Torre de Vigia","f"),
 "tradehouse":("Casa de Comércio","f"),"cornerclub":("Clube de Esquina","m"),
 "smuggler den":("Covil de Contrabandista","m"),"storage shack":("Cabana de Depósito","f"),
 "tower shack":("Cabana da Torre","f"),"tower dungeon":("Masmorra da Torre","f"),
 "tower guardpost":("Posto de Guarda da Torre","m"),"tower entry":("Entrada da Torre","f"),
 "tower services":("Serviços da Torre","m"),"holding cells":("Celas de Detenção","f"),
 "plot and plaster":("Terreno e Gesso","m"),"census and excise warehouse":("Armazém do Censo e da Alfândega","m"),
 "mining company office":("Escritório da Companhia de Mineração","m"),
 "royal palace":("Palácio Real","m"),"secret library":("Biblioteca Secreta","f"),
 "hall of justice":("Salão da Justiça","m"),"hall of wisdom":("Salão da Sabedoria","m"),
 "guild of fighters":("Guilda dos Lutadores","f"),"fighter's guild":("Guilda dos Lutadores","f"),
 "guild of mages":("Guilda dos Magos","f"),"mage's guild":("Guilda dos Magos","f"),
 "morag tong guild":("Guilda Morag Tong","f"),
 "fighters quarters":("Aposentos dos Lutadores","m"),
 "arena fighters quarters":("Aposentos dos Lutadores da Arena","m"),
 "arena hidden area":("Área Oculta da Arena","f"),
 "arena underworks":("Subterrâneos da Arena","m"),"arena storage":("Depósito da Arena","m"),
 "brewers and fishmongers hall":("Salão dos Cervejeiros e Peixeiros","m"),
 "farmers and laborers hall":("Salão dos Fazendeiros e Trabalhadores","m"),
 "tailors and dyers hall":("Salão dos Alfaiates e Tintureiros","m"),
 "tanners and miners hall":("Salão dos Curtidores e Mineiros","m"),
 "craftsmen's hall":("Salão dos Artesãos","m"),
 "glassworker's hall":("Salão do Vidreiro","m"),"potter's hall":("Salão do Oleiro","m"),
 "wise woman's yurt":("Iurte da Mulher Sábia","f"),"queen's lair":("Covil da Rainha","m"),
 "canal north-one":("Canal Norte-Um","m"),"canal north-two":("Canal Norte-Dois","m"),"canal north-three":("Canal Norte-Três","m"),
 "canal south-one":("Canal Sul-Um","m"),"canal south-two":("Canal Sul-Dois","m"),"canal south-three":("Canal Sul-Três","m"),
 "waist north-one":("Cintura Norte-Um","f"),"waist north-two":("Cintura Norte-Dois","f"),
 "waist south-one":("Cintura Sul-Um","f"),"waist south-two":("Cintura Sul-Dois","f"),
 "upper north-one":("Superior Norte-Um","m"),"upper north-two":("Superior Norte-Dois","m"),
 "upper south-one":("Superior Sul-Um","m"),"upper south-two":("Superior Sul-Dois","m"),
}
ATOM_MAX=max(len(k.split()) for k in ATOMS)

ADJ = {
 "abandoned":("Abandonado","Abandonada"),"ancient":("Antigo","Antiga"),"derelict":("Destroçado","Destroçada"),
 "deserted":("Deserto","Deserta"),"desolate":("Desolado","Desolada"),"neglected":("Negligenciado","Negligenciada"),
 "obscure":("Obscuro","Obscura"),"lonely":("Solitário","Solitária"),"lonesome":("Isolado","Isolada"),
 "lost":("Perdido","Perdida"),"remote":("Remoto","Remota"),"shunned":("Evitado","Evitada"),
 "strange":("Estranho","Estranha"),"unexplored":("Inexplorado","Inexplorada"),
 "uncharted":("Não Mapeado","Não Mapeada"),"unchartered":("Não Cartografado","Não Cartografada"),
 "unmarked":("Não Marcado","Não Marcada"),"unknown":("Desconhecido","Desconhecida"),
 "small":("Pequeno","Pequena"),"big":("Grande","Grande"),"great":("Grande","Grande"),"old":("Antigo","Antiga"),
 "secret":("Secreto","Secreta"),"sunken":("Afundado","Afundada"),"forgotten":("Esquecido","Esquecida"),
 "flooded":("Inundado","Inundada"),"vacant":("Vazio","Vazia"),"hidden":("Oculto","Oculta"),
 "inner":("Interno","Interna"),"outer":("Externo","Externa"),"upper":("Superior","Superior"),
 "lower":("Inferior","Inferior"),"right":("Direito","Direita"),"left":("Esquerdo","Esquerda"),
 "central":("Central","Central"),"eastern":("Oriental","Oriental"),"western":("Ocidental","Ocidental"),
 "northern":("Norte","Norte"),"southern":("Sul","Sul"),"northeastern":("Nordeste","Nordeste"),
 "grand":("Grande","Grande"),"royal":("Real","Real"),"general":("Geral","Geral"),"private":("Privado","Privada"),
 "fair":("Justo","Justa"),"deep":("Profundo","Profunda"),"divine":("Divino","Divina"),
}

GENDER = {n:"f" for n in "house tomb yurt tower manor shack mine cabin guild grotto plantation storage wing cave cavern chamber dwelling plaza prison entrance inn keep arena cell dome facility village library dungeon glacier legion ministry ruin wall woman area arrow company passage truth academy antechamber citadel city crypt fortress garrison hollow infirmary music shop song stair sister".split()}
GENDER.update({k:"m" for k in "camp shipwreck shrine hall temple quarters barrow palace lair council castle fort quarter sewers empire barracks basement bedrooms vault building courtyard district eye office ring storehouse stronghold battlefield bazaar cult den depot haven hole interior lighthouse market mount ore outpost pattern room throne garden onyx".split()})
ATOMS["shaft"]=("Poço","m")
ADJ["foreign"]=("Estrangeiro","Estrangeira")
GENDER.update({"guard":"f","mining":"f","curio":"f","farmhouse":"f"})
ATOMS.update({
 "slave market":("Mercado de Escravos","m"),
 "barracks and armory":("Quartel e Arsenal","m"),
 "training academy":("Academia de Treinamento","f"),
 "services tower":("Torre de Serviços","f"),
 "fine alchemist":("Alquimista Fino","m"),
})

WORD = {
 "house":"Casa","houses":"Casas","tomb":"Tumba","tombs":"Tumbas","camp":"Acampamento","camps":"Acampamentos",
 "shipwreck":"Naufrágio","shipwrecks":"Naufrágios","yurt":"Iurte","yurts":"Iurtes","tower":"Torre","towers":"Torres",
 "shrine":"Santuário","manor":"Mansão","shack":"Cabana","hall":"Salão","halls":"Salões","mine":"Mina","mines":"Minas",
 "temple":"Templo","cabin":"Cabana","guard":"Guarda","guards":"Guardas","quarters":"Aposentos","barrow":"Túmulo",
 "canal":"Canal","guild":"Guilda","rock":"Rocha","grotto":"Gruta","palace":"Palácio","underworks":"Subterrâneos",
 "lair":"Covil","plantation":"Plantação","sewers":"Esgotos","sewer":"Esgoto","storage":"Depósito","wing":"Ala",
 "cave":"Caverna","cavern":"Caverna","caverns":"Cavernas","caves":"Cavernas","council":"Conselho","east":"Leste",
 "north":"Norte","south":"Sul","west":"Oeste","castle":"Castelo","chambers":"Câmaras","chamber":"Câmara",
 "dwelling":"Moradia","plaza":"Praça","prison":"Prisão","entrance":"Entrada","fort":"Forte","inn":"Estalagem",
 "keep":"Torre de Menagem","quarter":"Bairro","slave":"Escravo","slaves":"Escravos","arena":"Arena","cells":"Celas",
 "cell":"Cela","dome":"Cúpula","facility":"Instalação","village":"Vila","warehouse":"Armazém","barracks":"Quartel",
 "basement":"Porão","bedrooms":"Quartos","bedroom":"Quarto","dungeon":"Masmorra","empire":"Império","glacier":"Geleira",
 "legion":"Legião","library":"Biblioteca","mining":"Mineração","ministry":"Ministério","prelude":"Prelúdio","ruin":"Ruína",
 "ruins":"Ruínas","services":"Serviços","vault":"Cofre","vaults":"Cofres","wall":"Muralha","walls":"Muralhas",
 "wise":"Sábio","woman":"Mulher","area":"Área","armory":"Arsenal","arrow":"Flecha","bottom":"Fundo",
 "building":"Edifício","bldg":"Edifício","company":"Companhia","courtyard":"Pátio","dawn":"Amanhecer","dusk":"Crepúsculo",
 "district":"Distrito","entry":"Entrada","eye":"Olho","justice":"Justiça","museum":"Museu","artifacts":"Artefatos",
 "office":"Escritório","passage":"Passagem","passageway":"Passagem","ring":"Anel","smith":"Ferreiro",
 "storehouse":"Armazém","stronghold":"Fortaleza","top":"Topo","truth":"Verdade","waist":"Cintura","whispers":"Sussurros",
 "academy":"Academia","antechamber":"Antecâmara","armigers":"Armígeros","banquet":"Banquete","basilica":"Basílica",
 "battlefield":"Campo de Batalha","bazaar":"Bazar","bladder":"Bexiga","brewers":"Cervejeiros","catacombs":"Catacumbas",
 "census":"Censo","centrifuge":"Centrífuga","checkpoint":"Posto de Controle","citadel":"Cidadela","city":"Cidade",
 "clutter":"Tralhas","cornerclub":"Clube de Esquina","covenant":"Pacto","crypt":"Cripta","cult":"Culto","curio":"Curiosidade",
 "delirium":"Delírio","den":"Covil","depot":"Depósito","dyers":"Tintureiros","earthly":"Terreno",
 "everything":"Tudo","excise":"Alfândega","farmers":"Fazendeiros","farmhouse":"Fazenda","fast":"Rápido","fine":"Fino",
 "fishmongers":"Peixeiros","fortress":"Fortaleza","galleries":"Galerias","garrison":"Guarnição","gate":"Portão",
 "guardpost":"Posto de Guarda","hand":"Mão","haven":"Refúgio","head":"Cabeça","hearthfire":"Fogo do Lar",
 "hermitage":"Eremitério","hole":"Buraco","hollow":"Cavidade","infirmary":"Enfermaria","interior":"Interior",
 "laborers":"Trabalhadores","lighthouse":"Farol","magic":"Magia","market":"Mercado","miners":"Mineiros","mount":"Monte",
 "music":"Música","nine":"Nove","nord":"Nórdico","one":"Um","two":"Dois","three":"Três","onyx":"Ônix",
 "ordinator":"Ordenador","ore":"Minério","outpost":"Posto Avançado","pattern":"Padrão","pilgrim":"Peregrino",
 "plaster":"Gesso","plot":"Terreno","reception":"Recepção","residential":"Residencial","rest":"Descanso","room":"Sala",
 "shipping":"Transporte","shop":"Loja","smuggler":"Contrabandista","song":"Canção","stair":"Escada","tailors":"Alfaiates",
 "tanners":"Curtidores","tears":"Lágrimas","test":"Teste","throne":"Trono","toes":"Dedos","training":"Treinamento",
 "wails":"Lamentos","watch":"Vigia","white":"Branco","winds":"Ventos","wisdom":"Sabedoria",
 "governor":"Governador","queen":"Rainha","slavemaster":"Senhor de Escravos","of":"de","and":"e","alchemist":"Alquimista",
 "north-one":"Norte-Um","north-two":"Norte-Dois","north-three":"Norte-Três",
 "south-one":"Sul-Um","south-two":"Sul-Dois","south-three":"Sul-Três",
 "canyon":"Cânion","torque":"Torque","band":"Bando",
}
SKIP = {"the","an","a"}

def cap_like(src,dst): return (dst[:1].upper()+dst[1:]) if src[:1].isupper() else dst

def de_article(g):
    return {"f":"da","m":"do"}.get(g,"de")

def tokenize(seg):
    toks=seg.split()
    units=[]  # dict kind N/A/P/OF/AND/ART
    i=0
    while i<len(toks):
        matched=False
        for L in range(min(ATOM_MAX,len(toks)-i),0,-1):
            ph=" ".join(toks[i:i+L]).lower()
            if ph in ATOMS:
                pt,g=ATOMS[ph]; units.append({"kind":"N","pt":pt,"g":g}); i+=L; matched=True; break
        if matched: continue
        t=toks[i]; lw=t.lower()
        if lw in SKIP: units.append({"kind":"ART"}); i+=1; continue
        if lw=="of": units.append({"kind":"OF"}); i+=1; continue
        if lw=="and": units.append({"kind":"AND"}); i+=1; continue
        if lw in ADJ: units.append({"kind":"A","pt":ADJ[lw]}); i+=1; continue
        if lw in WORD: units.append({"kind":"N","pt":WORD[lw],"g":GENDER.get(lw,"m")}); i+=1; continue
        units.append({"kind":"P","pt":t}); i+=1
    return units

def compose(seg):
    units=tokenize(seg)
    groups=[]; pend_adj=[]
    for u in units:
        if u["kind"]=="A": pend_adj.append(u["pt"])
        elif u["kind"] in ("N","P"):
            groups.append({"pt":u["pt"],"g":u.get("g","m"),"kind":u["kind"],"adjs":pend_adj}); pend_adj=[]
        elif u["kind"]=="AND":
            groups.append({"conj":"e"})
        elif u["kind"]=="OF":
            pass
    if pend_adj and groups and "pt" in groups[-1]:
        groups[-1]["adjs"].extend(pend_adj)
    ng=[g for g in groups if "pt" in g]
    if not ng:
        return " ".join(WORD.get(t.lower(),t) for t in seg.split())
    if all(g["kind"]=="P" for g in ng):
        return seg
    # merge adjacent proper-noun groups into a single modifier
    merged=[]
    for g in ng:
        if merged and g["kind"]=="P" and merged[-1]["kind"]=="P" and not g["adjs"] and not merged[-1]["adjs"]:
            merged[-1]["pt"]=merged[-1]["pt"]+" "+g["pt"]
        else:
            merged.append(dict(g))
    ng=merged
    def gtext(g):
        t=g["pt"]
        for a in g["adjs"]:
            t=t+" "+ (a[0] if g["g"]=="m" else a[1])
        return t
    head=ng[-1]; res=gtext(head)
    for g in reversed(ng[:-1]):
        conn="de" if g["kind"]=="P" else de_article(g["g"])
        res=res+" "+conn+" "+gtext(g)
    return res

def seg_translate(seg):
    seg=seg.strip()
    if seg in OVERRIDE: return OVERRIDE[seg]
    if seg.lower() in ATOMS: return ATOMS[seg.lower()][0]
    m=re.match(r"^(.*\S)(?:'s|s'|')\s+(.+)$", seg)
    if m:
        name,desc=m.group(1),m.group(2)
        d=compose(desc); n=compose(name)
        return f"{d} de {n}"
    toks=seg.split(); first=toks[0].lower()
    if first in ("fort","mount","castle") and len(toks)>1:
        headpt={"fort":"Forte","mount":"Monte","castle":"Castelo"}[first]
        return headpt+" "+compose(" ".join(toks[1:]))
    if first in ("st.","st","saint") and len(toks)>1:
        saint="São "+toks[1]
        rest=" ".join(toks[2:])
        r=compose(rest) if rest else ""
        return (r+" de "+saint).strip() if r else saint
    return compose(seg)

def contract(s):
    reps=[(" de o "," do "),(" de a "," da "),(" de os "," dos "),(" de as "," das "),
          (" de um "," dum "),(" de uma "," duma "),("  "," ")]
    for a,b in reps:
        while a in s: s=s.replace(a,b)
    return s.strip()

def translate(name):
    if name in OVERRIDE: return OVERRIDE[name]
    parts=re.split(r'(, |: )', name)
    out=[p if p in (", ",": ") else seg_translate(p) for p in parts]
    return contract("".join(out))

mapping={n: translate(n) for n in survivors}
dups={k:v for k,v in Counter(mapping.values()).items() if v>1}
json.dump(mapping, open(os.path.join(BASE,"cell_translations.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=0)
with open(os.path.join(BASE,"cell_map_report.txt"),"w",encoding="utf-8") as f:
    for n in survivors: f.write(f"{n}\t=>\t{mapping[n]}\n")
print("mapped:",len(mapping),"internal dups:",len(dups))
for k in list(dups)[:30]: print("  DUP",repr(k),[o for o in mapping if mapping[o]==k])
