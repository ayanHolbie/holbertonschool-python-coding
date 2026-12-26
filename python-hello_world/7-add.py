#!/usr/bin/python3
def add(a, b):
    try:
        result = a+b
        return result
    except:
        return "Error"
print(add(100, -2))
