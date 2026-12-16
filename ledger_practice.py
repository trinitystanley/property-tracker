# ---------------------------------------------
# Rent ledger practice
# Tracks tenants, their payments, and what they owe.
# Payments are saved in payments.csv so they persist between runs.
# ---------------------------------------------

import csv

# List of tenants. Each tenant is a dictionary with their name, house, and monthly rent.
tenants = [
    {"Name": "Jane Doe", "Address": "Maple St", "Rent": 1200},
    {"Name": "Bob Smith", "Address": "Oak Ave", "Rent": 950},
    {"Name": "Jannet Walker", "Address": "Gulf Dr", "Rent": 3000}
]

# List of allowed payment methods. Picking from a menu prevents typos like "Cash" vs "cash".
payment_methods = ["cash", "check", "deposit", "cashier's check"]


# =============================================
# FUNCTIONS
# =============================================

def show_menu():
    """Print the main menu options."""
    print()
    print("1 Add a payment")
    print("2 Show balances")
    print("3 Show totals by method")
    print("4 Quit")


def load_payments():
    """Read all payments from payments.csv and return them as a list of dictionaries."""
    loaded_payments = []
    with open("payments.csv", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # CSV gives back everything as text, so convert the amount to a number.
            row["Paid"] = int(row["Paid"])
            loaded_payments.append(row)
    # Variables inside a function disappear when it ends, so hand the list back with return.
    return loaded_payments


def save_payments(payments):
    """Write all payments back to payments.csv."""
    # Opening with "w" erases the file first, then we write everything back.
    # (Save the CSV in PyCharm before running, or the script may read an old version.)
    with open("payments.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["Tenant", "Paid", "Method"])
        writer.writeheader()
        for payment in payments:
            writer.writerow(payment)


def add_payment(payments):
    """Ask the user for a new payment, add it to the list, and save the file.

    Each input uses the same pattern:
      while True    -> keep asking until the input is valid
      try/except    -> catch errors (not a number, number too big) instead of crashing
      if + continue -> catch values that don't error but are still wrong (0, negatives)
      break         -> leave the loop once the input is valid
    """

    # --- Pick a tenant ---
    # Show a numbered menu of tenants so names can't be mistyped.
    tenant_number = 1
    for tenant in tenants:
        print(tenant_number, tenant["Name"])
        tenant_number += 1

    while True:
        try:
            tenant_choice = int(input("Pick a tenant: "))  # ValueError if not a number

            # 0 or negatives don't cause an error (tenants[-1] is the LAST tenant),
            # so they need their own check.
            if tenant_choice < 1:
                print("Invalid input. Please enter a numeric value between 1 -", len(tenants))
                continue  # jump back to the top of the loop and ask again

            # People count from 1, but lists count from 0, so subtract 1.
            picked_tenant = tenants[tenant_choice - 1]  # IndexError if the number is too big
            break  # only reached if the input was valid
        except (ValueError, IndexError):
            print("Invalid input. Please enter a numeric value between 1 -", len(tenants))

    print("You picked", picked_tenant["Name"])

    # --- Enter the amount ---
    while True:
        try:
            # input() always returns text, so wrap it in int() to make it a number.
            amount_paid = int(input("Amount paid: "))  # ValueError if not a number

            # A payment of 0 or less doesn't make sense, so ask again.
            if amount_paid < 1:
                print("Amount must be greater than 0")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a numeric value")

    # --- Pick a payment method ---
    # Same pattern as the tenant menu.
    method_number = 1
    for method in payment_methods:
        print(method_number, method)
        method_number += 1

    while True:
        try:
            method_choice = int(input("Pick a payment method: "))
            if method_choice < 1:
                print("Invalid input. Please enter a numeric value between 1 -",
                      len(payment_methods))
                continue
            # Pick from the LIST (payment_methods), not the loop variable (method).
            picked_method = payment_methods[method_choice - 1]
            break
        except (ValueError, IndexError):
            print("Invalid input. Please enter a numeric value between 1 -",
                  len(payment_methods))

    print("You picked", picked_method)

    # --- Add and save ---
    # Save only the tenant's NAME (not the whole dictionary) so it matches in show_balances.
    # payments is the SAME list as the main program's, so appending here changes it there too.
    payments.append({"Tenant": picked_tenant["Name"], "Paid": amount_paid, "Method": picked_method})
    save_payments(payments)


def show_balances(payments):
    """Print how much each tenant owes (rent minus total paid)."""
    for tenant in tenants:
        # Start at 0 for EACH tenant, so payments don't carry over between tenants.
        total = 0

        # Check every payment (this restarts from the first payment for each tenant).
        for payment in payments:
            # Only count payments that belong to this tenant.
            if tenant["Name"] == payment["Tenant"]:
                # Job 1: add up what they've paid (inside the loop).
                total = total + payment["Paid"]

        # Job 2: work out what they owe (after the loop, once all payments are counted).
        # A negative number means they overpaid (a credit).
        owed = tenant["Rent"] - total
        print(tenant["Name"], "owes", owed)


def show_totals(payments):
    """Print how much was paid in total by each payment method."""
    # Start all three totals at 0 ONCE, before the loop,
    # because we're counting across ALL payments, not per tenant.
    cash_total = 0
    check_total = 0
    other_total = 0

    # Go through every payment once and put it in the right bucket.
    for payment in payments:
        if payment["Method"] == "cash":
            cash_total += payment["Paid"]  # += is shorthand for cash_total = cash_total + ...
        elif payment["Method"] == "check":
            check_total += payment["Paid"]
        else:
            # Anything that isn't cash or check (deposit, cashier's check) lands here,
            # so no payment is ever silently skipped.
            other_total += payment["Paid"]

    print("Cash total:", cash_total)
    print("Check total:", check_total)
    print("Other total:", other_total)


# =============================================
# MAIN PROGRAM
# =============================================

# Load once at the start. The menu loop runs until the user picks Quit.
loaded_payments = load_payments()

while True:
    show_menu()
    # Compare as strings ("1", "2", ...) so bad input can't crash the menu.
    menu_choice = input("Pick an option: ")

    if menu_choice == "1":
        add_payment(loaded_payments)
    elif menu_choice == "2":
        show_balances(loaded_payments)
    elif menu_choice == "3":
        show_totals(loaded_payments)
    elif menu_choice == "4":
        print("Goodbye")
        break  # exits the menu loop, which ends the program
    else:
        print("Invalid option. Pick 1, 2, 3, or 4.")