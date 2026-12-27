"""Optional Windows Media Foundation decoder for the exact ARK clip only. NV12 has 400 padded Y rows."""
import ctypes as c,uuid,sys,numpy as np
from pathlib import Path
from PIL import Image,ImageDraw
P=c.c_void_p
U=c.c_uint32
def guid(s):return (c.c_ubyte*16).from_buffer_copy(uuid.UUID(s).bytes_le)
def call(o,i,*a):
 f=c.cast(o,c.POINTER(c.POINTER(P)))[0][i]
 h=c.WINFUNCTYPE(c.c_long,P,*[U if type(j)==int else P for j in a])(f)(o,*a)
 if h<0 and i!=2:raise Exception(i,hex(h&0xffffffff))
def new(fn,*a):
 v=P()
 h=fn(*a,c.byref(v))
 if h<0:raise Exception(hex(h&0xffffffff))
 return v
c.windll.ole32.CoInitialize(None)
mf=c.windll.mfplat
mf.MFStartup(0x20070,0)
r=new(c.windll.mfreadwrite.MFCreateSourceReaderFromURL,str(Path(sys.argv[1]).resolve()),None)
v=0xfffffffc
mt=new(mf.MFCreateMediaType)
call(mt,24,guid('48eba18e-f8c9-4687-bf11-0a74c9f96a8f'),guid('73646976-0000-0010-8000-00aa00389b71'))
call(mt,24,guid('f7e34c9a-42e8-4714-b74b-cb29d72c35e5'),guid('3231564e-0000-0010-8000-00aa00389b71'))
call(r,7,v,None,mt)
ty=P()
call(r,6,v,c.byref(ty))
sz=c.c_uint64()
call(ty,8,guid('1652c33d-d6b2-4012-b834-72030849a37d'),c.byref(sz))
w,h=sz.value>>32,sz.value&0xffffffff
assert (w,h)==(848,392)
Path('raw').mkdir(exist_ok=True)
times=[]
for i in range(3000):
 sm=P();ts=c.c_int64();flags=U()
 call(r,9,v,0,None,c.byref(flags),c.byref(ts),c.byref(sm))
 if flags.value&2:break
 if not sm:continue
 b=P();call(sm,41,c.byref(b))
 a=P();n=U();call(b,3,c.byref(a),None,c.byref(n))
 if n.value!=508800:raise ValueError('Unexpected NV12 pitch. Use the MP4 reader instead.')
 d=np.frombuffer(c.string_at(a,n.value),np.uint8).reshape(-1,w).astype('f')
 y=1.164*(d[:h]-16)
 u,vv=[(d[400:400+h//2,k::2]-128).repeat(2,0).repeat(2,1) for k in range(2)]
 rgb=np.stack([y+1.596*vv,y-.392*u-.813*vv,y+2.017*u],2).clip(0,255).astype('uint8')
 im=Image.fromarray(rgb)
 im.save('raw/%04d.png'%len(times),compress_level=1)
 times.append(ts.value/1e7)
 call(b,4);call(b,2);call(sm,2)
assert len(times)==239
print(len(times),times[:4],times[-1])
