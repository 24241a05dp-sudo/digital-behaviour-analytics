import pandas as pd
df=pd.read_csv("digital_behaviour.csv")
a=df.head()
b=df.tail()
c=df.shape
d=df.columns
e=df[["Instagram_Minutes",
      "Study_Minutes",
      "WhatsApp_Minutes",
     "LinkedIn_Minutes",
      "Study_Minutes"]].describe()
f=df["Instagram_Minutes"
     "YouTube_Minutes",
    "WhatsApp_Minutes",
     "LinkedIn_Minutes"
     ]

g=df[["Date","Instagram_Minutes",
        "YouTube_Minutes",
        "WhatsApp_Minutes",
        "LinkedIn_Minutes"]]

instagram_sum=df["Instagram_Minutes"].sum()
instagram_avg=df["Instagram_Minutes"].mean()
instagram_max=df["Instagram_Minutes"].max()

youtube_sum=df["YouTube_Minutes"].sum()
youtube_avg=df["YouTube_Minutes"].mean()
youtube_max=df["YouTube_Minutes"].max()

whatsapp_sum=df["WhatsApp_Minutes"].sum()
whatsapp_avg=df["WhatsApp_Minutes"].mean()
whatsapp_max=df["WhatsApp_Minutes"].max()

linkedin_sum=df["LinkedIn_Minutes"].sum()
linkedin_avg=df["LinkedIn_Minutes"].mean()
linkedin_max=df["LinkedIn_Minutes"].max()



val1=df[df["Instagram_Minutes"]>100]

val2=df[df["Study_Minutes"]>180]

print(f"{a} ,{b} ,{c} ,{d} ,{e} ,{f} ,{g} ,{sum} ,{avg} ,{max} ,{val1} ,{val2}")

df[(df["Instagram_Minutes"]>100) & (df["Study_Minutes"]<100)]

x,y,z=10,20,30

x and y and z
x or y or z


#df[df["Instagram_Minutes"]>avg]
#(df["Instagram_Minutes"]>avg).sum()

instagram_above_avg = df[df["Instagram_Minutes"] > instagram_avg]
youtube_above_avg = df[df["YouTube_Minutes"] > youtube_avg]
whatsapp_above_avg = df[df["WhatsApp_Minutes"] > whatsapp_avg]
linkedin_above_avg = df[df["LinkedIn_Minutes"] > linkedin_avg]

instagram_count = (df["Instagram_Minutes"] > instagram_avg).sum()
youtube_count = (df["YouTube_Minutes"] > youtube_avg).sum()
whatsapp_count = (df["WhatsApp_Minutes"] > whatsapp_avg).sum()
linkedin_count = (df["LinkedIn_Minutes"] > linkedin_avg).sum()



s=["nidhi","sneha","priya","hi"]

s.sort(key=len) #sort by length of each string

len(s) # count of strings in the list

#df.sort_values(col_name,ascending=False).head(5)
instagram_sorted = df.sort_values(
    "Instagram_Minutes",
    ascending=False
)

# Top 5 Instagram days
top_5_instagram = df.sort_values(
    "Instagram_Minutes",
    ascending=False
).head(5)

# Top 5 YouTube days
top_5_youtube = df.sort_values(
    "YouTube_Minutes",
    ascending=False
).head(5)

# Top 5 WhatsApp days
top_5_whatsapp = df.sort_values(
    "WhatsApp_Minutes",
    ascending=False
).head(5)

# Top 5 LinkedIn days
top_5_linkedin = df.sort_values(
    "LinkedIn_Minutes",
    ascending=False
).head(5)

# Top 5 study days
top_5_study = df.sort_values(
    "Study_Minutes",
    ascending=False
).head(5)


sort_values(by=["a","b"])

df['Total_Screen_Time'] = df['Instagram_Minutes'] + df['Study_Minutes']+ df['YouTube_Minutes'] + df['WhatsApp_Minutes'] + df['LinkedIn_Minutes']

#df["Screen_Hours"] = df["Total_Screen_Time"] / 60 #SCREEN HOURS

#DIGITAL BALANCE df["Digital_Balance"] = (df["Study_Minutes"] / df["Total_Screen_Time"])


df["Day_type"]="normal" #create a new column with default value

df.loc[df["Total_Screen_Time"] > 300, "Day_type"] = "heavy"


(df['Instagram_Minutes']>300)['Day_type']="heavy"  # wrong

loc[which rows, which columns] = value #syntax

df["row"]["day_type"] #wrong

df["Day_type"] #If you want the Day_type column
df.loc[0, "Day_type"] #If you want a particular row and column, .loc is usually clearer:


    app_totals = {
    "Instagram": df["Instagram_Minutes"].sum(),
    "YouTube": df["YouTube_Minutes"].sum(),
    "WhatsApp": df["WhatsApp_Minutes"].sum(),
    "LinkedIn": df["LinkedIn_Minutes"].sum()
}

high=max(app_totals,key=app_totals.get) #Compare the dictionary using its values, not the names.

for key,val in app_totals.items():
    print(f"{key:<6} : {round(val/60,2):>8} hours")
    








