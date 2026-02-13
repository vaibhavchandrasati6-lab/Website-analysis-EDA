# ===============================
# Import Required Libraries
# ===============================
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ===============================
# Load Dataset
# ===============================
# Reading CSV file (ignore encoding errors if present)
df = pd.read_csv('data_export.csv', encoding_errors='ignore')


# ===============================
# Data Cleaning & Column Setup
# ===============================

# Drop first row (if it contains duplicate headers or unwanted data)
df = df.drop(index=0).reset_index(drop=True)

# Rename columns properly for better readability
df.columns = ['channel group','DateHour','users','Sessions','Engaged sessions',
              'Average engagement time per session', 'Engaged sessions per user',
              'Events per session', 'Engagement rate', 'Event count']


# ===============================
# Convert DateHour Column
# ===============================

# Convert DateHour from format YYYYMMDDHH → datetime
df['DateHour'] = pd.to_datetime(df['DateHour'],
                                format='%Y%m%d%H',
                                errors='coerce')


# ===============================
# Convert Numeric Columns
# ===============================

# Select all numeric columns except categorical & datetime columns
numeric_cols = df.columns.drop(['channel group','DateHour'])

# Convert selected columns to numeric (invalid values become NaN)
df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors='coerce')

# Extract Hour from DateHour for time-based analysis
df['Hour'] = df['DateHour'].dt.hour


# ===============================
# Basic Data Inspection
# ===============================
print(df.head())
print(df.info())
print(df.describe())
print(df.columns)


# ===============================
# 1️⃣ Sessions & Users Over Time (Line Plot)
# ===============================

plt.figure(figsize=(10,5))
sns.set(style='whitegrid')

# Group data by DateHour and sum Sessions & Users
df.groupby('DateHour')[['Sessions','users']].sum().plot(ax=plt.gca())

plt.title('Sessions and Users Over Time')
plt.xlabel('DateHour')
plt.ylabel('Count')
plt.show()


# ===============================
# 2️⃣ Users by Channel Group (Bar Plot)
# ===============================

plt.figure(figsize=(10,5))

a = sns.barplot(x='channel group',
                y='users',
                hue='channel group',
                palette=['red','blue','yellow','black','green','pink','indigo'],
                data=df)

# Add value labels on bars
for bars in a.containers:
    a.bar_label(bars)

plt.title('Users from Different Channel Groups')
plt.xlabel('Channel Groups')
plt.ylabel('Number of Users')
plt.xticks(rotation=45)
plt.show()


# ===============================
# 3️⃣ Average Engagement Time by Channel
# ===============================

plt.figure(figsize=(10,5))

a = sns.barplot(x='channel group',
                y='Average engagement time per session',
                hue='channel group',
                estimator=np.mean,   # Calculate mean engagement time
                palette=['red','blue','yellow','black','green','pink','indigo'],
                data=df)

for bars in a.containers:
    a.bar_label(bars)

plt.xticks(rotation=45)
plt.title('Average Engagement Time by Channel Group')
plt.xlabel('Channel Groups')
plt.ylabel('Average Engagement Time per Session')
plt.show()


# ===============================
# 4️⃣ Engagement Rate Distribution (Box Plot)
# ===============================

plt.figure(figsize=(10,5))

sns.boxplot(x='channel group',
            y='Engagement rate',
            hue='channel group',
            palette='coolwarm',
            data=df,
            legend=False)

plt.title("Engagement Rate Distribution by Channel")
plt.xticks(rotation=45)
plt.show()


# ===============================
# 5️⃣ Engaged vs Non-Engaged Sessions
# ===============================

# Group by channel group and sum Sessions & Engaged sessions
session_df = df.groupby('channel group')[['Sessions','Engaged sessions']].sum().reset_index()

# Calculate Non-engaged sessions
session_df['Non-engaged'] = session_df['Sessions'] - session_df['Engaged sessions']

# Convert wide format → long format for plotting
session_df_melted = session_df.melt(id_vars='channel group',
                                    value_vars=['Engaged sessions','Non-engaged'])

plt.figure(figsize=(10,5))

a = sns.barplot(x='channel group',
                y='value',
                hue='variable',
                palette=['red','blue','yellow','black','green','pink','indigo'],
                data=session_df_melted)

for bars in a.containers:
    a.bar_label(bars)

plt.title("Engaged vs Non-Engaged Sessions")
plt.xticks(rotation=45)
plt.show()


# ===============================
# 6️⃣ Heatmap: Traffic by Hour & Channel
# ===============================

# Create pivot table for heatmap
heatmap_data = df.groupby(['Hour','channel group'])['Sessions'] \
                  .sum().unstack().fillna(0)

plt.figure(figsize=(10,5))

sns.heatmap(heatmap_data,
            cmap='YlGnBu',
            linewidths=.5,
            annot=True,
            fmt='.0f')

plt.title("Traffic by Hour and Channel")
plt.xlabel('Channel Group')
plt.ylabel('Hour of the Day')
plt.show()


# ===============================
# 7️⃣ Engagement Rate vs Sessions Over Time
# ===============================

# Group by DateHour and calculate mean values
df_plot = df.groupby('DateHour')[['Engagement rate','Sessions']] \
            .mean().reset_index()

plt.figure(figsize=(10,5))

plt.plot(df_plot['DateHour'],
         df_plot['Engagement rate'],
         label='Engagement Rate',
         color='red')

plt.plot(df_plot['DateHour'],
         df_plot['Sessions'],
         label='Sessions',
         color='blue')

plt.title("Engagement Rate vs Sessions Over Time")
plt.xlabel("DateHour")
plt.legend()
plt.grid(True)
plt.show()
