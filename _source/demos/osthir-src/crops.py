from PIL import Image
import sys, json
# per original: (top y0,y1), (bottom y0,y1), (shoes y0,y1) as fractions of height
C={1:((.175,.468),(.47,.955),(.935,.995)),
   2:((.17,.50),(.45,.955),(.935,.993)),
   3:((.17,.49),(.44,.955),(.935,.995)),
   4:((.17,.50),(.44,.955),(.935,.995)),
   5:((.178,.47),(.42,.955),(.935,.993)),
   6:((.165,.475),(.42,.955),(.935,.997))}
def box(im,y0,y1):
    W,H=im.size; c=im.crop((0,int(y0*H),W,int(y1*H))); bb=c.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox()
    return c.crop(bb)
def fit(c,w,h,pad):
    s=min((w-2*pad)/c.width,(h-2*pad)/c.height); c=c.resize((max(1,round(c.width*s)),max(1,round(c.height*s))),Image.LANCZOS)
    out=Image.new('RGBA',(w,h),(0,0,0,0)); out.paste(c,((w-c.width)//2,(h-c.height)//2),c); return out
for o,parts in C.items():
    im=Image.open(f'original-look-{o}.webp').convert('RGBA')
    for k,(y0,y1) in zip(('top','bottom','shoes'),parts):
        c=box(im,y0,y1)
        if k=='shoes':
            import numpy as np, scipy.ndimage as nd
            A=np.array(c.getchannel('A'))>40; lab,n=nd.label(nd.binary_closing(A,iterations=2))
            sizes=nd.sum(A,lab,range(1,n+1)); big=sorted(range(1,n+1),key=lambda i:-sizes[i-1])[:2]
            sl=[nd.find_objects((lab==i).astype(int))[0] for i in big]
            sl.sort(key=lambda t:t[1].start); t=sl[-1]  # right-most foot
            pad=6; c=c.crop((max(0,t[1].start-pad),max(0,t[0].start-pad),min(c.width,t[1].stop+pad),min(c.height,t[0].stop+pad)))
            c=c.crop(c.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox())
        fit(c,400,500,26 if k!='shoes' else 30).save(f'/home/claude/rwbuild/img/p{o}-{k}.webp',quality=86,method=6)
