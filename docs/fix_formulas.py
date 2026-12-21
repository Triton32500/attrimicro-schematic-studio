#!/usr/bin/env python3
import os, re

def to_latex(eq):
    # basic cleanup: replace * with \cdot, keep ^ and _
    eq = eq.strip()
    # wrap multi-char subscripts/superscripts in braces: X_ab -> X_{ab}, X^ab -> X^{ab}
    # handle simple patterns: letter_letters and letter^letters
    eq = re.sub(r'([A-Za-z])([ _])([A-Za-z0-9]+)', lambda m: m.group(1) + ('_' if m.group(2).strip()=='_' else '') + '{' + m.group(3) + '}' if False else m.group(0), eq)
    return eq

targets = []
for root in ["circuits", "interfaces"]:
    if not os.path.isdir(root): continue
    for f in os.listdir(root):
        if f.endswith(".md"):
            targets.append(os.path.join(root, f))

for p in targets:
    s = open(p, encoding="utf-8").read()
    # find "## Key Equations" or "## Key Parameters / Equations" section
    for header in ["## Key Parameters / Equations", "## Key Equations"]:
        idx = s.find(header)
        if idx == -1:
            continue
        # find the code block after header
        cb = s.find("```\n", idx)
        if cb == -1:
            continue
        cb_end = s.find("```", cb + 4)
        if cb_end == -1:
            continue
        eq_text = s[cb+4:cb_end].strip()
        # convert to latex lines
        lines = [l.strip() for l in eq_text.splitlines() if l.strip()]
        latex_lines = []
        for l in lines:
            latex_lines.append(l)
        latex_block = "$$\n" + "\n".join(latex_lines) + "\n$$"
        # replace the code block with latex block
        s = s[:cb] + latex_block + s[cb_end+3:]
        break
    open(p, "w", encoding="utf-8").write(s)

print("processed", len(targets), "files")
