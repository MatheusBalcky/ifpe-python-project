import streamlit  as st
from functions.plot import plot_history

st.title('Warren Buffett Pitacos')

ticker =  st.text_input('Choose the ticker: ', value = 'AAPL')

fig = plot_history(ticker)

st.title(ticker)

st.plotly_chart(fig)