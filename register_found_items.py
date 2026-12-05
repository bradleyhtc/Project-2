
def generate_next_item_id(items: list[dict]) -> int:
    """Generate the next sequential item ID (starts at 101 if empty)."""
    if not items:
        return 101
    highest_id = max(item.get("item_id", 100) for item in items)
    return highest_id + 1


def register_found_item(items: list[dict]) -> dict:
    """Prompt the user for found item details, add to items list, and return it."""
    print("\n--- Register Found Item ---")

    while True:
        item_name = input("Item name: ").strip()
        if item_name:
            break
        print("Item name cannot be empty. Please try again.")

    while True:
        category = input("Category (e.g., Accessories, Electronics, IDs, Books): ").strip()
        if category:
            break
        print("Category cannot be empty. Please try again.")

    description = input("Description: ").strip()

    while True:
        location = input("Location found: ").strip()
        if location:
            break
        print("Location cannot be empty. Please try again.")

    default_date = date.today().isoformat()
    date_input = input(f"Date reported (YYYY-MM-DD) [default: {default_date}]: ").strip()
    date_reported = date_input if date_input else default_date

    new_item = {
        "item_id": generate_next_item_id(items),
        "item_name": item_name,
        "category": category,
        "description": description,
        "location": location,
        "date_reported": date_reported,
        "record_type": "Found",
        "status": "Found",  # Can be updated later (e.g., "Claimed") by Member 4
    }

    items.append(new_item)
    print(f"\nFound item recorded! Assigned Item ID: {new_item['item_id']}")
    return new_item


def search_items(items: list[dict]) -> list[dict]:
    """Search items by item name or category (partial, case-insensitive match)."""
    print("\n--- Search Items ---")
    if not items:
        print("No item records available to search.")
        return []

    print("Search by:")
    print("1. Item Name")
    print("2. Category")
    choice = input("Enter choice (1 or 2): ").strip()

    if choice == "1":
        field = "item_name"
        label = "item name"
    elif choice == "2":
        field = "category"
        label = "category"
    else:
        print("Invalid choice. Please enter 1 or 2.")
        return []

    query = input(f"Enter {label} to search for: ").strip().lower()
    if not query:
        print("Search term cannot be empty.")
        return []

    matches = [
        item for item in items
        if query in str(item.get(field, "")).lower()
    ]

    if not matches:
        print(f"No matching items found for {label} '{query}'.")
        return []

    print(f"\nFound {len(matches)} matching item(s):")
    for item in matches:
        print(
            f"- [ID: {item['item_id']}] {item['item_name']} | "
            f"Category: {item['category']} | Type: {item['record_type']} | "
            f"Status: {item['status']} | Location: {item['location']} | "
            f"Date: {item['date_reported']}"
        )
        if item.get("description"):
            print(f"  Description: {item['description']}")

    return matches


# Quick standalone test so you can run this file by itself before merging
if __name__ == "__main__":
    sample_items = [
        {
            "item_id": 101,
            "item_name": "Black wallet",
            "category": "Accessories",
            "description": "Black leather wallet",
            "location": "Library",
            "date_reported": "2026-11-28",
            "record_type": "Lost",
            "status": "Lost",
        }
    ]
    register_found_item(sample_items)
    search_items(sample_items)

from datetime import date


def generate_next_item_id(items: list[dict]) -> int:
    """Generate the next sequential item ID (starts at 101 if empty)."""
    if not items:
        return 101
    highest_id = max(item.get("item_id", 100) for item in items)
    return highest_id + 1


def register_found_item(items: list[dict]) -> dict:
    """Prompt the user for found item details, add to items list, and return it."""
    print("\n--- Register Found Item ---")

    while True:
        item_name = input("Item name: ").strip()
        if item_name:
            break
        print("Item name cannot be empty. Please try again.")

    while True:
        category = input("Category (e.g., Accessories, Electronics, IDs, Books): ").strip()
        if category:
            break
        print("Category cannot be empty. Please try again.")

    description = input("Description: ").strip()

    while True:
        location = input("Location found: ").strip()
        if location:
            break
        print("Location cannot be empty. Please try again.")

    default_date = date.today().isoformat()
    date_input = input(
        f"Date reported (YYYY-MM-DD) [default: {default_date}]: "
    ).strip()
    date_reported = date_input if date_input else default_date

    new_item = {
        "item_id": generate_next_item_id(items),
        "item_name": item_name,
        "category": category,
        "description": description,
        "location": location,
        "date_reported": date_reported,
        "record_type": "Found",
        "status": "Found",
    }

    items.append(new_item)
    print(f"\nFound item recorded! Assigned Item ID: {new_item['item_id']}")
    return new_item


def search_items(items: list[dict]) -> list[dict]:
    """Search items by item name or category (partial, case-insensitive match)."""
    print("\n--- Search Items ---")

    if not items:
        print("No item records available to search.")
        return []

    print("Search by:")
    print("1. Item Name")
    print("2. Category")
    choice = input("Enter choice (1 or 2): ").strip()

    if choice == "1":
        field = "item_name"
        label = "item name"
    elif choice == "2":
        field = "category"
        label = "category"
    else:
        print("Invalid choice. Please enter 1 or 2.")
        return []

    query = input(f"Enter {label} to search for: ").strip().lower()

    if not query:
        print("Search term cannot be empty.")
        return []

    matches = [
        item for item in items
        if query in str(item.get(field, "")).lower()
    ]

    if not matches:
        print(f"No matching items found for {label} '{query}'.")
        return []

    print(f"\nFound {len(matches)} matching item(s):")

    for item in matches:
        print(
            f"- [ID: {item['item_id']}] {item['item_name']} | "
            f"Category: {item['category']} | Type: {item['record_type']} | "
            f"Status: {item['status']} | Location: {item['location']} | "
            f"Date: {item['date_reported']}"
        )

        if item.get("description"):
            print(f"  Description: {item['description']}")

    return matches


if __name__ == "__main__":
    sample_items = [
        {
            "item_id": 101,
            "item_name": "Black wallet",
            "category": "Accessories",
            "description": "Black leather wallet",
            "location": "Library",
            "date_reported": "2026-11-28",
            "record_type": "Lost",
            "status": "Lost",
        }
    ]

    register_found_item(sample_items)
    search_items(sample_items)
