import re

PATTERNS = {
    "sid": r"[A-Z]\d{2,6}",
    "name": r"[A-Za-z][A-Za-z .'-]{1,49}",
    "email": r"[\w.+-]+@[\w-]+(\.[\w-]+)+",
    "phone": r"[6-9]\d{9}",
}


def is_valid(kind, value):
    return re.fullmatch(PATTERNS[kind], value) is not None


def ask(prompt, kind=None, default=None):
    """Keep asking until valid. Enter keeps the default, if one is given."""
    while True:
        value = input(prompt).strip()
        if not value and default is not None:
            return default
        if kind == "sid":
            value = value.upper()
        if value and (kind is None or is_valid(kind, value)):
            return value
        print("  Invalid input, please try again.")


def ask_number(prompt, cast=int, low=0, high=100):
    while True:
        try:
            number = cast(input(prompt))          
        except ValueError:
            print("  Please enter a number.")
        else:
            if low <= number <= high:
                return number
            print(f"  Enter a value from {low} to {high}.")
