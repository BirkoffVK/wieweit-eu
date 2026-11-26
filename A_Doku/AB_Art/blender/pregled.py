# kontaktni list: rub (stufen) + podloga s ikonom (erfolge) složeni kao u igri
import sys, os
from PIL import Image
base = os.path.join(os.path.dirname(os.path.abspath(globals().get('__file__', 'x'))), 'render')
def badge(eid, stufe='6-gold'):
    a = Image.open(f'{base}/stufen/{stufe}.png').convert('RGBA'); b = Image.open(f'{base}/erfolge/{eid}.png').convert('RGBA')
    a.alpha_composite(b); return a
def sheet(items, out, S=160, cols=8):
    rows = (len(items) + cols - 1) // cols
    W = Image.new('RGBA', (cols * (S + 8) + 8, rows * (S + 8) + 8), (245, 245, 240, 255))
    for i, im in enumerate(items):
        W.alpha_composite(im.resize((S, S), Image.LANCZOS), (8 + (i % cols) * (S + 8), 8 + (i // cols) * (S + 8)))
    W.convert('RGB').save(out)
