sample_code = """
def login_user(username, password, db):
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    result = db.execute(query)

    if result:
        print("User logged in")
        return True
    return False
"""