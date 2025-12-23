# Installation Guide

## System Requirements
- OS: Windows 10/11, macOS, or Linux
- Python: 3.10 or higher
- Docker: Desktop 4.0+ (optional)

## Setup Steps

1.  **Clone Repository**
    ```bash
    git clone https://github.com/org/repo.git
    cd repo
    ```

2.  **Install Poetry**
    ```bash
    curl -sSL https://install.python-poetry.org | python3 -
    ```

3.  **Install Project Dependencies**
    ```bash
    make install
    # OR
    poetry install
    ```

4.  **Activate Shell**
    ```bash
    poetry shell
    ```
