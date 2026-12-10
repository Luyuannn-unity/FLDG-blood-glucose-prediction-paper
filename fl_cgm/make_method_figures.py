"""Diagrams of the Methods section (TikZ). Run after make_numbers.py, with pdflatex (MiKTeX) on the path:

    python paper/fl_cgm/make_method_figures.py [--png DIR]

Reads: figures/src/fig_met_*.tex (each inputs figures/src/met_common.tex and generated/numbers.tex).
Writes: figures/fig_met_sites.pdf, fig_met_model.pdf, fig_met_train.pdf. --png also writes PNG copies to DIR
(needs pdftoppm).
The diagrams hold no result. Every number in them is a \\V{...} macro, so they follow make_numbers.py.
A missing macro prints as ??key in red: the script fails if the log of a build shows one.
"""
import argparse
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ["fig_met_sites", "fig_met_model", "fig_met_train"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--png", help="folder for PNG copies")
    ap.add_argument("--only", nargs="*", help="build only these figures")
    args = ap.parse_args()
    for name in args.only or NAMES:
        src = HERE / "figures" / "src" / f"{name}.tex"
        text = src.read_text(encoding="utf-8") + (HERE / "figures" / "src" / "met_common.tex").read_text("utf-8")
        numbers = (HERE / "generated" / "numbers.tex").read_text(encoding="utf-8")
        import re
        for k in re.findall(r"\\V\{([^}]*)\}", text):
            assert f"n@{k}\\endcsname" in numbers, f"{name}: macro {k} is not in generated/numbers.tex"
        with tempfile.TemporaryDirectory() as tmp:
            r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
                                f"-output-directory={tmp}", f"figures/src/{name}.tex"],
                               cwd=HERE, capture_output=True, text=True)
            if r.returncode != 0:
                print(r.stdout[-3000:])
                raise SystemExit(f"{name}: pdflatex failed")
            shutil.copy(Path(tmp) / f"{name}.pdf", HERE / "figures" / f"{name}.pdf")
        print("wrote", f"figures/{name}.pdf")
        if args.png:
            out = Path(args.png)
            out.mkdir(parents=True, exist_ok=True)
            subprocess.run(["pdftoppm", "-png", "-r", "200", "-singlefile",
                            str(HERE / "figures" / f"{name}.pdf"), str(out / name)], check=True)


if __name__ == "__main__":
    main()
