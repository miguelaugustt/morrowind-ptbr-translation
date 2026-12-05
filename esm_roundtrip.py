import struct, sys, hashlib

def u32(b,o): return struct.unpack_from('<I', b, o)[0]
def p32(v): return struct.pack('<I', v)

class Rec:
    __slots__=('type','flags','hdr1','subs','start','end','data')
    def __init__(s,t,f,h,subs): s.type=t;s.flags=f;s.hdr1=h;s.subs=subs
class Group:
    __slots__=('label','gtype','children','start','end')
    def __init__(s,l,g,c): s.label=l;s.gtype=g;s.children=c

def parse(data):
    n=len(data); pos=0
    def parse_items(pos, limit):
        items=[]
        while pos+16<=limit:
            t=data[pos:pos+4]; size=u32(data,pos+4)
            if t==b'GRUP':
                label=data[pos+8:pos+12]; gtype=u32(data,pos+12)
                cstart=pos+16; cend=cstart+size
                if cend>limit: cend=limit
                children,_=parse_items(cstart,cend)
                items.append(Group(label,gtype,children))
                pos=cend
                continue
            flags=u32(data,pos+8); hdr1=u32(data,pos+12)
            bstart=pos+16; bend=bstart+size
            if bend>limit: bend=limit
            subs=[]; p=bstart
            while p+8<=bend:
                sn=data[p:p+4]; ss=u32(data,p+4); sd=p+8; se=sd+ss
                if se>bend: break
                subs.append([sn,data[sd:se]])
                p=se
            items.append(Rec(t,flags,hdr1,subs))
            pos=bend
        return items,pos
    items,pos=parse_items(0,n)
    return items,pos

def serialize(items):
    out=bytearray()
    for it in items:
        if isinstance(it,Group):
            cbytes=serialize(it.children)
            out+=b'GRUP'+p32(len(cbytes))+it.label+p32(it.gtype)
            out+=cbytes
        else:
            body=bytearray()
            for sn,val in it.subs:
                body+=sn+p32(len(val))+val
            out+=it.type+p32(len(body))+p32(it.flags)+p32(it.hdr1)
            out+=body
    return bytes(out)

def stats(items):
    r=0;g=0;subs=0
    for it in items:
        if isinstance(it,Group):
            g+=1; a,b,c=stats(it.children); r+=a;g+=b;subs+=c
        else:
            r+=1; subs+=len(it.subs)
    return r,g,subs

if __name__=='__main__':
    for f in sys.argv[1:]:
        data=open(f,'rb').read()
        items,pos=parse(data)
        out=serialize(items)
        h_in=hashlib.sha256(data).hexdigest()
        h_out=hashlib.sha256(out).hexdigest()
        r,g,subs=stats(items)
        print(f"{f}")
        print(f"  in_len={len(data)} out_len={len(out)} parsed_to={pos} records={r} groups={g} subrecs={subs}")
        print(f"  IDENTICAL={data==out}  trailing_after_parse={len(data)-pos}")
        if data!=out:
            # find first diff
            m=min(len(data),len(out))
            for i in range(m):
                if data[i]!=out[i]:
                    print("  first diff at",i,data[i-4:i+8].hex(),out[i-4:i+8].hex()); break
            else:
                print("  length differs only; out tail len",len(out)-m,"in tail len",len(data)-m)
