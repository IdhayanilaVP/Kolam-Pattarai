import re
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def generate_kolam(design_type, kolam_style, kolam_number=None):
    # ---------------- Select CSV file ----------------
    csv_map = {
        "simpleline": "csv/kolam19.csv",
        "diamondloop": "csv/kolam29.csv",
        "spiralnexus": "csv/kolam109.csv"
    }

    if kolam_style not in csv_map:
        print("Invalid kolam style selected")
        return

    csv_path = csv_map[kolam_style]
    df = pd.read_csv(csv_path, header=0)

    # Detect available kolam indices
    x_pattern = re.compile(r"x-kolam\s*(\d+)", flags=re.IGNORECASE)
    available = sorted({int(m.group(1)) for col in df.columns if (m := x_pattern.match(col.strip()))})

    # ---------------- Choose Kolam ----------------
    if design_type == "random":
        chosen_num = random.choice(available)
        print(f"Randomly selected kolam: {chosen_num}")
    elif design_type == "number":
        if kolam_number is None:
            print("Error: kolam_number required")
            return
        chosen_num = int(kolam_number)
        if chosen_num not in available:
            print(f"Kolam {chosen_num} not found in dataset. Available: {available[:10]}...")
            return
    else:
        print("Invalid design type")
        return

    # ---------------- Extract Chosen Kolam ----------------
    x_col = f"x-kolam {chosen_num}"
    y_col = f"y-kolam {chosen_num}"

    x_vals = df[x_col].astype(float).values
    y_vals = df[y_col].astype(float).values

    # Normalize
    def normalize01(a):
        amin, amax = a.min(), a.max()
        return (a - amin) / (amax - amin) if amax > amin else np.zeros_like(a)

    x_norm = normalize01(x_vals)
    y_norm = normalize01(y_vals)

    # ---------------- Random Color ----------------
    colors = ["red", "blue", "green", "purple", "orange", "magenta", "cyan", "brown"]
    chosen_color = random.choice(colors)

    # ---------------- Plot ----------------
    fig, ax = plt.subplots(figsize=(6, 6), dpi=150)
    ax.set_aspect("equal", adjustable="box")
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_title(f"{kolam_style.capitalize()} - Kolam {chosen_num}", fontsize=12, weight="bold")

    line, = ax.plot([], [], color=chosen_color, linewidth=0.5)  # <-- use random color here

    # Animation
    duration_sec = 4
    total_points = len(x_norm)
    fps = 60
    points_per_frame = int(np.ceil(total_points / (fps * duration_sec)))
    total_frames = int(np.ceil(total_points / points_per_frame))

    def init():
        line.set_data([], [])
        return line,

    def update(frame):
        end = min(frame * points_per_frame, total_points)
        line.set_data(x_norm[:end], y_norm[:end])
        return line,

    ani = FuncAnimation(fig, update, frames=total_frames, init_func=init,
                        blit=True, interval=1000/fps, repeat=False)

    plt.show()

# ---------------- Example Usage ----------------
# generate_kolam("random", "simpleline")
# generate_kolam("number", "spiralnexus", kolam_number=5)
