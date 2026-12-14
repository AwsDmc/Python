#!/usr/bin/env python3

def find_the_redheads(people):
    keys = list(filter(lambda k : people[k] == "red", people))
    return keys

dupont_family = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}
print(find_the_redheads(dupont_family))