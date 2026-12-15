# write a program to diplay
# Datatype, Memory address, size in bytes

import sys

user = input("Enter a value:")

print("Datatype:", type(user))
print("Memory address:", id(user))
print("Size in bytes:", sys.getsizeof(user))
