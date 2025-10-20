
def max_digit_sum(strings):
    # Ensure input constraints
    valid_strings = [s[:12] for s in strings[:10]]  # Truncate strings and list if needed

    max_sum = 0
    for s in valid_strings:
        digit_sum = sum(int(char) for char in s if char.isdigit())
        max_sum = max(max_sum, digit_sum)
    return max_sum

# Example usage:
input_strings = ["abc123", "99bottlesihih907654k", "hello007", "99_digit9999", "1234567890123"]
print(max_digit_sum(input_strings))  

input_strings2 = ["a", "b","hi", "bye", "yes", "ed", "ab", "abcmno123", "99bottlesihih907654k", "hello007", "09_digit9999", "123856789012p"]
print(max_digit_sum(input_strings2))  
