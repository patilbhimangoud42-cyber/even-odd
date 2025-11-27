import sys

# sys.argv contains command line arguments
# sys.argv[0] = program name
# sys.argv[1:] = numbers passed by the user

numbers = list(map(int, sys.argv[1:]))

even = 0
odd = 0

for n in numbers:
    if n % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even numbers count:", even)
print("Odd numbers count:", odd)
