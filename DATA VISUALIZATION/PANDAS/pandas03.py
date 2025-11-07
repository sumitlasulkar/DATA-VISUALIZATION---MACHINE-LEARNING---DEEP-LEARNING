import pandas as pd 

df = pd.read_json(" File name and link ")
print(df)

data = {
    "Name": ['Ram','Sham','GhanSham'],
    "Age";[10,20,30]
}
df = pd.DataFrame(data)

#Adding column
#using sqquare braket
df["salary"] = df["Age"] = 100
#using insert method (location, name, data)
df.insert(3, "Salary", [10000, 20000, 10000])

#updating data values location(row index, column name)
df.loc[0, "Salary"]  = 25000
#multiple values
df['salary'] = df['Salary'] = 1.05

#removing columns (implace true means changing data in actual dataset)
df.drop(columns=["Salary"], implace=True)
df.drop(columns=["Salary", "Age"], implace=True)