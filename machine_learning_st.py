import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

st.title("Machine Learning Project Web App")

st.image("tiny_robot.png", width=1000)

data = pd.read_csv("DOE_rk.csv")

st.dataframe(data)
st.write("Shape of the dataset:", data.shape)

menu = st.sidebar.radio("Menu",["Home","RF1","RF2","RF3","Vonmises stress"])


# ---------------- HOME ---------------- #

if menu=="Home":

    st.header("Tabular Data")

    if st.checkbox("Show Dataset"):
        st.table(data.head())

    if st.checkbox("Statistical Summary"):
        st.table(data.describe())

    # Correlation Heatmap
    st.header("Correlation Heatmap")

    fig, ax = plt.subplots()
    sns.heatmap(data.corr(), annot=True, cmap="coolwarm", ax=ax)
    st.pyplot(fig)


# ---------------- RF1 MODEL ---------------- #

if menu=="RF1":

    st.header("Prediction of Reaction Force RF1")

    X = data.iloc[:,0:4]
    y = data["RF1"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=0
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    prediction = model.predict(X_test)

    st.write("Model Accuracy (R2 Score):", r2_score(y_test, prediction))


    # Actual vs Predicted Graph
    st.subheader("Actual vs Predicted RF1")

    fig, ax = plt.subplots()
    ax.scatter(y_test, prediction)

    ax.set_xlabel("Actual RF1")
    ax.set_ylabel("Predicted RF1")

    st.pyplot(fig)


    # RF1 Distribution
    st.subheader("RF1 Distribution")

    fig, ax = plt.subplots()
    sns.histplot(data["RF1"], kde=True, ax=ax)
    st.pyplot(fig)


    # Scatter Plot
    st.subheader("Feature vs RF1")

    fig, ax = plt.subplots()
    sns.scatterplot(x=data.iloc[:,0], y=data["RF1"], ax=ax)

    ax.set_xlabel(data.columns[0])
    ax.set_ylabel("RF1")

    st.pyplot(fig)


    # Prediction Interface
    st.subheader("Enter Input Parameters")

    input_values = []

    for column in X.columns:
        val = st.number_input(f"Enter {column}")
        input_values.append(val)

    if st.button("Predict RF1"):

        input_array = np.array(input_values).reshape(1,-1)

        pred = model.predict(input_array)

        st.success(f"Predicted RF1: {pred[0]}")


# ---------------- FORCE COMPARISON ---------------- #

if menu=="RF2" or menu=="RF3":

    st.header("Reaction Force Comparison")

    fig, ax = plt.subplots()

    ax.plot(data["RF1"], label="RF1")
    ax.plot(data["RF2"], label="RF2")
    ax.plot(data["RF3"], label="RF3")

    ax.legend()

    st.pyplot(fig)


# ---------------- VON MISES STRESS ---------------- #

if menu=="Vonmises stress":

    st.header("Von Mises Stress Visualization")

    fig, ax = plt.subplots()

    sns.histplot(data["Vonmises"], kde=True, ax=ax)

    st.pyplot(fig)

    st.subheader("Pairplot Visualization")

    fig = sns.pairplot(data)
    st.pyplot(fig)