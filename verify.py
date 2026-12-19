"""Recompute each finite check with the Python standard library."""
from pathlib import Path
import os
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parent
    env = {k: os.environ[k] for k in ("SystemRoot", "WINDIR") if k in os.environ}
    for name in ("finite", "distances", "periods", "tour"):
        run = subprocess.run(
            [sys.executable, "-I", "-B", "-X", "utf8", "-c",
             "import sys,runpy;sys.path.insert(0,sys.argv[1]);"
             "runpy.run_path(sys.argv[2],run_name='__main__')",
             str(root), str(root/(name+".py"))],
            cwd=root, env=env, check=True, stdout=subprocess.PIPE)
        expected = (root/"outputs"/(name+".txt")).read_bytes()
        if run.stdout.replace(b"\r\n", b"\n") != expected.replace(b"\r\n", b"\n"):
            raise SystemExit("Output changed for "+name)
        print(name, "matched", flush=True)


if __name__ == "__main__":
    main()
