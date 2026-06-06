"""
Generate a 3D low-altitude route visualization for the SkyDispatch-LCAS project.

Important:
- This script uses simulated template coordinates.
- z-axis represents flight altitude in meters.
- Ground nodes have z = 0, while route altitude is taken from routes_template.csv.
"""

import matplotlib.pyplot as plt
from utils import load_nodes, load_routes, ensure_figure_dir

def main():
    nodes = load_nodes()
    routes = load_routes()
    fig_dir = ensure_figure_dir()
    node_lookup = nodes.set_index("node_id").to_dict("index")

    fig = plt.figure(figsize=(11, 8))
    ax = fig.add_subplot(111, projection="3d")

    for _, node in nodes.iterrows():
        ax.scatter(node["x"], node["y"], node["z"], s=70)
        ax.text(node["x"], node["y"], node["z"] + 2, node["node_id"], fontsize=8)

    for _, route in routes.iterrows():
        a = node_lookup[route["from_node"]]
        b = node_lookup[route["to_node"]]
        z = route["altitude_m"]
        ax.plot([a["x"], b["x"]], [a["y"], b["y"]], [z, z], linewidth=2)
        ax.plot([a["x"], a["x"]], [a["y"], a["y"]], [0, z], linestyle="--", linewidth=1)
        ax.plot([b["x"], b["x"]], [b["y"], b["y"]], [0, z], linestyle="--", linewidth=1)
        mid_x = (a["x"] + b["x"]) / 2
        mid_y = (a["y"] + b["y"]) / 2
        ax.text(mid_x, mid_y, z + 2, f'{route["route_id"]}: {z}m', fontsize=8)

    obstacle = nodes[nodes["node_type"] == "obstacle"]
    for _, obs in obstacle.iterrows():
        ax.scatter(obs["x"], obs["y"], 0, s=120)
        ax.plot([obs["x"], obs["x"]], [obs["y"], obs["y"]], [0, 80], linestyle="--", linewidth=2)
        ax.text(obs["x"], obs["y"], 82, "simulated\nrestricted area", fontsize=8)

    ax.set_title("SkyDispatch-LCAS 3D Simulated Low-altitude Route")
    ax.set_xlabel("Simulated X coordinate")
    ax.set_ylabel("Simulated Y coordinate")
    ax.set_zlabel("Altitude / m")
    ax.set_zlim(0, 100)

    plt.tight_layout()
    out = fig_dir / "campus_3d_simulated.png"
    plt.savefig(out, dpi=200)
    print(f"3D figure saved to: {out}")

if __name__ == "__main__":
    main()
