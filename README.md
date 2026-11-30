
Password Generator

This project is a simple password generator made with Python.

Features
- Allows the user to insert their own password.
- Checks password strength.
- Generates a new password if the entered password is not strong enough.
- Generates passwords with uppercase letters, lowercase letters, numbers and special characters.
- Allows the user to encrypt the password using Caesar Cipher.

 Files
- `main.py`: Runs the program.
- `passgen.py`: Contains the password generator, password strength checker and Caesar Cipher functions.

 How to Run
1. Make sure Python is installed.
2. Keep `main.py` and `passgen.py` in the same folder.
3. Run the following command:
bash
python main.py


# Feedback
I have replaced the original files with the modified version.
Overall: 4/5
- Very clear project, splitting the logic (passgen.py - which I have replaced with the entry.py) with the main.py.
- Having one character in each type is a solid approach, the flow is easy to follow.
- Main issue are just crash handling and security. I have added solutions for crash attempts.
# Suggestion:
- Random is good but isn't meant for password and is quite predictable. Secrets.choice() and random.SystemRandom().shuffle() are better choices.
- No maximum length. Typing a huge number makes the program freeze. Add an upper limit.
- The password is visible while typing 
- The Caesar cipher doesn't make the password stronger.
- "0" is missing from the list of characters
- Some spelling mistakes.
  This is just a small project so no high expectation
