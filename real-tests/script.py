import os
import subprocess
import sys

LOX_BINARY = sys.argv[1].split() if len(sys.argv) > 1 else ["plox"]

currentdir = os.path.dirname(os.path.abspath(__file__))

for lox_file in filter(lambda f: f.endswith(".lox"), sorted(os.listdir(currentdir))):
    print(f"$ {' '.join(LOX_BINARY)} real-tests/{lox_file}")

    result = subprocess.run(
        [*LOX_BINARY, os.path.join(currentdir, lox_file)],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        stdin=subprocess.DEVNULL,
    )

    out = result.stdout.decode().strip()
    print(out)
    print()

    if "ERROR".lower() in out.lower() or "FIN" not in out.splitlines():
        print(" -------- ")
        print("|  ERROR  |")
        print(" -------- ")
        sys.exit(1)

print(" -------- ")
print("| Todo OK |")
print(" -------- ")
