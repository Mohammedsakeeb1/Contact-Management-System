import sys


class ContactManager:
    """Manages contact storage and operations using a dictionary (Hash Map)."""

    def __init__(self):
        # Hash map mapping phone_number (key) -> contact details dictionary (value)
        self.contacts = {}

    def validate_phone(self, phone: str) -> str:
        """Validates that phone number contains 10 to 15 digits."""
        phone = phone.strip()
        if not phone.isdigit():
            raise ValueError("Phone number must contain only digits.")
        if not (10 <= len(phone) <= 15):
            raise ValueError("Phone number must be between 10 and 15 digits long.")
        return phone

    def validate_email(self, email: str) -> str:
        """Validates basic email structure."""
        email = email.strip()
        if email and ("@" not in email or "." not in email or email.startswith("@")):
            raise ValueError("Invalid email format. (e.g., user@example.com)")
        return email

    def add_contact(self, name: str, phone: str, email: str) -> None:
        """Adds a new contact. O(1) time complexity."""
        phone = self.validate_phone(phone)
        email = self.validate_email(email)
        name = name.strip()

        if not name:
            raise ValueError("Contact name cannot be empty.")

        # Duplicate check - Hash Map key lookup in O(1)
        if phone in self.contacts:
            raise KeyError(f"Contact with phone number '{phone}' already exists.")

        self.contacts[phone] = {"name": name, "email": email if email else "N/A"}
        print(f"\nSuccess: Contact for '{name}' added successfully.")

    def search_contact(self, query: str) -> None:
        """Searches contact by phone number O(1) or name O(n)."""
        query = query.strip()
        if not query:
            raise ValueError("Search query cannot be empty.")

        # Direct Hash Map lookup if query is a phone number
        if query in self.contacts:
            details = self.contacts[query]
            print("\n--- Contact Found ---")
            print(f"Phone : {query}")
            print(f"Name  : {details['name']}")
            print(f"Email : {details['email']}")
            return

        # Name search (Linear scan through hash map values)
        matches = [
            (phone, details)
            for phone, details in self.contacts.items()
            if query.lower() in details["name"].lower()
        ]

        if matches:
            print(f"\n--- Found {len(matches)} Matching Contact(s) ---")
            for phone, details in matches:
                print(
                    f"Name: {details['name']} | Phone: {phone} | Email: {details['email']}"
                )
        else:
            print("\nNo matching contact found.")

    def update_contact(self, phone: str) -> None:
        """Updates contact details using phone key. O(1) lookup."""
        phone = self.validate_phone(phone)

        if phone not in self.contacts:
            raise KeyError(f"No contact found with phone number '{phone}'.")

        current = self.contacts[phone]
        print(
            f"\nUpdating Contact: {current['name']} (Press Enter to keep current value)"
        )

        new_name = input(f"New Name [{current['name']}]: ").strip()
        new_email = input(f"New Email [{current['email']}]: ").strip()

        if new_name:
            current["name"] = new_name

        if new_email:
            new_email = self.validate_email(new_email)
            current["email"] = new_email

        print(f"\nSuccess: Contact '{current['name']}' updated successfully.")

    def delete_contact(self, phone: str) -> None:
        """Deletes a contact by phone number. O(1) time complexity."""
        phone = self.validate_phone(phone)

        if phone not in self.contacts:
            raise KeyError(f"No contact found with phone number '{phone}'.")

        deleted = self.contacts.pop(phone)
        print(f"\nSuccess: Removed '{deleted['name']}' from contacts.")

    def display_all(self) -> None:
        """Displays all contacts stored in the hash map."""
        if not self.contacts:
            print("\nContact list is currently empty.")
            return

        print(f"\n{'='*55}")
        print(f"{'PHONE NUMBER':<18} | {'NAME':<20} | {'EMAIL':<15}")
        print(f"{'='*55}")
        for phone, details in self.contacts.items():
            print(f"{phone:<18} | {details['name']:<20} | {details['email']:<15}")
        print(f"{'='*55}")


def main():
    manager = ContactManager()

    while True:
        print("\n===== CONTACT MANAGEMENT SYSTEM =====")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. View All Contacts")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        try:
            if choice == "1":
                name = input("Enter Name: ")
                phone = input("Enter Phone Number (10-15 digits): ")
                email = input("Enter Email (optional): ")
                manager.add_contact(name, phone, email)

            elif choice == "2":
                query = input("Enter Name or Phone Number to search: ")
                manager.search_contact(query)

            elif choice == "3":
                phone = input("Enter Phone Number of contact to update: ")
                manager.update_contact(phone)

            elif choice == "4":
                phone = input("Enter Phone Number of contact to delete: ")
                manager.delete_contact(phone)

            elif choice == "5":
                manager.display_all()

            elif choice == "6":
                print("\nExiting system. Goodbye!")
                sys.exit(0)

            else:
                print("\nError: Invalid choice. Please select an option from 1 to 6.")

        except (ValueError, KeyError) as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()