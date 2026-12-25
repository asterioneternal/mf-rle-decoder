import os
import re

inp = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
name = os.listdir(inp)[0]
case = name[:-3] if name.endswith('.in') else name
data = open(os.path.join(inp, name), 'rb').read().rstrip(b'\n')
decoded = b''.join(c * int(n) for c, n in re.findall(rb'([a-z])(\d+)', data))
with open(os.path.join(out, case + '.out'), 'wb') as f:
    f.write(decoded + b'\n')
