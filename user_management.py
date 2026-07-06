# Action 1: Create a mock database using a Python List
active_users = []

# Action 3: Encapsulating Logic into a helper function
def is_user_eligible(age, status):
    """Helper function to check if a user is allowed to be added."""
    return age >= 18 and status == "active"

def is_duplicate(username):
    """Helper function to prevent duplicate entries."""
    for user in active_users:
        if user['username'] == username:
            return True
    return False

# Action 2: Write isolated functions to interact with the list
def add_user(username, age, status):
    """Adds a user to the active_users list after validating."""
    if not is_user_eligible(age, status):
        print(f"Cannot add: {username} is not eligible.")
        return
    
    if is_duplicate(username):
        print(f"Cannot add: {username} already exists.")
        return
        
    active_users.append({'username': username, 'age': age, 'status': status})
    print(f"Success: {username} has been added.")

def remove_user(username):
    """Removes a user from the active_users list."""
    for user in active_users:
        if user['username'] == username:
            active_users.remove(user)
            print(f"Success: {username} has been removed.")
            return
    print(f"Error: {username} not found.")

def check_status(username):
    """Checks the status of a specific user."""
    for user in active_users:
        if user['username'] == username:
            print(f"{username}'s status is: {user['status']}")
            return
    print(f"Error: {username} not found.")

# --- Testing the code manually ---
if __name__ == "__main__":
    add_user("izaz_ali", 21, "active")    # This will succeed
    add_user("test_user", 16, "active")   # This will fail (under 18)
    add_user("izaz_ali", 21, "active")    # This will fail (duplicate)
    check_status("izaz_ali")              # Will print status
    remove_user("izaz_ali")               # Will remove user