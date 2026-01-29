import streamlit_authenticator as stauth

passwords = ["admin123", "student123"]

hashed = stauth.Hasher(passwords).generate()

print(hashed)
