#!/usr/bin/env python3

def greetings(guest = "noble stranger"):
    if isinstance(guest, str):
        print(f"Hello, {guest}.")
    else:
        print("Error! It was not a name")

greetings()
greetings("Aws")
greetings(42)
