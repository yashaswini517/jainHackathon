
from datetime import datetime

farmers = []
shops = []
allocations = []

# 1. Register farmer produce
def register_farmer():
    print("\n--- Farmer Registration ---")

    farmer_id = len(farmers) + 1
    name = input("Farmer name: ")
    produce = input("Produce name: ").lower()
    quantity = float(input("Available quantity (kg): "))
    harvest = input("Harvest date and time (YYYY-MM-DD HH:MM): ")
    location = input("Farmer location: ")

    # Check duplicate listing
    for f in farmers:
        if (f["name"].lower() == name.lower()
                and f["produce"] == produce
                and f["harvest"] == harvest):
            print("Duplicate listing detected!")
            return

    farmers.append({
        "id": farmer_id,
        "name": name,
        "produce": produce,
        "quantity": quantity,
        "harvest": harvest,
        "location": location
    })

    print("Farmer registered successfully!")


# 2. Register shop demand
def register_shop():
    print("\n--- Shop Registration ---")

    shop_id = len(shops) + 1
    name = input("Shop name: ")
    produce = input("Required produce: ").lower()
    demand = float(input("Required quantity (kg): "))
    location = input("Shop location: ")
    max_distance = float(input("Maximum delivery distance (km): "))

    shops.append({
        "id": shop_id,
        "name": name,
        "produce": produce,
        "demand": demand,
        "location": location,
        "max_distance": max_distance
    })

    print("Shop demand registered successfully!")


# 3. Calculate simulated distance
def calculate_distance(loc1, loc2):
    distances = {
        ("Bangalore", "Koramangala"): 5,
        ("Bangalore", "Jayanagar"): 7,
        ("Koramangala", "Jayanagar"): 4,
        ("Jayanagar", "Koramangala"): 4
    }

    if loc1.lower() == loc2.lower():
        return 0

    key = (loc1, loc2)
    reverse_key = (loc2, loc1)

    return distances.get(
        key, distances.get(reverse_key, 10)
    )


# 4. Match farmers with shops
def match_produce():
    print("\n--- Produce Matching ---")

    allocations.clear()

    remaining_supply = {
        f["id"]: f["quantity"] for f in farmers
    }

    remaining_demand = {
        s["id"]: s["demand"] for s in shops
    }

    current_time = datetime.now()

    for shop in shops:
        for farmer in farmers:

            if remaining_demand[shop["id"]] <= 0:
                break

            if remaining_supply[farmer["id"]] <= 0:
                continue

            if farmer["produce"] != shop["produce"]:
                continue

            harvest_time = datetime.strptime(
                farmer["harvest"], "%Y-%m-%d %H:%M"
            )

            age_hours = (
                current_time - harvest_time
            ).total_seconds() / 3600

            # Freshness limit: 48 hours
            if age_hours < 0 or age_hours > 48:
                continue

            distance = calculate_distance(
                farmer["location"], shop["location"]
            )

            if distance > shop["max_distance"]:
                continue

            # Allocate without exceeding supply or demand
            quantity = min(
                remaining_supply[farmer["id"]],
                remaining_demand[shop["id"]]
            )

            remaining_supply[farmer["id"]] -= quantity
            remaining_demand[shop["id"]] -= quantity

            allocations.append({
                "farmer": farmer["name"],
                "shop": shop["name"],
                "produce": farmer["produce"],
                "quantity": quantity,
                "distance": distance
            })

    print("\nMatching Results")

    if not allocations:
        print("No valid matches found.")

    for a in allocations:
        print(
            f'{a["farmer"]} -> {a["shop"]} | '
            f'{a["produce"]} | {a["quantity"]} kg | '
            f'{a["distance"]} km'
        )

    # Display unfulfilled demand
    print("\n--- Unfulfilled Shop Demand ---")

    unfulfilled = []

    for shop in shops:
        remaining = remaining_demand[shop["id"]]

        if remaining > 0:
            unfulfilled.append((shop["name"], remaining))
            print(f'{shop["name"]}: {remaining} kg')

    if not unfulfilled:
        print("All shop demands fulfilled!")

    # Display unsold produce
    print("\n--- Unsold Farmer Produce ---")

    unsold = []

    for farmer in farmers:
        remaining = remaining_supply[farmer["id"]]

        if remaining > 0:
            unsold.append((farmer["name"], remaining))
            print(f'{farmer["name"]}: {remaining} kg')

    if not unsold:
        print("No unsold produce!")

    # Rank by remaining quantity (highest first)
    print("\n--- Demand Ranking ---")
    for name, qty in sorted(
        unfulfilled, key=lambda x: x[1], reverse=True
    ):
        print(f"{name}: {qty} kg unfulfilled")

    print("\n--- Unsold Produce Ranking ---")
    for name, qty in sorted(
        unsold, key=lambda x: x[1], reverse=True
    ):
        print(f"{name}: {qty} kg unsold")


# 5. Display all farmers
def view_farmers():
    print("\n--- Registered Farmers ---")
    for f in farmers:
        print(f)


# 6. Display all shops
def view_shops():
    print("\n--- Registered Shops ---")
    for s in shops:
        print(s)


# Main menu
while True:
    print("\n====== FARMER-TO-SHOP PRODUCE MATCHER ======")
    print("1. Register Farmer")
    print("2. Register Shop")
    print("3. Match Produce")
    print("4. View Farmers")
    print("5. View Shops")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        register_farmer()

    elif choice == "2":
        register_shop()

    elif choice == "3":
        match_produce()

    elif choice == "4":
        view_farmers()

    elif choice == "5":
        view_shops()

    elif choice == "6":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice. Try again.")
