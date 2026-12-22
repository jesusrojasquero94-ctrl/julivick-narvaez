# Prepara fotos, logos e íconos a partir de original/ (se corre una vez)
import sys
from PIL import Image,ImageOps,ImageChops
O=sys.argv[1]+'/';S=sys.argv[2]+'/img/'
for n,k in(('hero','hero'),('about','retrato'),('don-pedro','donpedro'),('tva','tva'),('suzuki','mitsuki')):
    i=ImageOps.exif_transpose(Image.open(O+f'julivick-{n}.jpg')).convert('RGB')
    for w,q in((480,74),(720,74),(min(i.width,960),76)):
        i.resize((w,round(i.height*w/i.width)),Image.LANCZOS).save(S+k+(f'-{w}' if w in(480,720) else '')+'.webp',quality=q,method=6)
    print(k,i.size)
for n in('mavesa','mitsuki','haojin','sansimon','tva','heladoscali'):
    i=Image.open(O+f'brand-{n}.png').convert('RGBA');b=i.getchannel('A').getbbox();i=i.crop(b)
    if i.width>520:i=i.resize((520,round(i.height*520/i.width)),Image.LANCZOS)
    if i.height>240:i=i.resize((round(i.width*240/i.height),240),Image.LANCZOS)
    i.save(S+f'marca-{n}.webp',quality=88,method=6);print(n,i.size)
