#!/usr/bin/env python3

def array_of_names(persons):
    result = []

    for first_name in persons:
        full_name = first_name.capitalize() + " " + persons[first_name].capitalize()
        result.append(full_name)

    return result

persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}

print(array_of_names(persons))