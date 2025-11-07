# Handling missing data from dataset
# NaN : not a number
# None : for object data type
import pandas as pd 

data = {
    "Name": ['Ram','Sham','GhanSham', None, "Badshah", "DOn"],
    "Age":[10,20,30, None, 40, 50]
}
df = pd.DataFrame(data)


#identify how much data is missing
print(df.isnull().sum())
#identify where is data missing (true or false)
print(df.isnull())

# removing missing data (row)
df.dropna(axis = 0, implace = True)
# removing missing data (column)
df.dropna(axis = 1, implace = True)

# filling missing values (defaut value)
df.fillna(0, implace=true)
# filling missing values (calculated value)
df["Age"].fillna(df['Age'].mean(), implace=True)

# to fill estimated values (interpolation), there are many methods like linear
df.interpolate( method="linear", axis = 0, implace=True)
df['Value'] = df['Value'].interpolate(method="linear")

#sorting : arrange data in meaningfull order
df.sort_values(by="Age", ascending=False, implace=True) # descending order
df.sort_values(by="Age", ascending=True, implace=True) # ascending order
df.sort_values(by=["Age", "Salary"], ascending=[True, True], implace=True) # ascending order & multiple columns

#aggregation : calculating summary of data like mean, average, min , max
df["Age"].mean()
df["Age"].max()
df["Age"].min()

#Grouping in pandas
a = df.groupby("Age")("Salary").sum()
a = df.groupby(["Age", "Name"])("Salary").sum()


