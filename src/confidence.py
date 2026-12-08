import pandas as pd

data = pd.read_csv("../data/cleaned_data.csv")

box = data.plot.box(column="score", by="confidence_level")["score"]
box.set_title("score vs confidence level")
box.set_xlabel("confidence level")
box.set_ylabel("score")
box.figure.savefig("score_vs_confidence.png")