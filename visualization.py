import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Popular_Spotify_Songs.csv", encoding="latin1")

df['streams'] = pd.to_numeric(df['streams'], errors='coerce')

#print(df.head())
#print(df.info())

# Visualization 1
top_songs = df.nlargest(10, 'streams')

plt.figure(figsize=(10,6))
plt.barh(top_songs['track_name'], top_songs['streams'])

plt.title('Top 10 Most Streamed Songs')
plt.xlabel('Streams')
plt.ylabel('Track Name')

plt.tight_layout()
plt.show()

plt.figure(figsize=(10,6))
df['released_year'].value_counts().sort_index().plot(kind='bar')

plt.title('Songs Released by Year')
plt.xlabel('Year')
plt.ylabel('Number of Songs')

plt.tight_layout()
plt.show()

plt.figure(figsize=(8,5))
plt.hist(df['danceability_%'], bins=15)

plt.title('Distribution of Danceability')
plt.xlabel('Danceability (%)')
plt.ylabel('Frequency')

plt.tight_layout()
plt.show()

plt.figure(figsize=(8,6))
plt.scatter(df['energy_%'], df['danceability_%'])

plt.title('Energy vs Danceability')
plt.xlabel('Energy (%)')
plt.ylabel('Danceability (%)')

plt.tight_layout()
plt.show()

import seaborn as sns

numeric_df = df.select_dtypes(include='number')

plt.figure(figsize=(12,8))
sns.heatmap(numeric_df.corr(), annot=False)

plt.title('Correlation Heatmap')

plt.tight_layout()
plt.show()
