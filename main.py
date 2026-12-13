import os

os.umask(0o022)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
line = "At 6:04 p.m. you called it a 'quick question,' then scheduled 14 staff to hear you answer it yourself."
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(line + "\n")
os.chmod(path, 0o644)
