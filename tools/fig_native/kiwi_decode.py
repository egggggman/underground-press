import struct,sys,json
class R:
    def __init__(s,b): s.b=b;s.i=0
    def byte(s): v=s.b[s.i];s.i+=1;return v
    def varuint(s):
        v=0;sh=0
        while True:
            c=s.byte();v|=(c&127)<<sh;sh+=7
            if c<128:return v
    def varint(s):
        v=s.varuint();return ~(v>>1) if v&1 else v>>1
    def string(s):
        j=s.b.index(0,s.i);t=s.b[s.i:j].decode('utf8','replace');s.i=j+1;return t
    def float(s):
        f=s.byte()
        if f==0:return 0.0
        b=f|s.byte()<<8|s.byte()<<16|s.byte()<<24
        b=((b<<23)|(b>>9))&0xffffffff
        return struct.unpack('<f',struct.pack('<I',b))[0]
NAT=['bool','byte','int','uint','float','string','int64','uint64']
def schema(b):
    r=R(b);n=r.varuint();defs=[]
    for _ in range(n):
        name=r.string();kind=r.byte();fc=r.varuint();fl=[]
        for _ in range(fc):
            fn=r.string();t=r.varint();arr=r.byte();val=r.varuint();fl.append(dict(name=fn,type=(NAT[~t] if t<0 else t),arr=bool(arr),val=val))
        defs.append(dict(name=name,kind=['ENUM','STRUCT','MESSAGE'][kind],fields=fl))
    return defs
def rd(r,defs,t):
    if isinstance(t,str):
        return {'bool':lambda:bool(r.byte()),'byte':r.byte,'int':r.varint,'uint':r.varuint,'float':r.float,'string':r.string,'int64':r.varint,'uint64':r.varuint}[t]()
    d=defs[t]
    if d['kind']=='ENUM':
        v=r.varuint();return next((f['name'] for f in d['fields'] if f['val']==v),v)
    if d['kind']=='STRUCT':
        return {f['name']:rdf(r,defs,f) for f in d['fields']}
    o={}
    while True:
        i=r.varuint()
        if i==0:return o
        f=next(f for f in d['fields'] if f['val']==i);o[f['name']]=rdf(r,defs,f)
def rdf(r,defs,f):
    if f['arr']:
        n=r.varuint();return [rd(r,defs,f['type']) for _ in range(n)]
    return rd(r,defs,f['type'])
if __name__=='__main__':
    defs=schema(open('schema.bin','rb').read());print(len(defs),[d['name'] for d in defs][:12])
    root=next(i for i,d in enumerate(defs) if d['name']=='Message')
    r=R(open('data.bin','rb').read());msg=rd(r,defs,root);print(r.i,len(r.b),list(msg))
    json.dump(msg,open('message.json','w'),default=lambda o:o.hex() if isinstance(o,bytes) else str(o))
