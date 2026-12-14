#!/usr/bin/env python3

number = 0

while number <= 10:
    line = "Table of " + str(number) + ":"

    multiplier = 0

    while multiplier <= 10:
        line = line + " " + str(number * multiplier)
        multiplier = multiplier + 1

    print(line)
    number = number + 1
