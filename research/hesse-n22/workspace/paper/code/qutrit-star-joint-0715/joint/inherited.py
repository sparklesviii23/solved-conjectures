"""Access the immutable moment-profile replay and its nested coefficient archive."""
from contextlib import contextmanager
from io import BytesIO
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile


@contextmanager
def inherited(archive=None):
    """Expose the inherited replay modules and yield its fixture archive."""
    if archive is None:
        old = Path(__file__).resolve().parents[2] / "qutrit-moment-profile/verify_moment_profile.pyz"
        raw = old.read_bytes()
    else:
        raw = archive.read("prior.pyz")
    with TemporaryDirectory() as directory, ZipFile(BytesIO(raw)) as moment:
        old = Path(directory) / "moment.pyz"
        base = Path(directory) / "base.pyz"
        old.write_bytes(raw)
        with ZipFile(BytesIO(moment.read("prior.pyz"))) as prior:
            base.write_bytes(prior.read("baseline.pyz"))
        paths = [str(old), str(base)]
        # Drop these imports on exit so a second run can load an independent zip.
        before = set(sys.modules)
        sys.path[:0] = paths
        try:
            yield moment
        finally:
            for name in sys.modules.keys() - before:
                filename = getattr(sys.modules[name], "__file__", None)
                if filename and any(filename.startswith(path + "/") for path in paths):
                    sys.modules.pop(name)
            del sys.path[:len(paths)]
