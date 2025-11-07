# Data Exploration
import pandas as pd 

df = pd.read_json(" File name and link ")
print(df)

data = {
    "Name": ['Ram','Sham'],
    "Age":[10,20,30]
}
df = pd.DataFrame(data)

# by default header, tail takes 5 value
# use to anaylyze the data , use to check data load correctly or not
print("First 10 rows of data")
df.head(10)
print("last 10 rows of data")
df.tail(10)

# to summarize the data
# gives no. of columns and rows , coumn names, data types, non null  counts , memory usage of data frame
print(df.info())

# to find descriptive statistics of data like average, mean, standard deviation, middle, 30%, 40% of data (highest and lowest) or much more
print(df.describe())

# to find size of dataset
print(f'Shape: {df.shape}')
# to find name of columns
print(f'Column  Names: { df.columns}')

# to select specific columns, filter rows, to combine multiple rows
# using square brackets, boolean conditions
print(df["Name"])
#or
name = df['Name']
print(name)

subset = df[['Name', 'Age']]
print(subset)

old_age =  df[df['Age'] > 23]
print(old_age)

filtered = df[{df['Age'] > 23} & {df['Name'] = Ram}]
print(filtered)

#for or condition
#filtered = df[{df['Age'] > 23} straight line {df['Name'] = Ram}]

