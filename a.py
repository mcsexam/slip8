def count_case_alphabets(input_string):
    uppercase_count = 0
    lowercase_count = 0

    for char in input_string:
        if char.isupper():
            uppercase_count += 1
        elif char.islower():
            lowercase_count += 1

    return uppercase_count, lowercase_count


user_string = input("Enter a string: ")
upper, lower = count_case_alphabets(user_string)

print(f"Number of uppercase alphabets: {upper}")
print(f"Number of lowercase alphabets: {lower}")
