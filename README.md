# Supply Chain Network Optimization using MILP

## Overview

This project implements a Multi-Echelon Supply Chain Optimization model using Mixed Integer Linear Programming (MILP).  
The objective is to determine optimal product flow from factories to warehouses to regional demand centers while minimizing total operational and transportation costs.

The model uses real retail sales data to derive regional demand and supports scenario-based analysis including centralized strategy enforcement and fuel cost sensitivity.

---

## Business Problem

A retail company operates:

- Multiple factories  
- Multiple warehouses  
- Multiple regional demand centers  

Goal:

Minimize total supply chain cost while satisfying all regional demand.

Cost components:

- Factory → Warehouse transportation cost  
- Warehouse → Region transportation cost  
- Fixed warehouse operating cost  

---

## Dataset

Retail sales data was sourced from Kaggle (Retail Supply Chain Sales Dataset).

From this dataset:

- Regional demand was derived by aggregating historical sales quantity.
- Demand per region was extracted and used as input to the optimization model.

Raw dataset is not included in this repository.  
Processed file used: `data/stores_demand.csv`

---

## Mathematical Formulation

### Decision Variables

- `x_fw` : Quantity transported from Factory *f* to Warehouse *w*  
- `y_ws` : Quantity transported from Warehouse *w* to Region *s*  
- `z_w`  : Binary variable indicating whether Warehouse *w* is activated  

---

### Objective Function

Minimize Total Cost:

Transportation Cost (Factory → Warehouse)  
+ Transportation Cost (Warehouse → Region)  
+ Fixed Warehouse Operating Cost  

---

### Constraints

1. **Factory Capacity Constraint**  
   Total outbound shipment from each factory must not exceed capacity.

2. **Demand Satisfaction Constraint**  
   Each region’s demand must be fully satisfied.

3. **Flow Conservation Constraint**  
   Inflow to each warehouse equals outflow.

4. **Warehouse Capacity Constraint**  
   Warehouse flow must not exceed capacity and is allowed only if activated.

5. **Optional Centralized Strategy Constraint**  
   Enforces activation of exactly one warehouse to test centralized feasibility.

---

## Model Characteristics

- Mixed Integer Linear Programming (MILP)
- Binary infrastructure decisions
- Capacity-constrained network flow
- Solved using CBC solver via PuLP

---

## Scenario Analysis

The model evaluates:

1. Base Case (Distributed Warehousing)
2. Fuel Cost Increase Scenario (+10%)
3. Centralized Strategy (Single Warehouse)

### Observations

- Distributed strategy activated two warehouses.
- Centralized strategy became infeasible due to capacity limitations.
- Demonstrates structural trade-offs in supply chain network design.

---

## Results

Optimized outputs are stored in the `results/` folder:

- Factory → Warehouse shipment plan  
- Warehouse → Region shipment plan  
- Warehouse activation decisions  

---

## Technologies Used

- Python
- PuLP
- Pandas
- OpenPyXL

---

## How to Run
pip install -r requirements.txt
Run the model: python model.py



Install dependencies:

