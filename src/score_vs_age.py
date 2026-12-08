import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/cleaned_data.csv")

plt.figure(figsize=(8, 5))
plt.scatter(df["age"], df["score"])

plt.xlabel("Age")
plt.ylabel("Score")
plt.title("Score vs. Age")

plt.grid(True, alpha=0.3)
plt.tight_layout()


plt.savefig("score_vs_age.png", dpi=300)
