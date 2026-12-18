import pexpect
import sys

child = pexpect.spawn("devcontainer", ["up", "--workspace-folder", "src/typescript"], encoding="utf-8", timeout=100)
child.logfile_read = sys.stdout
declines = 0
while True:
    result = child.expect([r"Do you want to continue\? \[y/N\]:", pexpect.EOF])
    if result == 1:
        break
    declines += 1
    if declines > 12:
        raise RuntimeError("Unexpected number of trust prompts")
    child.sendline("n")
child.close()
assert child.exitstatus == 0, child.exitstatus
assert declines >= 1, "A fresh Gemini profile must request operator consent"
print(f"Declined {declines} extension trust prompts")
