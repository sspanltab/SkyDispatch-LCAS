"""
Generate a 2D schematic map for the SkyDispatch-LCAS project.

Important:
- This script uses simulated template coordinates.
- It does not represent real geographic coordinates of Beijing Wuzi University.
- Replace data/nodes_template.csv and data/routes_template.csv with verified data later.
"""

import matplotlib.pyplot as plt
from utils import load_nodes, load_routes, ensure_figure_dir

def main():
    nodes = load_nodes()
    routes = load_routes()
    fig_dir = ensure_figure_dir()
    node_lookup = nodes.set_index("node_id").to_dict("index")

    plt.figure(figsize=(10, 7))

    for _, route in routes.iterrows():
        a = node_lookup[route["from_node"]]
        b = node_lookup[route["to_node"]]
        plt.plot([a["x"], b["x"]], [a["y"], b["y"]], linewidth=2)
        mid_x = (a["x"] + b["x"]) / 2
        mid_y = (a["y"] + b["y"]) / 2
        plt.text(mid_x, mid_y, route["route_id"], fontsize=8)

    for _, node in nodes.iterrows():
        plt.scatter(node["x"], node["y"], s=90)
        label = f'{node["node_id"]}\n{node["node_type"]}'
        plt.text(node["x"] + 0.05, node["y"] + 0.05, label, fontsize=8)

    obstacle = nodes[nodes["node_type"] == "obstacle"]
    for _, obs in obstacle.iterrows():
        circle = plt.Circle((obs["x"], obs["y"]), 0.45, fill=False, linestyle="--")
        plt.gca().add_patch(circle)
        plt.text(obs["x"] - 0.35, obs["y"] - 0.55, "obstacle area\nsimulated", fontsize=8)

    plt.title("SkyDispatch-LCAS 2D Simulated Campus Delivery Network")
    plt.xlabel("Simulated X coordinate")
    plt.ylabel("Simulated Y coordinate")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.axis("equal")
    plt.tight_layout()

    out = fig_dir / "campus_2d_simulated.png"
    plt.savefig(out, dpi=200)
    print(f"2D figure saved to: {out}")

if __name__ == "__main__":
    main()
