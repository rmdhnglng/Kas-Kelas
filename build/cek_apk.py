import struct as S,hashlib,zlib
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
a=open(__import__('sys').argv[1],'rb').read()
e=a.rfind(b'PK\5\6');cdo=S.unpack('<I',a[e+16:e+20])[0];assert a[cdo-16:cdo]==b'APK Sig Block 42'
n=S.unpack('<Q',a[cdo-24:cdo-16])[0];st=cdo-n-8;assert S.unpack('<Q',a[st:st+8])[0]==n
def lp(b):
    l=S.unpack('<I',b[:4])[0];return b[4:4+l],b[4+l:]
v=a[st+20:cdo-24];signer=lp(lp(v)[0])[0];sd,r=lp(signer);sigs,r=lp(r);pub,_=lp(r)
digs,r=lp(sd);certs,_=lp(r);cert=x509.load_der_x509_certificate(lp(certs)[0])
cert.public_key().verify(lp(lp(sigs)[0][4:])[0],sd,padding.PKCS1v15(),hashes.SHA256())
parts=[a[:st],a[cdo:e],a[e:e+16]+S.pack('<I',st)+a[e+20:]];d=[]
for p in parts:
    for i in range(0,len(p),1<<20):
        c=p[i:i+(1<<20)];d.append(hashlib.sha256(b'\xa5'+S.pack('<I',len(c))+c).digest())
assert lp(lp(digs)[0][4:])[0]==hashlib.sha256(b'\x5a'+S.pack('<I',len(d))+b''.join(d)).digest()
print('tanda tangan cocok')
