import pandas as pd
import image_classifications as ic
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
data = pd.read_csv(BASE_DIR / "data" / "cleaned_data.csv")

accuracy = {}
for category, image in ic.categories.items():
    accuracy[category] = (data[image] == True).sum().sum() / data[image].size * 100

bar = pd.Series(accuracy).sort_values(ascending=True).plot.bar(rot=18)
bar.set_title("Category Accuracy Distribution")
bar.set_ylabel("% Accuracy")
bar.set_xlabel("Category")
bar.set_ylim(0, 100)

bar.figure.savefig(BASE_DIR / "images" / "category_scores.png", bbox_inches="tight")