import pandas as pd


# data = {
# "Name" : ["Amit", "Sara", "Rahul", "Meena"],
# 'Class': [10, 10, 9, 9, ],
# 'Marks' : [85, 90, 78, 88],
# 'Age' : [20,21,19,20]
# }

# df = pd.DataFrame(data)


# print(df)
# print(df.shape)
# print(df.columns)
# print(df.iloc[2])
# print(df["Marks"])


# df = pd.read_csv("Students.csv")

# print(df.head(5))
# print(df.tail(5))
# print(df.info())

# print(df.describe())

# print(df[df["Marks"] > 80])
# print(df[df["Marks"] < 75])
# print(df[["Marks", "Name"]])
# print(df.sort_values(by='Marks', ascending=True))
# print(df.sort_values(by="Marks", ascending=False))


data = {
    "Name" : ["Amit", 'Sara', 'John', 'Riya', 'Arjun', 'Meena', 'johnwick', 'Amit'],
    "Marks" : [85,90,78,88,92,70,None, 85],
    'Class' : [10, 10, 9, 10, 9, 9, 10, 10]
}

df = pd.DataFrame(data)

# print(df.groupby('Class')['Marks'].mean())
# print(df.groupby('Class')['Marks'].sum())
# print(df.groupby('Class')['Marks'].count())
# print(df.groupby('Class')['Marks'].max())
# print(df.groupby('Class')['Marks'].min())


print(df.isnull())
print(df.duplicated())
df['Marks'] = df['Marks'].fillna(df['Marks'].mean())
print(df.drop_duplicates())
print(df)