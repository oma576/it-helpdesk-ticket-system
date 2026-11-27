# IT Help Desk Ticket System

A command-line ticketing system written in Python for logging, prioritizing, assigning, and resolving IT support requests, the same workflow a real help desk uses. Tickets are saved to a JSON file, so they're still there the next time you run the program.

It started as a class assignment in CSE 1321 at Kennesaw State University. I expanded it into a full tool with saved data, technician assignment, search, and reporting.

## Features

- **Create tickets** with a description and a priority level (Critical, High, Medium, Low)
- **Assign tickets** to a technician
- **Resolve tickets** with a note on how the issue was fixed and a timestamp
- **View tickets** by priority, or all open tickets at once
- **Search** tickets by keyword or technician name
- **Help desk report**: totals, resolution rate, unassigned tickets, and open workload per technician
- **Saved data**: everything is stored in `tickets.json` and loaded automatically on startup
- **Input validation**: bad input (letters where a number belongs, blank fields, out-of-range choices) gets a clear message instead of crashing the program

## How to run

You need Python 3.8 or newer. No extra packages are required.

```bash
git clone https://github.com/oma576/it-helpdesk-ticket-system.git
cd it-helpdesk-ticket-system
python3 helpdesk.py
```

The first time you run it, the program creates `tickets.json` with four sample tickets so there's something to work with.

## Sample output

```
===== OWL IT HELP DESK =====
1. View tickets
2. Add new ticket
3. Assign ticket to technician
4. Resolve ticket
5. Search tickets
6. Help desk report
7. Exit
Enter choice: 4
Enter ticket ID: 101
How was it fixed? Restarted core switch; service restored
Ticket #101 resolved.

Enter choice: 6

===== HELP DESK REPORT =====
Total tickets:     5
Open:              4
Resolved:          1
Resolution rate:   20%
Open & unassigned: 3

Open tickets by technician:
  Priya           1
  Unassigned      3

Enter choice: 1

===== TICKET SUMMARY =====
Critical  total=1  open=0  resolved=1
High      total=2  open=2  resolved=0
Medium    total=1  open=1  resolved=0
Low       total=1  open=1  resolved=0
```

## How it's built

| Part | What it does |
|---|---|
| `SupportTicket` class | Holds one ticket's details (ID, issue, priority, status, technician, timestamps) and knows how to resolve and display itself |
| `HelpDesk` class | Manages the list of tickets: loading and saving, adding, assigning, resolving, searching, and reporting |
| `tickets.json` | Where tickets are stored between runs (created automatically) |
| `ask_int()` / `ask_text()` | Helper functions that keep asking until the user gives valid input |

**Concepts used:** object-oriented programming (classes, objects, methods), lists and dictionaries, list comprehensions, file I/O with JSON, error handling with `try/except`, and the `datetime` module.

## What I'd add next

- A SQLite database in place of the JSON file
- Separate logins for technicians and end users
- Exporting the report to a CSV file

## Author

**Omar Swoope** · Information Technology student at Kennesaw State University
