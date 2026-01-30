# Contact Management System

A command-line contact management system built with Python that allows you to store, search, update, and manage your contacts.

## Features

- Add new contacts with validation
- Search contacts by name
- Update existing contacts
- Delete contacts
- View all contacts
- Export contacts to CSV
- View contact statistics
- Persistent storage using JSON

## Requirements

- Python 3.6 or higher

## How to Run

```bash
python3 contact_management.py
```

Or using npm:

```bash
npm start
```

## Usage

When you run the program, you'll see a menu with the following options:

1. **Add New Contact** - Add a new contact with name, phone, email, address, and group
2. **Search Contact** - Search for contacts by name (partial match supported)
3. **Update Contact** - Update an existing contact's information
4. **Delete Contact** - Remove a contact from the system
5. **View All Contacts** - Display all stored contacts
6. **Export to CSV** - Export all contacts to a CSV file
7. **View Statistics** - View contact statistics including group distribution
8. **Exit** - Save and exit the program

## Data Storage

Contacts are automatically saved to `contacts_data.json` in the same directory as the script.

## Validation

- **Phone numbers**: Must contain 10-15 digits (international format supported)
- **Email addresses**: Must be in valid email format (e.g., user@example.com)
