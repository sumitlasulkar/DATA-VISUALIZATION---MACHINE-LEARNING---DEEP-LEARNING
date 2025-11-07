import pandas as pd

data1 = {
    "Name": ['Ram','Sham','GhanSham', None, "Badshah", "DOn"],
    "Age":[10,20,30, None, 40, 50]
}
df = pd.DataFrame(data)


data2 = {
    "Name": ['Ram','Sham','GhanSham', None, "Badshah", "DOn"],
    "Age":[10,20,30, None, 40, 50],
    "Salary":[22222,33333,25233,422355,5366,55335]
}

# merging and joining dataframes
# pd.merge(data1, data2, on="columnName", how="type of join")

df.merged = pd.merge(data1, data2, on="Age", how="inner") # only matching keys
df.merged = pd.merge(data1, data2, on="Age", how="outeer") #  matching keys and missing values with None
df.merged = pd.merge(data1, data2, on="Age", how="left") #  matching keys and left and missing values with None
df.merged = pd.merge(data1, data2, on="Age", how="right") #  matching keys and right and missing values with None
df.merged = pd.merge(data1, data2, on="Age", how="cross")

# concating data
# pd.concate(data1, data2, axis=0, ignore_index=True) reset index
# combining vertically (row wise)
a = pd.concate([data1, data2], axis=0, ignore_index=True)
# combining Horizontally (column wise)
a = pd.concate([data1, data2], axis=1, ignore_index=True)