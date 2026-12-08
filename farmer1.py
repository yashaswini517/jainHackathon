class Produce:
    def __init__(self, name, quantity, harvest_time, farmer_location, freshness_limit):
        self.name = name
        self.quantity = quantity
        self.harvest_time = harvest_time
        self.farmer_location = farmer_location
        self.freshness_limit = freshness_limit

class Shop:
    def __init__(self, name, acceptable_delivery_range):
        self.name = name
        self.acceptable_delivery_range = acceptable_delivery_range

class Demand:
    def __init__(self, shop, produce, quantity):
        self.shop = shop
        self.produce = produce
        self.quantity = quantity

class Match:
    def __init__(self, produce, shop, quantity):
        self.produce = produce
        self.shop = shop
        self.quantity = quantity

class ProduceMatcher:
    def __init__(self):
        self.produces = []
        self.shops = []
        self.demands = []
        self.matches = []

    def register_produce(self, name, quantity, harvest_time, farmer_location, freshness_limit):
        produce = Produce(name, quantity, harvest_time, farmer_location, freshness_limit)
        self.produces.append(produce)

    def register_shop(self, name, acceptable_delivery_range):
        shop = Shop(name, acceptable_delivery_range)
        self.shops.append(shop)

    def register_demand(self, shop, produce, quantity):
        demand = Demand(shop, produce, quantity)
        self.demands.append(demand)

    def match_produce(self, produce_id, shop_id, quantity_allocated):
        produce = next((p for p in self.produces if p.name == produce_id), None)
        shop = next((s for s in self.shops if s.name == shop_id), None)
        if produce and shop and produce.quantity >= quantity_allocated and quantity_allocated <= produce.freshness_limit:
            match = Match(produce, shop, quantity_allocated)
            self.matches.append(match)
            produce.quantity -= quantity_allocated

    def rank_unfulfilled_demand(self):
        unfulfilled_demand = [(demand.id, demand.quantity) for demand in self.demands if demand.quantity > 0]
        unfulfilled_demand.sort(key=lambda x: x[1], reverse=True)
        return unfulfilled_demand

    def rank_unsold_produce(self):
        unsold_produce = [(produce.id, produce.quantity) for produce in self.produces if produce.quantity > 0]
        unsold_produce.sort(key=lambda x: x[1], reverse=True)
        return unsold_produce

matcher = ProduceMatcher()

while True:
    print("1. Register produce")
    print("2. Register shop")
    print("3. Register demand")
    print("4. Match produce")
    print("5. Rank unfulfilled demand")
    print("6. Rank unsold produce")
    print("7. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter produce name: ")
        quantity = int(input("Enter produce quantity: "))
        harvest_time = input("Enter harvest time: ")
        farmer_location = input("Enter farmer location: ")
        freshness_limit = int(input("Enter freshness limit: "))
        matcher.register_produce(name, quantity, harvest_time, farmer_location, freshness_limit)
    elif choice == "2":
        name = input("Enter shop name: ")
        acceptable_delivery_range = input("Enter acceptable delivery range: ")
        matcher.register_shop(name, acceptable_delivery_range)
    elif choice == "3":
        shop = input("Enter shop name: ")
        produce = input("Enter produce name: ")
        quantity = int(input("Enter demand quantity: "))
        matcher.register_demand(shop, produce, quantity)
    elif choice == "4":
        produce_id = input("Enter produce ID: ")
        shop_id = input("Enter shop ID: ")
        quantity_allocated = int(input("Enter quantity allocated: "))
        matcher.match_produce(produce_id, shop_id, quantity_allocated)
    elif choice == "5":
        unfulfilled_demand = matcher.rank_unfulfilled_demand()
        print("Unfulfilled demand:")
        for demand in unfulfilled_demand:
            print(f"{demand[0]}: {demand[1]}")
    elif choice == "6":
        unsold_produce = matcher.rank_unsold_produce()
        print("Unsold produce:")
        for produce in unsold_produce:
            print(f"{produce[0]}: {produce[1]}")
    elif choice == "7":
        break
    else:
        print("Invalid option. Please choose a valid option.")

        