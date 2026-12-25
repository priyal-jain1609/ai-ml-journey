import pandas as pd

df = pd.read_csv("employees.csv")
#---------------------Basics---------------------------
print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())
df.info()

#------------------------queries--------------------
print(df["name"])
print(df[["name","salary"]])
print(df[df["salary"]>70000])
print(df[df["city"]=="Pune"])

#----------------------------filling missing value-------------------------
print(df.isnull().sum())
df["salary"]=df["salary"].fillna(df["salary"].median())
df["experience"]=df["experience"].fillna(df["experience"].median())
print(df.isnull().sum())
print(df)

#----------------groupby--------------------

#avg salary per department

print(df.groupby("department")["salary"].mean())
print(df.groupby("city").size())
print(df.groupby("department")["salary"].agg(["mean","max","count"]))
print(df.sort_values("salary",ascending=False))

#------------saving cleaned data-------------

df.to_csv("employees_clean.csv",index=False)
print("Cleaned file saved")