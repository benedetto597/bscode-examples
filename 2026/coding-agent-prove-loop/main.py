import subprocess
import sys
import tempfile
from pathlib import Path


def prove(cmd, fix, tries=3):
    for n in range(tries):
        r = subprocess.run(
            cmd, capture_output=True,
            text=True)
        if r.returncode == 0:
            return True, n + 1
        fix(r.stdout + r.stderr)
    return False, tries


def main():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        target = tmp / "target.py"
        target.write_text("def add(a, b):\n    return a - b\n")
        check = tmp / "check.py"
        check.write_text(
            "from target import add\n"
            "assert add(2, 3) == 5, 'add(2, 3) != 5'\n"
        )

        def fix(log):
            lines = log.strip().splitlines()
            print("error:", lines[-1] if lines else "unknown")
            text = target.read_text().replace("a - b", "a + b")
            target.write_text(text)

        ok, attempts = prove([sys.executable, str(check)], fix)
        print(f"proved={ok} attempts={attempts}")


if __name__ == "__main__":
    main()
