# IT Help Desk Ticket System

**A program that tracks IT support requests from "my printer is broken" to "fixed," the same way a real help desk does.**

When someone has a tech problem, a help desk opens a **ticket**: a record of the issue, how urgent it is, who's working on it, and how it was fixed. This program does that from the command line. You can log new issues, set their priority, assign them to a technician, mark them resolved with a note, search past tickets, and get a report on how the team is doing. Tickets are saved to a file, so nothing is lost when you close the program.

It started as a class assignment in CSE 1321 at Kennesaw State University. I expanded it into a full tool with saved data, technician assignment, search, and reporting.

| Real help desk task | How this program handles it |
|---|---|
| A user reports a problem | **Add ticket** with a description and priority |
| Urgent issues get handled first | Priorities: **Critical, High, Medium, Low** |
| A tech takes ownership | **Assign** the ticket to a technician |
| The fix is recorded for next time | **Resolve** with a note and timestamp |
| "Has this happened before?" | **Search** by keyword or technician |
| A manager checks the team's workload | **Report**: resolution rate, unassigned tickets, open tickets per tech |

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

<details>
<summary><b>📖 Key terms, explained simply</b> (click to expand)</summary>

| Term | Plain-English meaning |
|---|---|
| **Ticket** | A record of one support request: the problem, its priority, who owns it, and how it was fixed. |
| **Priority** | How urgent a ticket is. A whole office offline is *Critical*; a toner refill is *Low*. |
| **Resolution rate** | The percentage of tickets that have been fixed. |
| **Command-line program** | A program you use by typing in a terminal window instead of clicking buttons. |
| **JSON file** | A simple text file format for storing data. Here it's where tickets are saved between runs. |
| **Class / object** (programming) | A blueprint (`SupportTicket`) and the individual things built from it (each ticket). |
| **Input validation** | Checking what the user typed before using it, so bad input gets a helpful message instead of crashing the program. |

</details>

## Author

**Omar Swoope** · Information Technology student at Kennesaw State University
