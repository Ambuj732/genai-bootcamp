import os

# ============================================================
# Assignment 2 - Python Functions, File & Exception Handling
# ============================================================


# ------------------------------------------------------------
# 1. Factorial Function
# ------------------------------------------------------------
def factorial(n):
    """
    Calculates and returns the factorial of a non-negative integer n.
    Example: factorial(5) -> 5 * 4 * 3 * 2 * 1 = 120
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n in (0, 1):
        return 1

    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


# ------------------------------------------------------------
# 2. Variable Arguments (*args) - Average Calculator
# ------------------------------------------------------------
def calculate_average(*args):
    """
    Accepts any number of numbers using *args and returns their average.
    Example: calculate_average(10, 20, 30, 40) -> 25.0
    """
    if not args:
        return 0.0
    return sum(args) / len(args)


# ------------------------------------------------------------
# 3. Lambda Function - Sort Employees by Salary
# ------------------------------------------------------------
def sort_employees_by_salary(employees):
    """
    Sorts a list of tuples containing (name, salary) in ascending order of salary
    using a lambda function as the sorting key.
    """
    return sorted(employees, key=lambda employee: employee[1])


# ------------------------------------------------------------
# 4. File Handling - Write and Read student.txt
# ------------------------------------------------------------
def handle_student_records(filename="student.txt"):
    """
    Creates student.txt, writes 5 student names into it,
    and then reads and displays them.
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(base_dir, filename)

    student_names = ["Aarav", "Priya", "Rohan", "Sneha", "Vikram"]

    # Writing 5 student names to the file
    with open(file_path, "w", encoding="utf-8") as file:
        for name in student_names:
            file.write(name + "\n")
    print(f"Written 5 names to '{filename}' successfully.")

    # Reading and displaying student names from the file
    print(f"\nReading names from '{filename}':")
    with open(file_path, "r", encoding="utf-8") as file:
        lines = [line.strip() for line in file.readlines() if line.strip()]
        for index, student in enumerate(lines, start=1):
            print(f"  {index}. {student}")

    return lines


# ------------------------------------------------------------
# 5. Exception Handling - Safe Division (ZeroDivisionError)
# ------------------------------------------------------------
def safe_divide(a, b):
    """
    Performs division a / b with error handling for division by zero.
    """
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        print(f"[Error] Division by zero is not allowed! (tried: {a} / {b})")
        return None
    except TypeError as e:
        print(f"[Error] Invalid data types for division: {e}")
        return None


# ============================================================
# Demonstration with Assignment Examples
# ============================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Day 02 - Assignment Solutions Demonstration")
    print("=" * 50)

    # 1. Factorial
    print("\n--- 1. Factorial ---")
    n = 5
    print(f"Input:  n = {n}")
    print(f"Output: factorial({n}) = {factorial(n)}")

    # 2. *args Average
    print("\n--- 2. Average with *args ---")
    numbers = (10, 20, 30, 40, 50)
    print(f"Input:  numbers = {numbers}")
    print(f"Output: Average = {calculate_average(*numbers)}")

    # 3. Lambda Sort by Salary
    print("\n--- 3. Sort Employees by Salary (Lambda) ---")
    employees = [("A", 70000), ("B", 50000), ("C", 90000)]
    print(f"Original: {employees}")
    sorted_employees = sort_employees_by_salary(employees)
    print(f"Sorted:   {sorted_employees}")

    # 4. File Handling student.txt
    print("\n--- 4. File Handling (student.txt) ---")
    handle_student_records("student.txt")

    # 5. Division by Zero Handling
    print("\n--- 5. Exception Handling (Division by Zero) ---")
    print("Test 1 (Valid Division 10 / 2):")
    res1 = safe_divide(10, 2)
    print(f"Result: {res1}")

    print("\nTest 2 (Division by Zero 10 / 0):")
    res2 = safe_divide(10, 0)
    print(f"Result: {res2}")
    print("=" * 50)
