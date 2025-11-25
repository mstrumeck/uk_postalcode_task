# Scurri Puzzle - UK Postal Codes Task

An advanced CLI tool and Python library for validating and formatting United Kingdom postal codes task (Task 3). The project leverages `Pydantic` for strict data validation, splitting the postal code into Outward and Inward parts according to UK standards.

## 🚀 About the Project

The tool verifies the correctness of postal code formats, accounting for specific rules (e.g., forbidden letters in specific positions, special codes like 'GIR 0AA' or 'IM'). The application normalizes input (removes spaces, converts to uppercase) and returns a correctly formatted code or a detailed error report.

## 🛠 Technologies

* **Python 3.14** (Latest language version)
* **Docker** (Containerization for runtime and testing environments)
* **Poetry** (Dependency management)
* **Task** (Command automation via Taskfile)
* **Click** (Command Line Interface)
* **Pydantic** (Data parsing and validation)
* **Pytest** (Unit testing)

## ✨ Key Features

* **Full Validation:** Checks structure, length, and character sets for both Outward and Inward parts.
* **CLI Tool:** Console interface with colored output (blue for valid, red for invalid).
* **Business Rules:**
    * Blocks forbidden letters (C, I, K, M, O, V) in the `unit` part.
    * Validates district letter constraints based on area length.
    * Handles exceptions (Girobank, Isle of Man).
* **Normalization:** Automatic formatting `sw1a1aa` -> `SW1A 1AA`.

## 📂 Project Structure

```text
uk_postal_codes_task/
├── src/
│   ├── models/uk/      # Pydantic models (InwardCode, OutwardCode, UKPostalCode)
│   ├── cli.py          # Command Line Interface implementation
│   └── exceptions.py   # Custom validation exceptions
├── tests/              # Test suite (parameterized test cases)
├── Taskfile.yaml       # Command shortcuts
├── Dockerfile          # Docker image definitions
└── pyproject.toml      # Poetry and tool configuration
```

## ⚡ Quick Start (Recommended)

This project uses [Task](https://taskfile.dev/). If you have it installed, use the following commands:

### 1. Run Validator

Builds the image and runs the CLI tool for the provided code.

```bash
# Example valid code
task run -- "SW1A 1AA"

# Example invalid code
task run -- "M1 1"
```

### 2. Run Tests

Builds the test image and runs the `pytest` suite for the entire project.

```bash
task test
```

### 3. Code Quality Check

Runs static analysis tools (`ruff` and `mypy`) locally.

```bash
task check
```

## 🐳 Manual Execution (Docker)

If you do not have `task` installed, you can use Docker commands directly:

```bash
# Build and Run (provide the postal code as an argument)
docker build --target runtime -t postal-codes-app .
docker run --rm postal-codes-app "EC1A 1BB"

# Testing
docker build --target test -t postal-codes-test .
docker run --rm postal-codes-test
```

## 🐍 Local Installation (Poetry)

For development without Docker:

```bash
poetry install
poetry shell

# Use as a CLI script (defined in pyproject.toml)
validate-postcode "SW1A 1AA"

# Run tests
pytest
```