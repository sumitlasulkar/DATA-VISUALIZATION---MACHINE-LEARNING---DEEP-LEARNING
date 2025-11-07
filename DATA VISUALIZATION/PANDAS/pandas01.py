import pandas as pd 

# Read data from csv, excel, json file into datframe
# use gcsfs lirary to read data from cloud

df = pd.read_csv(" File name and link ", encoading="latin1")
print(df)

df = pd.read_excel(" File name and link ")
print(df)

df = pd.read_json(" File name and link ")
print(df)


# saving data after manipulation
data = {
    "Name": ['Ram','Sham'],
    "Age":[10,20,30]
}
df = pd.DataFrame(data)
print(df)
# to create csv, excel, json file and save abovedata in it, index tells to not give index to data
df.to_csv("output.csv", index=False)
df.to_excel("output.xlsx", index=False)
df.to_json("output.json", index=False)