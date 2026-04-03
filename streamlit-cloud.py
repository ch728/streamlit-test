import streamlit as st
import pandas as pd
from st_aggrid import AgGrid, GridOptionsBuilder

st.title("AgGrid Test")

df = pd.DataFrame({"A": [1, 2, 3], "B": ["x", "y", "z"]})
st.write(df.shape, df.head())

gb = GridOptionsBuilder.from_dataframe(df)
AgGrid(df, gridOptions=gb.build(), enable_enterprise_modules=False, height=300)
