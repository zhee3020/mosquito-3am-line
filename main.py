import os
ENTRY = "3 a.m., your left ear by the pillow: I booked the ankle, but the ear had better reviews."
def validate(t):
    t = t.strip()
    assert 1 <= len(t) <= 100 and "\n" not in t
    return t
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "entry.txt"), "w").write(validate(ENTRY))
except OSError:
    open("entry.txt", "w").write(validate(ENTRY))
