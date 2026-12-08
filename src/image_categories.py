import pandas as pd
import image_classifications as ic

all = pd.read_csv("../data/cleaned_data.csv")

totals = {}
for category, image in ic.categories.items():
    totals[category] = (all[image] == True).sum().sum()

bar = pd.Series(totals).sort_values(ascending=True).plot.bar(rot=18)
bar.set_title("total correct for given categories")
bar.set_ylabel("# correct")
bar.set_xlabel("category")
bar.figure.savefig("category_scores.png", bbox_inches="tight")