"""The skill's own commands, run the way an agent runs them: on a page with planted faults and on one without."""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from PIL import Image
from . import ROOT

HERE = Path(__file__).resolve().parent
FAULTS = {
    "use": ["quick hands: Change", "below the first screen: Remove"],
    "play": ["12:00 today\" runs into \"Black city bike", "cut off sideways: \"A very long customer name", "\"Covered line\" lies under",
             "nobody can scroll to it: Remove", "swallowed when pressed quickly, works a moment later: Change", "after a reload the page is as new"]}
FOLDS = ["error: split view failed", 'control on the crease: "Pin boat"', 'control under the clock: "Menu"',
         "no longer on the first screen: Call them in", 'large text on the crease: "Seven boats out"', "under the clock:", "check text enlargement", "the reader loses the place, now open", "typing in Note, now open: the field is gone",
         "chosen or open is nothing, before it was ['North pier']"]
FOLD_ALARMS = ["crease", "enlargement", "clock", "loses", "is gone", "are gone", "lost", "moved", "chosen", "found no field", "error"]
ALARMS = ["quick hands", "runs into", "cut off", "lies under", "nobody can scroll", "swallowed", "error", "could not press", "as new"]


def run(script, *args, code=0):
    done = subprocess.run([sys.executable, "-B", ROOT / "scripts" / script, *map(str, args)], capture_output=True, text=True)
    assert done.returncode == code, (script, args, done.returncode, done.stdout[-600:], done.stderr[-1200:])
    return done.stdout


def check():
    with TemporaryDirectory() as folder, ThreadPoolExecutor(3) as pool:
        out = Path(folder)
        jobs = {(what, page): pool.submit(run, "look.py", what, out / f"{what}-{page}", HERE / f"{page}.html")
                for what in FAULTS for page in ("faulty", "clean")}
        for (what, page), job in jobs.items():
            said = job.result()
            if page == "faulty":
                assert not (missed := [fault for fault in FAULTS[what] if fault not in said]), (what, missed, said)
            else:
                assert not (wrong := [alarm for alarm in ALARMS if alarm in said]), (what, wrong, said)
                assert what == "use" or "a reload keeps what was done" in said, said
            assert len(list((out / f"{what}-{page}").glob("*.png"))) == 2
        mail = out / "email.html"
        mail.write_text((HERE / "fold-clean.html").read_text().replace("<input />", '<input type="email" />'))
        email = pool.submit(run, "fold.py", out / "email.png", mail)
        folds = {page: pool.submit(run, "fold.py", out / f"{page}.png", HERE / f"{page}.html") for page in ("fold-faulty", "fold-clean", "clean")}
        said = folds["fold-faulty"].result()
        assert not (missed := [fault for fault in FOLDS if fault not in said]), (missed, said)
        for said in (folds["fold-clean"].result(), email.result()):
            assert not (wrong := [alarm for alarm in FOLD_ALARMS if alarm in said]) and said.count("\n") == 2, (wrong, said)
            assert "11 pictures" in said, said
        assert "under the clock" not in folds["clean"].result()  # the system keeps this page off the strip
        run("fold.py", out / "folds.png", HERE / "fold-faulty.html", HERE / "fold-clean.html")
        assert Image.open(out / "folds.png").size == (1500, 1290)
        run("look.py", "compare", out / "drafts.png", HERE / "faulty.html", HERE / "clean.html")
        assert Image.open(out / "drafts.png").width > 1200
        run("audit.py", HERE / "clean.html", "--out", out / "clean", "--widths", "320,390,768,1280", "--states")
        run("audit.py", HERE / "faulty.html", "--out", out / "faulty", "--widths", "390", "--states", code=1)
    faces = run("face.py", "dm-sans", "archivo", "big-shoulders", "bricolage-grotesque", "fredoka", "literata", "martian-mono")
    assert faces.count("@font-face") == faces.count("base64,") == 7 and "SIL Open Font License" in faces
    run("face.py", "comic-sans", code=1)
    # studio.py needs Blender, which the test machine does not have.
    compile((ROOT / "scripts/studio.py").read_text(), "studio.py", "exec")
    print("the skill's commands found every planted fault and raised no false alarm")
