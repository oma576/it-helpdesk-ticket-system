"""
IT Help Desk Ticket System
A command-line app for creating, tracking, assigning, and resolving IT support tickets.
Tickets are saved to tickets.json so they are still there the next time the program runs.

Author: Omar Swoope
"""

import json
import os
from datetime import datetime

DATA_FILE = "tickets.json"
PRIORITY_NAMES = {1: "Critical", 2: "High", 3: "Medium", 4: "Low"}


def now():
    """Return the current date and time as a readable string."""
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def ask_int(prompt, low, high):
    """Keep asking until the user types a whole number between low and high."""
    while True:
        answer = input(prompt).strip()
        if answer.isdigit() and low <= int(answer) <= high:
            return int(answer)
        print(f"Please enter a number from {low} to {high}.")


def ask_text(prompt):
    """Keep asking until the user types something that isn't blank."""
    while True:
        answer = input(prompt).strip()
        if answer != "":
            return answer
        print("This field can't be blank.")


class SupportTicket:
    def __init__(self, ticket_id, description, priority, status="Open",
                 created="", assigned_to="Unassigned", resolved="", resolution_note=""):
        self.ticket_id = ticket_id
        self.description = description
        self.priority = priority
        self.status = status
        self.created = created if created else now()
        self.assigned_to = assigned_to
        self.resolved = resolved
        self.resolution_note = resolution_note

    def resolve(self, note):
        if self.status == "Resolved":
            print(f"Ticket {self.ticket_id} is already resolved.")
            return False
        self.status = "Resolved"
        self.resolved = now()
        self.resolution_note = note
        return True

    def display(self):
        print(f"Ticket #{self.ticket_id}  [{PRIORITY_NAMES[self.priority]}]  {self.status}")
        print(f"  Issue:       {self.description}")
        print(f"  Assigned to: {self.assigned_to}")
        print(f"  Created:     {self.created}")
        if self.status == "Resolved":
            print(f"  Resolved:    {self.resolved}")
            print(f"  Resolution:  {self.resolution_note}")

    def to_dict(self):
        """Turn the ticket into a dictionary so it can be saved as JSON."""
        return {
            "ticket_id": self.ticket_id,
            "description": self.description,
            "priority": self.priority,
            "status": self.status,
            "created": self.created,
            "assigned_to": self.assigned_to,
            "resolved": self.resolved,
            "resolution_note": self.resolution_note,
        }


class HelpDesk:
    def __init__(self, data_file=DATA_FILE):
        self.data_file = data_file
        self.tickets = []
        self.next_ticket_id = 101
        self.load()

    # ---------- saving and loading ----------

    def load(self):
        """Load tickets from the JSON file. If there is no file yet, start with sample tickets."""
        if not os.path.exists(self.data_file):
            self.add_sample_tickets()
            return
        try:
            with open(self.data_file, "r") as file:
                data = json.load(file)
            self.tickets = [SupportTicket(**t) for t in data["tickets"]]
            self.next_ticket_id = data["next_ticket_id"]
        except (json.JSONDecodeError, KeyError, TypeError):
            print(f"Warning: {self.data_file} could not be read. Starting with an empty ticket list.")
            self.tickets = []

    def save(self):
        data = {
            "next_ticket_id": self.next_ticket_id,
            "tickets": [t.to_dict() for t in self.tickets],
        }
        with open(self.data_file, "w") as file:
            json.dump(data, file, indent=2)

    def add_sample_tickets(self):
        samples = [
            ("Campus network outage", 1),
            ("Printer toner replacement", 4),
            ("Student Wi-Fi connection issue", 3),
            ("Classroom projector not working", 2),
        ]
        for description, priority in samples:
            self.tickets.append(SupportTicket(self.next_ticket_id, description, priority))
            self.next_ticket_id += 1
        self.save()

    # ---------- helpers ----------

    def find_ticket(self, ticket_id):
        for ticket in self.tickets:
            if ticket.ticket_id == ticket_id:
                return ticket
        return None

    def ask_for_ticket(self):
        """Ask for a ticket ID and return the ticket, or None if it doesn't exist."""
        answer = input("Enter ticket ID: ").strip()
        if not answer.isdigit():
            print("Ticket IDs are numbers, like 101.")
            return None
        ticket = self.find_ticket(int(answer))
        if ticket is None:
            print(f"No ticket found with ID {answer}.")
        return ticket

    # ---------- menu actions ----------

    def show_summary(self):
        print("\n===== TICKET SUMMARY =====")
        for priority in range(1, 5):
            matching = [t for t in self.tickets if t.priority == priority]
            open_count = len([t for t in matching if t.status == "Open"])
            print(f"{PRIORITY_NAMES[priority]:<9} total={len(matching)}  open={open_count}  "
                  f"resolved={len(matching) - open_count}")

    def view_tickets(self):
        self.show_summary()
        print("\n1. Critical  2. High  3. Medium  4. Low  5. All open tickets  6. Back")
        choice = ask_int("Which tickets? ", 1, 6)
        if choice == 6:
            return
        if choice == 5:
            results = [t for t in self.tickets if t.status == "Open"]
            title = "OPEN"
        else:
            results = [t for t in self.tickets if t.priority == choice]
            title = PRIORITY_NAMES[choice].upper()
        print(f"\n===== {title} TICKETS =====")
        if not results:
            print("No tickets here.")
        for ticket in results:
            ticket.display()
            print()

    def add_ticket(self):
        description = ask_text("Describe the issue: ")
        priority = ask_int("Priority (1=Critical, 2=High, 3=Medium, 4=Low): ", 1, 4)
        ticket = SupportTicket(self.next_ticket_id, description, priority)
        self.tickets.append(ticket)
        self.next_ticket_id += 1
        self.save()
        print(f"Ticket #{ticket.ticket_id} created.")

    def assign_ticket(self):
        ticket = self.ask_for_ticket()
        if ticket is None:
            return
        if ticket.status == "Resolved":
            print("That ticket is already resolved.")
            return
        ticket.assigned_to = ask_text("Technician name: ")
        self.save()
        print(f"Ticket #{ticket.ticket_id} assigned to {ticket.assigned_to}.")

    def resolve_ticket(self):
        ticket = self.ask_for_ticket()
        if ticket is None:
            return
        if ticket.status == "Resolved":
            print(f"Ticket #{ticket.ticket_id} is already resolved.")
            return
        note = ask_text("How was it fixed? ")
        if ticket.resolve(note):
            self.save()
            print(f"Ticket #{ticket.ticket_id} resolved.")

    def search_tickets(self):
        keyword = ask_text("Search for: ").lower()
        results = [t for t in self.tickets
                   if keyword in t.description.lower() or keyword in t.assigned_to.lower()]
        print(f"\n{len(results)} ticket(s) found for '{keyword}':")
        for ticket in results:
            ticket.display()
            print()

    def show_report(self):
        total = len(self.tickets)
        resolved = len([t for t in self.tickets if t.status == "Resolved"])
        open_tickets = [t for t in self.tickets if t.status == "Open"]
        unassigned = len([t for t in open_tickets if t.assigned_to == "Unassigned"])

        print("\n===== HELP DESK REPORT =====")
        print(f"Total tickets:     {total}")
        print(f"Open:              {len(open_tickets)}")
        print(f"Resolved:          {resolved}")
        if total > 0:
            print(f"Resolution rate:   {resolved / total * 100:.0f}%")
        print(f"Open & unassigned: {unassigned}")

        workload = {}
        for ticket in open_tickets:
            workload[ticket.assigned_to] = workload.get(ticket.assigned_to, 0) + 1
        if workload:
            print("\nOpen tickets by technician:")
            for tech, count in sorted(workload.items()):
                print(f"  {tech:<15} {count}")


def main():
    desk = HelpDesk()
    while True:
        print("\n===== OWL IT HELP DESK =====")
        print("1. View tickets")
        print("2. Add new ticket")
        print("3. Assign ticket to technician")
        print("4. Resolve ticket")
        print("5. Search tickets")
        print("6. Help desk report")
        print("7. Exit")
        choice = ask_int("Enter choice: ", 1, 7)

        if choice == 1:
            desk.view_tickets()
        elif choice == 2:
            desk.add_ticket()
        elif choice == 3:
            desk.assign_ticket()
        elif choice == 4:
            desk.resolve_ticket()
        elif choice == 5:
            desk.search_tickets()
        elif choice == 6:
            desk.show_report()
        else:
            print("Tickets saved. Goodbye!")
            break


if __name__ == "__main__":
    main()
