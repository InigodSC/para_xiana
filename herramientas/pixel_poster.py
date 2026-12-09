# Versión en pixel art de un póster, con el mismo marco que los demás (contorno, borde crema y sombra)
import sys
from PIL import Image
def hacer(src,dst,alto=201,colores=48):
    im=Image.open(src).convert('RGB')
    w=round(im.width*alto/im.height)
    p=im.resize((w,alto),Image.LANCZOS).quantize(colores,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGBA')
    W,H=w+6,alto+6
    c=Image.new('RGBA',(W+4,H+4),(0,0,0,0))
    c.paste(Image.new('RGBA',(W,H),(0,0,0,128)),(4,4))
    c.paste(Image.new('RGBA',(W,H),(43,29,54,255)),(0,0))
    c.paste(Image.new('RGBA',(W-2,H-2),(242,234,211,255)),(1,1))
    c.paste(p,(3,3)); c.save(dst); print(dst,c.size)
hacer('poster/honeymoon.png','/mnt/user-data/outputs/images/honeymoon-pixel.png')
hacer('poster/howl.png','/mnt/user-data/outputs/images/castillo-ambulante-pixel.png')
