**End of every session:** write DEVLOG entry → Cmd + K (commit) → Cmd + Shift + K (push)
# Property Tracker – Dev Log

## 2026-12-09

**What I did:**
- Planned the project: a rent and business tracker for my family's rentals
- Decided to start with rent tracking and do a plain-Python warm-up before learning Django
- Set up PyCharm and wrote my first practice script: a rent ledger with tenants and payments

**What I learned:**
- Lists hold a collection of things; dictionaries hold labeled values (like one tenant's name, house, and rent)
- Python uses indentation for blocks, not { } like C++
- Accumulator pattern: start a total at 0, loop through items, add only the ones that match
- Nested loops: the inner loop starts over from the beginning for every item in the outer loop

**Bugs / mistakes:**
- Used braces out of C++ habit
- Wrote `for payments in payments`, which overwrote my list (use singular/plural names)
- Replaced the total each time instead of adding to it, so only the last payment counted
- Moving `total = 0` outside the outer loop made totals carry over between tenants

**Next time:**
- Rebuild the ledger from a blank file without looking

## 2026-12-10

**What I did:**
- Rebuilt the ledger from scratch from memory
- Added a second payment for Bob to test partial payments
- Wrote a new loop to total payments by method (cash vs. check) with no hints

**What I learned:**
- Brackets: [ ] for a list, { } for a dictionary
- Dictionary keys are case-sensitive ("Name" is not "name")
- Numbers need no quotes: "1200" is text and can't be added to a number
- Two separate jobs: add up payments INSIDE the loop, do rent minus paid AFTER the loop
- Where a total resets depends on what I'm counting: per tenant goes inside the outer loop, across all payments goes before the loop
- `elif` and `+=`

**Bugs / mistakes:**
- Did the subtraction inside the loop again, so a tenant with no payments showed as owing 0
- After the loop, used `payment["Paid"]` instead of my total, so it only used the last payment

**Questions / ideas:**
- What happens to a payment with a method like "deposit"? It gets skipped silently, which is bad for tax records

**Next time:**
- Handle other payment methods so nothing gets skipped
- Save and load the data from a CSV file

## 2026-12-11

**What I did:**
- Fixed Part 2 so no payment gets skipped: added an "other" bucket with `else`
- Learned to save and load data with CSV files (csv module, DictWriter, DictReader)
- Changed the script to work like a real app: load from payments.csv, add a payment, save, then report

**What I learned:**
- Labels vs. values: the brackets hold the LABEL (like "Paid"), never a value (like "deposit")
- `else` already means "everything that didn't match above," so there's no need to re-check
- Python uses `and`, `or`, `not` instead of &&, ||, !
- `print()` with nothing prints a blank line
- A CSV is plain text, so everything loads as a string. Use int() on number fields
- Opening a file with "w" erases it immediately. If the code crashes after that, the data is gone
- Real app order: load → add → save
- `.append()` adds ONE item, so a new payment must be one dictionary with { } and labels

**Bugs / mistakes:**
- Used payment[""] and payment["Method"] instead of payment["Paid"]
- Added a True/False condition instead of the amount in `else`
- Used pandas, which returns a DataFrame, not a list of dicts, and could have wiped my CSV
- Put save before load
- Passed 3 values to append() instead of one dictionary

**Next time:**
- Let the user type in a new payment with input() instead of hardcoding it
- Set up Git and GitHub (first real backup)
- 
## 2026-12-12

**What I did:**
- Replaced the hardcoded payment with user input (input())
- Tested messy input to see what breaks (lowercase names, "Cash", letters as the amount)
- Added a numbered tenant menu so names can't be mistyped

**What I learned:**
- input() always returns text, so use int(input(...)); nested functions run inside-out
- A list uses position numbers (tenants[0]); only each dictionary uses labels (tenant["Name"])
- People count from 1, lists count from 0, so use choice - 1
- A negative balance means the tenant overpaid (a credit)
- Picking from a list is safer than typing names, because there are no typos

**Bugs / mistakes:**
- Wrote input(int(...)) instead of int(input(...))
- Tried tenants["Name"] on a list
- Saved the whole tenant dictionary instead of picked_tenant["Name"], so the payment didn't match anyone

**Wins:**
- Figured out the string/int problem from the error message myself
- Predicted all 3 messy-input results correctly and suggested lowercasing as a fix

**Next time:**
- Make payment methods consistent with .lower() or a numbered menu

## 2026-12-13
**Did:** 
-Added a payment method menu and input checking (try/except + if checks), so bad input asks again instead of crashing or saving bad data.

**Learned:** 
-while True + try/except + break = keep asking until the input is valid. continue jumps back to the top of the loop. Negative indexes don't cause an error, so they need an if check.

**Bug:** 
-Singular/plural mix-up again (payment_method vs payment_methods). Also, an unsaved CSV in PyCharm made my results look wrong.

**Next:** 
-Main menu loop (add payment / show balances / show totals / quit).

## 2026-12-14
**Did:** Turned the ledger into a menu app (add payment / show balances / show totals / quit). Set up Git + GitHub and pushed the project.

**Learned:** A while True loop can run a whole program. break only exits the nearest loop. Menu choices can be compared as strings, so bad input can't crash them. .gitignore keeps junk files off GitHub.

**Bug:** Leftover code from the example (todos = []).

**Next:** Reorganize the script into functions (add_payment, show_balances, show_totals).

## 2026-12-16
**Did:** Refactored the ledger into functions (show_menu, load_payments, save_payments, add_payment, show_balances, show_totals). Wrote a README and made the repo public.

**Learned:** Variables inside a function only exist inside it (scope), so use return to hand data back. A list passed into a function is the same list, so changes inside affect the original. A function only needs the data it works with as parameters. Docstrings describe what a function does.

**Bug:** Forgot return in load_payments (gave back None). Put the totals code in a function named show_balances. Names should match what the code does.

**Next:** Start the Django tutorial.

## 2026-12-18
**Did:** Django tutorial part 1 (project, app, first view, URLs) and the first half of part 2 (database setup, models, migrations). Drafted Tenant and Payment models for the property tracker.

**Learned:** Project = whole site, app = one feature area. A view is a function that returns a page; urls.py maps addresses to views, and the project's urls include the app's urls. Model = table, field = column, ForeignKey = link between tables. makemigrations writes the change instructions; migrate applies them to the database. Rerun both whenever models.py changes.

**Bug:** Typo `names=` instead of `name=` in path(). Read errors from the bottom: last line = what, last line in my own file = where. Ran manage.py without `python` and tried to `cd` into a file.

**Design notes for my app:** Use DecimalField for money (cents, no float rounding). Use DateField for payment dates. Don't default amounts to 0. Use on_delete=PROTECT on payments so financial records can't be deleted by accident.

**Next:** Part 2 continued: playing with the API (shell) and the admin panel.