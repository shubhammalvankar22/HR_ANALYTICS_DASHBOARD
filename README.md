# 👥 HR Analytics Dashboard

> A production-ready, portfolio-grade HR Analytics Dashboard built with Python, Streamlit, and Plotly — delivering Power BI–quality insights without Power BI.

![Dashboard Preview](screenshots/dashboard_preview.png)

---

## 🚀 Quick Start

```bash
# 1. Clone / download the project
cd HR_ANALYTICS_DASHBOARD

# 2. Install dependencies
pip install -r requirements.txt

# 3. Prepare the data
python data/data_prep.py

# 4. Launch the dashboard
streamlit run dashboard/app.py
```

Open your browser at **http://localhost:8501** — the dashboard loads instantly.

---

## 📊 Dashboard Sections

| Section | Charts & Features |
|---------|-------------------|
| **KPI Cards** | Total / Active Employees, Attrition Count & Rate, Avg Salary, Experience, Satisfaction |
| **Employee Overview** | Department & Gender pie charts, Education field & level bars, Job Role headcount |
| **Attrition Analytics** | By Department, Gender, Age Group, Overtime, Marital Status, Work-Life Balance |
| **Performance & Compensation** | Salary box plots, Salary vs Performance scatter, Satisfaction heatmap, Radar chart |
| **Trend Analytics** | Monthly Hiring vs Attrition dual-axis, Experience group stacks, Yearly attrition trend |
| **Geographic Insights** | City headcount & attrition, Marital status by gender |
| **AI Insights** | Auto-generated recommendations, Department summary table |
| **Data Explorer** | Filterable raw table, CSV & Excel export |

---

## 🎛️ Filter Panel (Sidebar)

- 🏢 Department (multi-select)
- 👤 Gender (multi-select)
- 💼 Job Role (multi-select)
- 🎓 Education Field (multi-select)
- 🏙️ City (multi-select)
- 🚪 Attrition status (Yes / No / All)
- ⏱️ Overtime (Yes / No / All)
- 💰 Salary Range (slider)
- 🔄 Reset All Filters button

All charts update instantly when any filter changes.

---

## 🗂️ Project Structure

```
HR_ANALYTICS_DASHBOARD/
│
├── data/
│   ├── employee_data.csv          ← Raw IBM HR dataset
│   ├── employee_clean.csv         ← Cleaned & enriched (auto-generated)
│   └── data_prep.py               ← Data preparation pipeline
│
├── sql/
│   ├── schema.sql                 ← MySQL database schema
│   └── analysis.sql               ← 20 analysis queries (CTEs, Window Fns)
│
├── dashboard/
│   └── app.py                     ← Main Streamlit application (1,000+ lines)
│
├── notebook/
│   └── analysis.ipynb             ← Jupyter EDA notebook
│
├── screenshots/                   ← Dashboard screenshots
│
├── requirements.txt
├── README.md
└── run_project.md
```

---

## 🛠️ Technology Stack

| Layer | Technology |
|-------|-----------|
| **Data Source** | CSV (IBM HR Attrition Dataset) |
| **Data Processing** | Python · Pandas · NumPy |
| **Visualization** | Plotly Express · Plotly Graph Objects |
| **Web Framework** | Streamlit |
| **Database** | MySQL 8.0 (optional) · SQLAlchemy |
| **Notebook** | Jupyter · ipykernel |
| **Styling** | Custom CSS · Glassmorphism · Dark Blue Theme |

---

## 📋 Dataset Overview

- **Source:** IBM HR Analytics Employee Attrition & Performance
- **Records:** 1,470 employees · 35 original columns · 48 after enrichment
- **Attrition Rate:** ~16.1%

### Enriched Columns Added

| Column | Description |
|--------|-------------|
| `Employee_Name` | Synthetic Indian names |
| `City` | 15 Indian metro cities |
| `Joining_Date` | Derived from `YearsAtCompany` |
| `Age_Group` | `<25 / 25-35 / 35-45 / 45-60 / 60+` |
| `Experience_Group` | `0-2 / 3-5 / 6-10 / 11-20 / 20+ yrs` |
| `Salary_Band` | `<3k / 3k-6k / 6k-10k / 10k-15k / 15k+` |
| `Education_Label` | Human-readable education level |
| `Employee_Status` | `Active / Attrited` |
| `Attrition_Flag` | Binary 0/1 for numeric ops |

---

## 🗄️ SQL Integration (Optional)

For MySQL integration, update the connection string in `dashboard/app.py`:

```python
# In app.py — replace CSV loading with SQLAlchemy
from sqlalchemy import create_engine, text

engine = create_engine(
    "mysql+pymysql://user:password@localhost:3306/hr_analytics"
)

@st.cache_data
def load_data():
    with engine.connect() as conn:
        return pd.read_sql("SELECT * FROM employees", conn)
```

Then import data into MySQL:
```bash
mysql -u root -p hr_analytics < sql/schema.sql
# Load employee_clean.csv via MySQL Workbench or LOAD DATA INFILE
```

---

## 🎨 Design System

| Element | Value |
|---------|-------|
| Primary Color | `#4FC3F7` (Sky Blue) |
| Background | `#0A0E1A → #112240` (Dark Navy Gradient) |
| Card Style | Glassmorphism (`backdrop-filter: blur`) |
| Chart Theme | Dark transparent background |
| Font | Inter (Google Fonts) |
| Border Radius | 14px cards, 8px inputs |

---

## 📦 Export Features

- **Filtered CSV** — Downloads the currently filtered dataset
- **Filtered Excel** — Same data in `.xlsx` format
- **Plotly charts** — Each chart has a camera icon for PNG download

---

## 🧪 Running the Notebook

```bash
cd HR_ANALYTICS_DASHBOARD
jupyter notebook notebook/analysis.ipynb
```

---

## 📌 Requirements

- Python 3.9+
- pip (latest)
- ~500MB disk space
- Internet connection (for Google Fonts CDN — offline fallback included)

---

## 🏆 Portfolio Highlights

✅ Production-ready Streamlit dashboard  
✅ 20+ interactive Plotly charts  
✅ Dark blue glassmorphism UI  
✅ Dynamic sidebar filters with instant cross-filtering  
✅ AI-generated insights & recommendations  
✅ CSV & Excel export  
✅ Complete SQL schema with Window Functions & CTEs  
✅ Full data pipeline (raw → clean → dashboard)  
✅ Jupyter EDA notebook  
✅ Modular, well-commented Python code  

---

*Built with ❤️ using Python · Streamlit · Plotly*
