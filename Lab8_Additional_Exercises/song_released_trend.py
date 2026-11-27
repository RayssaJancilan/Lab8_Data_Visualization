import pandas as pd
import matplotlib.pyplot as plt

student_name = "Jancilan"
student_id = "TUPM-26-3228"

color_bar = "teal"
color_line = "orange"

df = pd.read_csv("spotify_top_1000_tracks.csv")

df["year"] = pd.to_numeric(
    df["release_date"], errors="coerce"
)

df = df.dropna(subset=["year"])

df["year"] = df["year"].astype(int)

yearly_counts = df.groupby("year").size()

yearly_counts = yearly_counts.sort_index()


cumulative_counts = yearly_counts.cumsum()

summary = pd.DataFrame({
    "Year": yearly_counts.index,
    "Songs Released": yearly_counts.values,
    "Cumulative Songs": cumulative_counts.values
})


print("=" * 65)
print("              SONG RELEASE TREND")
print("=" * 65)

print(summary.to_string(index=False))

print("\nSTUDENT INFORMATION")
print("-" * 65)
print("Student Name:", student_name)
print("Student ID:", student_id)

print("\nSONG RELEASE SUMMARY")
print("-" * 65)

print("Total Songs:", yearly_counts.sum())
print("Number of Years:", len(yearly_counts))

print("Year with Most Releases:",
      yearly_counts.idxmax())

print("Highest Number of Releases:",
      yearly_counts.max())

print("Year with Fewest Releases:",
      yearly_counts.idxmin())

print("Lowest Number of Releases:",
      yearly_counts.min())


fig, ax1 = plt.subplots(figsize=(13, 7))

ax1.bar(
    yearly_counts.index,
    yearly_counts.values,
    color=color_bar,
    edgecolor="black",
    label="Songs Released Per Year"
)

ax1.set_xlabel("Release Year", fontsize=11)
ax1.set_ylabel(
    "Number of Songs Released",
    color=color_bar,
    fontsize=11
)

ax1.tick_params(axis="y", labelcolor=color_bar)

ax2 = ax1.twinx()

ax2.plot(
    cumulative_counts.index,
    cumulative_counts.values,
    color=color_line,
    marker="o",
    linewidth=2.5,
    markersize=5,
    label="Cumulative Song Count"
)

ax2.set_ylabel(
    "Cumulative Number of Songs",
    color=color_line,
    fontsize=11
)

ax2.tick_params(axis="y", labelcolor=color_line)

plt.title(
    f"SONG RELEASE TREND\n"
    f"Student: {student_name} | ID: {student_id}",
    fontsize=15,
    fontweight="bold"
)

bars, bar_labels = ax1.get_legend_handles_labels()
lines, line_labels = ax2.get_legend_handles_labels()

ax1.legend(
    bars + lines,
    bar_labels + line_labels,
    loc="upper left"
)

ax1.grid(
    axis="y",
    linestyle="--",
    alpha=0.4
)

plt.tight_layout()

plt.savefig(
    "song_release_trend.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nChart successfully saved as song_release_trend.png")
