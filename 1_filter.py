# Maya asked me to:
# Import pandas to work with the Titanic table.
import pandas as pd

# Load the original Titanic data.
titanic = pd.read_csv("titanic.csv")

# Keep only passengers in third class.
third_class = titanic[titanic["Pclass"] == 3]

# Save the filtered data without adding a row-number column.
third_class.to_csv("third_class.csv", index=False)

# Maya asked me to write these files an I did a good job
