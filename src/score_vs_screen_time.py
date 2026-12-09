import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
data = pd.read_csv(BASE_DIR / "data" / "cleaned_data.csv")

box = data.plot.box(column="score", by="screen_time")["score"]
box.set_title("Score vs. Screen Time")
box.set_xlabel("Daily Average Screen Time (hours)")
box.set_ylabel("Score")
box.set_ylim(0, 20)
box.set_yticks(range(0, 21, 2))

box.figure.savefig(BASE_DIR / "images" / "score_vs_screen_time.png")