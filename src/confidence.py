import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
data = pd.read_csv(BASE_DIR / "data" / "cleaned_data.csv")

box = data.plot.box(column="score", by="confidence_level")["score"]
box.set_title("Score vs Confidence Level")
box.set_xlabel("Confidence Level")
box.set_ylabel("Score")
box.set_ylim(0, 20)
box.set_yticks(range(0, 21, 2))

box.figure.savefig(BASE_DIR / "images" / "score_vs_confidence.png")