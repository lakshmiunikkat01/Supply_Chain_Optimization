import pulp
import pandas as pd
import os


def solve_supply_chain(fuel_multiplier=1.0, force_single_wh=False, scenario_name="base"):

    stores_df = pd.read_csv("data/stores_demand.csv")

    stores = stores_df["store"].tolist()
    demand = dict(zip(stores_df["store"], stores_df["demand"]))

    total_demand = sum(demand.values())

    factories = ['F1', 'F2']
    warehouses = ['W1', 'W2', 'W3']

    supply = {
        'F1': int(total_demand * 0.7),
        'F2': int(total_demand * 0.6)
    }

    warehouse_capacity = {
        'W1': int(total_demand * 0.8),
        'W2': int(total_demand * 0.6),
        'W3': int(total_demand * 0.9)
    }

    fixed_cost = {
        'W1': 5000,
        'W2': 4000,
        'W3': 4500
    }

    base_fw_cost = {
        ('F1','W1'): 4, ('F1','W2'): 6, ('F1','W3'): 9,
        ('F2','W1'): 5, ('F2','W2'): 4, ('F2','W3'): 7
    }

    base_ws_cost = {}
    for w in warehouses:
        for s in stores:
            base_ws_cost[(w, s)] = 5

    cost_fw = {k: v * fuel_multiplier for k, v in base_fw_cost.items()}
    cost_ws = {k: v * fuel_multiplier for k, v in base_ws_cost.items()}

    model = pulp.LpProblem("SupplyChainOptimization", pulp.LpMinimize)

    x = pulp.LpVariable.dicts(
        "flow_fw",
        [(f, w) for f in factories for w in warehouses],
        lowBound=0
    )

    y = pulp.LpVariable.dicts(
        "flow_ws",
        [(w, s) for w in warehouses for s in stores],
        lowBound=0
    )

    z = pulp.LpVariable.dicts(
        "activate_wh",
        warehouses,
        cat='Binary'
    )

    model += (
        pulp.lpSum(cost_fw[f, w] * x[f, w] for f in factories for w in warehouses)
        +
        pulp.lpSum(cost_ws[w, s] * y[w, s] for w in warehouses for s in stores)
        +
        pulp.lpSum(fixed_cost[w] * z[w] for w in warehouses)
    )

    for f in factories:
        model += pulp.lpSum(x[f, w] for w in warehouses) <= supply[f]

    for s in stores:
        model += pulp.lpSum(y[w, s] for w in warehouses) >= demand[s]

    for w in warehouses:
        model += (
            pulp.lpSum(x[f, w] for f in factories)
            ==
            pulp.lpSum(y[w, s] for s in stores)
        )

    for w in warehouses:
        model += (
            pulp.lpSum(y[w, s] for s in stores)
            <= warehouse_capacity[w] * z[w]
        )

    if force_single_wh:
        model += pulp.lpSum(z[w] for w in warehouses) == 1

    model.solve()

    print("Status:", pulp.LpStatus[model.status])
    print("Total Cost:", pulp.value(model.objective))

    print("\nWarehouse Activation:")
    for w in warehouses:
        print(w, z[w].varValue)

    flow_fw_results = []
    flow_ws_results = []

    print("\nFactory → Warehouse Flow:")
    for f in factories:
        for w in warehouses:
            if x[f, w].varValue > 0:
                print(f, "to", w, "=", x[f, w].varValue)
                flow_fw_results.append([f, w, x[f, w].varValue])

    print("\nWarehouse → Store Flow:")
    for w in warehouses:
        for s in stores:
            if y[w, s].varValue > 0:
                print(w, "to", s, "=", y[w, s].varValue)
                flow_ws_results.append([w, s, y[w, s].varValue])

    if not os.path.exists("results"):
        os.makedirs("results")

    pd.DataFrame(flow_fw_results,
                 columns=["Factory", "Warehouse", "Quantity"]).to_csv(
        f"results/{scenario_name}_factory_warehouse.csv", index=False)

    pd.DataFrame(flow_ws_results,
                 columns=["Warehouse", "Store", "Quantity"]).to_csv(
        f"results/{scenario_name}_warehouse_store.csv", index=False)

    return pulp.value(model.objective)


if __name__ == "__main__":

    print("\n=== Base Case ===")
    solve_supply_chain(scenario_name="base")

    print("\n=== Fuel Cost +10% ===")
    solve_supply_chain(fuel_multiplier=1.1, scenario_name="fuel_10")

    print("\n=== Centralized Strategy ===")
    solve_supply_chain(force_single_wh=True, scenario_name="centralized")
