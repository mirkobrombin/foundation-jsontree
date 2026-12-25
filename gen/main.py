"""Packs the files of the JSONTestSuite.

Run it with the directory test_parsing from https://github.com/nst/JSONTestSuite.
A case is its letter (y must be read, n must be refused, i may be either), three
sizes with four bytes each, and then the name, the file and, for y, the value as
Python writes it.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "..", "testdata", "suite.bin"), "wb") as out:
    for name in sorted(os.listdir(sys.argv[1])):
        with open(os.path.join(sys.argv[1], name), "rb") as file:
            data = file.read()
        value = b""
        if name[0] == "y":
            value = json.dumps(json.loads(data), ensure_ascii=False).encode()
        out.write(name[0].encode())
        for part in (name.encode(), data, value):
            out.write(len(part).to_bytes(4, "big"))
        out.write(name.encode() + data + value)
