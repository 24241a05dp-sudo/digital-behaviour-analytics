
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("digital_behaviour_analysis/digital_behaviour.csv")

df["Total_Screen_Time"] = (
    df["Instagram_Minutes"]
    + df["YouTube_Minutes"]
    + df["WhatsApp_Minutes"]
    + df["LinkedIn_Minutes"]
)

# Part B - Total Screen Time by Day
plt.figure(figsize=(10, 6))

plt.bar(df["Date"], df["Total_Screen_Time"], color="skyblue")

plt.xlabel("Date")
plt.ylabel("Total Screen Time")
plt.title("Total Screen Time for Each Day")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
plt.close()


# Part C - Total Time by App
app_totals = df[
    ["Instagram_Minutes",
     "YouTube_Minutes",
     "WhatsApp_Minutes",
     "LinkedIn_Minutes"]
].sum()

plt.figure(figsize=(10, 6))

plt.bar(app_totals.index, app_totals.values)

plt.title("Total Time by App")
plt.xlabel("Apps")
plt.ylabel("Total Minutes")

plt.show()
plt.close()


# Part E - App Usage Share
plt.figure(figsize=(8, 8))

plt.pie(
    app_totals.values,
    labels=app_totals.index,
    autopct="%1.1f%%"
)

plt.title("Share of Total App Time")
plt.show()
plt.close()


# Part D - Study vs Screen Time
plt.figure(figsize=(10, 6))

plt.plot(df["Date"], df["Study_Minutes"], label="Study Minutes")
plt.plot(df["Date"], df["Total_Screen_Time"], label="Total Screen Time")

plt.title("Study vs Screen Time")
plt.xlabel("Date")
plt.ylabel("Minutes")

plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()

plt.show()
plt.close()
