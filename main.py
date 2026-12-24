import numpy as np
import pandas as pd
import sklearn
import joblib
from sklearn.model_selection import train_test_split  
from sklearn.tree import DecisionTreeClassifier  
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report


df = pd.read_csv("data/student_data.csv")
# print(df)
X = df.drop("performance",axis=1)
Y = df["performance"]

X_train, X_test,Y_train,Y_test = train_test_split(X,Y,test_size=0.2,random_state=42)

# print("X_train size:",X_train.shape)
# print("X_test size:",X_test.shape)
# print("Y_train size:",Y_train.shape)
# print("Y_test size:",Y_test.shape)

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train,Y_train) 

Y_pred = model.predict(X_test)
print("Predicted values:",Y_pred)

print("Actual values:",Y_test.values)
print("Predicted values:",Y_pred)

cm = confusion_matrix(Y_test,Y_pred)
print("Confusion Matrix:\n",cm)

model_accurancy = accuracy_score(Y_test,Y_pred)
print("Model accuracy: ",model_accurancy)

print("Classification Report:\n",classification_report(Y_test,Y_pred))
print("Model trained successfully!")

joblib.dump(model,"models/student_performance_predictor.pkl")




# print("\nFirst five rows:")
# print(df.head())

# print("\ndataset shapes:")
# print(df.shape)

# print("\nDataset info:")
# print(df.info())

# print("\ndf last 5 rows:")
# print(df.tail())

# print("\nDataset description:")
# print(df.describe())

# print("\n missing values:")
# print(df.isnull().sum())

# print("\nunique performance category:")
# print(df["performance"].unique())

# print("\nperformance counts:")
# print(df["performance"].value_counts())

# print("\nnumerical columns:")
# print(df.select_dtypes(include="number").columns)

# print("\nCategorical columns:")
# print(df.select_dtypes(include="object").columns)

# df_test = df.copy()
# df_test.loc[2,"attendance"]= None
# print(df_test.isnull().sum())
# df_test["attendance"]= df_test["attendance"].fillna(df_test["attendance"].mean())
# print("After cleaning:")
# print(df_test.isnull().sum())
# print("duplicated rows: ",df_test.duplicated().sum())

# X = df_test.drop("performance",axis=1)
# Y = df_test["performance"]

# print("Features(X): ")
# print(X)
# print("Target(Y): ")
# print(Y)

# x_train, x_test, y_train, y_test = train_test_split(X,Y, test_size = 0.2,random_state =42)

# print("x_train shape: ",x_train.shape)
# print("x_test shape: ",x_test.shape)
# print("y_train shape: ",y_train.shape)
# print("y_test shape: ",y_test.shape)


