import struct as S,zlib,hashlib
u16=lambda v:S.pack('<H',v);u32=lambda v:S.pack('<I',v&0xffffffff)
def uleb(v):
    o=b''
    while True:
        b=v&127;v>>=7
        o+=bytes([b|(128 if v else 0)])
        if not v:return o
P='Lid/kaskelas/app/';ME=P+'MainActivity;';JB=P+'Jembatan;';PG=P+'Pengingat;';PM=P+'Pemilih;'
def L(x):return 'L'+x+';'
AC=L('android/app/Activity');WV=L('android/webkit/WebView');WS=L('android/webkit/WebSettings');WC=L('android/webkit/WebViewClient')
JI=L('android/webkit/JavascriptInterface');BU=L('android/os/Bundle');VI=L('android/view/View');CX=L('android/content/Context')
IT=L('android/content/Intent');BR=L('android/content/BroadcastReceiver');PI=L('android/app/PendingIntent');AM=L('android/app/AlarmManager')
NM=L('android/app/NotificationManager');NC=L('android/app/NotificationChannel');NB=L('android/app/Notification$Builder');NO=L('android/app/Notification');IC=L('android/graphics/drawable/Icon')
ST=L('java/lang/String');CS=L('java/lang/CharSequence');OB=L('java/lang/Object');CL=L('java/lang/Class');AS='['+ST
URL='file:///android_asset/index.html'
# instruksi: (nama, argumen)
def m(c,n,r,*p):return ('M',c,n,r,p)
CTX=('F',JB,'ctx',CX)
# pemilih file
CR=L('android/webkit/WebChromeClient');VC=L('android/webkit/ValueCallback');FP=L('android/webkit/WebChromeClient$FileChooserParams')
ACT=('F',PM,'act',ME);CB=('F',ME,'cb',VC);ISI=('F',ME,'isi',L('java/lang/String'))
CRS=L('android/content/ContentResolver');URI=L('android/net/Uri');OS=L('java/io/OutputStream');TO=L('android/widget/Toast');B64=L('android/util/Base64')
def label(n):return ('label',n)
def jika_beda(a,b,n):return ('lompat',b<<12|a<<8|0x33,n)
def jika_kosong(a,n):return ('lompat',a<<8|0x38,n)
def inv(kind,meth,*r):return ('inv',{'virtual':0x6e,'super':0x6f,'direct':0x70,'static':0x71}[kind],meth,r)
def s(reg,v):return ('str',reg,v)
def new(reg,t):return ('typ',0x22,reg,t)
def cls(reg,t):return ('typ',0x1c,reg,t)
def cast(reg,t):return ('typ',0x1f,reg,t)
def res(reg):return ('raw',[reg<<8|0x0c])
def c4(reg,v):return ('raw',[(v<<12)|(reg<<8)|0x12])
def flags(reg):return ('raw',[reg<<8|0x15,0x0c00])
RET=('raw',[0x0e])
def iget(a,b,f=CTX):return ('fld',0x54,a,b,f)
def iput(a,b,f=CTX):return ('fld',0x5b,a,b,f)
def ifnull(reg,lompat):return ('raw',[reg<<8|0x38,lompat])
def terima(*r):return ('inv',0x72,m(VC,'onReceiveValue','V',OB),r)

niat=m(JB,'niat',IT,ST,ST)
getB=m(PI,'getBroadcast',PI,CX,'I',IT,'I')
gss=m(CX,'getSystemService',OB,ST)
intentInit=m(IT,'<init>','V',CX,CL)
classes=[
 (ME,AC,[CB,ISI],[
  (m(ME,'<init>','V'),0x10001,True,False,1,1,1,[inv('direct',m(AC,'<init>','V'),0),RET]),
  (m(ME,'onCreate','V',BU),1,False,False,8,2,3,[
    inv('super',m(AC,'onCreate','V',BU),6,7),
    new(0,WV),inv('direct',m(WV,'<init>','V',CX),0,6),
    inv('virtual',m(WV,'getSettings',WS),0),res(1),c4(2,1),
    inv('virtual',m(WS,'setJavaScriptEnabled','V','Z'),1,2),inv('virtual',m(WS,'setDomStorageEnabled','V','Z'),1,2),
    new(3,WC),inv('direct',m(WC,'<init>','V'),3),inv('virtual',m(WV,'setWebViewClient','V',WC),0,3),
    new(3,PM),inv('direct',m(PM,'<init>','V',ME),3,6),inv('virtual',m(WV,'setWebChromeClient','V',CR),0,3),
    new(3,JB),inv('direct',m(JB,'<init>','V',CX),3,6),s(4,'Android'),inv('virtual',m(WV,'addJavascriptInterface','V',OB,ST),0,3,4),
    s(2,URL),inv('virtual',m(WV,'loadUrl','V',ST),0,2),inv('virtual',m(AC,'setContentView','V',VI),6,0),
    c4(1,1),('arr',2,1,AS),c4(3,0),s(4,'android.permission.POST_NOTIFICATIONS'),('raw',[4<<8|0x4d,2|3<<8]),
    inv('virtual',m(AC,'requestPermissions','V',AS,'I'),6,2,1),RET]),
  (m(ME,'onActivityResult','V','I','I',IT),4,False,False,8,4,3,[
    c4(0,2),jika_beda(5,0,'pilih'),
    c4(0,15),jika_beda(6,0,'usai'),jika_kosong(7,'usai'),iget(0,4,ISI),jika_kosong(0,'usai'),
    inv('virtual',m(AC,'getContentResolver',CRS),4),res(1),
    inv('virtual',m(IT,'getData',URI),7),res(2),s(3,'wt'),
    inv('virtual',m(CRS,'openOutputStream',OS,URI,ST),1,2,3),res(1),
    c4(3,0),inv('static',m(B64,'decode','[B',ST,'I'),0,3),res(0),
    inv('virtual',m(OS,'write','V','[B'),1,0),inv('virtual',m(OS,'close','V'),1),
    c4(0,0),iput(0,4,ISI),s(1,'Berkas tersimpan'),
    inv('static',m(TO,'makeText',TO,CX,CS,'I'),4,1,0),res(1),inv('virtual',m(TO,'show','V'),1),
    label('usai'),RET,
    label('pilih'),iget(0,4,CB),jika_kosong(0,'kosong'),
    inv('static',m(FP,'parseResult','['+URI,'I',IT),6,7),res(1),
    terima(0,1),c4(1,0),iput(1,4,CB),label('kosong'),RET])]),
 (PM,CR,[ACT],[
  (m(PM,'<init>','V',ME),0x10001,True,False,2,2,1,[inv('direct',m(CR,'<init>','V'),0),iput(1,0,ACT),RET]),
  (m(PM,'onShowFileChooser','Z',WV,VC,FP),1,False,False,7,4,3,[
    iget(0,3,ACT),iget(1,0,CB),ifnull(1,6),c4(2,0),terima(1,2),
    iput(5,0,CB),
    new(1,IT),s(2,'android.intent.action.GET_CONTENT'),inv('direct',m(IT,'<init>','V',ST),1,2),
    s(2,'android.intent.category.OPENABLE'),inv('virtual',m(IT,'addCategory',IT,ST),1,2),
    s(2,'*/*'),inv('virtual',m(IT,'setType',IT,ST),1,2),
    c4(2,1),inv('virtual',m(AC,'startActivityForResult','V',IT,'I'),0,1,2),
    c4(0,1),('raw',[0x0f])])]),
 (JB,OB,[CTX],[
  (m(JB,'simpan','V',ST,ST,ST),1,False,True,7,4,3,[
    iget(0,3),cast(0,ME),iput(6,0,ISI),
    new(1,IT),s(2,'android.intent.action.CREATE_DOCUMENT'),inv('direct',m(IT,'<init>','V',ST),1,2),
    s(2,'android.intent.category.OPENABLE'),inv('virtual',m(IT,'addCategory',IT,ST),1,2),
    inv('virtual',m(IT,'setType',IT,ST),1,5),
    s(2,'android.intent.extra.TITLE'),inv('virtual',m(IT,'putExtra',IT,ST,ST),1,2,4),
    c4(2,2),inv('virtual',m(AC,'startActivityForResult','V',IT,'I'),0,1,2),RET]),
  (m(JB,'<init>','V',CX),0x10001,True,False,2,2,1,[inv('direct',m(OB,'<init>','V'),0),iput(1,0),RET]),
  (niat,0x2,True,False,6,3,3,[new(0,IT),iget(1,3),cls(2,PG),inv('direct',intentInit,0,1,2),
    s(1,'j'),inv('virtual',m(IT,'putExtra',IT,ST,ST),0,1,4),s(1,'i'),inv('virtual',m(IT,'putExtra',IT,ST,ST),0,1,5),('raw',[0x11])]),
  (m(JB,'tes','V',ST,ST),1,False,True,5,3,3,[inv('direct',niat,2,3,4),res(0),iget(1,2),inv('virtual',m(CX,'sendBroadcast','V',IT),1,0),RET]),
  (m(JB,'jadwal','V',ST,ST,'J','J'),1,False,True,16,7,7,[
    inv('direct',niat,9,10,11),res(0),iget(1,9),c4(2,1),flags(3),inv('static',getB,1,2,0,3),res(0),
    s(2,'alarm'),inv('virtual',gss,1,2),res(2),cast(2,AM),c4(3,0),
    ('raw',[(12<<12)|(4<<8)|0x04,(14<<12)|(6<<8)|0x04,(0<<12)|(8<<8)|0x07]),
    ('range',0x74,m(AM,'setInexactRepeating','V','I','J','J',PI),2,7),RET]),
  (m(JB,'batal','V'),1,False,True,5,1,4,[
    s(0,''),inv('direct',niat,4,0,0),res(0),iget(1,4),c4(2,1),flags(3),inv('static',getB,1,2,0,3),res(0),
    s(2,'alarm'),inv('virtual',gss,1,2),res(1),cast(1,AM),inv('virtual',m(AM,'cancel','V',PI),1,0),RET])]),
 (PG,BR,[],[
  (m(PG,'<init>','V'),0x10001,True,False,1,1,1,[inv('direct',m(BR,'<init>','V'),0),RET]),
  (m(PG,'onReceive','V',CX,IT),1,False,False,9,3,4,[
    s(0,'notification'),inv('virtual',gss,7,0),res(0),cast(0,NM),
    new(1,NC),s(2,'kas'),s(3,'Pengingat kas'),c4(4,3),inv('direct',m(NC,'<init>','V',ST,CS,'I'),1,2,3,4),
    inv('virtual',m(NM,'createNotificationChannel','V',NC),0,1),
    new(1,NB),inv('direct',m(NB,'<init>','V',CX,ST),1,7,2),
    ('raw',[3<<8|0x14,0x0001,0x7f01]),inv('virtual',m(NB,'setSmallIcon',NB,'I'),1,3),
    ('raw',[4<<8|0x14,0x0000,0x7f01]),inv('static',m(IC,'createWithResource',IC,CX,'I'),7,4),res(3),inv('virtual',m(NB,'setLargeIcon',NB,IC),1,3),
    s(3,'j'),inv('virtual',m(IT,'getStringExtra',ST,ST),8,3),res(3),inv('virtual',m(NB,'setContentTitle',NB,CS),1,3),
    s(3,'i'),inv('virtual',m(IT,'getStringExtra',ST,ST),8,3),res(3),inv('virtual',m(NB,'setContentText',NB,CS),1,3),
    c4(3,1),inv('virtual',m(NB,'setAutoCancel',NB,'Z'),1,3),
    new(3,IT),cls(4,ME),inv('direct',intentInit,3,7,4),c4(4,0),flags(5),
    inv('static',m(PI,'getActivity',PI,CX,'I',IT,'I'),7,4,3,5),res(3),inv('virtual',m(NB,'setContentIntent',NB,PI),1,3),
    inv('virtual',m(NB,'build',NO),1),res(1),c4(3,1),inv('virtual',m(NM,'notify','V','I',NO),0,3,1),RET])]),
]
def build():
    meths=set();strs=set();types={JI};flds={CTX,ACT,CB,ISI}
    for c,sup,f,ms in classes:
        types|={c,sup}
        for md,*_,ins in ms:
            meths.add(md)
            for i in ins:
                if i[0]=='inv':meths.add(i[2])
                elif i[0]=='range':meths.add(i[2])
                elif i[0]=='str':strs.add(i[2])
                elif i[0] in('typ','arr'):types.add(i[3])
    for _,c,n,r,p in meths:types|={c,r,*p};strs.add(n)
    for _,c,n,t in flds:types|={c,t};strs.add(n)
    short=lambda r,p:''.join('L' if t[0] in 'L[' else t for t in (r,)+p)
    protos={(x[3],x[4]) for x in meths}
    strs|=types|{short(*q) for q in protos}
    strs=sorted(strs);si={v:i for i,v in enumerate(strs)}
    types=sorted(types,key=si.get);ti={v:i for i,v in enumerate(types)}
    protos=sorted(protos,key=lambda q:(ti[q[0]],[ti[t] for t in q[1]]));pi={v:i for i,v in enumerate(protos)}
    meths=sorted(meths,key=lambda x:(ti[x[1]],si[x[2]],pi[(x[3],x[4])]));mi={v:i for i,v in enumerate(meths)}
    flds=sorted(flds,key=lambda x:(ti[x[1]],si[x[2]],ti[x[3]]));fi={v:i for i,v in enumerate(flds)}
    def asm(ins):
        w=[];tanda={};tunda=[]
        for i in ins:
            k=i[0]
            if k=='label':tanda[i[1]]=len(w)
            elif k=='lompat':tunda.append((len(w),i[2]));w+=[i[1],0]
            elif k=='inv':
                _,op,md,r=i
                need=(0 if op==0x71 else 1)+sum(2 if t in 'JD' else 1 for t in md[4])
                assert need==len(r)<=5 and all(x<16 for x in r),md
                q=list(r)+[0]*(5-len(r))
                w+=[(len(r)<<12)|(q[4]<<8)|op,mi[md],q[0]|q[1]<<4|q[2]<<8|q[3]<<12]
            elif k=='range':
                _,op,md,first,n=i
                assert n==1+sum(2 if t in 'JD' else 1 for t in md[4])
                w+=[n<<8|op,mi[md],first]
            elif k=='str':w+=[i[1]<<8|0x1a,si[i[2]]]
            elif k=='typ':w+=[i[2]<<8|i[1],ti[i[3]]]
            elif k=='arr':w+=[i[2]<<12|i[1]<<8|0x23,ti[i[3]]]
            elif k=='fld':w+=[i[3]<<12|i[2]<<8|i[1],fi[i[4]]]
            else:w+=i[1]
        for p,n in tunda:w[p+1]=(tanda[n]-p)&0xffff
        return w
    ns,nt,np_,nf,nm,nc=len(strs),len(types),len(protos),len(flds),len(meths),len(classes)
    off_s=0x70;off_t=off_s+4*ns;off_p=off_t+4*nt;off_f=off_p+12*np_;off_m=off_f+8*nf;off_c=off_m+8*nm;doff=off_c+32*nc
    d=bytearray();mp={}
    at=lambda:doff+len(d)
    def put(kind,b,al=4):
        while al==4 and at()%4:d.append(0)
        o=at();d.extend(b)
        n,first=mp.get(kind,(0,o));mp[kind]=(n+1,first)
        return o
    tl={}
    for r,p in protos:
        if p and p not in tl:tl[p]=put(0x1001,u32(len(p))+b''.join(u16(ti[t]) for t in p))
    codes={}
    for c,sup,f,ms in classes:
        for md,acc,direct,js,regs,ins,outs,body in ms:
            assert ins==1+sum(2 if t in 'JD' else 1 for t in md[4]),md
            w=asm(body)
            codes[md]=put(0x2001,u16(regs)+u16(ins)+u16(outs)+u16(0)+u32(0)+u32(len(w))+b''.join(map(u16,w)))
    so=[put(0x2002,uleb(len(x))+x.encode()+b'\0',1) for x in strs]
    item=put(0x2004,b'\x01'+uleb(ti[JI])+uleb(0),1)
    aset=put(0x1003,u32(1)+u32(item))
    adir={}
    for c,sup,f,ms in classes:
        j=sorted(mi[md] for md,acc,direct,js,*_ in ms if js)
        if j:adir[c]=put(0x2006,u32(0)+u32(0)+u32(len(j))+u32(0)+b''.join(u32(x)+u32(aset) for x in j))
    cd={}
    for c,sup,f,ms in classes:
        def lst(direct):
            out=b'';last=0;sel=sorted((mi[md],acc,codes[md]) for md,acc,dr,*_ in ms if dr==direct)
            for idx,acc,co in sel:out+=uleb(idx-last)+uleb(acc)+uleb(co);last=idx
            return len(sel),out
        nd,bd=lst(True);nv,bv=lst(False)
        cd[c]=put(0x2000,uleb(0)+uleb(len(f))+uleb(nd)+uleb(nv)+b''.join(uleb(fi[x]-(fi[y] if y else 0))+uleb(1 if x[1]==ME else 2) for y,x in zip([None]+sorted(f,key=fi.get),sorted(f,key=fi.get)))+bd+bv,1)
    while at()%4:d.append(0)
    om=at()
    items=[(0,1,0),(1,ns,off_s),(2,nt,off_t),(3,np_,off_p),(4,nf,off_f),(5,nm,off_m),(6,nc,off_c)]+sorted([(k,n,o) for k,(n,o) in mp.items()]+[(0x1000,1,om)],key=lambda x:x[2])
    d.extend(u32(len(items))+b''.join(u16(k)+u16(0)+u32(n)+u32(o) for k,n,o in items))
    ids=b''.join(map(u32,so))+b''.join(u32(si[t]) for t in types)
    ids+=b''.join(u32(si[short(r,p)])+u32(ti[r])+u32(tl.get(p,0)) for r,p in protos)
    ids+=b''.join(u16(ti[c])+u16(ti[t])+u32(si[n]) for _,c,n,t in flds)
    ids+=b''.join(u16(ti[x[1]])+u16(pi[(x[3],x[4])])+u32(si[x[2]]) for x in meths)
    for c,sup,f,ms in classes:ids+=u32(ti[c])+u32(1)+u32(ti[sup])+u32(0)+u32(-1)+u32(adir.get(c,0))+u32(cd[c])+u32(0)
    size=doff+len(d)
    h=b''.join(map(u32,[size,0x70,0x12345678,0,0,om,ns,off_s,nt,off_t,np_,off_p,nf,off_f,nm,off_m,nc,off_c,len(d),doff]))
    rest=h+ids+bytes(d);sha=hashlib.sha1(rest).digest()
    out=b'dex\n035\0'+u32(zlib.adler32(sha+rest))+sha+rest
    assert len(out)==size
    return out
