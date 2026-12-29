# Maya asked me to:
# Import pandas to load the summary and seaborn to make the bar plot.
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the mean survival values by sex.
survival = pd.read_csv("survival.csv")

# Draw a bar for each sex and give each sex a different color.
sns.barplot(data=survival, x="Sex", y="Survived", hue="Sex")

# Label the axes and the plot.
plt.xlabel("Sex")
plt.ylabel("Mean survival")
plt.title("Mean survival by sex in third class")

# Save the bar plot as a PNG in the project folder.
plt.savefig("survival_by_sex.png")

# Maya asked me to write these files an I did a good job
