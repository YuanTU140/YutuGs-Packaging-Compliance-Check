from PyInstaller.utils.hooks import collect_submodules
from pathlib import Path
root = Path(__file__).parent
hidden = collect_submodules('PySide6')
a = Analysis(['main.py'], pathex=[str(root)], binaries=[],
             datas=[('assets/yutugs-app-icon.ico', 'assets'),
                    ('assets/yutugs-app-icon.png', 'assets'),
                    ('data/laws/registry.json', 'data/laws'),
                    ('data/rules', 'data/rules')],
             hiddenimports=hidden, hookspath=[], hooksconfig={},
             runtime_hooks=[], excludes=[], noarchive=False)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True,
          name='原图公社包装合规审核', console=False,
          icon=str(root / 'assets' / 'yutugs-app-icon.ico'))
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=True,
               name='原图公社包装合规审核')
