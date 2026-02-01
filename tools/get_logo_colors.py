from PIL import Image
from collections import Counter
import os
p='static/logo.png'
if not os.path.exists(p):
    print('MISSING')
else:
    img=Image.open(p).convert('RGBA')
    img=img.resize((120,120))
    pixels=[px for px in img.getdata() if px[3]>0]
    cnt=Counter(pixels)
    most=cnt.most_common(6)
    def hexc(c):
        return '#%02x%02x%02x' % (c[0],c[1],c[2])
    for col,count in most:
        print(hexc(col),count)
