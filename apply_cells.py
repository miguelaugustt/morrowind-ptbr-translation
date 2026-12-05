import struct, sys, os, json, io, shutil, hashlib
BASE=r'C:\Program Files (x86)\Steam\steamapps\common\Morrowind\Data Files'
TR=r'C:\Users\Pichau\AppData\Local\Temp\opencode\morrowind_tr'
sys.path.insert(0,TR)
from esm_roundtrip import parse, serialize

FILES=['Morrowind.esm','Tribunal.esm','Bloodmoon.esm']
STAGE=os.path.join(TR,'stage_cells')
os.makedirs(STAGE,exist_ok=True)
APPLY='--apply' in sys.argv

mapping=json.load(io.open(os.path.join(TR,'cell_translations.json'),encoding='utf-8'))
# sanity: encodable
for k,v in mapping.items():
    if not k: raise SystemExit('empty key')
    v.encode('cp1252'); k.encode('cp1252')

def split_term(val):
    if val.endswith(b'\x00'):
        return val[:-1].decode('cp1252','strict'), True
    return val.decode('cp1252','strict'), False

def mk(new, term):
    b=new.encode('cp1252')
    return b+b'\x00' if term else b

counts={}
changed_cells={}   # newname set actually applied as CELL
used_keys=set()
new_names=set()

def patch(items, fname):
    c={'cell':0,'dnam':0,'anam':0,'scvr':0,'pgrd':0,'npc_dnam':0,'acti':0,'other_dnam_before':0}
    for it in items:
        if it.type==b'CELL':
            # first NAME = cell name
            if it.subs and it.subs[0][0]==b'NAME':
                s,term=split_term(it.subs[0][1])
                if s in mapping and mapping[s]!=s:
                    it.subs[0][1]=mk(mapping[s],term)
                    c['cell']+=1; used_keys.add(s); new_names.add(mapping[s]); changed_cells.setdefault(fname,set()).add(mapping[s])
            # door destination DNAM (reference-level, after FRMR)
            ffr=None
            for i,(sn,val) in enumerate(it.subs):
                if sn==b'FRMR' and ffr is None: ffr=i
                if sn==b'DNAM':
                    if ffr is None: c['other_dnam_before']+=1
                    s,term=split_term(val)
                    if s in mapping and mapping[s]!=s:
                        it.subs[i][1]=mk(mapping[s],term); c['dnam']+=1; used_keys.add(s); new_names.add(mapping[s])
        elif it.type==b'PGRD':
            for i,(sn,val) in enumerate(it.subs):
                if sn==b'NAME':
                    s,term=split_term(val)
                    if s in mapping and mapping[s]!=s:
                        it.subs[i][1]=mk(mapping[s],term); c['pgrd']+=1; used_keys.add(s); new_names.add(mapping[s])
        elif it.type==b'INFO':
            for i,(sn,val) in enumerate(it.subs):
                if sn==b'ANAM':
                    s,term=split_term(val)
                    if s in mapping and mapping[s]!=s:
                        it.subs[i][1]=mk(mapping[s],term); c['anam']+=1; used_keys.add(s); new_names.add(mapping[s])
                elif sn==b'SCVR':
                    if len(val)>=5 and val[0:1].isdigit() and val[1:5]==b'BLX0':
                        try: cell=val[5:].decode('cp1252','strict')
                        except UnicodeDecodeError: continue
                        if cell in mapping and mapping[cell]!=cell:
                            it.subs[i][1]=val[:5]+mapping[cell].encode('cp1252'); c['scvr']+=1; used_keys.add(cell); new_names.add(mapping[cell])
        elif it.type==b'NPC_':
            for i,(sn,val) in enumerate(it.subs):
                if sn==b'DNAM':
                    s,term=split_term(val)
                    if s in mapping and mapping[s]!=s:
                        it.subs[i][1]=mk(mapping[s],term); c['npc_dnam']+=1; used_keys.add(s); new_names.add(mapping[s])
        elif it.type==b'ACTI':
            for i,(sn,val) in enumerate(it.subs):
                if sn==b'FNAM':
                    s,term=split_term(val)
                    if s in mapping and mapping[s]!=s:
                        it.subs[i][1]=mk(mapping[s],term); c['acti']+=1; used_keys.add(s); new_names.add(mapping[s])
    return c

allitems={}
for fn in FILES:
    path=os.path.join(BASE,fn)
    data=open(path,'rb').read()
    items,pos=parse(data)
    if pos!=len(data): raise SystemExit(f'parse incomplete {fn} {pos}/{len(data)}')
    c=patch(items,fn)
    out=serialize(items)
    # round-trip check of output
    items2,pos2=parse(out)
    out2=serialize(items2)
    if out2!=out: raise SystemExit(f'roundtrip mismatch {fn}')
    outpath=os.path.join(STAGE,fn)
    open(outpath,'wb').write(out)
    counts[fn]=c
    allitems[fn]=items2
    print(fn,c,'in',len(data),'out',len(out),'delta',len(out)-len(data))

print('used_keys',len(used_keys),'of',len(mapping))
missing=[k for k in mapping if k not in used_keys]
print('keys never applied:',len(missing),missing[:20])

# reference integrity across union of all files
union_cells=set(); renamed_old=set(mapping.keys()); 
for fn,items in allitems.items():
    for it in items:
        if it.type==b'CELL' and it.subs and it.subs[0][0]==b'NAME':
            union_cells.add(split_term(it.subs[0][1])[0])
# collect references post-patch
bad_refs=[]; old_left=[]
refcount=0
for fn,items in allitems.items():
    for it in items:
        if it.type==b'CELL':
            ffr=None
            for sn,val in it.subs:
                if sn==b'FRMR' and ffr is None: pass
                if sn==b'DNAM':
                    s,_=split_term(val); refcount+=1
                    if s in mapping and mapping[s]!=s: old_left.append((fn,'DNAM',s))
                    if s not in union_cells: bad_refs.append((fn,'DNAM',s))
        elif it.type==b'PGRD':
            for sn,val in it.subs:
                if sn==b'NAME':
                    s,_=split_term(val); refcount+=1
                    if s in mapping and mapping[s]!=s: old_left.append((fn,'PGRD',s))
                    if s not in union_cells: bad_refs.append((fn,'PGRD',s))
        elif it.type==b'NPC_':
            for sn,val in it.subs:
                if sn==b'DNAM':
                    s,_=split_term(val); refcount+=1
                    if s in mapping and mapping[s]!=s: old_left.append((fn,'NPC_DNAM',s))
                    if s not in union_cells: bad_refs.append((fn,'NPC_DNAM',s))
        elif it.type==b'INFO':
            for sn,val in it.subs:
                if sn==b'ANAM':
                    s,_=split_term(val); refcount+=1
                    if s in mapping and mapping[s]!=s: old_left.append((fn,'ANAM',s))
                    if s not in union_cells: bad_refs.append((fn,'ANAM',s))
                elif sn==b'SCVR' and len(val)>=5 and val[0:1].isdigit() and val[1:5]==b'BLX0':
                    try: s=val[5:].decode('cp1252','strict')
                    except UnicodeDecodeError: continue
                    refcount+=1
                    if s in mapping and mapping[s]!=s: old_left.append((fn,'SCVR',s))
                    if s not in union_cells: bad_refs.append((fn,'SCVR',s))
print('refcount',refcount,'union_cells',len(union_cells))
print('OLD REFERENCES LEFT (should be 0):',len(old_left),old_left[:10])
print('BAD REFS (not an existing cell; may be cross-mod/nonexistent):',len(bad_refs))
# show distinct bad refs
seen=set(); shown=0
for fn,t,s in bad_refs:
    if s in seen: continue
    seen.add(s); print('   BAD',fn,t,repr(s)); shown+=1
    if shown>=25: break
print('distinct bad refs:',len(seen))

if APPLY:
    for fn in FILES:
        live=os.path.join(BASE,fn); staged=os.path.join(STAGE,fn)
        tmp=live+'.tmp_new'
        shutil.copyfile(staged,tmp)
        os.replace(tmp,live)
    print('APPLIED to live')
    for fn in FILES:
        p=os.path.join(BASE,fn)
        print(fn,hashlib.sha256(open(p,'rb').read()).hexdigest().upper())
