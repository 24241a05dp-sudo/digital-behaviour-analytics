import numpy as np
import csv

insta_list=[]
study_minutes=[]
APP="Instagram"

with open("digital_behaviour.csv","r",encoding="utf-8") as f:
    reader=csv.DictReader(f)
    for row in reader:
        insta_list.append(int(row[APP+"_Minutes"]))
        study_minutes.append(int(row["Study_Minutes"]))

        insta_list=insta_list[:7]
        study_minutes=study_minutes[:7]
    insta_array=np.array(insta_list)
    study_array=np.array(study_minutes)

    total=insta_array.sum()
    avg=insta_array.mean()
    highest=insta_array.max()
    lowest=insta_array.min()

    insta_array[0]
    insta_array[-1]
    insta_array[2]

    insta_array[0:3]

    insta_array[-2::]

    insta_array[1:4]

    ans=insta_array/60

    diff=insta_array-study_array

    greater_than_100=insta_array>100

    greater=insta_array[greater_than_100]

    average=insta_array[insta_array>avg]

print(f"{total} ,{average} ,{highest} ,{lowest} ,{greater}")

    #insta_array=[val/60 for val in insta_array] python way
