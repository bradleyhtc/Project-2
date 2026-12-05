def view_items(items):
    """Display all recorded lost and found items."""
    print("\n--- View Item Records ---")

    if not items:
        print("No item records found.")
        return

    for item in items:
        name = item.get("item_name") or item.get("name", "N/A")
        rec_type = item.get("record_type") or item.get("type", "N/A")

        print("-" * 40)
        print(f"Item ID: {item.get('item_id')}")
        print(f"Item Name: {name}")
        print(f"Category: {item.get('category')}")
        print(f"Description: {item.get('description')}")
        print(f"Location: {item.get('location')}")
        print(f"Date Reported: {item.get('date_reported')}")
        print(f"Record Type: {rec_type}")
        print(f"Status: {item.get('status')}")



def update_item_status(items):
    """Update the status of an existing item by its Item ID."""
    print("\n--- Update Item Status ---")

    if not items:
        print("No item records available to update.")
        return

    while True:
        try:
            target_id = int(input("Enter Item ID to update: ").strip())
            break
        except ValueError:
            print("Invalid input. Please enter a numeric Item ID.")

    found_item = None
    for item in items:
        if item.get("item_id") == target_id:
            found_item = item
            break

    if found_item is None:
        print(f"No item found with ID {target_id}.")
        return

    print("\nSelect new status:")
    print("1. Claimed")
    print("2. Recovered")
    print("3. Lost")
    print("4. Found")

    while True:
        choice = input("Enter choice (1-4): ").strip()
        if choice == "1":
            new_status = "Claimed"
            break
        elif choice == "2":
            new_status = "Recovered"
            break
        elif choice == "3":
            new_status = "Lost"
            break
        elif choice == "4":
            new_status = "Found"
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

    found_item["status"] = new_status
    print(f"Status updated! Item ID {target_id} is now '{new_status}'.")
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

    view_items(sample_items)
    update_item_status(sample_items)
    view_items(sample_items)
