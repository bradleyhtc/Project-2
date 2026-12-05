from report_lost_items import report_lost_item
from register_found_items import register_found_item, search_items
from update_item_status import update_item_status


def main():
    item_records = []

    while True:
        try:
            print("LOST AND FOUND MANAGEMENT")

            print("1. Report a Lost Item")
            print("2. Register a Found Item")
            print("3. Search for an Item")
            print("4. View All Item Records")
            print("5. Update Item Status")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice not in ["1", "2", "3", "4", "5", "6"]:
                print("Invalid Choice. Please try again.")
                continue

            if choice == "6":
                print("Thank you for using the Lost and Found Management System.")
                break

            elif choice == "1":
                report_lost_item(item_records)

            elif choice == "2":
                register_found_item(item_records)

            elif choice == "3":
                search_items(item_records)

            elif choice == "4":
                view_all_item_records(item_records)

            elif choice == "5":
                update_item_status(item_records)

        except (EOFError, KeyboardInterrupt):
            print("\nProgram interrupted.")
            break

def view_all_item_records(item_records):
    print("\n--- ALL ITEM RECORDS ---")

    if not item_records:
        print("No item records available.")
        return

    for item in item_records:
        print("\nItem ID:", item["item_id"])
        print("Item Name:", item["item_name"])
        print("Category:", item["category"])
        print("Description:", item["description"])
        print("Location:", item["location"])
        print("Date Reported:", item["date_reported"])
        print("Record Type:", item["record_type"])
        print("Status:", item["status"])
        print("--------------------------")


main()

