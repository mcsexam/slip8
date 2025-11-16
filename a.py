def count_case_alphabets(input_string):
    upper_count = 0
    lower_count = 0
    for char in input_string:
        if char.isalpha():
            if char.isupper():
                upper_count += 1
            elif char.islower():
                lower_count += 1
    return upper_count, lower_count

if __name__ == "__main__":
    user_input = input("Enter a string: ")
    upper, lower = count_case_alphabets(user_input)
    print("--- String Analysis ---")
    print(f"Input String: '{user_input}'")
    print("-" * 25)
    print(f"Number of Uppercase Alphabets: {upper}")
    print(f"Number of Lowercase Alphabets: {lower}")
    print(f"Total Alphabets Found: {upper + lower}")
