import pandas as pd

all = pd.read_csv("../data/cleaned_data.csv")

scores = all["score"]
bar = scores.value_counts().reindex(range(21), fill_value=0).plot.bar()
bar.set_title("score distribution")
bar.set_xlabel("score")
bar.set_ylabel("# of results")
bar.axvline(scores.mean(), color="red", label="mean")
bar.axvline(scores.median(), color="black", label="median")
bar.set_xlim(scores.min() - 0.5, scores.max() + 0.5)
bar.legend()

bar.figure.savefig("../images/scores.png")