# AI Command Center

A learning project to build a professional AI application in Python with clean architecture.

> Built while learning software engineering from scratch. The goal is not just working
> code, but code that is organized, tested, and easy to understand.

---

## What is this?

The **AI Command Center** is a Python application that will (over time) act as a central
hub to run and manage AI-powered tasks. Right now it is a clean, well-structured starting
point — the "skeleton" that we will grow feature by feature.

## Project structure

```
AI-Bootcamp/
├── app/            # The application's core code (the "brain")
├── tests/          # Automated tests that check the code works
├── docs/           # Documentation and design notes
├── data/           # Data files the app reads/writes (ignored by Git)
├── scripts/        # Helper/automation scripts (not part of the main app)
├── main.py         # Entry point — the file you run to start the app
├── requirements.txt# List of external Python libraries the project needs
├── .gitignore      # Files Git should ignore (secrets, junk, envs)
├── LICENSE         # Legal terms for using this code (MIT)
└── README.md       # You are here
```

## Getting started

**1. Create a virtual environment** (an isolated space for this project's libraries):

```bash
python -m venv .venv
```

**2. Activate it:**

- Windows (PowerShell): `.venv\Scripts\Activate.ps1`
- macOS / Linux:        `source .venv/bin/activate`

**3. Install dependencies:**

```bash
pip install -r requirements.txt
```

**4. Run the app:**

```bash
python main.py
```

## Running tests

```bash
python -m pytest
```

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
