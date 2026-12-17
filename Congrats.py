import time
import os
import sys
owner = "0"
def ask_text(message: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    answer = input(f"{message}{suffix}: ").strip()
    return answer or default


def ask_password(message: str) -> str:
    import getpass
    return getpass.getpass(f"{message}: ")


def ask_confirm(message: str, default: bool = True) -> bool:
    hint = "[Y/n]" if default else "[y/N]"
    while True:
        answer = input(f"{message} {hint}: ").strip().lower()
        if not answer:
            return default
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter y or n.")


def ask_select(message: str, choices: list[str]) -> str:
    print(message)
    for i, choice in enumerate(choices, start=1):
        print(f"  {i}. {choice}")
    while True:
        answer = input("Enter a number: ").strip()
        if answer.isdigit() and 1 <= int(answer) <= len(choices):
            return choices[int(answer) - 1]
        print(f"Please enter a number from 1 to {len(choices)}.")


def ask_checkbox(message: str, choices: list[str]) -> list[str]:
    print(message)
    for i, choice in enumerate(choices, start=1):
        print(f"  {i}. {choice}")
    while True:
        answer = input("Enter numbers separated by commas (blank for none): ").strip()
        if not answer:
            return []
        try:
            indexes = {int(part.strip()) for part in answer.split(",")}
        except ValueError:
            print("Please enter numbers separated by commas.")
            continue
        if all(1 <= i <= len(choices) for i in indexes):
            return [choices[i - 1] for i in sorted(indexes)]
        print(f"Numbers must be between 1 and {len(choices)}.")


def ask_path(message: str, default: str = "") -> str:
    return ask_text(message, default)


def ask_with_validation(message: str, validator) -> str:
    while True:
        answer = input(f"{message}: ").strip()
        result = validator(answer)
        if result is True:
            return answer
        print(result if isinstance(result, str) else "Invalid input, try again.")
print(" BEN CODE ")


def code():
    global owner
    try:
        while True:
            cmd = input("~$ ").strip().lower()
            if cmd == "hello":
                print("Unknown command, Maybe it was but nothing settled for 'hello'.")
            elif cmd == "owner":
                perms = ask_password("Are you sure you are an owner?")
                if perms == "111":
                    print("Owner is approved, Another commands is available.")
                    owner = "1"
                else:
                    print("Wrong, Exiting for trying to be owner.")
                    sys.exit()
            elif cmd == "advanced":
                if owner == "1":
                    print("Didn't set up the advanced command, go edit it.")
                elif owner == "0":
                    print("You don't have permissions to use this command.")
                else:
                    print("Bro hacked it, but didn't get it right")
            else:
                print("Unknown command, maybe be good at typing, or ask your parents.")
    except (KeyboardInterrupt, EOFError):
        print("\nExiting.")


if __name__ == "__main__":
<<<<<<< HEAD
    code()
=======
    code()
>>>>>>> 82e4fbf9b3de3e744b6bbaab15c66be910669fb9
