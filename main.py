import pandas as pd
import numpy as np
df = pd.DataFrame(
    data={
        "company": ["CK", "Gucci", "H&M", "Zara", "Prada", "CK", "Gucci", "Zara"],
        "quality": ["Average", "Good", "Excellent", "Good", "Good", "Average", "Good", "Excellent"],
        "color": ["Red", "Yellow", "Black", "Blue", "Red", "Yellow", "Blue", "Blue"],
        "price": [50, 120, 80, np.nan, 200, 60, np.nan, 90]
    }
)

#onehot
colors = df["color"].unique().tolist()
for i in colors:
    df[i] = df["color"].apply(lambda x : 1 if x==i else 0)
print(df)    

#ordinal
ratings = df["quality"].unique().tolist()
df["quality_ordinal"] = df["quality"].apply(lambda x : ratings.index(x))
print(df)

#imputation
df["price"] = df["price"].apply(lambda x : df["price"].mean() if pd.isna(x) else x)
print(df)