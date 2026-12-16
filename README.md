# Property Tracker

A rent and property tracker I'm building for my family's rental business.

## Why I'm building this
My family owns and manages several rental houses. Rent comes in as cash, checks, and
deposits across multiple accounts, and at tax time everything has to be rebuilt by hand
from bank statements. I'm building a tool to track rent and payments as they happen,
so the business side is organized all year.

## Current status: in progress
Right now this is a command-line Python app (`ledger_practice.py`) where I'm building
the core logic before moving to a web app.

**What works so far:**
- Add payments by picking a tenant and payment method from numbered menus (no typos)
- Input validation: bad input asks again instead of crashing or saving bad data
- Show each tenant's balance (rent minus payments, including credits for overpayment)
- Show payment totals by method (cash, check, other)
- Payments are saved to a CSV file and persist between runs

## Planned
- Rebuild as a Django web app that works on phones
- Rent board (paid / due soon / late)
- Tenants, leases, and a full charges-and-payments ledger
- Tax-season tools: bank statement import and year-end summaries

## Tech
Python, CSV (now) → Django, SQLite/PostgreSQL (planned)

## Note
All data in this repo is fake. No real tenant or financial information is stored here.

## Dev log
See `DEVLOG.md` for what I've learned and built along the way.