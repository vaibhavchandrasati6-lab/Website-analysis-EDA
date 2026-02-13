# 🌐 Website Traffic & Engagement Analysis

A complete Exploratory Data Analysis (EDA) project focused on understanding website traffic behavior, user engagement, and marketing channel performance.

This project analyzes website analytics data and answers key business questions related to traffic trends, engagement metrics, and channel effectiveness.

---

## 📌 Project Objective

The goal of this project is to extract actionable business insights from website traffic data by analyzing:

- Sessions & Users trends over time
- Marketing channel performance
- Engagement rate variations
- Engaged vs Non-engaged sessions
- Hourly traffic distribution
- Relationship between traffic and engagement

---

## 🛠 Tech Stack Used

- Python
- Pandas – Data Cleaning & Transformation
- NumPy – Numerical Operations
- Matplotlib – Data Visualization
- Seaborn – Advanced Visualizations

---

## 📂 Dataset Overview

The dataset includes the following features:

- channel group
- DateHour
- users
- Sessions
- Engaged sessions
- Average engagement time per session
- Engaged sessions per user
- Events per session
- Engagement rate
- Event count

---

## 🔄 Data Cleaning & Preprocessing

- Removed duplicate header row
- Renamed columns for clarity
- Converted DateHour from `YYYYMMDDHH` format to proper datetime
- Converted numeric columns using `pd.to_numeric()`
- Extracted Hour from datetime for time-based analysis
- Handled invalid values using `errors='coerce'`

---

## 📊 Business Questions Answered

### 1️⃣ What patterns or trends can be observed in sessions and users over time?
Used time-series line plots to analyze traffic growth, spikes, and fluctuations.

### 2️⃣ Which marketing channel brings the highest number of users?
Compared user distribution across channels using bar plots.

### 3️⃣ Which channel has the highest average engagement time?
Analyzed engagement quality using mean engagement time comparison.

### 4️⃣ How does engagement rate vary across channels?
Used boxplots to visualize engagement rate distribution.

### 5️⃣ Which channels drive more engaged vs non-engaged sessions?
Calculated non-engaged sessions and visualized engagement comparison.

### 6️⃣ At what hours do channels drive the most traffic?
Created a heatmap to identify peak traffic hours per channel.

### 7️⃣ Is there a correlation between sessions and engagement rate?
Compared sessions and engagement rate over time using line plots.

---

## 📈 Visualizations Included

- Line plots (Sessions & Users over time)
- Bar charts (Channel comparison)
- Boxplots (Engagement rate distribution)
- Heatmap (Traffic by Hour and Channel)
- Comparative line chart (Engagement rate vs Sessions)

---

## 🚀 How to Run This Project

1. Clone the repository:

   git clone https://github.com/vaibhavchandrasati6-lab/Website-analysis-EDA.git

2. Install required libraries:

   pip install pandas numpy matplotlib seaborn

3. Run the script:

   python analysis.py

---

## 🎯 Skills Demonstrated

- Data Cleaning & Preprocessing
- Datetime Handling
- Feature Engineering
- GroupBy & Aggregation
- Data Reshaping (melt)
- Business Insight Generation
- Data Visualization

---

## 📌 Project Impact

This analysis helps businesses:

- Optimize marketing channel investments
- Identify high and low performing channels
- Improve engagement in underperforming sources
- Determine peak traffic hours
- Make data-driven marketing decisions

---

## 👤 Author

Vaibhav Chandra Sati
Aspiring Data Scientist | Python & Data Analytics Enthusiast  

---

⭐ If you found this project useful, consider giving it a star!
