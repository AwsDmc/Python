#!/usr/bin/env python3

import sys

def shrink(word):
    print(word[:8])

def enlarge(word):
    while len(word) < 8:
        word+="Z"
    print(word)

if len(sys.argv) == 1:
    print("none")
else:
    for i in sys.argv[1:]:
        if len(i) < 8:
            enlarge(i)
        else:
            shrink(i)