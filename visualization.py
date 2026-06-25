import os
import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------
# Load Dataset
# ----------------------------
FILE_NAME = "books_advanced.csv"

try:
    df = pd.read_csv(FILE_NAME)
except FileNotFoundError:
    print("Dataset not found!")
    exit()

# ----------------------------
# Create Output Folder
# ----------------------------
OUTPUT_FOLDER = "output"

if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

# ----------------------------
# Chart Style
# ----------------------------
plt.style.use("ggplot")

# ----------------------------
# 1. Rating Distribution
# ----------------------------
plt.figure(figsize=(8,5))

rating = df["Rating"].value_counts().sort_index()

plt.bar(rating.index.astype(str), rating.values)

plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")

plt.savefig(f"{OUTPUT_FOLDER}/bar_chart.png")

plt.close()

# ----------------------------
# 2. Price Distribution
# ----------------------------
plt.figure(figsize=(8,5))

plt.hist(df["Price"], bins=10)

plt.title("Book Price Distribution")
plt.xlabel("Price (£)")
plt.ylabel("Frequency")

plt.savefig(f"{OUTPUT_FOLDER}/histogram.png")

plt.close()

# ----------------------------
# 3. Pie Chart
# ----------------------------
plt.figure(figsize=(7,7))

plt.pie(
    rating.values,
    labels=rating.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Book Ratings")

plt.savefig(f"{OUTPUT_FOLDER}/pie_chart.png")

plt.close()

# ----------------------------
# 4. Top 10 Expensive Books
# ----------------------------
top = df.sort_values("Price", ascending=False).head(10)

plt.figure(figsize=(12,6))

plt.bar(top["Title"], top["Price"])

plt.xticks(rotation=90)

plt.title("Top 10 Most Expensive Books")

plt.tight_layout()

plt.savefig(f"{OUTPUT_FOLDER}/top10_books.png")

plt.close()

# ----------------------------
# 5. Price Trend
# ----------------------------
plt.figure(figsize=(10,5))

plt.plot(
    df.index,
    df["Price"],
    marker="o"
)

plt.title("Book Price Trend")

plt.xlabel("Book Number")
plt.ylabel("Price")

plt.grid(True)

plt.savefig(f"{OUTPUT_FOLDER}/line_chart.png")

plt.close()

# ----------------------------
# Summary
# ----------------------------
print("="*50)
print("DATA VISUALIZATION COMPLETED")
print("="*50)

print("Total Books :", len(df))
print("Average Price :", round(df["Price"].mean(),2))
print("Highest Price :", df["Price"].max())
print("Lowest Price :", df["Price"].min())

print("\nCharts saved inside 'output' folder.")