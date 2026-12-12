"""Rough LaTeX sanity checks: brace balance, environment nesting, inline-math parity, label/ref lists."""
import re, sys
t = open(sys.argv[1]).read()
body = re.sub(r'(?<!\\)%.*', '', t)
depth = 0
for i, ch in enumerate(body):
    if ch == '{' and body[i-1] != '\\': depth += 1
    elif ch == '}' and body[i-1] != '\\':
        depth -= 1
        if depth < 0: print('negative brace depth at', body[:i].count('\n')+1); depth = 0
print('final brace depth', depth)
stack = []
for m in re.finditer(r'\\(begin|end)\{([^}]+)\}', body):
    line = body[:m.start()].count('\n')+1
    if m.group(1) == 'begin': stack.append((m.group(2), line))
    else:
        if not stack or stack[-1][0] != m.group(2): print('env mismatch', m.group(2), 'line', line, 'open', stack[-1] if stack else None)
        else: stack.pop()
print('unclosed envs', stack)
for k, para in enumerate(re.split(r'\n\s*\n', body)):
    p2 = re.sub(r'\\\$', '', para)
    p2 = re.sub(r'\\\[.*?\\\]', '', p2, flags=re.S)
    if p2.count('$') % 2: print('odd $ in paragraph starting:', para.strip()[:80].replace('\n', ' '))
labels = re.findall(r'\\label\{([^}]+)\}', body); refs = set(re.findall(r'\\(?:ref|eqref)\{([^}]+)\}', body))
print('labels', len(labels), 'dups', [l for l in set(labels) if labels.count(l) > 1])
print('external refs', sorted(r for r in refs if r not in labels))
cmds = set(re.findall(r'\\([A-Za-z]+)', body))
print('commands used', sorted(cmds))
