"""
core.py — a first small piece of the application's logic.

Keeping logic here (instead of in main.py) is the heart of "clean
architecture": each file has one clear job. As the project grows you will
add more files to the `app/` package (for example: config.py, agents.py).
"""


def get_welcome_message() -> str:
    """Return the message shown when the AI Command Center starts.

    Returning a value (instead of printing directly) makes this function
    easy to TEST — see tests/test_core.py.
    """
    return "AI Command Center is online. Ready for your commands!"
