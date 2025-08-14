# PY4E - Module 11 Exercise
import re
handle = open("regex_sum_42.txt")
sumOfValues = 0
try:
    for line in handle:
        sumOfValues = re.findall('[0-9+]',line) + sumOfValues
        print(sumOfValues)
except:
    print("error")

print(sumOfValues)
