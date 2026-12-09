import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

data = pd.read_csv(BASE_DIR / "data" / "cleaned_data.csv")

scores = data["score"]
bar = scores.value_counts().reindex(range(21), fill_value=0).plot.bar()
bar.set_title("Score Distribution")
bar.set_xlabel("Score")
bar.set_ylabel("# of Results")
bar.axvline(scores.mean(), color="red", label="mean")
bar.axvline(scores.median(), color="black", label="median")
bar.set_xlim(0, 20)
bar.legend()

bar.figure.savefig(BASE_DIR / "images" / "scores.png")