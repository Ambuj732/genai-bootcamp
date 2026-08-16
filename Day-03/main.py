import json
import os
import sys

# Ensure clean UTF-8 encoding support across all terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

# Define file path for users.json in the same directory as this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
USERS_FILE = os.path.join(BASE_DIR, "users.json")


# ------------------------------------------------------------
# 1. Base Class: User
# ------------------------------------------------------------
class User:
    """
    Base class representing a general User with properties: name, experience, and skills.
    """

    def __init__(self, name: str, experience: int, skills: list):
        """
        Constructor to initialize User object properties.
        """
        self.name = name
        self.experience = experience
        self.skills = skills

    def display(self):
        """
        Displays user details in a clean, formatted layout.
        """
        skills_str = ", ".join(self.skills) if self.skills else "None"
        print(f"  * Name       : {self.name}")
        print(f"    Experience : {self.experience} year(s)")
        print(f"    Skills     : {skills_str}")
        print("-" * 35)

    def to_dict(self):
        """
        Converts the User object into a dictionary for JSON serialization.
        """
        return {
            "name": self.name,
            "experience": self.experience,
            "skills": self.skills
        }

    @classmethod
    def from_dict(cls, data: dict):
        """
        Factory method to instantiate a User (or AIEngineer if favorite_llm exists).
        """
        if "favorite_llm" in data or data.get("role") == "AIEngineer":
            return AIEngineer(
                name=data.get("name", ""),
                experience=data.get("experience", 0),
                skills=data.get("skills", []),
                favorite_llm=data.get("favorite_llm", "None")
            )
        return cls(
            name=data.get("name", ""),
            experience=data.get("experience", 0),
            skills=data.get("skills", [])
        )


# ------------------------------------------------------------
# 2. Subclass: AIEngineer (Inheritance & Method Overriding)
# ------------------------------------------------------------
class AIEngineer(User):
    """
    Bonus Challenge: Subclass inheriting from User.
    Demonstrates OOP Inheritance and Method Overriding with an extra favorite_llm field.
    """

    def __init__(self, name: str, experience: int, skills: list, favorite_llm: str):
        """
        Constructor using super() to initialize base properties + favorite_llm.
        """
        super().__init__(name, experience, skills)
        self.favorite_llm = favorite_llm

    def display(self):
        """
        Overrides User.display() to show the extra favorite_llm field.
        """
        skills_str = ", ".join(self.skills) if self.skills else "None"
        print(f"  * Name         : {self.name} [AI Engineer]")
        print(f"    Experience   : {self.experience} year(s)")
        print(f"    Skills       : {skills_str}")
        print(f"    Favorite LLM : {self.favorite_llm}")
        print("-" * 35)

    def to_dict(self):
        """
        Overrides to_dict() to include the favorite_llm field in JSON serialization.
        """
        data = super().to_dict()
        data["favorite_llm"] = self.favorite_llm
        data["role"] = "AIEngineer"
        return data


# ------------------------------------------------------------
# 3. Function: Add User (Object Instantiation with Inheritance)
# ------------------------------------------------------------
def add_user(users_list: list):
    """
    Prompts user for input, creates either a User or AIEngineer object,
    and appends it to the in-memory users list.
    """
    print("\n--- Add New User ---")
    print("Select Profile Type:")
    print("  1. Standard User")
    print("  2. AI Engineer (Bonus)")
    user_type = input("Choose (1 or 2, default 1): ").strip()

    name = input("Enter Name: ").strip()
    if not name:
        print("[!] Name cannot be empty.")
        return

    # Input validation for experience
    while True:
        exp_input = input("Enter Experience (in years): ").strip()
        try:
            experience = int(exp_input)
            if experience < 0:
                print("[!] Experience cannot be negative. Try again.")
                continue
            break
        except ValueError:
            print("[!] Invalid input. Please enter a valid integer for experience.")

    skills_input = input("Enter Skills (separated by comma, e.g. React, Node, Python): ").strip()
    skills = [s.strip() for s in skills_input.split(",") if s.strip()]

    # Instantiate based on chosen type
    if user_type == "2":
        favorite_llm = input("Enter Favorite LLM (e.g. GPT-4.1, Claude, Gemini, Llama): ").strip()
        if not favorite_llm:
            favorite_llm = "Gemini"
        new_user = AIEngineer(name=name, experience=experience, skills=skills, favorite_llm=favorite_llm)
        print(f"AI Engineer '{name}' added successfully!")
    else:
        new_user = User(name=name, experience=experience, skills=skills)
        print(f"User '{name}' added successfully!")

    users_list.append(new_user)


# ------------------------------------------------------------
# 4. Function: View Users (Polymorphic display call)
# ------------------------------------------------------------
def view_users(users_list: list):
    """
    Displays all users currently stored in the in-memory list.
    Polymorphically calls display() on User and AIEngineer instances.
    """
    if not users_list:
        print("\n[!] No users in the active list. Add users or Load from JSON first.")
        return

    print("\n" + "=" * 35)
    print("         ACTIVE USERS LIST")
    print("=" * 35)
    for index, user in enumerate(users_list, start=1):
        print(f"User #{index}:")
        user.display()


# ------------------------------------------------------------
# 5. Function: Save JSON (JSON Serialization & File Handling)
# ------------------------------------------------------------
def save_json(users_list: list, filename=USERS_FILE):
    """
    Serializes the list of User/AIEngineer objects to a JSON file.
    Uses Exception Handling for file operations.
    """
    if not users_list:
        print("\n[!] No users to save. The list is empty.")
        return

    try:
        users_data = [user.to_dict() for user in users_list]

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(users_data, file, indent=4)

        print(f"\nSuccessfully saved {len(users_list)} user(s) to '{os.path.basename(filename)}'!")
    except IOError as e:
        print(f"[Error] Failed to write JSON file: {e}")
    except Exception as e:
        print(f"[Error] Unexpected error while saving: {e}")


# ------------------------------------------------------------
# 6. Function: Load JSON (JSON Deserialization & File Handling)
# ------------------------------------------------------------
def load_json(users_list: list, filename=USERS_FILE):
    """
    Reads users from a JSON file, deserializes data into User/AIEngineer objects,
    and displays all loaded users.
    """
    try:
        with open(filename, "r", encoding="utf-8") as file:
            users_data = json.load(file)

        if not isinstance(users_data, list) or not users_data:
            print("\n[!] The JSON file is empty or formatted incorrectly.")
            return

        users_list.clear()
        for item in users_data:
            user_obj = User.from_dict(item)
            users_list.append(user_obj)

        print(f"\nSuccessfully loaded {len(users_list)} user(s) from '{os.path.basename(filename)}':")
        print("=" * 35)
        for index, user in enumerate(users_list, start=1):
            print(f"User #{index}:")
            user.display()

    except FileNotFoundError:
        print(f"\n[!] File '{os.path.basename(filename)}' not found. Please save users first.")
    except json.JSONDecodeError:
        print(f"\n[Error] Failed to parse '{os.path.basename(filename)}'. File contains invalid JSON.")
    except IOError as e:
        print(f"[Error] Failed to read file: {e}")
    except Exception as e:
        print(f"[Error] Unexpected error while loading: {e}")


# ------------------------------------------------------------
# 7. Function: Display Menu
# ------------------------------------------------------------
def display_menu():
    """
    Displays the interactive CLI menu options.
    """
    print("\n" + "=" * 35)
    print("         AI USER MANAGER")
    print("=" * 35)
    print("1. Add User (Standard / AI Engineer)")
    print("2. View Users")
    print("3. Save JSON")
    print("4. Load JSON")
    print("5. Exit")
    print("=" * 35)


# ------------------------------------------------------------
# 8. Main Execution Loop
# ------------------------------------------------------------
def main():
    """
    Main application loop for AI User Manager.
    """
    users = []

    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_user(users)
        elif choice == "2":
            view_users(users)
        elif choice == "3":
            save_json(users)
        elif choice == "4":
            load_json(users)
        elif choice == "5":
            print("\nExiting AI User Manager. Goodbye!")
            break
        else:
            print("[!] Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
