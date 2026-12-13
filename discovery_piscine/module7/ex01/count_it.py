#!/usr/bin/env python3

import sys

for i in sys.argv[1:]:
    print(f"{i}: {len(i)}")