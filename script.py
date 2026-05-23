# youtube_analysis.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load the dataset
df = pd.read_csv("USvideos.csv")
print("✅ Dataset Loaded Successfully.\n")

# Step 2: Preview the dataset
print("📌 First 5 rows:")
print(df.head())

# Step 3: View structure & stats
print("\n📌 Dataset Info:")
print(df.info())
print("\n📌 Dataset Summary:")
print(df.describe())

# Step 4: Select only relevant columns
df = df[['title', 'channel_title', 'views', 'likes', 'dislikes', 'comment_count']]

# Step 5: Remove duplicates
df = df.drop_duplicates()
print(f"\n🧹 Removed duplicates. Rows left: {len(df)}")

# Step 6: Top 10 most viewed videos
top_views = df.sort_values(by='views', ascending=False).head(10)
print("\n🔥 Top 10 Most Viewed Videos:")
print(top_views[['title', 'views']])

# Step 7: Top 10 most active channels
top_channels = df['channel_title'].value_counts().head(10)
print("\n🏆 Top 10 Most Active Channels:")
print(top_channels)

# Step 8: Bar plot of most active channels
plt.figure(figsize=(10,6))
top_channels.plot(kind='bar', color='skyblue')
plt.title('Top 10 Most Active Channels')
plt.xlabel('Channel Name')
plt.ylabel('Number of Trending Videos')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_channels.png")
plt.show()

# Step 9: Views vs Likes Scatter Plot
plt.figure(figsize=(8,5))
sns.scatterplot(x='views', y='likes', data=df)
plt.title("Views vs Likes")
plt.xlabel("Views")
plt.ylabel("Likes")
plt.savefig("views_vs_likes.png")
plt.show()

# Step 10: Correlation Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(df[['views', 'likes', 'dislikes', 'comment_count']].corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.show()

# Step 11: Save Summary Statistics
summary = df.describe()
summary.to_csv("youtube_summary_stats.csv")
print("\n📁 Summary statistics saved as 'youtube_summary_stats.csv'")
