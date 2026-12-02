import pandas as pd


# Load the dataset using pd.read_csv().
df = pd.read_csv("students.csv")

# Display the first and last five rows.
print(df.head())

# Display the shape and column names.
print(df.shape)
print(df.columns)

# Display the dataset information.
df.info()

# Filter students scoring more than 80 marks.
print(df[df['Marks'] > 80])

# Display only the Name and Marks columns.
print(df[['Marks','Name']])

# Sort students by marks in descending order.
print(df.sort_values(by="Marks", ascending=False))

# Calculate the average marks for each class using groupby().
print(df.groupby('Class')["Marks"].mean())

# Find the highest and lowest marks for each class.
print(df.groupby('Class')['Marks'].max())
print(df.groupby('Class')['Marks'].min())

# Add one missing value and one duplicate row.
df.loc[0, 'Marks'] = None
df = pd.concat([df, df.iloc[[1]]], ignore_index=True)

# print(df)

# Clean the dataset using fillna() and drop_duplicates().
df['Marks'] = df["Marks"].fillna(df["Marks"].mean())

df = df.drop_duplicates()

print(df)

# Display the final cleaned dataset.
print(df)