test_dict = {
    "a": 10,
    "b": 20,
    "c": 10,
    "d": 30,
    "e": 10
}

value = 10
count = 0

for v in test_dict.values():
    if v == value:
        count += 1

print("Frequency of", value, "is", count)