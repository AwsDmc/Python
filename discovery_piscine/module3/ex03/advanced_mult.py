num = 0
while num <= 10:
    print(f"Table of {num}:", end="")
    mult = 0
    while mult <= 10:
        print(f" {num * mult}", end="")
        mult+=1
    print()
    num+=1