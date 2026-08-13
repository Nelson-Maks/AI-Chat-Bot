from app.utils.security import hash_password, verify_password

hashed = hash_password("maks123")

print("Hash:", hashed)
print("Correct password:", verify_password("maks123", hashed))
print("Wrong password:", verify_password("wrongpassword", hashed))