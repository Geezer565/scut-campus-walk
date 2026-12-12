"""Draw the three guide maps from the same packed geometry as the tour."""
import gzip
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

site = Path(__file__).resolve().parents[1] / 'docs'
areas = json.loads((site / 'geometry.js').read_text('utf8').split('=', 1)[1].strip().rstrip(';'))
out = site / 'maps'
out.mkdir(exist_ok=True)


def render(name, parts, meta, left, top, width, height):
    updated = site.parent / 'build' / (name + '.json')
    if updated.exists():
        meta = json.loads(updated.read_text('utf8'))
    data = gzip.decompress(b''.join((site / (p+'.bin')).read_bytes() for p in parts))
    # The static objects precede all instanced trees in the vertex buffer.
    count = min(pair[0] for pair in meta['trees'].values())
    vertices = np.frombuffer(data, [('xyz', '<f4', 3), ('rgba', 'u1', 4)], count)
    faces = vertices['xyz'].reshape(-1, 3, 3)
    a, b, c = faces.transpose(1, 2, 0)
    area = abs((b[0]-a[0])*(c[1]-a[1]) - (c[0]-a[0])*(b[1]-a[1]))
    keep = (area > 0.85) & (faces[:, :, 0].max(1) > left) & (faces[:, :, 0].min(1) < left+width)
    keep &= (faces[:, :, 1].max(1) > top-height) & (faces[:, :, 1].min(1) < top)
    idx = np.flatnonzero(keep)
    idx = idx[faces[idx, :, 2].mean(1).argsort(kind='stable')]
    tri = faces[idx]
    colors = vertices['rgba'][::3][idx]
    coords = ((tri[:, :, :2] - [left, top]) * [2, -2]).round().astype('i').reshape(-1, 6)
    base = Image.new('RGB', (width*2, height*2), '#d6e7cf')
    pen = ImageDraw.Draw(base)
    roofs = []
    for pts, (r, g, b, tag), z in zip(coords.tolist(), colors.tolist(), tri[:, :, 2].mean(1)):
        if tag == 1:
            color = '#83c8d3'
        elif tag == 3 or (g > r and g > b and z < 2):
            color = '#afd5ac' if g < 130 else '#d4e7be'
        elif tag == 4:
            color = '#fffef8'
        elif z > 4 and tag != 5:
            roofs.append((pts, '#cc8367' if r > g*1.35 else '#e7b89a' if r > g else '#bbc7bb'))
            continue
        elif r > g*1.5:
            color = '#e89874'
        else:
            color = '#f8f3dc'
        pen.polygon(pts, fill=color)
    for key, (offset, n) in meta['pos'].items():
        if not key.startswith(('tree', 'palm')):
            continue
        trees = np.frombuffer(data, '<f4', n*6, offset).reshape(-1, 6)
        for x, y, _, scale, *_ in trees.tolist():
            u, v, r = (x-left)*2, (top-y)*2, 10*scale
            pen.ellipse((u-r, v-r, u+r, v+r), fill=('#82b99a', '#98c594', '#78b294')[int(x+y) % 3])
    for pts, _ in roofs:
        pen.polygon([v+5 for v in pts], fill='#a6b69d')
    for pts, color in roofs:
        pen.polygon(pts, fill=color)
    boundary = Image.frombytes('L', (1500, 1600), data[meta['mask']:meta['obstacles']])
    mask = boundary.crop(((1600+left)//2, (700+top-height)//2, (1600+left+width)//2, (700+top)//2))
    mask = mask.transpose(Image.Transpose.FLIP_TOP_BOTTOM).resize((width, height))
    campus = base.resize((width, height), Image.Resampling.LANCZOS)
    outside = Image.blend(campus, Image.new('RGB', campus.size, '#edf2e8'), .8)
    Image.composite(campus, outside, mask).save(out / (name + '.webp'), quality=90)


render('wushan', ('campus', 'park'), areas[0], -1100, 2300, 1800, 2800)
render('town', ('town',), areas[1], -600, 1100, 1600, 1600)
render('gzic', ('gzic',), areas[2], -1000, 1200, 1600, 1600)
