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
    if st.header("Correlation Heatmap"):

        fig, ax = plt.subplots(figsize=(5,2.5))
        sns.heatmap(data.corr(), annot=True, cmap="coolwarm", ax=ax)
        st.pyplot(fig)

        st.title("Graphs")
        graph=st.selectbox("Graphs",["Scatter plot","Bar graph","Histogram"])
        if graph=="Scatter plot":
            value=st.slider("Filter data",100,300)
            data=data.loc[data["Speed"]>=value]

            fig,ax=plt.subplots(figsize=(10,5))
            sns.scatterplot(data=data,x=data.iloc[:,0], y=data["RF1"], ax=ax)
            st.pyplot(fig)



# ---------------- VON MISES STRESS ---------------- #

if menu=="Vonmises stress":
    st.title("Prediction of Vonmises stress")

    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import r2_score
    lr=LinearRegression()
    #X=np.array(data["Speed"]).reshape(-1,1)
    X=data[["Tool","Speed","Feed","Doc"]]
    y=np.array(data["Vonmises_stress"]).reshape(-1,1)
    lr.fit(X,y)
    
    tool = st.number_input("Tool",1,3, step=1)
    speed=st.number_input("Speed",120,240,step=60)
    feed = st.number_input("Feed",0.01,0.03,step=0.01)
    doc = st.number_input("Doc",0.1,0.3,step=0.1)
    value=np.array([[tool,speed,feed,doc]])
    value=np.array(value)
    prediction=lr.predict(value)[0]
    if st.button("Vonmises stress prediction"):
        st.write(f"{prediction}")


  