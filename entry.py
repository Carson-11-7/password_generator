import main


def run():
    password = main.insert_pass()
    strength = main.password_strenght(password)
    while not main.check_password(strength):
        password = main.password_generator()
        strength = main.password_strenght(password)
    cesar = main.caeser_sipher(password)
    print("Your final password is:", cesar)


if __name__ == "__main__":
    try:
        run()
    except (KeyboardInterrupt, EOFError):
        print("\nCancelled.")
