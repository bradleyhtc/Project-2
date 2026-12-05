from datetime import datetime



def get_the_required_input(prompt):
    """Collect a non-empty input from the user."""
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field must not be empty.")

def get_the_report_date():
    """Collect a valid date in the YYYY-MM-DD order."""
    while True:
        date_reported = input(
            "Enter the date reported (YYYY-MM-DD):"
        ).strip()

        try:
            parsed_date = datetime.strptime(
                date_reported,"%Y-%m-%d"
            )

            if parsed_date.strftime("%Y-%m-%d") != date_reported:
                print("Please ensure to use the YYYY-MM-DD format!")
                continue

            return date_reported


        except ValueError:
            print("Invalid date. Please enter a valid YYYY-MM-DD date.")

def report_lost_item(item_records):
    """Report any lost item and save it to the shared records list."""
    print("\n--- REPORT LOST ITEM ---")

    name = get_the_required_input("ENTER ITEM NAME:")
    category = get_the_required_input("ENTER ITEM CATEGORY:")
    description = get_the_required_input("ENTER ITEM DESCRIPTION:")
    location = get_the_required_input("ENTER POSSIBLE LOCATION IT WENT MISSING:")
    date_reported = get_the_report_date()

    item_id = max(
        (item["item_id"] for item in item_records),
        default=0
    ) +1

    lost_item = {
        "item_id": item_id,
        "item_name": name,
        "category": category,
        "description": description,
        "location": location,
        "date_reported": date_reported,
        "record_type": "Lost",
        "status": "Lost"
    }
    item_records.append(lost_item)

    print("\nLost item reported successfully!")
    print("Item ID:", item_id)
    print("Item Name:", name)
    print("Status: Lost")


