#!/usr/bin/python3
def pow(a, b):
    try:
        result = a**b
        return result
    except ValueError:
        return "Traceback (most recent call last):"
