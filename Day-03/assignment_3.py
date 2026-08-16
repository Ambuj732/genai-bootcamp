import json
import os
import requests

# ------------------------------------------------------------
# 1. Class Car (OOP: Class, Constructor, Method)
# ------------------------------------------------------------
class Car:
    """
    Represents a Car with brand and price properties.
    """

    def __init__(self, brand: str, price: float):
        self.brand = brand
        self.price = price

    def display(self):
        """
        Displays the brand and price of the car.
        """
        print(f"Car Brand : {self.brand}")
        print(f"Car Price : ${self.price:,.2f}")


# ------------------------------------------------------------
# 2. Inheritance: Vehicle -> Bike
# ------------------------------------------------------------
class Vehicle:
    """
    Base class representing a general Vehicle.
    """

    def __init__(self, brand: str, model: str):
        self.brand = brand
        self.model = model

    def display_info(self):
        """
        Displays basic vehicle information.
        """
        print(f"Vehicle Brand : {self.brand}")
        print(f"Vehicle Model : {self.model}")


class Bike(Vehicle):
    """
    Subclass inheriting from Vehicle representing a Bike with extra properties.
    """

    def __init__(self, brand: str, model: str, engine_cc: int):
        # Using super() to initialize base class attributes
        super().__init__(brand, model)
        self.engine_cc = engine_cc

    def display_info(self):
        """
        Overrides display_info() to show bike-specific details.
        """
        super().display_info()
        print(f"Engine CC     : {self.engine_cc}cc")


# ------------------------------------------------------------
# 3. Convert Dictionary into JSON
# ------------------------------------------------------------
def convert_dict_to_json(data: dict) -> str:
    """
    Converts a Python dictionary into a formatted JSON string using json.dumps().
    """
    json_string = json.dumps(data, indent=4)
    return json_string


# ------------------------------------------------------------
# 4. Read student.json and Print All Students
# ------------------------------------------------------------
def read_and_print_students(filename="student.json"):
    """
    Reads student records from a JSON file and displays each student.
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(base_dir, filename)

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            students = json.load(file)

        print(f"\n--- Students List (from {filename}) ---")
        for index, student in enumerate(students, start=1):
            print(f"Student #{index}:")
            print(f"  ID     : {student.get('id')}")
            print(f"  Name   : {student.get('name')}")
            print(f"  Course : {student.get('course')}")
            print(f"  Grade  : {student.get('grade')}")
            print("-" * 30)

        return students
    except FileNotFoundError:
        print(f"[Error] File '{filename}' not found.")
        return []
    except json.JSONDecodeError:
        print(f"[Error] Failed to decode JSON from '{filename}'.")
        return []


# ------------------------------------------------------------
# 5. Call API and Print 'title' using requests
# ------------------------------------------------------------
def fetch_todo_title(url="https://jsonplaceholder.typicode.com/todos/1"):
    """
    Calls the API using requests.get() and prints the 'title' from JSON response.
    """
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises HTTPError for bad responses (4xx/5xx)

        data = response.json()
        title = data.get("title")

        print(f"API Endpoint : {url}")
        print(f"Status Code  : {response.status_code}")
        print(f"TODO Title   : {title}")
        return title
    except requests.RequestException as e:
        print(f"[Error] HTTP request failed: {e}")
        return None


# ============================================================
# Demonstration with Assignment Examples
# ============================================================
if __name__ == "__main__":
    print("=" * 55)
    print("Day 03 - Assignment Solutions Demonstration")
    print("=" * 55)

    # 1. Car Class
    print("\n--- 1. Car Class ---")
    car1 = Car(brand="Tesla Model 3", price=38990)
    car1.display()

    # 2. Vehicle -> Bike Inheritance
    print("\n--- 2. Vehicle -> Bike Inheritance ---")
    bike1 = Bike(brand="Yamaha", model="MT-15", engine_cc=155)
    bike1.display_info()

    # 3. Dict to JSON
    print("\n--- 3. Convert Dictionary to JSON ---")
    sample_user_dict = {
        "name": "Ambuj",
        "role": "AI Engineer",
        "skills": ["Python", "LangChain", "FastAPI"],
        "is_active": True
    }
    json_output = convert_dict_to_json(sample_user_dict)
    print("Python Dictionary converted to JSON String:")
    print(json_output)

    # 4. Read student.json
    print("\n--- 4. Read student.json ---")
    read_and_print_students("student.json")

    # 5. API Call with requests
    print("\n--- 5. Fetch API Data with requests ---")
    fetch_todo_title()
    print("=" * 55)
