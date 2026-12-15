''' OBJECTS
    (1) What is object
    (2) Iterable objects & RANGE
    (3) DICTIONARY
    (4) Error handling system
'''

import array  # package/module
import math  # package
from math import ceil, asin

print("===== What is object =====")
# An object has state and method properties.
# Everything is object in Python!

print(type('Hello World!'))
print(type(100))
print(type(True))
print(type(array))
print(type(math))

# Paradigm > Functional Programming & OOP
# OOP 4 CONCEPTS > Abstraction | Encapsulation | Inheritence | Polimorphism
# result1 = math(97.7)  # CALL
result1 = math.ceil(97.7)
print("result1:", result1)

result2 = ceil(98.7)
print("result2:", result2)


print("===== Error handling system =====")
car_dict = dict(name="Tayota", year=2026, electric=True)


# oringin degan nomli fayl yoq bizda va bu KeyErr
try:
    print("passed here")
    result = car_dict["origin"]
    print("result", result)
except KeyError as err:
    print("No origin state property found:", err)
else:
    print("Executed successfully without errors")
finally:
    print("Final closing logic")


# try:
#     print("passed here")
#     result = car_dict["year"]
#     print("result", result)
# except KeyError as err:
#     print("No origin state property found:", err)
# else:
#     print("Executed successfully without errors")
# finally:
#     print("Final closing logic")


try:
    print("passed here")
    a = car_dict.speed
    result = car_dict["origin"]
    print("result", result)
except KeyError as err:
    print("No origin state property found:", err)
except AttributeError as err:
    print("No speed state  found:", err)
else:
    print("Executed successfully without errors")
finally:
    print("Final closing logic")

    # ======================================================


try:
    print("passed here")
    # a = car_dict.speed
    result = car_dict["origin"]
    print("result", result)
except (KeyError, AttributeError) as err:
    print("ERROR:", err)

else:
    print("Executed successfully without errors")
finally:
    print("Final closing logic")

    # ===========================================================

    # AGAR HAR QANDAY ERRORNI OTQAZIB YUBORIB KORSAT DESAK


try:
    print("passed here")
    a = car_dict.speed
    result = car_dict["origin"]
    print("result", result)
except Exception as err:
    print("General ERROR:", err)

else:
    print("Executed successfully without errors")
finally:
    print("Final closing logic")
