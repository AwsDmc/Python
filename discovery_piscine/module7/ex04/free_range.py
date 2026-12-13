#!/usr/bin/env python3

import sys

if len(sys.argv) != 3:
    print("none")
else:
    my_list = []
    for i in range(int(sys.argv[1]),int(sys.argv[2]) + 1):
        my_list.append(i)
    print(my_list)