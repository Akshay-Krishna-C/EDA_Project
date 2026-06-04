import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("StudentsPerformance.csv")

# First 5 rows
print(df.head())

# Dataset info
print("\nDataset Information")
print(df.info())

# Statistical summary
print("\nStatistical Summary")
print(df.describe())

# Check missing values
print("\nMissing Values")
print(df.isnull().sum())

# Correlation
print("\nCorrelation Matrix")
print(df.corr(numeric_only=True))

# Histogram
df.hist(figsize=(8,6))
plt.savefig("histogram.png")
plt.show()

# Correlation Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(df.corr(numeric_only=True),
            annot=True,
            cmap="coolwarm")
plt.savefig("heatmap.png")
plt.show()

# Boxplot
plt.figure(figsize=(6,4))
sns.boxplot(data=df[['math score',
                     'reading score',
                     'writing score']])
plt.savefig("boxplot.png")
plt.show()