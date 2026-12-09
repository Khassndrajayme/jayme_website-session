import streamlit as st
import duckdb

st.title("Website Sessions Dashboard")

# Total Sessions 
total = duckdb.sql("""
    SELECT COUNT(DISTINCT session_id)
    FROM 'silver_website_session.parquet'
""").fetchall()[0][0]
st.write("Total Sessions:", total)

# kani kay Chart by Device
rows = duckdb.sql("""
    SELECT device_type, COUNT(*)
    FROM 'silver_website_session.parquet'
    GROUP BY device_type
""").fetchall()

chart_data = {}
for r in rows:
    chart_data[r[0]] = r[1]

st.bar_chart(chart_data)

# mao nani nag full Table
table_rows = duckdb.sql("""
    SELECT *
    FROM 'silver_website_session.parquet'
""").fetchall()
st.write(table_rows)