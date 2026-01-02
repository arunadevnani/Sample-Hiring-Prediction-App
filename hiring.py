import streamlit as st 
import pandas as pd 
from sklearn.tree import DecisionTreeClassifier

st.title("Hiring prediction App")

data = pd.read_csv("hiringHr.csv")

st.subheader("Hiring Data")
st.dataframe(data)

# Convert output to numbers
data["Hire"] = data["Hire"].map({"Yes": 1, "No": 0})
model = DecisionTreeClassifier()

X = data[["Experience", "Skill_Test_Score"]]
y = data["Hire"]

model.fit(X,y)

st.subheader("Enter the details")
experience = st.number_input("Enetr the Emploee Experience", 0, 20)
Skill_Test_Score = st.number_input("Enetr Skill Test Score", 40,100)


pred = model.predict([[experience, Skill_Test_Score]])

if pred[0] == 1:
    st.success("Hire the candidate")
else:
    st.error("Reject the candidate")