"""
Contact Management System
Week 3 Project - Functions & Dictionaries
"""

import json
import re
from datetime import datetime, timedelta
import csv
import os

# File to store contacts
CONTACTS_FILE = "contacts_data.json"

def validate_phone(phone):
    """Validate phone number format"""
    # Remove all non-digit characters
    digits = re.sub(r'\D', '', phone)

    # Check if we have 10-15 digits (international format)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def load_contacts():
    """Load contacts from JSON file"""
    if os.path.exists(CONTACTS_FILE):
        try:
            with open(CONTACTS_FILE, 'r') as file:
                contacts = json.load(file)
                print(f"✅ Loaded {len(contacts)} contact(s) from {CONTACTS_FILE}\n")
                return contacts
        except:
            print("⚠️ Error loading contacts file. Starting fresh.\n")
            return {}
    else:
        print("✅ No existing contacts file found. Starting fresh.\n")
        return {}

def save_contacts(contacts):
    """Save contacts to JSON file"""
    with open(CONTACTS_FILE, 'w') as file:
        json.dump(contacts, file, indent=2)
    print(f"✅ Contacts saved to {CONTACTS_FILE}")

def add_contact(contacts):
    """Add a new contact to the dictionary"""
    print("\n--- ADD NEW CONTACT ---")

    # Get contact name
    while True:
        name = input("Enter contact name: ").strip()
        if name:
            if name in contacts:
                print(f"Contact '{name}' already exists!")
                choice = input("Do you want to update instead? (y/n): ").lower()
                if choice == 'y':
                    update_contact(contacts, name)
                    return contacts
            break
        print("Name cannot be empty!")

    # Get phone number with validation
    while True:
        phone = input("Enter phone number: ").strip()
        is_valid, cleaned_phone = validate_phone(phone)
        if is_valid:
            break
        print("Invalid phone number! Please enter 10-15 digits.")

    # Get email with validation
    while True:
        email = input("Enter email (optional, press Enter to skip): ").strip()
        if not email or validate_email(email):
            break
        print("Invalid email format!")

    # Get additional info
    address = input("Enter address (optional): ").strip()
    group = input("Enter group (Friends/Work/Family/Other): ").strip() or "Other"

    # Store in dictionary
    contacts[name] = {
        'phone': cleaned_phone,
        'email': email if email else None,
        'address': address if address else None,
        'group': group,
        'created_at': datetime.now().isoformat(),
        'updated_at': datetime.now().isoformat()
    }

    print(f"✅ Contact '{name}' added successfully!")
    save_contacts(contacts)
    return contacts

def search_contacts(contacts):
    """Search contacts by name (partial match)"""
    print("\n--- SEARCH CONTACT ---")
    search_term = input("Enter name to search: ").strip().lower()

    results = {}
    for name, info in contacts.items():
        if search_term in name.lower():
            results[name] = info

    display_search_results(results)

def display_search_results(results):
    """Display search results in formatted way"""
    if not results:
        print("\nNo contacts found.")
        return

    print(f"\nFound {len(results)} contact(s):")
    print("-" * 50)

    for i, (name, info) in enumerate(results.items(), 1):
        print(f"{i}. {name}")
        print(f"   📞 Phone: {info['phone']}")
        if info['email']:
            print(f"   📧 Email: {info['email']}")
        if info['address']:
            print(f"   📍 Address: {info['address']}")
        print(f"   👥 Group: {info['group']}")
        print()

def update_contact(contacts, name=None):
    """Update an existing contact"""
    print("\n--- UPDATE CONTACT ---")

    if not name:
        name = input("Enter contact name to update: ").strip()

    if name not in contacts:
        print(f"❌ Contact '{name}' not found!")
        return contacts

    print(f"\nUpdating contact: {name}")
    print("(Press Enter to keep current value)")

    current = contacts[name]

    # Update phone
    phone_input = input(f"Phone [{current['phone']}]: ").strip()
    if phone_input:
        is_valid, cleaned_phone = validate_phone(phone_input)
        if is_valid:
            current['phone'] = cleaned_phone
        else:
            print("Invalid phone number! Keeping current value.")

    # Update email
    email_input = input(f"Email [{current['email'] or 'None'}]: ").strip()
    if email_input:
        if validate_email(email_input):
            current['email'] = email_input
        else:
            print("Invalid email format! Keeping current value.")

    # Update address
    address_input = input(f"Address [{current['address'] or 'None'}]: ").strip()
    if address_input:
        current['address'] = address_input

    # Update group
    group_input = input(f"Group [{current['group']}]: ").strip()
    if group_input:
        current['group'] = group_input

    current['updated_at'] = datetime.now().isoformat()
    contacts[name] = current

    print(f"✅ Contact '{name}' updated successfully!")
    save_contacts(contacts)
    return contacts

def delete_contact(contacts):
    """Delete a contact"""
    print("\n--- DELETE CONTACT ---")
    name = input("Enter contact name to delete: ").strip()

    if name not in contacts:
        print(f"❌ Contact '{name}' not found!")
        return contacts

    # Confirm deletion
    confirm = input(f"Are you sure you want to delete '{name}'? (y/n): ").lower()
    if confirm == 'y':
        del contacts[name]
        print(f"✅ Contact '{name}' deleted successfully!")
        save_contacts(contacts)
    else:
        print("❌ Deletion cancelled.")

    return contacts

def view_all_contacts(contacts):
    """Display all contacts"""
    print(f"\n--- ALL CONTACTS ({len(contacts)} total) ---")

    if not contacts:
        print("No contacts available.")
        return

    print("=" * 60)
    for name, info in contacts.items():
        print(f"👤 {name}")
        print(f"   📞 {info['phone']}")
        if info['email']:
            print(f"   📧 {info['email']}")
        if info['address']:
            print(f"   📍 {info['address']}")
        print(f"   👥 {info['group']}")
        print("-" * 40)

def export_to_csv(contacts):
    """Export contacts to CSV file"""
    print("\n--- EXPORT TO CSV ---")

    if not contacts:
        print("No contacts to export!")
        return

    filename = input("Enter CSV filename (default: contacts.csv): ").strip()
    if not filename:
        filename = "contacts.csv"

    if not filename.endswith('.csv'):
        filename += '.csv'

    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['Name', 'Phone', 'Email', 'Address', 'Group', 'Created At', 'Updated At']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()
            for name, info in contacts.items():
                writer.writerow({
                    'Name': name,
                    'Phone': info['phone'],
                    'Email': info['email'] or '',
                    'Address': info['address'] or '',
                    'Group': info['group'],
                    'Created At': info['created_at'],
                    'Updated At': info['updated_at']
                })

        print(f"✅ Successfully exported {len(contacts)} contact(s) to {filename}")
    except Exception as e:
        print(f"❌ Error exporting to CSV: {e}")

def view_statistics(contacts):
    """Display contact statistics"""
    print("\n--- CONTACT STATISTICS ---")

    if not contacts:
        print("No contacts available.")
        return

    # Total contacts
    print(f"Total Contacts: {len(contacts)}")

    # Contacts by group
    groups = {}
    for name, info in contacts.items():
        group = info['group']
        groups[group] = groups.get(group, 0) + 1

    print("\nContacts by Group:")
    for group, count in sorted(groups.items()):
        print(f"  {group}: {count} contact(s)")

    # Recently updated (last 7 days)
    week_ago = datetime.now() - timedelta(days=7)
    recent_count = 0

    for name, info in contacts.items():
        try:
            updated_at = datetime.fromisoformat(info['updated_at'])
            if updated_at > week_ago:
                recent_count += 1
        except:
            pass

    print(f"\nRecently Updated (last 7 days): {recent_count}")

def display_menu():
    """Display the main menu"""
    print("\n" + "=" * 30)
    print("          MAIN MENU")
    print("=" * 30)
    print("1. Add New Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. View All Contacts")
    print("6. Export to CSV")
    print("7. View Statistics")
    print("8. Exit")
    print("=" * 30)

def main():
    """Main program loop"""
    print("=" * 50)
    print("      CONTACT MANAGEMENT SYSTEM")
    print("=" * 50)
    print()

    # Load existing contacts
    contacts = load_contacts()

    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == '1':
            contacts = add_contact(contacts)
        elif choice == '2':
            search_contacts(contacts)
        elif choice == '3':
            contacts = update_contact(contacts)
        elif choice == '4':
            contacts = delete_contact(contacts)
        elif choice == '5':
            view_all_contacts(contacts)
        elif choice == '6':
            export_to_csv(contacts)
        elif choice == '7':
            view_statistics(contacts)
        elif choice == '8':
            save_contacts(contacts)
            print("\n" + "=" * 50)
            print("Thank you for using Contact Management System!")
            print("=" * 50)
            break
        else:
            print("❌ Invalid choice! Please enter 1-8.")

if __name__ == "__main__":
    main()
