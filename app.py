import streamlit as st
import pandas as pd
import plotly.express as px
import io


st.set_page_config(page_title="Excel Insight Pro", layout="wide")

st.title("📊 Excel Data Analyzer")
# --- Guidance Section ---
with st.expander("💡 See formatting requirements"):
    st.markdown("""
    To ensure your analysis is accurate, please format your Excel sheet like a **flat database table**:
    
    * **Row 1:** Must be your header (Column names like 'Date', 'Sales', etc.).
    * **No Merged Cells:** Every piece of data should have its own individual cell.
    * **Continuous Data:** Avoid leaving entirely blank rows or columns in the middle of your data.
    * **No Summary Rows:** Remove 'Total' or 'Subtotal' rows at the bottom (the app calculates these for you!).
    """)
    
    # Optional: Display a small sample of what "Good" looks like
    sample_data = {
        "Date": ["2026-01-01", "2026-01-02"],
        "Product": ["Widget A", "Widget B"],
        "Sales": [150, 200]
    }
    st.table(sample_data)
st.write("Upload your spreadsheet to generate instant insights.")

# 1. File Uploader
uploaded_file = st.file_uploader("Choose an Excel file", type=['xlsx', 'xls', 'csv'])

if uploaded_file:
    # Load data based on file type
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    # 2. Data Preview
    st.subheader("📋 Data Preview")
    st.dataframe(df.head(10))

    # 3. Basic Stats
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🔢 Summary Statistics")
        st.write(df.describe())

    with col2:
        st.subheader("🗂️ Dataset Info")
        buffer = io.StringIO()
        df.info(buf=buffer)
        st.text("\n".join(buffer))
        info_str = buffer.getvalue()
        print(info_str)

    # 4. Interactive Visualization
    st.divider()
    st.subheader("📈 Visual Exploration")
    
    columns = df.columns.tolist()
    x_axis = st.selectbox("Select X-axis", columns)
    y_axis = st.selectbox("Select Y-axis", columns)
    
    fig = px.bar(df, x=x_axis, y=y_axis, title=f"{y_axis} vs {x_axis}", 
                 template="plotly_white", color_discrete_sequence=['#00CC96'])
    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("💡 Please upload an Excel or CSV file to begin.")