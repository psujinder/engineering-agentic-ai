from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

# Calculate context growth
turns = list(range(1, 9))
tokens = [100 + 100 * n + 200 * (n - 1) for n in turns]

# Create plot
fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(turns, tokens, marker="o", linewidth=2.5)

ax.set_title("Context Growth Over Successive Requests")
ax.set_xlabel("Conversation Turn")
ax.set_ylabel("Context Size (Tokens)")
ax.set_xticks(turns)
ax.set_ylim(0, 2600)
ax.grid(axis="y", linestyle="--", alpha=0.3)

for turn, count in zip(turns, tokens):
    ax.annotate(
        f"{count:,}",
        (turn, count),
        xytext=(0, 10),
        textcoords="offset points",
        ha="center",
    )

fig.tight_layout()

# Save image in the same directory as the Python script
output_path = Path(__file__).resolve().parent / "context_growth.png"

print(f"Saving image to: {output_path}")

fig.savefig(output_path, dpi=300, bbox_inches="tight")
plt.close(fig)

# Verify that the file was created
if output_path.exists():
    print("Image created successfully!")
    print(f"File size: {output_path.stat().st_size:,} bytes")
else:
    print("ERROR: Image was not created.")
