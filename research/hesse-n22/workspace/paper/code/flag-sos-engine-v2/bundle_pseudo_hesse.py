"""Package the exact pseudomoment replay as an isolated, stdlib-only app."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


def main():
    root = Path(__file__).resolve().parent
    target = root / 'verify_pseudo_hesse.pyz'
    with ZipFile(target, 'w') as archive:
        sources = ['pseudo_hesse.py', 'model_v2.py', 'legacy_model.py',
                   'polar_cut.py', 'verify_flag_sos_v2.py', 'primal_certificate_075.json']
        for name in sources + ['__main__.py']:
            data = (root / name).read_bytes() if name != '__main__.py' else b'from pseudo_hesse import main\nmain()\n'
            archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
    print(target)


if __name__ == '__main__':
    main()
