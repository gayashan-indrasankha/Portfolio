"""Run in Blender: blender -b -P build.py -- look traffictwin vatmatch      (quick pictures)
                               blender -b -P build.py -- make traffictwin       (bake and export for the site)"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bpy  # noqa: E402
import kit  # noqa: E402
import scenes  # noqa: E402

args = sys.argv[sys.argv.index('--') + 1:]
OUT = os.environ.get('OUT', HERE)
for name in args[1:]:
    kit.clear()
    s = scenes.SCENES[name](lambda f: os.path.join(HERE, 'screens', f))
    kit.assemble(s)
    if args[0] == 'look':
        for t in [float(x) for x in (os.environ.get('AT') or str(s.still)).split(',')]:
            kit.pose(s, t)
            kit.picture_of(s, os.path.join(OUT, f'{name}-{t:g}.png'))
    if args[0] == 'make':
        kit.ship(s, os.path.join(HERE, '..', 'src', 'assets', 'models', name + '.glb'), OUT)
    print('DONE', name, len(s.body.data.polygons), 'faces,', len(s.movers), 'moving')
