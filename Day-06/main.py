import sys
from api_client import APIClient

# Ensure clean UTF-8 encoding support across all terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

# Instantiate APIClient (Bonus Challenge)
client = APIClient(base_url="https://jsonplaceholder.typicode.com", timeout=10)


# ------------------------------------------------------------
# 1. Option 1: View All Users (GET /users)
# ------------------------------------------------------------
def view_all_users():
    """
    Fetches all users via GET /users and displays ID, Name, and Email.
    """
    print("\n" + "=" * 55)
    print("                ALL USERS (GET /users)")
    print("=" * 55)

    response = client.get("/users")
    if not response:
        print("[!] Failed to retrieve users.")
        return

    users = response.json()
    print(f"{'ID':<4} | {'Name':<25} | {'Email'}")
    print("-" * 55)
    for u in users:
        print(f"{u.get('id'):<4} | {u.get('name', 'N/A'):<25} | {u.get('email', 'N/A')}")
    print("=" * 55)
    print(f"Total Users: {len(users)}")


# ------------------------------------------------------------
# 2. Option 2: View User By ID (GET /users/{id})
# ------------------------------------------------------------
def view_user_by_id():
    """
    Prompts for user ID, fetches user via GET /users/{id},
    and displays Name, Company, and Website.
    """
    user_id_input = input("\nEnter User ID (1-10): ").strip()
    if not user_id_input.isdigit():
        print("[!] Invalid input. User ID must be a positive number.")
        return

    response = client.get(f"/users/{user_id_input}")
    if not response:
        print(f"[!] User with ID '{user_id_input}' not found.")
        return

    user = response.json()
    company_info = user.get("company", {})
    company_name = company_info.get("name") if isinstance(company_info, dict) else "N/A"

    print("\n" + "=" * 45)
    print(f"       USER DETAILS (ID: {user.get('id')})")
    print("=" * 45)
    print(f"  * Name    : {user.get('name')}")
    print(f"  * Company : {company_name}")
    print(f"  * Website : {user.get('website')}")
    print("=" * 45)


# ------------------------------------------------------------
# 3. Option 3: Create User (POST /users)
# ------------------------------------------------------------
def create_user():
    """
    Prompts for user details and sends POST /users to create a new user.
    Displays 201 Created along with response payload.
    """
    print("\n--- Create New User (POST /users) ---")
    name = input("Enter Name (default: Ambuj): ").strip() or "Ambuj"
    email = input("Enter Email (default: ambuj@gmail.com): ").strip() or "ambuj@gmail.com"

    payload = {
        "name": name,
        "email": email
    }

    response = client.post("/users", json=payload)
    if response is not None:
        print("\n" + "=" * 45)
        print(f"Status Code: {response.status_code} Created")
        print("Created User Data:")
        print(response.json())
        print("=" * 45)


# ------------------------------------------------------------
# 4. Option 4: Update User Email (PATCH /users/{id})
# ------------------------------------------------------------
def update_user():
    """
    Prompts for user ID and new email, then sends PATCH /users/{id}.
    """
    print("\n--- Update User Email (PATCH /users/{id}) ---")
    user_id_input = input("Enter User ID to update (e.g. 1): ").strip()
    if not user_id_input.isdigit():
        print("[!] Invalid input. User ID must be a number.")
        return

    new_email = input("Enter New Email (e.g. updated_ambuj@ai.com): ").strip()
    if not new_email:
        print("[!] Email cannot be empty.")
        return

    payload = {"email": new_email}
    response = client.patch(f"/users/{user_id_input}", json=payload)

    if response is not None:
        print("\n" + "=" * 45)
        print(f"Status Code: {response.status_code} OK")
        print("Updated User Response:")
        print(response.json())
        print("=" * 45)


# ------------------------------------------------------------
# 5. Option 5: Delete User (DELETE /users/{id})
# ------------------------------------------------------------
def delete_user():
    """
    Prompts for user ID and sends DELETE /users/{id}.
    Displays 204 Success (or 200 OK from mock API).
    """
    print("\n--- Delete User (DELETE /users/{id}) ---")
    user_id_input = input("Enter User ID to delete (e.g. 1): ").strip()
    if not user_id_input.isdigit():
        print("[!] Invalid input. User ID must be a number.")
        return

    response = client.delete(f"/users/{user_id_input}")
    if response is not None:
        # JSONPlaceholder returns 200 OK on delete, while standard REST servers return 204
        status_msg = "204 Success" if response.status_code in (200, 204) else f"{response.status_code} Deleted"
        print("\n" + "=" * 45)
        print(f"Status Code: {status_msg}")
        print(f"User with ID {user_id_input} deleted successfully!")
        print("=" * 45)


# ------------------------------------------------------------
# 6. Display Menu & Main Loop
# ------------------------------------------------------------
def display_menu():
    """
    Displays the interactive CLI menu options.
    """
    print("\n" + "=" * 45)
    print("         AI USER API EXPLORER")
    print("=" * 45)
    print("1. View All Users")
    print("2. View User By ID")
    print("3. Create User")
    print("4. Update User")
    print("5. Delete User")
    print("6. Exit")
    print("=" * 45)


def main():
    """
    Main application loop driving the CLI.
    """
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            view_all_users()
        elif choice == "2":
            view_user_by_id()
        elif choice == "3":
            create_user()
        elif choice == "4":
            update_user()
        elif choice == "5":
            delete_user()
        elif choice == "6":
            print("\nExiting AI User API Explorer. Goodbye!")
            break
        else:
            print("[!] Invalid choice. Please select an option between 1 and 6.")


if __name__ == "__main__":
    main()
