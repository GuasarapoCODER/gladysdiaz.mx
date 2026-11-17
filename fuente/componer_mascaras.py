import os,sys,re
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
d=sys.argv[1]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
files=sorted(os.listdir(d))
used=set()
for i,f in enumerate(files):
    if f in used: continue
    p=os.path.join(d,f); im=Image.open(p)
    if im.mode in ('L','1') and f.endswith('.png'): continue
    mask=None
    if i+1<len(files) and files[i+1].endswith('.png'):
        m=Image.open(os.path.join(d,files[i+1]))
        if m.mode in ('L','1') and m.size==im.size:
            mask=m.convert('L'); used.add(files[i+1])
    im=im.convert('RGB')
    if mask is not None:
        bg=Image.new('RGB',im.size,'white'); bg.paste(im,(0,0),mask); im=bg
    im.save(os.path.join(out,os.path.splitext(f)[0]+'.jpg'),quality=92)
    print(f, im.size, 'masked' if mask else '')
