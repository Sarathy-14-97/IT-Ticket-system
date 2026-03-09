class TicketSystem:
    
    def __init__(self):
        self.tickets = {}      
        self.ticket_id = 1     

    def create_ticket(self):
        name = input("Enter your name: ")
        issue = input("Enter issue details: ")

        self.tickets[self.ticket_id] = {
            "name": name,
            "issue": issue,
            "status": "Open"
        }

        print(f"Ticket created successfully! Ticket ID: {self.ticket_id}")
        self.ticket_id += 1

    def view_tickets(self):
        if not self.tickets:
            print("Tickets NA")
            return

        print("\n Ticket List ")

        print("------------------------")
        for tid, details in self.tickets.items():
            print(f"ID: {tid}")
            print(f"User: {details['name']}")
            print(f"Issue: {details['issue']}")
            print(f"Status: {details['status']}")
            print("------------------------")

    def close_ticket(self):
        tid = int(input("Enter Ticket ID to close: "))

        if tid in self.tickets:
            self.tickets[tid]["status"] = "Closed"
            print("Ticket closed successfully!")
        else:
            print("Invalid Ticket ID.")

    def menu(self):
        while True:
            print("\n===== IT Ticket Management System =====")
            print("1. Create Ticket")
            print("2. View Tickets")
            print("3. Close Ticket")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.create_ticket()
            elif choice == "2":
                self.view_tickets()
            elif choice == "3":
                self.close_ticket()
            elif choice == "4":
                print("Exiting system...")
                break
            else:
                print("Invalid choice! Try again.")
                
system = TicketSystem()
system.menu()