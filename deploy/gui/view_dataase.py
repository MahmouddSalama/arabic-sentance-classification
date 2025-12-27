import streamlit as st
import sqlite3
import pandas as pd
import database as db

# Create a connection to the SQLite database


# Convert the data to a Pandas DataFrame
df = pd.DataFrame(db.return_all(), columns=['Column1', 'Column2', ...])

# Create the Streamlit app
st.title('Database Viewer')

# Display the data in a table
st.write(df)
