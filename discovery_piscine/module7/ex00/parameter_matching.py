#!/usr/bin/env python3
import sys
if len(sys.argv) !=2:
   print("none")
else:
    user_word = input("what was the parameter?")
    if user_word == sys.argv[1]:
       print("Good job")
    else:
        print("Nope, sorry...")
