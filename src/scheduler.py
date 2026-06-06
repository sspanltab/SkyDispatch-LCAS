"""
Simple scheduling demo for SkyDispatch-LCAS.

This is not a final optimization algorithm.
It is a readable baseline used to explain:
- order-drone assignment
- distance-based dispatch
- simulated workload balancing

Later, this file can be upgraded to:
- dynamic VRP
- time-window constrained scheduling
- multi-UAV conflict-aware routing
- rolling horizon optimization
"""

from dataclasses import dataclass
from math import sqrt
from typing import List, Dict

@dataclass
class Drone:
    drone_id: str
    x: float
    y: float
    payload_capacity_kg: float
    available_time_min: float = 0.0

@dataclass
class Order:
    order_id: str
    target_node: str
    x: float
    y: float
    weight_kg: float
    deadline_min: float

def distance(a_x, a_y, b_x, b_y):
    return sqrt((a_x - b_x) ** 2 + (a_y - b_y) ** 2)

def assign_orders(drones: List[Drone], orders: List[Order]) -> Dict[str, str]:
    assignments = {}
    for order in orders:
        feasible = [d for d in drones if d.payload_capacity_kg >= order.weight_kg]
        if not feasible:
            assignments[order.order_id] = "unassigned"
            continue

        selected = min(
            feasible,
            key=lambda d: (
                d.available_time_min,
                distance(d.x, d.y, order.x, order.y)
            )
        )
        assignments[order.order_id] = selected.drone_id

        # Update simple workload. This is a baseline, not a verified flight-time model.
        selected.available_time_min += distance(selected.x, selected.y, order.x, order.y) / 0.5
        selected.x = order.x
        selected.y = order.y

    return assignments

def demo():
    drones = [
        Drone("UAV-1", 0, 0, 2.0),
        Drone("UAV-2", 0, 0, 2.0),
    ]

    orders = [
        Order("ORD-001", "P1", 4, 2, 1.0, 15),
        Order("ORD-002", "P2", 5, 4, 1.5, 20),
        Order("ORD-003", "P3", 3, 5, 0.8, 18),
    ]

    assignments = assign_orders(drones, orders)
    for order_id, drone_id in assignments.items():
        print(f"{order_id} -> {drone_id}")

if __name__ == "__main__":
    demo()
