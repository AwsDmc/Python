#!/usr/bin/env python3

import sys

if len(sys.argv) == 1:
    print("none")
else:
    for i in sys.argv[1:]:
        pos = len(i) - 3
        if i.find("ism", pos) != pos:
            print(i + "ism")