import pandas as pd
import matplotlib.pyplot as plt


student_name = "Jancilan"
student_id = "TUPM-26-3228"
color_bar = "teal"


df = pd.read_csv("spotify_top_1000_tracks.csv")

df = df[["track_name", "artist", "duration_min"]]

df["duration_min"] = pd.to_numeric(
    df["duration_min"], errors="coerce"
)

df = df.dropna(
    subset=["track_name", "artist", "duration_min"]
)


df_sorted = df.sort_values(
    by="duration_min",
    ascending=False
)

top_10 = df_sorted.head(10).copy()


print("=" * 65)
print("           TOP 10 LONGEST SPOTIFY TRACKS")
print("=" * 65)

print(top_10.to_string(
    index=False,
    formatters={
        "duration_min": lambda x: f"{x:.2f} minutes"
    }
))

print("\nStudent Name:", student_name)
print("Student ID:", student_id)
print("\nTRACK CHARACTERISTICS")
print("-" * 65)

print("Longest Track:",
      top_10.iloc[0]["track_name"])

print("Artist:",
      top_10.iloc[0]["artist"])

print("Duration:",
      round(top_10.iloc[0]["duration_min"], 2),
      "minutes")

print("Average Duration:",
      round(top_10["duration_min"].mean(), 2),
      "minutes")

print("Shortest Among Top 10:",
      round(top_10["duration_min"].min(), 2),
      "minutes")


plt.figure(figsize=(12, 7))

plt.barh(
    top_10["track_name"],
    top_10["duration_min"],
    color=color_bar,
    edgecolor="black"
)

plt.gca().invert_yaxis()

plt.title(
    f"TOP 10 LONGEST TRACKS\n"
    f"Student: {student_name} | ID: {student_id}",
    fontsize=14,
    fontweight="bold"
)

plt.xlabel("Duration (Minutes)", fontsize=11)
plt.ylabel("Track Name", fontsize=11)

plt.grid(axis="x", linestyle="--", alpha=0.5)

for index, value in enumerate(top_10["duration_min"]):
    plt.text(
        value + 0.2,
        index,
        f"{value:.2f} min",
        va="center",
        fontsize=9
    )

plt.tight_layout()

plt.savefig(
    "top_10_longest_tracks.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nChart successfully saved as top_10_longest_tracks.png")
