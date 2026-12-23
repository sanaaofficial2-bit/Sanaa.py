"""My First Program - a small personal assistant that runs in the terminal."""

import json
import secrets
import string
from datetime import date

DATA_FILE = "data.json"


# ---------- Saving and loading ----------

def load_data():
    """Read saved tasks and expenses, or start empty."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"tasks": [], "expenses": []}
    except json.JSONDecodeError:
        print("data.json is damaged. Rename or delete it, then run again.")
        raise SystemExit(1)


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


# ---------- Input helpers ----------

def ask_number(prompt):
    """Keep asking until the user types a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number.")


def pick_item(items):
    """Return the index of the chosen item, or None."""
    choice = input("Enter item number: ").strip()
    if choice.isdecimal() and 1 <= int(choice) <= len(items):
        return int(choice) - 1
    print("Invalid number.")
    return None


# ---------- To-do list ----------

def show_tasks(data):
    if not data["tasks"]:
        print("No tasks yet.")
    for number, task in enumerate(data["tasks"], start=1):
        mark = "x" if task["done"] else " "
        print(f"{number}. [{mark}] {task['title']}")


def todo_menu(data):
    while True:
        print("\n--- TO-DO LIST ---")
        show_tasks(data)
        print("a) Add  d) Done  r) Remove  b) Back")
        choice = input("Choice: ").strip().lower()

        if choice == "a":
            title = input("Task: ").strip()
            if title:
                data["tasks"].append({"title": title, "done": False})
                save_data(data)
        elif choice in ("d", "r"):
            index = pick_item(data["tasks"])
            if index is not None:
                if choice == "d":
                    data["tasks"][index]["done"] = True
                else:
                    data["tasks"].pop(index)
                save_data(data)
        elif choice == "b":
            return
        else:
            print("Unknown choice.")


# ---------- Expense tracker ----------

def show_expenses(data):
    if not data["expenses"]:
        print("No expenses yet.")
        return
    totals = {}
    for number, item in enumerate(data["expenses"], start=1):
        print(f"{number}. {item['date']}  {item['category']}: {item['amount']:.2f}")
        totals[item["category"]] = totals.get(item["category"], 0) + item["amount"]
    print("\nTotal by category:")
    for category, total in totals.items():
        print(f"  {category}: {total:.2f}")
    print(f"Grand total: {sum(totals.values()):.2f}")


def expense_menu(data):
    while True:
        print("\n--- EXPENSES ---")
        print("a) Add  s) Show  r) Remove  b) Back")
        choice = input("Choice: ").strip().lower()

        if choice == "a":
            category = input("Category (food, travel...): ").strip().lower()
            amount = ask_number("Amount: ")
            if not 0 < amount < float("inf"):
                print("Amount must be a positive number.")
                continue
            data["expenses"].append({
                "date": date.today().isoformat(),
                "category": category or "other",
                "amount": amount,
            })
            save_data(data)
            print("Saved.")
        elif choice == "s":
            show_expenses(data)
        elif choice == "r":
            show_expenses(data)
            if data["expenses"]:
                index = pick_item(data["expenses"])
                if index is not None:
                    data["expenses"].pop(index)
                    save_data(data)
        elif choice == "b":
            return
        else:
            print("Unknown choice.")


# ---------- Calculator ----------

def calculator():
    print("\n--- CALCULATOR ---")
    first = ask_number("First number: ")
    operator = input("Operator (+ - * /): ").strip()
    second = ask_number("Second number: ")

    if operator == "+":
        print("Result:", first + second)
    elif operator == "-":
        print("Result:", first - second)
    elif operator == "*":
        print("Result:", first * second)
    elif operator == "/":
        if second == 0:
            print("Cannot divide by zero.")
        else:
            print("Result:", first / second)
    else:
        print("Unknown operator.")


# ---------- Password generator ----------

def make_password(length):
    """Build a random password with letters, digits and symbols."""
    groups = [string.ascii_lowercase, string.ascii_uppercase,
              string.digits, "!@#$%^&*"]
    characters = [secrets.choice(group) for group in groups]
    everything = "".join(groups)
    characters += [secrets.choice(everything) for _ in range(length - len(groups))]
    secrets.SystemRandom().shuffle(characters)
    return "".join(characters)


def password_menu():
    print("\n--- PASSWORD GENERATOR ---")
    length = input("Length (8-64): ").strip()
    if length.isdecimal() and 8 <= int(length) <= 64:
        print("Your password:", make_password(int(length)))
    else:
        print("Enter a whole number from 8 to 64.")


# ---------- Main program ----------

def main():
    data = load_data()
    print("Welcome to My First Program!")

    while True:
        print("\n===== MAIN MENU =====")
        print("1. To-do list")
        print("2. Expense tracker")
        print("3. Calculator")
        print("4. Password generator")
        print("5. Exit")
        choice = input("Choose 1-5: ").strip()

        if choice == "1":
            todo_menu(data)
        elif choice == "2":
            expense_menu(data)
        elif choice == "3":
            calculator()
        elif choice == "4":
            password_menu()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please choose 1 to 5.")


if __name__ == "__main__":
    main()
