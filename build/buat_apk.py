import struct as S,zlib,hashlib,zipfile,io,datetime as D
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes,serialization as ser
from cryptography.hazmat.primitives.asymmetric import rsa,padding
from cryptography.hazmat.primitives.serialization import pkcs12
u16=lambda v:S.pack('<H',v);u32=lambda v:S.pack('<I',v&0xffffffff)
pad=lambda b:b+b'\0'*(-len(b)%4)
def chunk(t,head,body):return S.pack('<HHI',t,8+len(head),8+len(head)+len(body))+head+body
def pool(strs):
    off=[];d=b''
    for x in strs:
        off.append(len(d));d+=u16(len(x))+x.encode('utf-16le')+b'\0\0'
    d=pad(d);n=len(strs)
    return chunk(1,u32(n)+u32(0)+u32(0)+u32(28+4*n)+u32(0),b''.join(map(u32,off))+d)
# ---- AndroidManifest.xml biner
A={'theme':0x01010000,'label':0x01010001,'icon':0x01010002,'name':0x01010003,'exported':0x01010010,'configChanges':0x0101001f,
'minSdkVersion':0x0101020c,'versionCode':0x0101021b,'versionName':0x0101021c,'windowSoftInputMode':0x0101022b,'targetSdkVersion':0x01010270}
URI='http://schemas.android.com/apk/res/android';PKG='id.kaskelas.app'
tree=('manifest',[('versionCode',20),('versionName','3.9.2'),('package',PKG)],[
 ('uses-sdk',[('minSdkVersion',26),('targetSdkVersion',34)],[]),
 ('uses-permission',[('name','android.permission.INTERNET')],[]),
 ('uses-permission',[('name','android.permission.POST_NOTIFICATIONS')],[]),
 ('application',[('theme',('ref',0x0103000d)),('label','Kas Kelas'),('icon',('ref',0x7f010000))],[
  ('receiver',[('name',PKG+'.Pengingat'),('exported',False)],[]),
  ('activity',[('name',PKG+'.MainActivity'),('exported',True),('configChanges',('flag',0x5a0)),('windowSoftInputMode',('flag',0x10))],[
   ('intent-filter',[],[('action',[('name','android.intent.action.MAIN')],[]),('category',[('name','android.intent.category.LAUNCHER')],[])])])])])
strs=list(A)
def I(x):
    if x not in strs:strs.append(x)
    return strs.index(x)
I('android');I(URI)
def node(n):
    tag,attrs,kids=n;out=b''
    attrs=sorted(attrs,key=lambda a:A.get(a[0],0xffffffff))
    enc=b''
    for k,v in attrs:
        ns=I(URI) if k in A else 0xffffffff;raw=0xffffffff
        if isinstance(v,bool):t,d=0x12,0xffffffff if v else 0
        elif isinstance(v,int):t,d=0x10,v
        elif isinstance(v,str):t,d=3,I(v);raw=d
        else:t,d={'ref':1,'flag':0x11}[v[0]],v[1]
        enc+=u32(ns)+u32(I(k))+u32(raw)+u16(8)+bytes([0,t])+u32(d)
    line=u32(1)+u32(-1)
    out+=chunk(0x102,line,u32(-1)+u32(I(tag))+u16(20)+u16(20)+u16(len(attrs))+u16(0)*3+enc)
    for c in kids:out+=node(c)
    return out+chunk(0x103,line,u32(-1)+u32(I(tag)))
body=node(tree)
ns=u32(I('android'))+u32(I(URI));line=u32(1)+u32(-1)
x=pool(strs)+chunk(0x180,b'',b''.join(u32(v) for v in A.values()))+chunk(0x100,line,ns)+body+chunk(0x101,line,ns)
manifest=chunk(3,b'',x)
# ---- resources.arsc (hanya ikon)
tp=pool(['mipmap']);kp=pool(['icon','notif'])
spec=chunk(0x202,bytes([1,0,0,0])+u32(2),u32(0)*2)
cfg=u32(64)+b'\0'*60
ent=lambda i:u16(8)+u16(0)+u32(i)+u16(8)+bytes([0,3])+u32(i)
typ=chunk(0x201,bytes([1,0,0,0])+u32(2)+u32(8+12+64+8)+cfg,u32(0)+u32(16)+ent(0)+ent(1))
name=PKG.encode('utf-16le').ljust(256,b'\0')
pkg=chunk(0x200,u32(0x7f)+name+u32(288)+u32(1)+u32(288+len(tp))+u32(1)+u32(0),tp+kp+spec+typ)
arsc=chunk(2,u32(1),pool(['res/icon.png','res/notif.png'])+pkg)
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'build'))
if not os.path.exists(os.path.join(ROOT,'kunci-kas-kelas.p12')):sys.exit('Taruh kunci-kas-kelas.p12 di folder utama proyek dulu.')
SANDI=os.environ.get('SANDI_KUNCI') or sys.exit('Isi variabel SANDI_KUNCI dengan sandi kunci.')
from dex import build
dex=build()
# ---- zip dengan penyelarasan 4 byte
files=[('AndroidManifest.xml',manifest,8),('classes.dex',dex,8),('resources.arsc',arsc,0),('res/notif.png',open(os.path.join(ROOT,'src/notif.png'),'rb').read(),0),('res/icon.png',open(os.path.join(ROOT,'src/icon.png'),'rb').read(),0),
('assets/index.html',open(os.path.join(ROOT,'src/index.html'),'rb').read(),8),('assets/app.html',open(os.path.join(ROOT,'src/app.html'),'rb').read(),8)]
z=bytearray();cd=b''
for n,d,m in files:
    n=n.encode();c=d
    if m==8:
        o=zlib.compressobj(9,zlib.DEFLATED,-15);c=o.compress(d)+o.flush()
    extra=b'\0'*((-(len(z)+30+len(n)))%4) if m==0 else b''
    off=len(z);common=u16(20)+u16(0)+u16(m)+u16(0)+u16(0x5b9b)+u32(zlib.crc32(d))+u32(len(c))+u32(len(d))+u16(len(n))
    z+=u32(0x04034b50)+common+u16(len(extra))+n+extra+c
    cd+=u32(0x02014b50)+u16(20)+common+u16(0)*4+u32(0)+u32(off)+n
def eocd(cdoff):return u32(0x06054b50)+u16(0)*2+u16(len(files))*2+u32(len(cd))+u32(cdoff)+u16(0)
# ---- tanda tangan v2
key,cert,_=pkcs12.load_key_and_certificates(open(os.path.join(ROOT,'kunci-kas-kelas.p12'),'rb').read(),SANDI.encode())
lp=lambda b:u32(len(b))+b
parts=[bytes(z),cd,eocd(len(z))];dg=[]
for p in parts:
    for i in range(0,len(p),1<<20):
        c=p[i:i+(1<<20)];dg.append(hashlib.sha256(b'\xa5'+u32(len(c))+c).digest())
top=hashlib.sha256(b'\x5a'+u32(len(dg))+b''.join(dg)).digest()
sd=lp(lp(u32(0x103)+lp(top)))+lp(lp(cert.public_bytes(ser.Encoding.DER)))+lp(b'')
sig=key.sign(sd,padding.PKCS1v15(),hashes.SHA256())
pub=key.public_key().public_bytes(ser.Encoding.DER,ser.PublicFormat.SubjectPublicKeyInfo)
val=lp(lp(lp(sd)+lp(lp(u32(0x103)+lp(sig)))+lp(pub)))
pair=S.pack('<Q',4+len(val))+u32(0x7109871a)+val
sz=S.pack('<Q',len(pair)+8+16)
blk=sz+pair+sz+b'APK Sig Block 42'
open(os.path.join(ROOT,'Kas-Kelas.apk'),'wb').write(bytes(z)+blk+cd+eocd(len(z)+len(blk)))
