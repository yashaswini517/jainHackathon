
from datetime import datetime, timedelta

farmers = []
shops = []

# Freshness limits in hours
FRESHNESS = {
    "leafy": 24,
    "root": 72,
    "fruit": 48,
    "other": 36
}

LEAFY = ["spinach", "lettuce", "cabbage", "coriander",
         "mint", "fenugreek", "amaranth"]

ROOT = ["potato", "onion", "carrot", "beetroot",
        "radish", "ginger", "garlic"]

FRUITS = ["apple", "banana", "mango", "orange",
          "grapes", "papaya", "guava"]

SPEED = 30  # Average delivery speed in km/hour


# 1. Identify produce category
def get_category(produce):

    if produce in LEAFY:
        return "leafy"

    elif produce in ROOT:
        return "root"

    elif produce in FRUITS:
        return "fruit"

    return "other"


# 2. Register Farmer Listing
def add_farmer():

    listing_id = input("Listing ID: ")
    fid = input("Farmer ID: ")
    name = input("Farmer Name: ")
    produce = input("Produce: ").lower()

    for f in farmers:
        if f["listing_id"] == listing_id:
            print("Duplicate listing ID!")
            return

    try:
        qty = float(input("Quantity (kg): "))
        min_price = float(input("Minimum price per kg: "))
        distance = float(input("Distance (km): "))

        harvest = datetime.strptime(
            input("Harvest time (YYYY-MM-DD HH:MM): "),
            "%Y-%m-%d %H:%M"
        )

        if qty <= 0 or min_price < 0 or distance < 0:
            print("Invalid values!")
            return

        if harvest > datetime.now():
            print("Invalid harvest time!")
            return

        farmers.append({
            "listing_id": listing_id,
            "id": fid,
            "name": name,
            "produce": produce,
            "qty": qty,
            "min_price": min_price,
            "distance": distance,
            "harvest": harvest
        })

        print("Farmer listing registered successfully!")

    except ValueError:
        print("Invalid input!")


# 3. Register Shop Demand
def add_shop():

    demand_id = input("Demand ID: ")
    sid = input("Shop ID: ")
    name = input("Shop Name: ")
    produce = input("Required Produce: ").lower()

    for s in shops:
        if s["demand_id"] == demand_id:
            print("Duplicate demand ID!")
            return

    try:
        demand = float(input("Required quantity (kg): "))
        max_price = float(input("Maximum price per kg: "))
        distance = float(input("Maximum delivery distance (km): "))

        if demand <= 0 or max_price < 0 or distance < 0:
            print("Invalid values!")
            return

        shops.append({
            "demand_id": demand_id,
            "id": sid,
            "name": name,
            "produce": produce,
            "demand": demand,
            "max_price": max_price,
            "distance": distance
        })

        print("Shop demand registered successfully!")

    except ValueError:
        print("Invalid input!")


# 4. Calculate Remaining Shelf Life
def remaining_shelf_life(f, travel_hours):

    category = get_category(f["produce"])

    freshness_limit = FRESHNESS[category]

    age = (datetime.now() - f["harvest"]).total_seconds() / 3600

    remaining = freshness_limit - age - travel_hours

    return remaining


# 5. Check Whether Farmer Can Supply Shop
def is_suitable(f, s):

    # Same produce
    if f["produce"] != s["produce"]:
        return False

    # Delivery distance
    if f["distance"] > s["distance"]:
        return False

    # Price condition
    if f["min_price"] > s["max_price"]:
        return False

    # Calculate travel time
    travel_hours = f["distance"] / SPEED

    # Check remaining shelf life after travel
    if remaining_shelf_life(f, travel_hours) <= 0:
        return False

    return True


# 6. Matching Algorithm
def match_produce(strategy):

    # Independent stock and demand for each strategy
    stock = {
        f["listing_id"]: f["qty"] for f in farmers
    }

    demand_left = {
        s["demand_id"]: s["demand"] for s in shops
    }

    allocations = []

    for s in shops:

        suitable = []

        for f in farmers:

            if (stock[f["listing_id"]] > 0
                    and is_suitable(f, s)):

                suitable.append(f)

        # Strategy 1: Nearest First
        if strategy == "nearest":

            suitable.sort(
                key=lambda f: f["distance"]
            )

        # Strategy 2: Freshest First
        elif strategy == "freshest":

            suitable.sort(
                key=lambda f: -remaining_shelf_life(
                    f, f["distance"] / SPEED
                )
            )

        # Allocate quantities
        for f in suitable:

            if demand_left[s["demand_id"]] <= 0:
                break

            qty = min(
                stock[f["listing_id"]],
                demand_left[s["demand_id"]]
            )

            if qty > 0:

                stock[f["listing_id"]] -= qty
                demand_left[s["demand_id"]] -= qty

                allocations.append({
                    "farmer": f["name"],
                    "shop": s["name"],
                    "produce": s["produce"],
                    "quantity": qty,
                    "price": f["min_price"],
                    "listing_id": f["listing_id"],
                    "demand_id": s["demand_id"]
                })

    return allocations, stock, demand_left


# 7. Display Strategy Results
def display_results(strategy, allocations, stock, demand_left):

    print("\n===================================")
    print(strategy.upper(), "ALLOCATION RESULTS")
    print("===================================")

    print("\nALLOCATIONS:")

    if not allocations:
        print("No matching allocations!")

    for a in allocations:

        print(
            "\nFarmer:", a["farmer"],
            "\nShop:", a["shop"],
            "\nProduce:", a["produce"],
            "\nQuantity:", a["quantity"], "kg",
            "\nPrice per kg: Rs.", a["price"]
        )

    print("\nUNSOLD PRODUCE:")

    total_unsold = 0

    for f in farmers:

        remaining = stock[f["listing_id"]]

        if remaining > 0:

            print(
                f["name"], "-", f["produce"],
                "-", remaining, "kg"
            )

            total_unsold += remaining

    print("\nUNMET SHOP DEMAND:")

    total_unmet = 0

    for s in shops:

        remaining = demand_left[s["demand_id"]]

        if remaining > 0:

            print(
                s["name"], "-", s["produce"],
                "-", remaining, "kg"
            )

            total_unmet += remaining

    total_allocated = sum(
        a["quantity"] for a in allocations
    )

    print("\n--------- SUMMARY ---------")
    print("Total Allocated:", total_allocated, "kg")
    print("Total Unsold:", total_unsold, "kg")
    print("Total Unmet Demand:", total_unmet, "kg")


# 8. Compare Both Strategies
def compare_strategies():

    nearest = match_produce("nearest")

    freshest = match_produce("freshest")

    display_results(
        "Nearest First",
        nearest[0], nearest[1], nearest[2]
    )

    display_results(
        "Freshest First",
        freshest[0], freshest[1], freshest[2]
    )

    print("\n========== STRATEGY COMPARISON ==========")

    for name, result in [
        ("Nearest First", nearest),
        ("Freshest First", freshest)
    ]:

        allocated = sum(
            a["quantity"] for a in result[0]
        )

        unsold = sum(result[1].values())
        unmet = sum(result[2].values())

        print("\n", name)
        print("Allocated:", allocated, "kg")
        print("Unsold:", unsold, "kg")
        print("Unmet:", unmet, "kg")


# 9. Main Menu
while True:

    print("\n===== FARMER TO SHOP MATCHER =====")
    print("1. Register Farmer Listing")
    print("2. Register Shop Demand")
    print("3. Compare Allocation Strategies")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_farmer()

    elif choice == "2":
        add_shop()

    elif choice == "3":
        compare_strategies()

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
