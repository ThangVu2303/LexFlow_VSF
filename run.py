"""Run the LexFlow application from the repository root."""

from pathlib import Path
import subprocess
import sys


def main() -> int:
    root = Path(__file__).resolve().parent
    args = sys.argv[1:]
    script = root / "codebase" / "app.py"
    if args == ["benchmark"]:
        script = root / "eval" / "core.py"
        args = []
    elif args and args[0] in {"check", "eval", "score"}:
        script = root / "eval" / "run_eval.py"
        args = ([] if args[0] == "eval" else ["--" + args[0]]) + args[1:]
    else:
        args = []
    try:
        return subprocess.call([sys.executable, "-X", "utf8", str(script), *args], cwd=root)
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(main())
