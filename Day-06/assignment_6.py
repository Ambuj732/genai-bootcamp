import requests

# Base URL for JSONPlaceholder API
BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10

# ============================================================
# Assignment 6 - Python REST API Requests & HTTP Methods
# ============================================================


# ------------------------------------------------------------
# 1. Fetch /posts & Print title of First 5 Posts
# ------------------------------------------------------------
def get_first_five_posts():
    """
    Sends GET request to /posts and prints the titles of the first 5 posts.
    """
    print("\n--- 1. First 5 Post Titles (GET /posts) ---")
    url = f"{BASE_URL}/posts"
    try:
        response = requests.get(url, timeout=TIMEOUT)
        response.raise_for_status()
        posts = response.json()

        for index, post in enumerate(posts[:5], start=1):
            print(f"  {index}. {post.get('title')}")

        return posts[:5]
    except requests.RequestException as e:
        print(f"[Error] Failed to fetch posts: {e}")
        return []


# ------------------------------------------------------------
# 2. Create New Todo using POST
# ------------------------------------------------------------
def create_todo(title="Master GenAI Bootcamp", user_id=1):
    """
    Sends POST request to /todos to create a new Todo item.
    """
    print(f"\n--- 2. Create New Todo (POST /todos) ---")
    url = f"{BASE_URL}/todos"
    payload = {
        "title": title,
        "completed": False,
        "userId": user_id
    }

    try:
        response = requests.post(url, json=payload, timeout=TIMEOUT)
        response.raise_for_status()
        created_data = response.json()

        print(f"Status Code : {response.status_code} Created")
        print(f"Response    : {created_data}")
        return created_data
    except requests.RequestException as e:
        print(f"[Error] Failed to create todo: {e}")
        return None


# ------------------------------------------------------------
# 3. Update Todo Title using PATCH
# ------------------------------------------------------------
def update_todo_title(todo_id=1, new_title="Master LangChain, RAG & Agents"):
    """
    Sends PATCH request to /todos/{todo_id} to partially update the title.
    """
    print(f"\n--- 3. Update Todo Title (PATCH /todos/{todo_id}) ---")
    url = f"{BASE_URL}/todos/{todo_id}"
    payload = {
        "title": new_title
    }

    try:
        response = requests.patch(url, json=payload, timeout=TIMEOUT)
        response.raise_for_status()
        updated_data = response.json()

        print(f"Status Code : {response.status_code} OK")
        print(f"Response    : {updated_data}")
        return updated_data
    except requests.RequestException as e:
        print(f"[Error] Failed to update todo: {e}")
        return None


# ------------------------------------------------------------
# 4. Delete Todo
# ------------------------------------------------------------
def delete_todo(todo_id=1):
    """
    Sends DELETE request to /todos/{todo_id} to remove the item.
    """
    print(f"\n--- 4. Delete Todo (DELETE /todos/{todo_id}) ---")
    url = f"{BASE_URL}/todos/{todo_id}"

    try:
        response = requests.delete(url, timeout=TIMEOUT)
        response.raise_for_status()

        status_msg = "204 Success" if response.status_code in (200, 204) else f"{response.status_code} OK"
        print(f"Status Code : {status_msg}")
        print(f"Todo with ID {todo_id} deleted successfully.")
        return response.status_code
    except requests.RequestException as e:
        print(f"[Error] Failed to delete todo: {e}")
        return None


# ------------------------------------------------------------
# 5. Concept Explanations (2 Lines Each)
# ------------------------------------------------------------
HTTP_METHODS_EXPLANATION = {
    "GET": (
        "Retrieves/fetches data from a server without modifying server state (Safe & Idempotent).\n"
        "Parameters are passed inside the URL query string."
    ),
    "POST": (
        "Submits data in the request body to create a new resource on the server.\n"
        "It is non-idempotent because multiple calls create multiple distinct records."
    ),
    "PUT": (
        "Completely replaces an existing resource with the full representation provided in the request.\n"
        "Missing fields in the payload are typically overwritten with null/defaults."
    ),
    "PATCH": (
        "Applies a partial update to an existing resource, modifying only the fields provided in the body.\n"
        "Preserves existing unmodified fields."
    ),
    "DELETE": (
        "Removes/deletes a specified resource from the server.\n"
        "Calling DELETE repeatedly on the same resource results in the same state (Idempotent)."
    )
}


# ============================================================
# Main Execution Demonstration
# ============================================================
def main():
    print("=" * 60)
    print("Day 06 - Assignment Solutions Demonstration")
    print("=" * 60)

    # 1. First 5 posts
    get_first_five_posts()

    # 2. POST create todo
    create_todo()

    # 3. PATCH update todo title
    update_todo_title()

    # 4. DELETE todo
    delete_todo()

    # 5. HTTP Methods summary
    print("\n" + "=" * 60)
    print("--- 5. HTTP Methods Explained (2 lines each) ---")
    print("=" * 60)
    for method, desc in HTTP_METHODS_EXPLANATION.items():
        print(f"\n* {method}:")
        print(f"  {desc}")
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
