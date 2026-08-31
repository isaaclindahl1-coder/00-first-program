print("Hello, World!")

# Hashtags in python can be used for line comments
# this will not be run or interpreted by pyton.

#Our first variable!
first_name = "Isaac" #Note: This is a string. It is surrrounded with quotes ""
print(first_name)
sport = "soccer"

#fstrings - allow you to embed variables into strings
# print(f"") - use  {} to embed variables
print(f"{first_name} likes {sport}")

#int (or integer) demo
age = 15 #NOTE: this integer is not in quotes
# "Bill likes cross coutry and is 100 years old"

# floats (decimal numbers)
gpa = 1.89
print(f"unfortunately, {first_name} has a gpa of {gpa}")

# booleans (true/false)
#more offten used in conditional logic
allowed_to_play = False
print(f"{first_name} is allowed to play: {allowed_to_play}")
#demo of an if statement
if allowed_to_play:
    print(f"{first_name} is allowed to play! Huzzah!")
else:
    print(f"{first_name} cannot play. What a bum.")


triangle = False
if triangle:
    print("   *")
    print("  * *")
    print(" *   *")
    print("*     *")
    print("*******")
else:
    print("****")
    print("*  *")
    print("*  *")
    print("****")

    