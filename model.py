import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle
from sklearn.preprocessing import LabelEncoder



df=pd.read_csv(r"C:\Users\anushka bobade\Downloads\mobile_phone_sales_1000.csv")

le=LabelEncoder()

df["Region"]=le.fit_transform(df["Region"])
df["State"]=le.fit_transform(df["State"])
df["Country"]=le.fit_transform(df["Country"])
df["City"]=le.fit_transform(df["City"])
df["Brand"]=le.fit_transform(df["Brand"])
df["Model"]=le.fit_transform(df["Model"])

x=df[["Year","Month","Day","Region","State","Country","City","Brand","Model","Quantity"]]
y=df["Price"]

model=DecisionTreeClassifier()
model.fit(x,y)


fh=open("model.pkl","wb")
pickle.dump(model,fh)
fh.close()







