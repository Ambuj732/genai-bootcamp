# ==========================================
# Day 01 - Quote Generator Project
# ==========================================

# 1. List: Category items
categories = ["Motivation", "Success", "Coding"]

# 2. Dictionary: Quotes mapped to category names
quotes_dict = {
    "Motivation": "The only way to do great work is to love what you do.",
    "Success": "Success is the sum of small efforts repeated every day.",
    "Coding": "Talk is cheap. Show me the code."
}

# 3. Function: Fetch and display quote based on category selection
def get_quote_by_index(choice_index):
    # 4. If-Else: Input validation and category lookup
    if 1 <= choice_index <= len(categories):
        category = categories[choice_index - 1]
        quote = quotes_dict.get(category)
        print("Output:-")
        print(quote)
    else:
        print("Invalid choice! Please choose a number between 1 and 3.")

def main():
    # 5. Loop: Iterate and display available options
    for index, category in enumerate(categories, start=1):
        print(f"{index} {category}")
    
    print("Choose :")
    user_input = input()

    if user_input.strip().isdigit():
        choice = int(user_input.strip())
        get_quote_by_index(choice)
    else:
        print("Invalid input. Please enter a valid number.")

if __name__ == "__main__":
    main()
