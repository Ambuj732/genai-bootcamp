# ============================================================
# Assignment 1 - Python Basics Solutions
# ============================================================

# ------------------------------------------------------------
# 1. Find Largest Number
# ------------------------------------------------------------
def find_largest(numbers):
    """
    Finds and returns the largest number from a list of numbers.
    """
    if not numbers:
        return None
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest


# ------------------------------------------------------------
# 2. Reverse String
# ------------------------------------------------------------
def reverse_string(text):
    """
    Reverses the given string.
    """
    return text[::-1]


# ------------------------------------------------------------
# 3. Count Vowels
# ------------------------------------------------------------
def count_vowels(text):
    """
    Counts and returns the number of vowels (a, e, i, o, u) in a string.
    """
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count


# ------------------------------------------------------------
# 4. Check Palindrome
# ------------------------------------------------------------
def is_palindrome(text):
    """
    Checks if a string is a palindrome (reads same forwards & backwards).
    """
    cleaned_text = text.lower()
    return cleaned_text == cleaned_text[::-1]


# ------------------------------------------------------------
# 5. Print Multiplication Table
# ------------------------------------------------------------
def print_table(number, up_to=10):
    """
    Prints the multiplication table of a given number.
    """
    for i in range(1, up_to + 1):
        print(f"{number} x {i} = {number * i}")


# ============================================================
# Demonstration with Assignment Examples
# ============================================================
if __name__ == "__main__":
    print("--- 1. Find Largest Number ---")
    nums = [1, 5, 3, 9, 2]
    print(f"Input:  {nums}")
    print(f"Output: {find_largest(nums)}\n")

    print("--- 2. Reverse String ---")
    word = "Ambuj"
    print(f"Input:  {word}")
    print(f"Output: {reverse_string(word)}\n")

    print("--- 3. Count Vowels ---")
    vowel_word = "OpenAI"
    print(f"Input:  {vowel_word}")
    print(f"Output: {count_vowels(vowel_word)}\n")

    print("--- 4. Check Palindrome ---")
    palindrome_word = "madam"
    print(f"Input:  {palindrome_word}")
    print(f"Output: {is_palindrome(palindrome_word)}\n")

    print("--- 5. Print Table ---")
    table_num = 7
    print(f"Input:  {table_num}")
    print("Output:")
    print_table(table_num)
