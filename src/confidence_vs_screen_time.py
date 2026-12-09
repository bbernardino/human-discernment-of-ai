import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
data = pd.read_csv(BASE_DIR / "data" / "cleaned_data.csv")

box = data.plot.box(column="confidence_level", by="screen_time")["confidence_level"]
box.set_title("Confidence Level vs. Screen Time")
box.set_xlabel("Daily Average Screen Time (hours)")
box.set_ylabel("Confidence Level")

box.figure.savefig(BASE_DIR / "images" / "confidence_vs_screen_time.png")