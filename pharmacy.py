
import json
import os


DATA_FILE = "medicine_data.json"


# Load existing data or create empty file
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}


# Save the dictionary to JSON file
def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


# Add medicine
def add_medicine():
    data = load_data()

    med_id = input("Enter Medicine ID: ")
    name = input("Enter Medicine Name: ")
    price = float(input("Enter Price: "))
    quantity = int(input("Enter Quantity: "))

    data[med_id] = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    save_data(data)
    print("Medicine added successfully!")


# View all medicines
def view_medicines():
    data = load_data()

    if not data:
        print("No medicines available.")
        return

    print("\n----- Medicines List -----")
    for med_id, details in data.items():
        print(f"ID: {med_id} | Name: {details['name']} | Price: {details['price']} | Qty: {details['quantity']}")
    print("--------------------------\n")


# Update quantity of existing medicine
def update_medicine():
    data = load_data()

    med_id = input("Enter Medicine ID to update: ")

    if med_id not in data:
        print("Medicine not found!")
        return

    new_qty = int(input("Enter new quantity: "))
    data[med_id]["quantity"] = new_qty

    save_data(data)
    print("Medicine updated successfully!")


# Delete medicine
def delete_medicine():
    data = load_data()

    med_id = input("Enter Medicine ID to delete: ")

    if med_id in data:
        del data[med_id]
        save_data(data)
        print("Medicine deleted successfully!")
    else:
        print("Medicine not found!")


# Main Menu
def main():
    while True:
        print("\n==== Pharmacy Management System ====")
        print("1. Add Medicine")
        print("2. View Medicines")
        print("3. Update Medicine")
        print("4. Delete Medicine")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_medicine()
        elif choice == "2":
            view_medicines()
        elif choice == "3":
            update_medicine()
        elif choice == "4":
            delete_medicine()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()

