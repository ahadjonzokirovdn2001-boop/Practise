''' FUNCTIONS
(1) DEFINE VA CALL
(2) Parametr vs Argument
(3) Keyword & default arguments
(4) Scope
'''


print("==== Define vs Call======")
# build in function > print() type()
# Function -  reusable block of code!
# instead of block {} in JAva, Python uses indenation!


# DEFINE - Parametr
def great(a):
    print(f"How do you do, {a}")


def greating(b):
    print("greating is executed")
    return f"Hi {b}"


# CALL  -Argument
# great("Albert")
result1 = great("Albert")
print("result1:", result1)

result2 = greating("Albert")
print("result2:", result2)


print("==== Keyword & default arguments======")

# DEFINE


def give_great(name, age=22):
    print("give_great is executed")
    return f"Hi {name}, you are {age} years old!"


# CALL

result3 = give_great(name="Albert", age=26)
print("result3:", result3)

result4 = give_great("John")
print("result4:", result4)


print("==== Scope======")


b = 100  # 3

# define


# def calculate(a, b):  # 2
#     c = a * b  # 1
#     print(f"the c value: {c}")


# # call
# calculate(5, 100)


def calculate(a):  # 2
    c = a * b  # 1
    print(f"the c value: {c}")


# call
calculate(5)
