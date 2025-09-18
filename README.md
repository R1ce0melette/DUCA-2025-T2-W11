# SQL Injection CTF Challenge

This is a simple web application for a CTF challenge. The application is a shopping list where users can create an account, login, and browse items. The search functionality is vulnerable to SQL injection.

## Goal

The goal of the challenge is to find the flag hidden in the database. The flag is in the `note` column of the `admin` user in the `users` table.

## Setup

1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Initialize the database:**
    This will create a `database.db` file with some sample data.
    ```bash
    python database.py
    ```
    You will be provided with the admin's password in the console. You don't need it for the intended solution, but it's there for testing.

3.  **Run the application:**
    ```bash
    flask run
    ```

The application will be running at `http://127.0.0.1:5000`.

## Vulnerability

The search bar is vulnerable to SQL injection. The application uses a simple filter to block `UNION` and `SELECT` keywords, so you'll have to find a way to bypass it.
