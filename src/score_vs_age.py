import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
data = pd.read_csv(BASE_DIR / "data" / "cleaned_data.csv")

plt.figure(figsize=(8, 5))
plt.scatter(data["age"], data["score"])

plt.xlabel("Age")
plt.ylabel("Score")
plt.title("Score vs. Age")

plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.ylim(0, 20)
plt.yticks(range(0, 21, 2))

plt.savefig(BASE_DIR / "images" / "score_vs_age.png", dpi=300)