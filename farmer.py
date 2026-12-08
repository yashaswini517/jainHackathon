
from datetime import datetime, timedelta

farmers = []
shops = []
allocations = []


# 1. Register Farmer
def add_farmer():

    fid = input("Farmer ID: ")
    name = input("Farmer Name: ")
    produce = input("Produce: ").lower()

    # Duplicate checking
    for f in farmers:
        if f["id"] == fid and f["produce"] == produce:
            print("Duplicate listing!")
            return

    try:
        qty = float(input("Quantity (kg): "))
        hours = float(input("Freshness limit (hours): "))
        distance = float(input("Distance (km): "))

        if qty <= 0 or hours <= 0 or distance < 0:
            print("Invalid values!")
            return

        harvest = datetime.strptime(
            input("Harvest time (YYYY-MM-DD HH:MM): "),
            "%Y-%m-%d %H:%M"
        )

        if harvest > datetime.now():
            print("Invalid harvest time!")
            return

        farmers.append({
            "id": fid,
            "name": name,
            "produce": produce,
            "qty": qty,
            "remaining": qty,
            "hours": hours,
            "harvest": harvest,
            "distance": distance
        })

        print("Farmer registered successfully!")

    except ValueError:
        print("Invalid input!")


# 2. Register Shop
def add_shop():

    sid = input("Shop ID: ")
    name = input("Shop Name: ")
    produce = input("Required Produce: ").lower()

    for s in shops:
        if s["id"] == sid and s["produce"] == produce:
            print("Duplicate demand!")
            return

    try:
        demand = float(input("Required Quantity (kg): "))
        distance = float(input("Maximum Distance (km): "))

        if demand <= 0 or distance < 0:
            print("Invalid values!")
            return

        shops.append({
            "id": sid,
            "name": name,
            "produce": produce,
            "demand": demand,
            "remaining": demand,
            "distance": distance
        })

        print("Shop registered successfully!")

    except ValueError:
        print("Invalid input!")


# 3. Check Freshness
def is_fresh(f):

    expiry = f["harvest"] + timedelta(hours=f["hours"])

    return datetime.now() <= expiry


# 4. Match Farmer and Shop
def match_produce():

    allocations.clear()

    for f in farmers:
        f["remaining"] = f["qty"]

    for s in shops:
        s["remaining"] = s["demand"]

    for s in shops:

        suitable = []

        for f in farmers:

            if (f["produce"] == s["produce"]
                and is_fresh(f)
                and f["distance"] <= s["distance"]
                and f["remaining"] > 0):

                suitable.append(f)

        # Nearest and freshest produce first
        suitable.sort(
            key=lambda f: (
                -(f["hours"] -
                  (datetime.now() - f["harvest"]).total_seconds() / 3600),
                f["distance"]
            )
        )

        for f in suitable:

            if s["remaining"] == 0:
                break

            qty = min(f["remaining"], s["remaining"])

            f["remaining"] -= qty
            s["remaining"] -= qty

            allocations.append(
                (f["name"], s["name"], s["produce"], qty)
            )

    print("Matching completed!")


# 5. Display Allocations
def show_allocations():

    if not allocations:
        print("No allocations found!")
        return

    for a in allocations:
        print("\nFarmer:", a[0])
        print("Shop:", a[1])
        print("Produce:", a[2])
        print("Allocated:", a[3], "kg")


# 6. Unfulfilled Demand
def show_demand():

    print("\nUnfulfilled Shop Demand:")

    for s in shops:
        if s["remaining"] > 0:
            print(s["name"], "-", s["remaining"], "kg")


# 7. Unsold Produce
def show_unsold():

    print("\nUnsold Farmer Produce:")

    for f in farmers:
        if f["remaining"] > 0:
            status = "Fresh" if is_fresh(f) else "Expired"

            print(
                f["name"], "-", f["produce"],
                "-", f["remaining"], "kg",
                "-", status
            )


# 8. Main Menu
while True:

    print("\n===== FARMER TO SHOP MATCHER =====")
    print("1. Register Farmer")
    print("2. Register Shop")
    print("3. Match Produce")
    print("4. Show Allocations")
    print("5. Unfulfilled Demand")
    print("6. Unsold Produce")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_farmer()

    elif choice == "2":
        add_shop()

    elif choice == "3":
        match_produce()

    elif choice == "4":
        show_allocations()

    elif choice == "5":
        show_demand()

    elif choice == "6":
        show_unsold()

    elif choice == "7":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")