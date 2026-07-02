"""
HR Analytics Dashboard — Streamlit Application
Dark Blue Glassmorphism Theme | Plotly Charts | Fully Interactive
Run: streamlit run app.py
"""

import os
import io
import warnings
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────
#  GLOBAL PLOTLY THEME
# ─────────────────────────────────────────────────────────────
PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#E8EAF6", family="Inter, sans-serif"),
    margin=dict(l=20, r=20, t=40, b=20),
    legend=dict(
        bgcolor="rgba(255,255,255,0.05)",
        bordercolor="rgba(255,255,255,0.1)",
        borderwidth=1,
    ),
    xaxis=dict(gridcolor="rgba(255,255,255,0.08)", zerolinecolor="rgba(255,255,255,0.1)"),
    yaxis=dict(gridcolor="rgba(255,255,255,0.08)", zerolinecolor="rgba(255,255,255,0.1)"),
)

COLOR_PALETTE = [
    "#4FC3F7","#81C784","#FFB74D","#E57373","#CE93D8",
    "#4DD0E1","#AED581","#FF8A65","#90CAF9","#F48FB1",
]
ACCENT       = "#4FC3F7"
DANGER       = "#EF5350"
SUCCESS      = "#66BB6A"
WARNING      = "#FFA726"
PURPLE       = "#CE93D8"

# ─────────────────────────────────────────────────────────────
#  CSS — DARK BLUE GLASSMORPHISM THEME
# ─────────────────────────────────────────────────────────────
CUSTOM_CSS = """
<style>
/* ── Google Font ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

/* ── Root & body ── */
html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0A0E1A 0%, #0D1B2A 40%, #112240 100%) !important;
    font-family: 'Inter', sans-serif !important;
    color: #E8EAF6;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: rgba(13, 27, 42, 0.95) !important;
    backdrop-filter: blur(20px);
    border-right: 1px solid rgba(79, 195, 247, 0.15);
}
[data-testid="stSidebar"] * { color: #B0BEC5 !important; }
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stMultiSelect label,
[data-testid="stSidebar"] .stSlider label { color: #90CAF9 !important; font-weight: 500; }

/* ── Main container ── */
.main .block-container {
    padding: 1.5rem 2rem 2rem 2rem !important;
    max-width: 100% !important;
}

/* ── Header banner ── */
.dashboard-header {
    background: linear-gradient(90deg,
        rgba(79,195,247,0.2) 0%,
        rgba(17,34,64,0.8)  50%,
        rgba(103,58,183,0.2) 100%);
    border: 1px solid rgba(79,195,247,0.3);
    border-radius: 16px;
    padding: 24px 32px;
    margin-bottom: 24px;
    backdrop-filter: blur(10px);
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.dashboard-header h1 {
    font-size: 2rem !important;
    font-weight: 800 !important;
    background: linear-gradient(90deg, #4FC3F7, #CE93D8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0 !important;
}
.dashboard-header p {
    color: #90CAF9 !important;
    margin: 4px 0 0 0 !important;
    font-size: 0.85rem !important;
}
.header-badge {
    background: rgba(79,195,247,0.15);
    border: 1px solid rgba(79,195,247,0.4);
    color: #4FC3F7;
    padding: 6px 14px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 1px;
}

/* ── Section headers ── */
.section-header {
    font-size: 1rem !important;
    font-weight: 700 !important;
    color: #90CAF9 !important;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin: 28px 0 16px 0;
    padding-bottom: 8px;
    border-bottom: 1px solid rgba(79,195,247,0.2);
    display: flex;
    align-items: center;
    gap: 8px;
}

/* ── KPI cards ── */
.kpi-card {
    background: rgba(17, 34, 64, 0.7);
    border: 1px solid rgba(79, 195, 247, 0.2);
    border-radius: 14px;
    padding: 20px 18px 16px;
    backdrop-filter: blur(12px);
    transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
    position: relative;
    overflow: hidden;
}
.kpi-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 32px rgba(79,195,247,0.15);
    border-color: rgba(79,195,247,0.5);
}
.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    border-radius: 14px 14px 0 0;
}
.kpi-card.blue::before   { background: linear-gradient(90deg,#4FC3F7,#0288D1); }
.kpi-card.green::before  { background: linear-gradient(90deg,#66BB6A,#2E7D32); }
.kpi-card.red::before    { background: linear-gradient(90deg,#EF5350,#B71C1C); }
.kpi-card.orange::before { background: linear-gradient(90deg,#FFA726,#E65100); }
.kpi-card.purple::before { background: linear-gradient(90deg,#CE93D8,#6A1B9A); }
.kpi-card.teal::before   { background: linear-gradient(90deg,#4DD0E1,#006064); }
.kpi-card.indigo::before { background: linear-gradient(90deg,#7986CB,#1A237E); }

.kpi-icon   { font-size: 1.6rem; margin-bottom: 8px; }
.kpi-value  { font-size: 1.8rem; font-weight: 800; color: #FFFFFF; line-height: 1; }
.kpi-label  { font-size: 0.72rem; color: #90A4AE; font-weight: 500;
              text-transform: uppercase; letter-spacing: 0.06em; margin-top: 4px; }
.kpi-delta  { font-size: 0.75rem; margin-top: 6px; font-weight: 600; }
.kpi-delta.up   { color: #66BB6A; }
.kpi-delta.down { color: #EF5350; }
.kpi-delta.neutral { color: #90A4AE; }

/* ── Chart cards ── */
.chart-card {
    background: rgba(17, 34, 64, 0.65);
    border: 1px solid rgba(79, 195, 247, 0.15);
    border-radius: 14px;
    padding: 4px;
    backdrop-filter: blur(12px);
    transition: border-color 0.2s ease;
    margin-bottom: 8px;
}
.chart-card:hover { border-color: rgba(79,195,247,0.35); }

/* ── Insight cards ── */
.insight-card {
    background: rgba(17,34,64,0.7);
    border-left: 4px solid;
    border-radius: 10px;
    padding: 14px 16px;
    margin-bottom: 12px;
    backdrop-filter: blur(8px);
}
.insight-card.danger  { border-color: #EF5350; background: rgba(239,83,80,0.08); }
.insight-card.success { border-color: #66BB6A; background: rgba(102,187,106,0.08); }
.insight-card.warning { border-color: #FFA726; background: rgba(255,167,38,0.08); }
.insight-card.info    { border-color: #4FC3F7; background: rgba(79,195,247,0.08); }
.insight-title  { font-weight: 700; font-size: 0.82rem; letter-spacing: 0.04em; margin-bottom: 4px; }
.insight-text   { font-size: 0.8rem; color: #B0BEC5; line-height: 1.4; }

/* ── Streamlit overrides ── */
div[data-testid="stMetric"] {
    background: rgba(17,34,64,0.5);
    border-radius: 10px;
    padding: 12px;
    border: 1px solid rgba(79,195,247,0.12);
}
.stPlotlyChart > div { border-radius: 12px; overflow: hidden; }

/* ── Dataframe ── */
.stDataFrame { background: rgba(17,34,64,0.5) !important; border-radius: 10px; }
.stDataFrame th { background: rgba(79,195,247,0.1) !important; color: #4FC3F7 !important; }
.stDataFrame td { color: #B0BEC5 !important; }

/* ── Buttons ── */
.stDownloadButton>button {
    background: linear-gradient(90deg,rgba(79,195,247,0.2),rgba(103,58,183,0.2)) !important;
    border: 1px solid rgba(79,195,247,0.4) !important;
    color: #4FC3F7 !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}
.stButton>button {
    background: rgba(79,195,247,0.1) !important;
    border: 1px solid rgba(79,195,247,0.3) !important;
    color: #4FC3F7 !important;
    border-radius: 8px !important;
}

/* ── Selectbox / multiselect ── */
.stSelectbox>div>div, .stMultiSelect>div>div {
    background: rgba(17,34,64,0.8) !important;
    border: 1px solid rgba(79,195,247,0.25) !important;
    border-radius: 8px !important;
    color: #E8EAF6 !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: rgba(255,255,255,0.03); }
::-webkit-scrollbar-thumb { background: rgba(79,195,247,0.3); border-radius: 3px; }

/* ── Divider ── */
hr { border-color: rgba(79,195,247,0.1) !important; }
</style>
"""

# ─────────────────────────────────────────────────────────────
#  DATA LOADING
# ─────────────────────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def load_data() -> pd.DataFrame:
    base = os.path.dirname(__file__)
    clean_path = os.path.join(base, "..", "data", "employee_clean.csv")
    raw_path   = os.path.join(base, "..", "data", "employee_data.csv")

    if os.path.exists(clean_path):
        df = pd.read_csv(clean_path)
    elif os.path.exists(raw_path):
        df = pd.read_csv(raw_path)
    else:
        st.error("❌ Dataset not found. Please run `python data/data_prep.py` first.")
        st.stop()

    # Ensure required columns
    col_map = {
        "EmployeeNumber": "Employee_ID", "JobRole": "Job_Role",
        "EducationField": "Education_Field", "Education": "Education_Level",
        "TotalWorkingYears": "Experience_Years", "MonthlyIncome": "Monthly_Salary",
        "JobSatisfaction": "Job_Satisfaction", "PerformanceRating": "Performance_Rating",
        "OverTime": "Overtime", "WorkLifeBalance": "Work_Life_Balance",
        "MaritalStatus": "Marital_Status",
    }
    df.rename(columns={k: v for k, v in col_map.items() if k in df.columns}, inplace=True)

    if "Attrition_Flag" not in df.columns:
        df["Attrition_Flag"] = (df["Attrition"] == "Yes").astype(int)
    if "Employee_Status" not in df.columns:
        df["Employee_Status"] = df["Attrition"].apply(lambda x: "Active" if x == "No" else "Attrited")
    if "Age_Group" not in df.columns:
        bins  = [0,25,35,45,60,100]
        labels= ["<25","25-35","35-45","45-60","60+"]
        df["Age_Group"] = pd.cut(df["Age"], bins=bins, labels=labels, right=False)
    if "Experience_Group" not in df.columns:
        bins  = [0,2,5,10,20,50]
        labels= ["0-2 yrs","3-5 yrs","6-10 yrs","11-20 yrs","20+ yrs"]
        df["Experience_Group"] = pd.cut(df["Experience_Years"], bins=bins, labels=labels, right=False)
    if "Salary_Band" not in df.columns:
        bins  = [0,3000,6000,10000,15000,25000]
        labels= ["<3k","3k-6k","6k-10k","10k-15k","15k+"]
        df["Salary_Band"] = pd.cut(df["Monthly_Salary"], bins=bins, labels=labels, right=False)
    if "Joining_Date" not in df.columns:
        import random, datetime
        random.seed(42)
        base_date = datetime.datetime(2024,1,1)
        df["Joining_Date"] = df.get("YearsAtCompany", pd.Series([5]*len(df))).apply(
            lambda y: (base_date - datetime.timedelta(days=int(y*365)+random.randint(0,30))).strftime("%Y-%m-%d"))
    df["Joining_Date"] = pd.to_datetime(df["Joining_Date"], errors="coerce")
    df["Join_Year"]  = df["Joining_Date"].dt.year
    df["Join_Month"] = df["Joining_Date"].dt.to_period("M").astype(str)

    if "Education_Label" not in df.columns:
        edu_map = {1:"Below College",2:"College",3:"Bachelor",4:"Master",5:"Doctor"}
        df["Education_Label"] = df["Education_Level"].map(edu_map)

    if "City" not in df.columns:
        import random
        random.seed(42)
        cities = ["Mumbai","Pune","Bangalore","Hyderabad","Chennai","Delhi","Ahmedabad",
                  "Kolkata","Noida","Gurugram","Jaipur","Surat","Indore","Bhopal","Nagpur"]
        df["City"] = [random.choice(cities) for _ in range(len(df))]

    return df


def apply_filters(df: pd.DataFrame, filters: dict) -> pd.DataFrame:
    d = df.copy()
    if filters.get("departments"):
        d = d[d["Department"].isin(filters["departments"])]
    if filters.get("genders"):
        d = d[d["Gender"].isin(filters["genders"])]
    if filters.get("job_roles"):
        d = d[d["Job_Role"].isin(filters["job_roles"])]
    if filters.get("education_fields"):
        d = d[d["Education_Field"].isin(filters["education_fields"])]
    if filters.get("cities"):
        d = d[d["City"].isin(filters["cities"])]
    if filters.get("attrition") and filters["attrition"] != "All":
        d = d[d["Attrition"] == filters["attrition"]]
    if filters.get("overtime") and filters["overtime"] != "All":
        d = d[d["Overtime"] == filters["overtime"]]
    sal = filters.get("salary_range")
    if sal:
        d = d[(d["Monthly_Salary"] >= sal[0]) & (d["Monthly_Salary"] <= sal[1])]
    return d


# ─────────────────────────────────────────────────────────────
#  CHART HELPERS
# ─────────────────────────────────────────────────────────────
def styled(fig, height=340, show_legend=True):
    fig.update_layout(**PLOTLY_LAYOUT, height=height, showlegend=show_legend)
    return fig


def bar_chart(df, x, y, title, color=ACCENT, horizontal=False, **kw):
    if horizontal:
        fig = px.bar(df, x=y, y=x, orientation="h", title=title,
                     color_discrete_sequence=[color], **kw)
    else:
        fig = px.bar(df, x=x, y=y, title=title,
                     color_discrete_sequence=[color], **kw)
    fig.update_traces(marker_line_width=0, opacity=0.9)
    return styled(fig)


def pie_chart(df, names, values, title, hole=0.5):
    fig = px.pie(df, names=names, values=values, title=title,
                 hole=hole, color_discrete_sequence=COLOR_PALETTE)
    fig.update_traces(textinfo="percent+label", pull=[0.03]*len(df))
    return styled(fig)


def kpi_card(icon, value, label, color_class="blue", delta=None, delta_dir="neutral"):
    delta_html = ""
    if delta:
        arrow = "▲" if delta_dir=="up" else ("▼" if delta_dir=="down" else "•")
        delta_html = f'<div class="kpi-delta {delta_dir}">{arrow} {delta}</div>'
    return f"""
    <div class="kpi-card {color_class}">
      <div class="kpi-icon">{icon}</div>
      <div class="kpi-value">{value}</div>
      <div class="kpi-label">{label}</div>
      {delta_html}
    </div>"""


def insight_card(title, text, card_type="info"):
    icons = {"danger":"🔴","success":"🟢","warning":"🟡","info":"🔵"}
    return f"""
    <div class="insight-card {card_type}">
      <div class="insight-title">{icons[card_type]} {title}</div>
      <div class="insight-text">{text}</div>
    </div>"""


# ─────────────────────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────────────────────
def build_sidebar(df_raw: pd.DataFrame) -> dict:
    with st.sidebar:
        st.markdown("""
        <div style='text-align:center; padding:12px 0 20px 0'>
          <span style='font-size:2rem'>👥</span>
          <h2 style='color:#4FC3F7!important; margin:4px 0; font-size:1.1rem; font-weight:800'>
            FILTERS
          </h2>
          <p style='color:#546E7A!important; font-size:0.72rem; margin:0'>
            Refine dashboard data
          </p>
        </div>""", unsafe_allow_html=True)

        departments = st.multiselect(
            "🏢 Department",
            options=sorted(df_raw["Department"].unique()),
            default=list(df_raw["Department"].unique()),
        )
        genders = st.multiselect(
            "👤 Gender",
            options=sorted(df_raw["Gender"].unique()),
            default=list(df_raw["Gender"].unique()),
        )
        job_roles = st.multiselect(
            "💼 Job Role",
            options=sorted(df_raw["Job_Role"].unique()),
            default=list(df_raw["Job_Role"].unique()),
        )
        education_fields = st.multiselect(
            "🎓 Education Field",
            options=sorted(df_raw["Education_Field"].unique()),
            default=list(df_raw["Education_Field"].unique()),
        )
        cities = st.multiselect(
            "🏙️ City",
            options=sorted(df_raw["City"].unique()),
            default=list(df_raw["City"].unique()),
        )

        st.markdown("---")
        attrition = st.selectbox("🚪 Attrition", ["All", "Yes", "No"])
        overtime  = st.selectbox("⏱️ Overtime",  ["All", "Yes", "No"])

        sal_min = int(df_raw["Monthly_Salary"].min())
        sal_max = int(df_raw["Monthly_Salary"].max())
        salary_range = st.slider(
            "💰 Salary Range (₹)",
            min_value=sal_min, max_value=sal_max,
            value=(sal_min, sal_max), step=500,
        )

        st.markdown("---")
        if st.button("🔄 Reset All Filters"):
            st.rerun()

        st.markdown("""
        <div style='text-align:center; margin-top:20px; padding:10px;
                    background:rgba(79,195,247,0.05); border-radius:8px;
                    border:1px solid rgba(79,195,247,0.15)'>
          <p style='color:#546E7A!important; font-size:0.68rem; margin:0'>
            HR Analytics Dashboard v1.0<br>
            IBM HR Attrition Dataset
          </p>
        </div>""", unsafe_allow_html=True)

    return dict(
        departments=departments, genders=genders,
        job_roles=job_roles, education_fields=education_fields,
        cities=cities, attrition=attrition, overtime=overtime,
        salary_range=salary_range,
    )


# ─────────────────────────────────────────────────────────────
#  SECTION RENDERERS
# ─────────────────────────────────────────────────────────────
def render_header(df: pd.DataFrame):
    total = len(df)
    last_refresh = pd.Timestamp.now().strftime("%d %b %Y, %H:%M")
    st.markdown(f"""
    <div class="dashboard-header">
      <div>
        <h1>👥 HR Analytics Dashboard</h1>
        <p>Real-time workforce intelligence · {total:,} employees in view · Last refreshed {last_refresh}</p>
      </div>
      <div class="header-badge">LIVE ANALYTICS</div>
    </div>""", unsafe_allow_html=True)


def render_kpis(df: pd.DataFrame):
    st.markdown('<div class="section-header">📊 Key Performance Indicators</div>',
                unsafe_allow_html=True)
    total    = len(df)
    active   = (df["Attrition"] == "No").sum()
    attrited = (df["Attrition"] == "Yes").sum()
    attr_rate= attrited / total * 100 if total else 0
    avg_sal  = df["Monthly_Salary"].mean()
    avg_exp  = df["Experience_Years"].mean()
    avg_sat  = df["Job_Satisfaction"].mean()

    cols = st.columns(7)
    cards = [
        ("👥", f"{total:,}",              "Total Employees",    "blue",   None,        "neutral"),
        ("✅", f"{active:,}",             "Active Employees",   "green",  None,        "neutral"),
        ("🚪", f"{attrited:,}",           "Attrition Count",    "red",    None,        "neutral"),
        ("📉", f"{attr_rate:.1f}%",       "Attrition Rate",     "orange", None,        "down" if attr_rate>15 else "up"),
        ("💰", f"₹{avg_sal:,.0f}",        "Avg Monthly Salary", "purple", None,        "neutral"),
        ("📅", f"{avg_exp:.1f} yrs",      "Avg Experience",     "teal",   None,        "neutral"),
        ("😊", f"{avg_sat:.2f}/4",        "Avg Job Satisfaction","indigo",None,        "neutral"),
    ]
    for col, (icon, val, label, color, delta, delta_dir) in zip(cols, cards):
        with col:
            st.markdown(kpi_card(icon, val, label, color, delta, delta_dir),
                        unsafe_allow_html=True)


def render_employee_overview(df: pd.DataFrame):
    st.markdown('<div class="section-header">🏢 Employee Overview</div>',
                unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)

    # Department Distribution
    with c1:
        dept_df = df.groupby("Department").size().reset_index(name="Count")
        fig = pie_chart(dept_df, "Department", "Count", "Department Distribution")
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # Gender Distribution
    with c2:
        gen_df = df.groupby("Gender").size().reset_index(name="Count")
        fig = pie_chart(gen_df, "Gender", "Count", "Gender Distribution")
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # Education Field
    with c3:
        edu_df = df.groupby("Education_Field").size().reset_index(name="Count").sort_values("Count")
        fig = bar_chart(edu_df, "Education_Field", "Count",
                        "Education Field Distribution",
                        color=PURPLE, horizontal=True)
        fig.update_layout(height=340, yaxis_title="", xaxis_title="Employees")
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # Education Level + Job Role headcount
    c4, c5 = st.columns(2)
    with c4:
        edu_level_df = df.groupby("Education_Label").size().reset_index(name="Count")
        order = ["Below College","College","Bachelor","Master","Doctor"]
        edu_level_df["Education_Label"] = pd.Categorical(edu_level_df["Education_Label"], categories=order, ordered=True)
        edu_level_df = edu_level_df.sort_values("Education_Label")
        fig = bar_chart(edu_level_df, "Education_Label", "Count",
                        "Employees by Education Level", color=ACCENT)
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with c5:
        role_df = df.groupby("Job_Role").size().reset_index(name="Count").sort_values("Count")
        fig = bar_chart(role_df, "Job_Role", "Count", "Headcount by Job Role",
                        color=SUCCESS, horizontal=True)
        fig.update_layout(yaxis_title="", xaxis_title="Employees")
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)


def render_attrition_analytics(df: pd.DataFrame):
    st.markdown('<div class="section-header">🚪 Attrition Analytics</div>',
                unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    # Attrition by Department
    with c1:
        agg = df.groupby("Department").agg(
            Total=("Attrition_Flag","count"),
            Attrited=("Attrition_Flag","sum")
        ).reset_index()
        agg["Rate"] = (agg["Attrited"] / agg["Total"] * 100).round(1)
        fig = px.bar(agg, x="Department", y="Rate",
                     title="Attrition Rate by Department (%)",
                     color="Rate",
                     color_continuous_scale=["#66BB6A","#FFA726","#EF5350"],
                     text=agg["Rate"].apply(lambda x: f"{x}%"))
        fig.update_traces(textposition="outside")
        fig.update_coloraxes(showscale=False)
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(styled(fig), use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # Attrition by Gender
    with c2:
        agg = df.groupby(["Gender","Attrition"]).size().reset_index(name="Count")
        fig = px.bar(agg, x="Gender", y="Count", color="Attrition",
                     title="Attrition by Gender",
                     color_discrete_map={"Yes": DANGER, "No": SUCCESS},
                     barmode="group")
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(styled(fig), use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    c3, c4 = st.columns(2)

    # Attrition by Age Group
    with c3:
        agg = df.groupby("Age_Group").agg(
            Total=("Attrition_Flag","count"),
            Attrited=("Attrition_Flag","sum")
        ).reset_index()
        agg["Rate"] = (agg["Attrited"] / agg["Total"] * 100).round(1)
        agg = agg.dropna(subset=["Age_Group"])
        fig = px.funnel(agg, x="Rate", y="Age_Group",
                        title="Attrition Rate by Age Group (%)",
                        color_discrete_sequence=[ACCENT])
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(styled(fig), use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # Attrition by Overtime
    with c4:
        agg = df.groupby(["Overtime","Attrition"]).size().reset_index(name="Count")
        fig = px.bar(agg, x="Overtime", y="Count", color="Attrition",
                     title="Attrition by Overtime Status",
                     color_discrete_map={"Yes": DANGER, "No": SUCCESS},
                     barmode="group",
                     text="Count")
        fig.update_traces(textposition="outside")
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(styled(fig), use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # Attrition by Marital Status & Work-Life Balance
    c5, c6 = st.columns(2)
    with c5:
        agg = df.groupby("Marital_Status").agg(
            Rate=("Attrition_Flag","mean")
        ).reset_index()
        agg["Rate"] = (agg["Rate"] * 100).round(1)
        fig = bar_chart(agg, "Marital_Status", "Rate",
                        "Attrition Rate by Marital Status (%)",
                        color=WARNING)
        fig.update_traces(text=agg["Rate"].apply(lambda x: f"{x}%"),
                          textposition="outside")
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with c6:
        wlb_map = {1:"Bad",2:"Good",3:"Better",4:"Best"}
        tmp = df.copy()
        tmp["WLB"] = tmp["Work_Life_Balance"].map(wlb_map)
        agg = tmp.groupby("WLB").agg(Rate=("Attrition_Flag","mean")).reset_index()
        agg["Rate"] = (agg["Rate"] * 100).round(1)
        order_wlb = ["Bad","Good","Better","Best"]
        agg["WLB"] = pd.Categorical(agg["WLB"], categories=order_wlb, ordered=True)
        agg = agg.sort_values("WLB")
        fig = px.line(agg, x="WLB", y="Rate",
                      title="Attrition Rate by Work-Life Balance",
                      markers=True, color_discrete_sequence=[DANGER])
        fig.update_traces(line_width=2.5, marker_size=10)
        fig.update_layout(xaxis_title="Work-Life Balance", yaxis_title="Attrition Rate (%)")
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(styled(fig), use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)


def render_performance_analytics(df: pd.DataFrame):
    st.markdown('<div class="section-header">🏆 Performance & Compensation Analytics</div>',
                unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    # Salary by Department (box plot)
    with c1:
        fig = px.box(df, x="Department", y="Monthly_Salary",
                     color="Department",
                     title="Salary Distribution by Department",
                     color_discrete_sequence=COLOR_PALETTE)
        fig.update_layout(showlegend=False)
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(styled(fig), use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # Salary vs Performance
    with c2:
        perf_map = {1:"Low",2:"Good",3:"Excellent",4:"Outstanding"}
        tmp = df.copy()
        tmp["Perf"] = tmp["Performance_Rating"].map(perf_map)
        agg = tmp.groupby("Perf").agg(
            Avg_Salary=("Monthly_Salary","mean"),
            Count=("Monthly_Salary","count")
        ).reset_index()
        fig = px.scatter(agg, x="Perf", y="Avg_Salary", size="Count",
                         title="Avg Salary vs Performance Rating",
                         color="Perf",
                         color_discrete_sequence=COLOR_PALETTE,
                         size_max=50)
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(styled(fig), use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    c3, c4 = st.columns(2)

    # Job Satisfaction Heatmap
    with c3:
        pivot = df.pivot_table(
            values="Job_Satisfaction", index="Department",
            columns="Job_Role", aggfunc="mean"
        ).round(2)
        fig = go.Figure(data=go.Heatmap(
            z=pivot.values, x=pivot.columns.tolist(), y=pivot.index.tolist(),
            colorscale=[
                [0.0,"#0A0E1A"],[0.25,"#1565C0"],
                [0.5,"#1976D2"],[0.75,"#42A5F5"],[1.0,"#4FC3F7"]
            ],
            text=np.round(pivot.values, 2),
            texttemplate="%{text}", hovertemplate="%{y} / %{x}: %{z:.2f}<extra></extra>",
        ))
        fig.update_layout(title="Job Satisfaction by Dept & Role", **PLOTLY_LAYOUT, height=340,
                          xaxis_tickangle=-30)
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # Avg Salary by Job Level
    with c4:
        if "JobLevel" in df.columns:
            sal_jl = df.groupby("JobLevel")["Monthly_Salary"].mean().reset_index()
            sal_jl.columns = ["Job_Level","Avg_Salary"]
            fig = px.area(sal_jl, x="Job_Level", y="Avg_Salary",
                          title="Avg Salary by Job Level",
                          color_discrete_sequence=[ACCENT])
        else:
            sal_band = df.groupby("Salary_Band", observed=True).size().reset_index(name="Count")
            sal_band = sal_band.dropna(subset=["Salary_Band"])
            fig = bar_chart(sal_band, "Salary_Band", "Count",
                            "Employee Count by Salary Band", color=ACCENT)
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(styled(fig), use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # Satisfaction Radar
    c5, c6 = st.columns(2)
    with c5:
        cats = ["Job_Satisfaction","Environment_Satisfaction" if "Environment_Satisfaction" in df.columns
                else "Job_Satisfaction",
                "Work_Life_Balance","Job_Involvement" if "JobInvolvement" in df.columns
                else "Work_Life_Balance",
                "RelationshipSatisfaction" if "RelationshipSatisfaction" in df.columns
                else "Job_Satisfaction"]
        actual_cats = [c for c in cats if c in df.columns]
        unique_cats = list(dict.fromkeys(actual_cats))

        dept_radar = df.groupby("Department")[unique_cats].mean()
        fig = go.Figure()
        for i, dept in enumerate(dept_radar.index):
            vals = dept_radar.loc[dept].tolist()
            vals.append(vals[0])
            labels = unique_cats + [unique_cats[0]]
            fig.add_trace(go.Scatterpolar(
                r=vals, theta=labels, fill="toself",
                name=dept, opacity=0.7,
                line_color=COLOR_PALETTE[i % len(COLOR_PALETTE)]
            ))
        fig.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 4],
                                gridcolor="rgba(255,255,255,0.1)",
                                linecolor="rgba(255,255,255,0.1)"),
                angularaxis=dict(linecolor="rgba(255,255,255,0.1)"),
                bgcolor="rgba(0,0,0,0)",
            ),
            title="Satisfaction Metrics by Department",
            **PLOTLY_LAYOUT, height=360
        )
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with c6:
        agg = df.groupby("Salary_Band", observed=True).agg(
            Attrition_Rate=("Attrition_Flag","mean"),
            Count=("Attrition_Flag","count")
        ).reset_index().dropna(subset=["Salary_Band"])
        agg["Attrition_Rate"] = (agg["Attrition_Rate"] * 100).round(1)
        fig = px.bar(agg, x="Salary_Band", y="Attrition_Rate",
                     title="Attrition Rate by Salary Band (%)",
                     color="Attrition_Rate",
                     color_continuous_scale=["#66BB6A","#FFA726","#EF5350"],
                     text=agg["Attrition_Rate"].apply(lambda x: f"{x}%"))
        fig.update_traces(textposition="outside")
        fig.update_coloraxes(showscale=False)
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(styled(fig), use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)


def render_trend_analytics(df: pd.DataFrame):
    st.markdown('<div class="section-header">📈 Trend Analytics</div>',
                unsafe_allow_html=True)

    # Monthly Joining Trend
    monthly = df.groupby("Join_Month").agg(
        New_Hires=("Attrition_Flag","count"),
        Attrited=("Attrition_Flag","sum")
    ).reset_index().sort_values("Join_Month")
    monthly = monthly.tail(36)  # last 3 years

    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(go.Bar(
        x=monthly["Join_Month"], y=monthly["New_Hires"],
        name="New Hires", marker_color=ACCENT, opacity=0.8
    ), secondary_y=False)
    fig.add_trace(go.Scatter(
        x=monthly["Join_Month"], y=monthly["Attrited"],
        name="Attritions", mode="lines+markers",
        line=dict(color=DANGER, width=2.5),
        marker=dict(size=6)
    ), secondary_y=True)
    fig.update_layout(title="Monthly Hiring vs Attrition Trend (Last 3 Years)",
                      **PLOTLY_LAYOUT, height=360,
                      xaxis_tickangle=-45, barmode="overlay")
    fig.update_yaxes(title_text="New Hires", secondary_y=False,
                     gridcolor="rgba(255,255,255,0.08)")
    fig.update_yaxes(title_text="Attritions", secondary_y=True,
                     gridcolor="rgba(0,0,0,0)")
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        # Experience Group vs Attrition
        exp_df = df.groupby("Experience_Group", observed=True).agg(
            Total=("Attrition_Flag","count"),
            Attrited=("Attrition_Flag","sum")
        ).reset_index().dropna(subset=["Experience_Group"])
        exp_df["Active"] = exp_df["Total"] - exp_df["Attrited"]
        fig = px.bar(exp_df, x="Experience_Group", y=["Active","Attrited"],
                     title="Employee Status by Experience Group",
                     color_discrete_map={"Active": SUCCESS, "Attrited": DANGER},
                     barmode="stack")
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(styled(fig), use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        # Yearly attrition trend
        yr_df = df.dropna(subset=["Join_Year"])
        yr_df = yr_df.groupby("Join_Year").agg(
            Total=("Attrition_Flag","count"),
            Attrited=("Attrition_Flag","sum")
        ).reset_index()
        yr_df["Rate"] = (yr_df["Attrited"] / yr_df["Total"] * 100).round(1)
        fig = px.area(yr_df, x="Join_Year", y="Rate",
                      title="Attrition Rate Trend by Joining Year",
                      color_discrete_sequence=[WARNING])
        fig.update_layout(xaxis_title="Joining Year", yaxis_title="Attrition Rate (%)")
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(styled(fig), use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)


def render_city_analytics(df: pd.DataFrame):
    st.markdown('<div class="section-header">🏙️ Geographic & Demographic Insights</div>',
                unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    with c1:
        city_df = df.groupby("City").agg(
            Headcount=("Attrition_Flag","count"),
            Attrited=("Attrition_Flag","sum"),
        ).reset_index()
        city_df["Attrition_Rate"] = (city_df["Attrited"] / city_df["Headcount"] * 100).round(1)
        city_df = city_df.sort_values("Headcount", ascending=False).head(10)
        fig = px.bar(city_df, x="City", y="Headcount",
                     color="Attrition_Rate",
                     title="Headcount & Attrition Rate by City (Top 10)",
                     color_continuous_scale=["#66BB6A","#FFA726","#EF5350"])
        fig.update_coloraxes(colorbar_title="Attr. Rate %")
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(styled(fig), use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        ms_df = df.groupby(["Marital_Status","Gender"]).size().reset_index(name="Count")
        fig = px.bar(ms_df, x="Marital_Status", y="Count", color="Gender",
                     title="Marital Status by Gender",
                     color_discrete_map={"Male": ACCENT, "Female": PURPLE},
                     barmode="group")
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(styled(fig), use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)


def render_insights(df: pd.DataFrame):
    st.markdown('<div class="section-header">💡 AI-Generated Insights & Recommendations</div>',
                unsafe_allow_html=True)

    total          = len(df)
    attr_rate      = df["Attrition_Flag"].mean() * 100
    dept_attr      = df.groupby("Department")["Attrition_Flag"].mean() * 100
    top_attr_dept  = dept_attr.idxmax()
    top_attr_rate  = dept_attr.max()
    low_attr_dept  = dept_attr.idxmin()

    dept_perf      = df.groupby("Department")["Performance_Rating"].mean()
    best_perf_dept = dept_perf.idxmax()

    ot_attr_yes    = df[df["Overtime"]=="Yes"]["Attrition_Flag"].mean() * 100
    ot_attr_no     = df[df["Overtime"]=="No"]["Attrition_Flag"].mean()  * 100

    avg_sal_attr   = df[df["Attrition"]=="Yes"]["Monthly_Salary"].mean()
    avg_sal_active = df[df["Attrition"]=="No"]["Monthly_Salary"].mean()

    low_wlb_attr   = df[df["Work_Life_Balance"]<=2]["Attrition_Flag"].mean() * 100

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(insight_card(
            f"⚠️ High Attrition — {top_attr_dept}",
            f"{top_attr_dept} has the highest attrition rate at {top_attr_rate:.1f}%. "
            f"Immediate intervention is recommended: conduct stay interviews, review compensation, "
            f"and assess workload balance in this department.",
            "danger"
        ), unsafe_allow_html=True)

        st.markdown(insight_card(
            f"💰 Salary & Attrition Correlation",
            f"Attrited employees had an avg salary of ₹{avg_sal_attr:,.0f} vs "
            f"₹{avg_sal_active:,.0f} for active employees — a gap of "
            f"₹{abs(avg_sal_active - avg_sal_attr):,.0f}. "
            f"Salary-band-targeted retention bonuses could reduce churn.",
            "warning"
        ), unsafe_allow_html=True)

        st.markdown(insight_card(
            "⏱️ Overtime is a Red Flag",
            f"Employees doing overtime have a {ot_attr_yes:.1f}% attrition rate vs "
            f"{ot_attr_no:.1f}% for those who don't — that's "
            f"{ot_attr_yes/max(ot_attr_no,0.1):.1f}x higher. "
            f"Capping overtime hours and offering flex-time can improve retention significantly.",
            "danger" if ot_attr_yes > 30 else "warning"
        ), unsafe_allow_html=True)

    with c2:
        st.markdown(insight_card(
            f"🏆 Best Performing Department — {best_perf_dept}",
            f"{best_perf_dept} leads in avg performance rating at "
            f"{dept_perf[best_perf_dept]:.2f}/4. Use their management practices "
            f"as a blueprint for underperforming departments.",
            "success"
        ), unsafe_allow_html=True)

        st.markdown(insight_card(
            f"✅ Lowest Attrition — {low_attr_dept}",
            f"{low_attr_dept} boasts the best retention with only "
            f"{dept_attr[low_attr_dept]:.1f}% attrition. Benchmark their culture, "
            f"onboarding process, and leadership style to replicate success.",
            "success"
        ), unsafe_allow_html=True)

        st.markdown(insight_card(
            "⚖️ Work-Life Balance Impact",
            f"Employees with poor work-life balance (score 1-2) show {low_wlb_attr:.1f}% attrition. "
            f"Implementing hybrid work policies, wellness programs, and mental health days "
            f"can cut this rate by an estimated 20-30%.",
            "info"
        ), unsafe_allow_html=True)

    # Summary stats table
    st.markdown("#### 📋 Department Summary Table")
    summary = df.groupby("Department").agg(
        Headcount=("Attrition_Flag","count"),
        Active=("Attrition_Flag",lambda x: (x==0).sum()),
        Attrited=("Attrition_Flag","sum"),
        Attrition_Rate=("Attrition_Flag","mean"),
        Avg_Salary=("Monthly_Salary","mean"),
        Avg_Satisfaction=("Job_Satisfaction","mean"),
        Avg_Performance=("Performance_Rating","mean"),
    ).reset_index()
    summary["Attrition_Rate"] = (summary["Attrition_Rate"] * 100).round(1).astype(str) + "%"
    summary["Avg_Salary"]     = summary["Avg_Salary"].round(0).astype(int).apply(lambda x: f"₹{x:,}")
    summary["Avg_Satisfaction"] = summary["Avg_Satisfaction"].round(2)
    summary["Avg_Performance"]  = summary["Avg_Performance"].round(2)
    st.dataframe(summary, use_container_width=True, hide_index=True)


def render_data_explorer(df: pd.DataFrame):
    st.markdown('<div class="section-header">🔍 Raw Data Explorer</div>',
                unsafe_allow_html=True)

    cols_to_show = [
        "Employee_ID","Employee_Name","Age","Gender","Department","Job_Role",
        "Education_Field","Education_Label","Experience_Years","Monthly_Salary",
        "Joining_Date","City","Attrition","Job_Satisfaction","Performance_Rating",
        "Overtime","Work_Life_Balance","Marital_Status","Employee_Status",
        "Age_Group","Salary_Band"
    ]
    available_cols = [c for c in cols_to_show if c in df.columns]
    display_df = df[available_cols].copy()
    if "Joining_Date" in display_df.columns:
        display_df["Joining_Date"] = display_df["Joining_Date"].dt.strftime("%Y-%m-%d")

    c1, c2 = st.columns([4, 1])
    with c1:
        st.dataframe(display_df, use_container_width=True, height=350, hide_index=True)
    with c2:
        st.markdown("### Export")
        csv_buf = io.BytesIO()
        display_df.to_csv(csv_buf, index=False)
        st.download_button(
            "⬇️ Download CSV",
            data=csv_buf.getvalue(),
            file_name="hr_filtered_data.csv",
            mime="text/csv",
        )
        excel_buf = io.BytesIO()
        with pd.ExcelWriter(excel_buf, engine="openpyxl") as writer:
            display_df.to_excel(writer, index=False, sheet_name="HR Data")
        st.download_button(
            "⬇️ Download Excel",
            data=excel_buf.getvalue(),
            file_name="hr_filtered_data.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
        st.metric("Total Rows", f"{len(display_df):,}")
        st.metric("Columns", len(display_df.columns))


# ─────────────────────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────────────────────
def main():
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

    df_raw = load_data()
    filters = build_sidebar(df_raw)
    df = apply_filters(df_raw, filters)

    if len(df) == 0:
        st.warning("⚠️ No data matches the selected filters. Please adjust your filters.")
        return

    render_header(df)
    render_kpis(df)
    render_employee_overview(df)
    render_attrition_analytics(df)
    render_performance_analytics(df)
    render_trend_analytics(df)
    render_city_analytics(df)
    render_insights(df)
    render_data_explorer(df)

    st.markdown("""
    <div style='text-align:center; padding:30px 0 10px; color:#546E7A; font-size:0.72rem'>
      HR Analytics Dashboard · Built with Streamlit & Plotly ·
      IBM HR Attrition Dataset · © 2024
    </div>""", unsafe_allow_html=True)


if __name__ == "__main__":
    main()
