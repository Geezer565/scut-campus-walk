"""Refresh site metadata after a rebuild, then generate the single-file offline tour."""
import base64
import json
import re
import shutil
from pathlib import Path

root = Path(__file__).resolve().parents[1]
build = root / 'build'
site = root / 'docs'
build.mkdir(exist_ok=True)
keys = ['wushan', 'town', 'gzic']
chunks = [['campus.bin', 'park.bin'], ['town.bin'], ['gzic.bin']]
metadata = site / 'geometry.js'
areas = json.loads(metadata.read_text('utf8').strip().split('=', 1)[1].rstrip(';')) if metadata.exists() else [None]*3
for i, name in enumerate(keys):
    data = build / (name + '.json')
    if data.exists():
        areas[i] = json.loads(data.read_text('utf8'))
    if not areas[i] or areas[i]['total'] != sum((site / part).stat().st_size for part in chunks[i]):
        raise ValueError(f'Rebuild {name} before packaging')
metadata.write_text('const areas=' + json.dumps(areas, separators=(',', ':')) + ';', 'utf8')
for name in keys[1:]:
    path = build / (name + '-places.json')
    if path.exists():
        (site / (name + '.js')).write_text('const ' + name + 'Places=' + path.read_text('utf8') + ';', 'utf8')
page = re.sub(r'\.(js|css)\?v=\d+', r'.\1', (site / 'index.html').read_text('utf8'))
page = page.replace('<link rel="stylesheet" href="guide.css">', '<style>\n' + (site / 'guide.css').read_text('utf8') + '\n</style>')
crest = 'data:image/png;base64,' + base64.b64encode((site / 'scut.png').read_bytes()).decode()
page = page.replace('scut.png', crest)
for file in ('geometry.js', 'town.js', 'gzic.js', 'scene.js', 'guide.js', 'walk.js'):
    page = page.replace(f'<script src="{file}"></script>', '<script>\n' + (site / file).read_text('utf8') + '\n</script>')
images = {f.stem: 'data:image/webp;base64,' + base64.b64encode(f.read_bytes()).decode() for f in site.glob('*.webp')}
page = re.sub(r'\.webp\?v=\d+', '.webp', page)
page = page.replace('welcome.webp', images.pop('welcome')).replace("name+'.webp'", '(' + json.dumps(images) + ')[name]')
(site / 'views').mkdir(exist_ok=True)
for photo in (site / 'photos').glob('*.jpg'):
    shutil.copyfile(root / 'gallery' / photo.name, site / 'views' / photo.name)
for folder, ext, mime in [('photos', 'jpg', 'jpeg'), ('views', 'jpg', 'jpeg'), ('maps', 'webp', 'webp')]:
    assets = {f.stem: f'data:image/{mime};base64,' + base64.b64encode(f.read_bytes()).decode()
              for f in (site / folder).glob('*.' + ext)}
    page = page.replace(f"'{folder}/'+key+'.{ext}'", '(' + json.dumps(assets) + ')[key]')
models = []
for i, group in enumerate(chunks):
    data = base64.b64encode(b''.join((site / f).read_bytes() for f in group)).decode()
    models.append(f'<script type="application/octet-stream" id="offline{i}">{data}</script>')
(build / 'scut-campus-walk.html').write_text(page.replace('<!--packed-->', ''.join(models)), 'utf8')
