import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("../dataset/netflix_titles.csv")

print("First 5 Rows")
print(df.head())

print("\nDataset Info")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

# -----------------------------
# DATA CLEANING
# -----------------------------

# Remove duplicates
df.drop_duplicates(inplace=True)

# Fill missing values
df['director'].fillna("Unknown", inplace=True)
df['country'].fillna("Unknown", inplace=True)
df['cast'].fillna("Not Available", inplace=True)

# Remove rows where type is missing
df.dropna(subset=['type'], inplace=True)

print("\nAfter Cleaning")
print(df.isnull().sum())

# -----------------------------
# VISUALIZATION 1
# Movies vs TV Shows
# -----------------------------

plt.figure(figsize=(6,4))
sns.countplot(x='type', data=df)

plt.title("Movies vs TV Shows on Netflix")
plt.savefig("../images/movies_vs_tvshows.png")
plt.show()

# -----------------------------
# VISUALIZATION 2
# Top 10 Countries
# -----------------------------

top_countries = df['country'].value_counts().head(10)

plt.figure(figsize=(10,5))
top_countries.plot(kind='bar')

plt.title("Top 10 Content Producing Countries")
plt.xlabel("Country")
plt.ylabel("Count")

plt.savefig("../images/top_countries.png")
plt.show()

# -----------------------------
# VISUALIZATION 3
# Release Year Trend
# -----------------------------

plt.figure(figsize=(12,5))
df['release_year'].value_counts().sort_index().plot()

plt.title("Content Release Trend Over Years")
plt.xlabel("Year")
plt.ylabel("Number of Shows")

plt.savefig("../images/release_trend.png")
plt.show()

print("\nProject Completed Successfully!")