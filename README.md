📊 Excel Insight Pro
A lightweight, powerful web application built with Streamlit that allows users to upload Excel or CSV files and instantly generate exploratory data analysis (EDA), summary statistics, and interactive visualizations.

✨ Features
Drag-and-Drop Upload: Supports .xlsx, .xls, and .csv formats.

Instant Statistics: Automatically calculates mean, median, standard deviation, and distribution.

Interactive Charts: Dynamic X and Y axis selection using Plotly for real-time data exploration.

Data Preview: High-speed rendering of raw dataframes with search and sort capabilities.

🛠️ Tech Stack
Language: Python

Web Framework: Streamlit

Data Handling: Pandas

Visualization: Plotly Express

Excel Engine: OpenPyXL

🚀 Getting Started
1. Prerequisites
Ensure you have Python 3.8 or higher installed on your system.

2. Installation
Clone this repository and install the required dependencies:

Bash
# Clone the repository
git clone https://github.com/your-username/excel-insight-pro.git
cd excel-insight-pro

# Install requirements
pip install streamlit pandas plotly openpyxl
3. Run the App
Launch the local development server:

Bash
streamlit run app.py
The app will automatically open in your default browser at http://localhost:8501.

📁 Data Requirements
To ensure the analyzer works correctly, please format your Excel sheets as follows:

First Row: Must contain column headers.

No Merged Cells: Ensure all data is in a "flat" table format.

Consistent Types: Columns should contain consistent data (e.g., don't mix text and numbers in a "Price" column).

📝 Roadmap
[ ] Add "Clean Data" button to handle missing values automatically.

[ ] Implement AI-powered natural language queries (Chat with your data).

[ ] Export analysis reports to PDF.

[ ] Support for multiple sheets within a single workbook.