import subprocess
import os

git_dir = "/srv/makefun-work/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.20261227T000620Z/entry/.git"
msg_path = os.path.join(git_dir, "COMMIT_EDITMSG")
if os.path.exists(msg_path):
    try:
        os.remove(msg_path)
    except Exception:
        pass

subprocess.run(["git", "-C", "/srv/makefun-work/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.20261227T000620Z/entry", "add", "."], check=True)
subprocess.run(["git", "-C", "/srv/makefun-work/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.20261227T000620Z/entry", "commit", "-m", "Clean up scripts"], check=True)
print("Committed all files successfully!")
