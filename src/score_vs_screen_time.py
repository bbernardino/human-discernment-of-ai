import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/cleaned_data.csv")

plt.figure(figsize=(8, 5))
plt.scatter(df["screen_time"], df["score"])

plt.xlabel("Screen Time (hours)")
plt.ylabel("Score")
plt.title("Score vs. Screen Time")

plt.grid(True, alpha=0.3)
plt.tight_layout()


plt.savefig("score_vs_screen_time.png", dpi=300)
