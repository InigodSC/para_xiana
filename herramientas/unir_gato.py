#!/usr/bin/env python3
"""Une los 12 fotogramas de images/frames-gato/NN_*.png (36x34 píxeles cada uno, en orden alfabético)
en images/gato-pixel.png (432x34). Edita un fotograma y vuelve a ejecutarlo."""
import glob, os
from PIL import Image
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'images')
fr = sorted(glob.glob(os.path.join(base, 'frames-gato', '*.png')))
assert len(fr) == 12, len(fr)
hoja = Image.new('RGBA', (36 * 12, 34), (0, 0, 0, 0))
for i, f in enumerate(fr):
    hoja.paste(Image.open(f).convert('RGBA'), (36 * i, 0))
hoja.save(os.path.join(base, 'gato-pixel.png'))
print('ok', hoja.size)
