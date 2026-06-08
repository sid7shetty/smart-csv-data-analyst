# 📊 Smart CSV Data Analyst

A Streamlit web application that allows users to upload any CSV file and instantly generate exploratory data analysis, visualizations, missing value reports, summary statistics, correlation analysis, and cleaned data exports.

## Features

- Upload and analyze CSV files
- Preview dataset rows
- View row and column counts
- Detect missing values and duplicate rows
- Identify numeric and categorical columns
- Generate summary statistics
- Create automatic visualizations
- Display correlation heatmap
- Generate simple rule-based insights
- Clean data and download the processed CSV

## Screenshots

### Dataset Overview

![Dataset Overview](screenshots/01-dataset-overview.png)

### Automatic Visualizations

![Automatic Visualizations](screenshots/02-automatic-visualizations.png)

### Insights and Cleaned Data

![Insights and Cleaned Data](screenshots/03-insights-cleaned-data.png)

## Sample CSV Format

```csv
Name,Age,Department,Salary,Experience,PerformanceScore
Alice,25,Marketing,42000,2,78
Bob,30,Engineering,62000,5,88
Charlie,28,Sales,51000,3,82
```

## Installation

Clone the repository:

```bash
git clone https://github.com/sid7shetty/smart-csv-data-analyst.git
```

Move into the project folder:

```bash
cd smart-csv-data-analyst
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate virtual environment:

### Windows

```bash
.venv\Scripts\activate
```

### Mac/Linux

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

## Technologies Used

- Python
- Streamlit
- Pandas
- Matplotlib
- NumPy

## Project Structure

```text
smart-csv-data-analyst/
│
├── app.py
├── requirements.txt
├── sample_data.csv
├── README.md
├── .gitignore
└── screenshots/
    ├── 01-dataset-overview.png
    ├── 02-automatic-visualizations.png
    └── 03-insights-cleaned-data.png
```

## Future Improvements

- AI-powered natural language dataset summary
- PDF report generation
- Advanced outlier detection
- Interactive Plotly charts
- Automated machine learning model suggestions
- LLM-based data cleaning recommendations

## Author

Sid Shetty  
M.Sc. Artificial Intelligence  
BTU Cottbus-Senftenberg