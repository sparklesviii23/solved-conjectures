"""Run the archived staggered LP with all writes redirected into this milestone."""

from copy import deepcopy
from pathlib import Path
import sys

from normal_faces import faces, fit_faces

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parents[1] / "qutrit-star-joint-0715"
sys.path.insert(0, str(PRIOR))


def verify_both_normals(data, band_checker):
    import pinching

    archived = pinching.face_list
    candidate = deepcopy(data)
    candidate["normal"] = False
    assert candidate["pinched"] is True

    def tightened(c1, c2, r1, r2, visibility):
        return archived(c1, c2, r1, r2, visibility) + faces(r1, r2, visibility)

    pinching.face_list = tightened
    try:
        return band_checker.verify_profile(candidate)
    finally:
        pinching.face_list = archived


if __name__ == "__main__":
    from contextlib import contextmanager
    from bands import normal_sampling, refit

    refit.HERE = HERE
    sys.argv.extend(("--output", str(HERE / "cert")))
    if "--both-normals" in sys.argv:
        sys.argv.remove("--both-normals")
        assert "--pinched" in sys.argv and "--fit-normal" in sys.argv
        normal_sampling.add_normal_faces = fit_faces
        prior_inherited = refit.inherited

        @contextmanager
        def inherited():
            with prior_inherited() as archive:
                from bands import band_checker
                original = band_checker.verify_profile

                class ArchivedChecker:
                    verify_profile = staticmethod(original)

                def confirm(data):
                    metrics = verify_both_normals(data, ArchivedChecker)
                    data["both_normals"] = True
                    return metrics

                band_checker.verify_profile = confirm
                try:
                    yield archive
                finally:
                    band_checker.verify_profile = original

        refit.inherited = inherited
    refit.main()
