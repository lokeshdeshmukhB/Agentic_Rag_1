import subprocess

try:
    result = subprocess.run(
        ["git", "push", "-u", "origin", "master", "--force"], 
        capture_output=True, 
        text=True
    )
    with open("git_output.txt", "w", encoding="utf-8") as f:
        f.write("=== STDOUT ===\n")
        f.write(result.stdout)
        f.write("\n=== STDERR ===\n")
        f.write(result.stderr)
        f.write(f"\n=== EXIT CODE: {result.returncode} ===\n")
    print("DONE writing to git_output.txt")
except Exception as e:
    with open("git_output.txt", "w", encoding="utf-8") as f:
        f.write(f"Exception: {e}")
