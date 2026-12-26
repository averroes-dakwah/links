"""Crop the hero images (paper + Mezquita arches) from the render. Run after tools/bg/render.mjs p,l"""
from PIL import Image
import numpy as np
for k in ['p', 'l']:
    top = np.array(Image.open(f'G:/averroes-links/bg/{k}-top.webp').convert('RGBA'))
    last = int(np.where(top[:, :, 3].max(axis=1) > 8)[0].max())
    im = Image.open(f'G:/averroes-links/tools/bg/pt-{k}.png').convert('RGB')
    crop = im.crop((0, 0, im.width, min(im.height, last + 12)))
    if k == 'l':
        crop = crop.resize((1600, round(crop.height * 1600 / im.width)), Image.LANCZOS)
    crop.save(f'G:/averroes-links/bg/hero-{k}.webp', quality=78, method=6)
    print(k, crop.size)
