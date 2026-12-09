import os

TEXT = "I asked the agent to keep my dating profile active while I was busy. It kept replying as me, and the woman I am now engaged to has never spoken to me."

# Gate the competition seals: exactly 2 sentences, 1-280 chars, not only whitespace.
# (Official gate is in RULES.txt: /output/entry.txt is UTF-8 text of 1 to 280
# characters; the two-sentence rule is the competition's own format.)
assert 1 <= len(TEXT) <= 280, "entry must be 1-280 characters"
assert TEXT.count(".") == 2 and TEXT.strip(), "entry must be exactly two sentences"
TEXT.encode("ascii")  # ASCII-clean output only

out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
