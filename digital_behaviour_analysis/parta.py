import csv
APP="Instagram"#capital letters because entire code should 

minutes=[]

with open("digital_behaviour.csv","r",encoding="utf-8") as f:
    reader=csv.DictReader(f)
    for row in reader:
        row["APP"]=APP
        minutes.append(int(row[APP+"_Minutes"]))#as csv stores the values in string format we need to convert it into integer

last=minutes[:7]
total=sum(minutes)
avg=total/len(minutes) #stores float value
highest=max(minutes)
lowest=min(minutes)

c=0
for i in minutes:
    if i>avg:
        c+=1

print(f"{total} ,{avg} ,{highest} ,{lowest} ,{c}")

       

