"""
main.py — the entry point of the AI Command Center.

This is the file you run to start the program:

    python main.py

BEST PRACTICE: keep this file small. Its only job is to *start* the
application. The real logic should live in the `app/` package so the
project stays organized as it grows.
"""

from app.core import get_welcome_message


def main() -> None:
    """Start the AI Command Center."""
    print(get_welcome_message())


# This line means: "only run main() when this file is executed directly
# (python main.py), not when it is imported by another file."
# It is a standard Python pattern you will see everywhere.
if __name__ == "__main__":
    main()
