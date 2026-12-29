---
icon: lucide/badge-question-mark
---


```python exec="on" idprefix=""

import os

filename = 'tests/conformance/README.md'

if os.path.isfile(filename):
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
        print(content)
else:
    raise FileNotFoundError(f"File {filename!r} not found")


```