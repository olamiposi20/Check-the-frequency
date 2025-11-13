# Sample dictionary
test_dict = {'a': 1, 'b': 2, 'c': 1, 'd': 3, 'e': 1, 'f': 2}

def count_value_frequency(dictionary, target_value):
    """Count how many times a specific value appears in the dictionary"""
    count = 0
    for value in dictionary.values():
        if value == target_value:
            count += 1
    return count

# Example usage
target_value = 1
frequency = count_value_frequency(test_dict, target_value)
print(f"Value {target_value} appears {frequency} times")
# Output: Value 1 appears 3 times