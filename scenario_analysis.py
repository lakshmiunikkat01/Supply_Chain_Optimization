from model import solve_supply_chain

base = solve_supply_chain()
print("Base Case")
print(base)

fuel = solve_supply_chain(fuel_multiplier=1.10)
print("Fuel Cost +10%")
print(fuel)

central = solve_supply_chain(force_single_wh=True)
print("Centralized Strategy (Single Warehouse)")
print(central)

print("Cost Comparison")
print("Base:", base["total_cost"])
print("Fuel +10%:", fuel["total_cost"])
print("Centralized:", central["total_cost"])
