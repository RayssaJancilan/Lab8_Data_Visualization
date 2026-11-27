import matplotlib.animation as animation
import matplotlib.pyplot as plt
import pandas as pd

student_name = "Jancilan"
student_id = "TUPM-26-3228"
cmap_color = "plasma"

df = pd.read_csv("spotify_top_1000_tracks.csv")
df = df[["duration_min", "popularity", "release_date"]].copy()

# 1. Convert duration & popularity to numbers, and extract the year from release_date
df["duration_min"] = pd.to_numeric(df["duration_min"], errors="coerce")
df["popularity"] = pd.to_numeric(df["popularity"], errors="coerce")
df["year"] = pd.to_datetime(df["release_date"], errors="coerce").dt.year

df = df.dropna(subset=["duration_min", "popularity", "year"])
df["year"] = df["year"].astype(int)

years = sorted(df["year"].unique())

print("=" * 60)
print(" ANIMATED DENSITY MAP: DURATION VS POPULARITY")
print("=" * 60)
print("Student Name:", student_name)
print("Student ID:", student_id)
print("Total Songs:", len(df))
print("Years Covered:", len(years))

fig, ax = plt.subplots(figsize=(11, 7))

x_min, x_max = df["duration_min"].min(), df["duration_min"].max()
y_min, y_max = df["popularity"].min(), df["popularity"].max()

x_margin = (x_max - x_min) * 0.05
y_margin = (y_max - y_min) * 0.05

# Create an initial hexbin & colorbar ONCE so it doesn't duplicate on every frame
hb = ax.hexbin(
    df["duration_min"],
    df["popularity"],
    gridsize=20,
    cmap=cmap_color,
    mincnt=1,
)
cbar = fig.colorbar(hb, ax=ax, label="Song Density")


def update(frame):
  ax.clear()
  current_year = years[frame]

  # 2. Match the 'year' column created above
  yearly_data = df[df["year"] == current_year]

  hb = ax.hexbin(
      yearly_data["duration_min"],
      yearly_data["popularity"],
      gridsize=20,
      cmap=cmap_color,
      mincnt=1,
      edgecolors="white",
      linewidths=0.3,
  )

  # 3. Update the existing colorbar instead of adding a new one
  cbar.update_normal(hb)

  ax.set_title(
      "ANIMATED DENSITY MAP\nDuration vs Popularity - Year"
      f" {current_year}\nStudent: {student_name} | ID: {student_id}",
      fontsize=13,
      fontweight="bold",
  )

  ax.set_xlabel("Song Duration (Minutes)")
  ax.set_ylabel("Song Popularity")
  ax.set_xlim(x_min - x_margin, x_max + x_margin)
  ax.set_ylim(y_min - y_margin, y_max + y_margin)
  ax.grid(linestyle="--", alpha=0.3)

  ax.text(
      0.02,
      0.95,
      f"Year: {current_year}\nNumber of Songs: {len(yearly_data)}",
      transform=ax.transAxes,
      verticalalignment="top",
      bbox=dict(facecolor="white", alpha=0.8),
  )


ani = animation.FuncAnimation(
    fig, update, frames=len(years), interval=1000, repeat=True
)

plt.tight_layout()
ani.save("animated_density_map.gif", writer="pillow", fps=1)

print("\nAnimation successfully saved!")
print("File: animated_density_map.gif")

plt.show()
