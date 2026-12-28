import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from streamlit.components.v1 import html as st_html

from presenter import ManagementPresentation


def render_executive_voice(script):
    """Render browser speech synthesis with a calm executive voice."""

    script_json = json.dumps(script).replace("</", "<\\/")
    st_html(
        f"""
        <div style="font-family: Arial, sans-serif; padding: 12px;">
            <button id="play" style="
                background: #0f766e;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 18px;
                font-size: 15px;
                cursor: pointer;
            ">Play executive briefing</button>
            <button id="stop" style="
                background: #334155;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 18px;
                margin-left: 8px;
                font-size: 15px;
                cursor: pointer;
            ">Stop</button>
            <p id="status" style="color: #475569; margin-top: 10px;">
                Browser voice synthesis
            </p>
        </div>
        <script>
            const script = {script_json};
            const playButton = document.getElementById("play");
            const stopButton = document.getElementById("stop");
            const status = document.getElementById("status");

            function preferredVoice() {{
                const voices = window.speechSynthesis.getVoices();
                const preferredNames = [
                    "Aria",
                    "Guy",
                    "Christopher",
                    "Jenny",
                    "Samantha",
                    "Google US English"
                ];

                for (const name of preferredNames) {{
                    const voice = voices.find(
                        item => item.name.includes(name)
                    );
                    if (voice) return voice;
                }}

                return voices.find(item => item.lang.startsWith("en"))
                    || voices[0]
                    || null;
            }}

            function playBriefing() {{
                window.speechSynthesis.cancel();
                const utterance = new SpeechSynthesisUtterance(script);
                utterance.voice = preferredVoice();
                utterance.rate = 0.92;
                utterance.pitch = 0.96;
                utterance.volume = 1;
                utterance.onstart = () => {{
                    status.textContent = "Playing executive briefing...";
                }};
                utterance.onend = () => {{
                    status.textContent = "Executive briefing complete.";
                }};
                utterance.onerror = event => {{
                    status.textContent =
                        "Voice playback is unavailable on this browser.";
                    console.error(event);
                }};
                window.speechSynthesis.speak(utterance);
            }}

            playButton.addEventListener("click", playBriefing);
            stopButton.addEventListener("click", () => {{
                window.speechSynthesis.cancel();
                status.textContent = "Voice playback stopped.";
            }});
        </script>
        """,
        height=110,
    )
# ============================================================
# CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Stratum Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)
# ============================================================
# STRATUM EXECUTIVE DESIGN SYSTEM
# ============================================================

st.markdown(
    """
    <style>

    /* --------------------------------------------------------
       GLOBAL
    -------------------------------------------------------- */

    .stApp {
        background:
            radial-gradient(
                circle at 85% 10%,
                rgba(70, 90, 120, 0.10),
                transparent 30%
            ),
            #f6f8fb;
    }

    /* --------------------------------------------------------
       MAIN CONTENT
    -------------------------------------------------------- */

    .main .block-container {
        padding-top: 2rem;
        padding-left: 3rem;
        padding-right: 3rem;
        padding-bottom: 4rem;
        max-width: 1500px;
    }

    /* --------------------------------------------------------
       SIDEBAR
    -------------------------------------------------------- */

    section[data-testid="stSidebar"] {
        background:
            linear-gradient(
                180deg,
                #111827 0%,
                #172033 100%
            );
    }

    section[data-testid="stSidebar"] * {
        color: #f8fafc;
    }

    section[data-testid="stSidebar"] [data-testid="stAlert"],
    section[data-testid="stSidebar"] [data-testid="stAlertContainer"] {
        background: #1e293b !important;
        border: 1px solid #475569 !important;
    }

    section[data-testid="stSidebar"] [data-testid="stAlert"] *,
    section[data-testid="stSidebar"] [data-testid="stAlertContainer"] * {
        color: #f8fafc !important;
    }

    section[data-testid="stSidebar"] .stRadio label {
        border-radius: 10px;
        padding: 0.55rem 0.75rem;
        transition: all 0.2s ease;
    }

    section[data-testid="stSidebar"] .stRadio label:hover {
        background: rgba(255,255,255,0.08);
        transform: translateX(3px);
    }

    /* --------------------------------------------------------
       HEADINGS
    -------------------------------------------------------- */

    h1 {
        font-size: 2.6rem !important;
        font-weight: 700 !important;
        letter-spacing: -0.04em;
    }

    h2 {
        font-weight: 650 !important;
        letter-spacing: -0.025em;
    }

    h3 {
        font-weight: 600 !important;
    }

    /* --------------------------------------------------------
       KPI METRICS
    -------------------------------------------------------- */

    div[data-testid="stMetric"] {
        background: rgba(255,255,255,0.88);
        border: 1px solid rgba(15,23,42,0.07);
        border-radius: 16px;
        padding: 1.25rem 1.4rem;
        box-shadow:
            0 8px 25px rgba(15,23,42,0.06);
        transition:
            transform 0.2s ease,
            box-shadow 0.2s ease;
    }

    div[data-testid="stMetric"]:hover {
        transform: translateY(-3px);
        box-shadow:
            0 14px 35px rgba(15,23,42,0.10);
    }

    div[data-testid="stMetricLabel"] {
        font-size: 0.78rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }

    div[data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 700;
    }

    /* --------------------------------------------------------
       DATAFRAMES
    -------------------------------------------------------- */

    div[data-testid="stDataFrame"] {
        border-radius: 14px;
        overflow: hidden;
        border: 1px solid rgba(15,23,42,0.07);
    }

    /* --------------------------------------------------------
       BUTTONS
    -------------------------------------------------------- */

    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
        padding: 0.55rem 1.2rem;
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
    }

    /* --------------------------------------------------------
       INSIGHT CARDS
    -------------------------------------------------------- */

    .stratum-insight {
        background: rgba(255,255,255,0.90);
        border: 1px solid rgba(15,23,42,0.07);
        border-left: 4px solid #334155;
        border-radius: 12px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.75rem;
        box-shadow:
            0 5px 18px rgba(15,23,42,0.05);
    }

    /* --------------------------------------------------------
       BRAND HEADER
    -------------------------------------------------------- */

    .stratum-brand {
        font-size: 0.85rem;
        font-weight: 700;
        letter-spacing: 0.22em;
        color: #64748b;
        text-transform: uppercase;
        margin-bottom: 0.3rem;
    }

    .stratum-subtitle {
        color: #64748b;
        font-size: 1rem;
        margin-bottom: 1.5rem;
    }

    /* --------------------------------------------------------
       DIVIDERS
    -------------------------------------------------------- */

    hr {
        border: none;
        border-top: 1px solid rgba(15,23,42,0.08);
        margin: 1.5rem 0;
    }

    </style>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# PATHS & CONSTANTS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

SKILL_LEVEL_SCORE = {
    "Beginner": 1,
    "Intermediate": 2,
    "Advanced": 3,
    "Expert": 4,
}


# ============================================================
# UTILITY FUNCTIONS
# ============================================================

def money(value) -> str:
    """Format numbers as business-friendly currency."""

    if pd.isna(value):
        return "$0"

    value = float(value)

    if abs(value) >= 1_000_000:
        return f"${value / 1_000_000:.1f}M"

    if abs(value) >= 1_000:
        return f"${value / 1_000:.0f}K"

    return f"${value:,.0f}"


def percentage(value) -> str:
    """Format a number as a percentage."""

    if pd.isna(value):
        return "0.0%"

    return f"{float(value):.1f}%"


def safe_margin(profit, revenue) -> float:
    """Calculate profit margin safely."""

    if revenue == 0:
        return 0.0

    return (profit / revenue) * 100


def clean_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize CSV column names.

    Example:
    ' employee_name ' -> 'employee_name'
    'Employee Name' -> 'employee_name'
    """

    df = df.copy()

    df.columns = (
        df.columns
        .astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    return df


# ============================================================
# DATA MANAGER
# ============================================================

class DataManager:
    """
    Handles loading, cleaning and preparing company datasets.
    """

    REQUIRED_FILES = [
        "employees.csv",
        "employee_skills.csv",
        "clients.csv",
        "services.csv",
        "projects.csv",
        "project_staffing.csv",
        "service_skill_requirements.csv",
    ]

    def __init__(self, data_dir: Path):
        self.data_dir = data_dir

        self.employees = pd.DataFrame()
        self.employee_skills = pd.DataFrame()
        self.clients = pd.DataFrame()
        self.services = pd.DataFrame()
        self.projects = pd.DataFrame()
        self.project_staffing = pd.DataFrame()
        self.service_requirements = pd.DataFrame()

    # --------------------------------------------------------
    # FILE VALIDATION
    # --------------------------------------------------------

    def validate_files(self):
        """Check that required CSV files exist."""

        missing = [
            filename
            for filename in self.REQUIRED_FILES
            if not (self.data_dir / filename).exists()
        ]

        if missing:
            raise FileNotFoundError(
                "Missing CSV files:\n"
                + "\n".join(f"- {file}" for file in missing)
            )

    # --------------------------------------------------------
    # LOAD DATA
    # --------------------------------------------------------

    def load(self):
        """Load all CSV files."""

        self.validate_files()

        self.employees = clean_columns(
            pd.read_csv(self.data_dir / "employees.csv")
        )

        self.employee_skills = clean_columns(
            pd.read_csv(self.data_dir / "employee_skills.csv")
        )

        self.clients = clean_columns(
            pd.read_csv(self.data_dir / "clients.csv")
        )

        self.services = clean_columns(
            pd.read_csv(self.data_dir / "services.csv")
        )

        self.projects = clean_columns(
            pd.read_csv(self.data_dir / "projects.csv")
        )

        self.project_staffing = clean_columns(
            pd.read_csv(self.data_dir / "project_staffing.csv")
        )

        self.service_requirements = clean_columns(
            pd.read_csv(
                self.data_dir / "service_skill_requirements.csv"
            )
        )

        self._prepare_data()

        return self

    # --------------------------------------------------------
    # PREPARE DATA
    # --------------------------------------------------------

    def _prepare_data(self):
        """Clean and enrich datasets."""

        # ====================================================
        # EMPLOYEES
        # ====================================================

        if "performance_score" in self.employees.columns:
            self.employees["performance_score"] = pd.to_numeric(
                self.employees["performance_score"],
                errors="coerce",
            )

        if "years_experience" in self.employees.columns:
            self.employees["years_experience"] = pd.to_numeric(
                self.employees["years_experience"],
                errors="coerce",
            )

        # ====================================================
        # PROJECTS
        # ====================================================

        for column in ["start_date", "end_date"]:
            if column in self.projects.columns:
                self.projects[column] = pd.to_datetime(
                    self.projects[column],
                    errors="coerce",
                )

        if "revenue" in self.projects.columns:
            self.projects["revenue"] = pd.to_numeric(
                self.projects["revenue"],
                errors="coerce",
            ).fillna(0)

        if "cost" in self.projects.columns:
            self.projects["cost"] = pd.to_numeric(
                self.projects["cost"],
                errors="coerce",
            ).fillna(0)

        self.projects["profit"] = (
            self.projects["revenue"]
            - self.projects["cost"]
        )

        self.projects["profit_margin"] = (
            self.projects["profit"]
            / self.projects["revenue"].replace(0, pd.NA)
            * 100
        )

        if "start_date" in self.projects.columns:
            self.projects["year"] = (
                self.projects["start_date"].dt.year
            )
        else:
            self.projects["year"] = pd.NA

        # ====================================================
        # CLIENTS
        # ====================================================

        if "client_since" in self.clients.columns:
            self.clients["client_since"] = pd.to_datetime(
                self.clients["client_since"],
                errors="coerce",
            )

        # ====================================================
        # EMPLOYEE SKILLS
        # ====================================================

        if "skill_level" in self.employee_skills.columns:

            self.employee_skills["skill_level"] = (
                self.employee_skills["skill_level"]
                .astype(str)
                .str.strip()
            )

            self.employee_skills["skill_score"] = (
                self.employee_skills["skill_level"]
                .map(SKILL_LEVEL_SCORE)
                .fillna(0)
                .astype(int)
            )

        if "years_using_skill" in self.employee_skills.columns:
            self.employee_skills["years_using_skill"] = pd.to_numeric(
                self.employee_skills["years_using_skill"],
                errors="coerce",
            ).fillna(0)

        # ====================================================
        # PROJECT STAFFING
        # ====================================================

        if "allocation_pct" in self.project_staffing.columns:
            self.project_staffing["allocation_pct"] = pd.to_numeric(
                self.project_staffing["allocation_pct"],
                errors="coerce",
            ).fillna(0)

    # --------------------------------------------------------
    # PROJECT DETAILS
    # --------------------------------------------------------

    def get_project_details(self):
        """
        Combine projects with client and service information.
        """

        result = self.projects.copy()

        # ----------------------------------------------------
        # CLIENT INFORMATION
        # ----------------------------------------------------

        client_columns = [
            "client_id",
            "client_name",
            "industry",
            "region",
            "account_manager",
        ]

        client_columns = [
            column
            for column in client_columns
            if column in self.clients.columns
        ]

        if "client_id" in client_columns:

            result = result.merge(
                self.clients[client_columns],
                on="client_id",
                how="left",
                suffixes=("", "_client"),
            )

        # ----------------------------------------------------
        # SERVICE INFORMATION
        # ----------------------------------------------------

        service_columns = [
            "service_id",
            "service_name",
            "service_category",
        ]

        service_columns = [
            column
            for column in service_columns
            if column in self.services.columns
        ]

        if "service_id" in service_columns:

            result = result.merge(
                self.services[service_columns],
                on="service_id",
                how="left",
                suffixes=("", "_service"),
            )

        return result


# ============================================================
# BUSINESS ANALYTICS ENGINE
# ============================================================

class BusinessAnalytics:
    """
    Performs financial, client, workforce and project analytics.
    """

    def __init__(self, data: DataManager):
        self.data = data

    # ========================================================
    # FINANCIAL ANALYTICS
    # ========================================================

    def financial_summary(self):

        projects = self.data.projects

        revenue = projects["revenue"].sum()
        cost = projects["cost"].sum()
        profit = projects["profit"].sum()

        return {
            "revenue": revenue,
            "cost": cost,
            "profit": profit,
            "margin": safe_margin(profit, revenue),
        }

    def revenue_by_year(self):

        result = (
            self.data.projects
            .groupby("year", as_index=False)
            .agg(
                revenue=("revenue", "sum"),
                cost=("cost", "sum"),
                profit=("profit", "sum"),
            )
            .sort_values("year")
        )

        result["profit_margin"] = (
            result["profit"]
            / result["revenue"].replace(0, pd.NA)
            * 100
        )

        result["yoy_growth"] = (
            result["revenue"]
            .pct_change()
            * 100
        )

        return result

    def profitability_by_service(self):

        projects = self.data.get_project_details()

        group_columns = ["service_name"]

        if "service_id" in projects.columns:
            group_columns.insert(0, "service_id")

        result = (
            projects
            .groupby(
                group_columns,
                as_index=False,
            )
            .agg(
                revenue=("revenue", "sum"),
                cost=("cost", "sum"),
                profit=("profit", "sum"),
                projects=("project_id", "nunique"),
            )
        )

        result["profit_margin"] = (
            result["profit"]
            / result["revenue"].replace(0, pd.NA)
            * 100
        )

        return result.sort_values(
            "profit",
            ascending=False,
        )

    def profitability_by_team(self):

        result = (
            self.data.projects
            .groupby("team", as_index=False)
            .agg(
                revenue=("revenue", "sum"),
                cost=("cost", "sum"),
                profit=("profit", "sum"),
                projects=("project_id", "nunique"),
            )
        )

        result["profit_margin"] = (
            result["profit"]
            / result["revenue"].replace(0, pd.NA)
            * 100
        )

        return result.sort_values(
            "profit",
            ascending=False,
        )

    def profitability_by_client(self):

        projects = self.data.get_project_details()

        result = (
            projects
            .groupby(
                ["client_id", "client_name"],
                as_index=False,
            )
            .agg(
                revenue=("revenue", "sum"),
                cost=("cost", "sum"),
                profit=("profit", "sum"),
                projects=("project_id", "nunique"),
            )
        )

        result["profit_margin"] = (
            result["profit"]
            / result["revenue"].replace(0, pd.NA)
            * 100
        )

        return result.sort_values(
            "profit",
            ascending=False,
        )

    # ========================================================
    # CLIENT ANALYTICS
    # ========================================================

    def client_summary(self):

        projects = self.data.get_project_details()

        result = (
            projects
            .groupby(
                ["client_id", "client_name"],
                as_index=False,
            )
            .agg(
                revenue=("revenue", "sum"),
                cost=("cost", "sum"),
                profit=("profit", "sum"),
                projects=("project_id", "nunique"),
            )
        )

        result["profit_margin"] = (
            result["profit"]
            / result["revenue"].replace(0, pd.NA)
            * 100
        )

        client_columns = [
            "client_id",
            "industry",
            "region",
            "account_manager",
            "status",
        ]

        client_columns = [
            column
            for column in client_columns
            if column in self.data.clients.columns
        ]

        result = result.merge(
            self.data.clients[client_columns],
            on="client_id",
            how="left",
        )

        return result.sort_values(
            "revenue",
            ascending=False,
        )

    def active_clients(self):

        if "status" not in self.data.clients.columns:
            return self.data.clients.copy()

        return self.data.clients[
            self.data.clients["status"]
            .astype(str)
            .str.lower()
            .eq("active")
        ].copy()

    def dormant_clients(self):

        if "status" not in self.data.clients.columns:
            return pd.DataFrame()

        return self.data.clients[
            self.data.clients["status"]
            .astype(str)
            .str.lower()
            .eq("dormant")
        ].copy()

    # ========================================================
    # WORKFORCE ANALYTICS
    # ========================================================

    def team_performance(self):
        """Analyze employee performance by team."""

        employees = self.data.employees.copy()

        required = [
            "employee_id",
            "team",
            "performance_score",
            "years_experience",
        ]

        missing = [
            column
            for column in required
            if column not in employees.columns
        ]

        if missing:
            raise ValueError(
                "Employee CSV is missing columns: "
                + ", ".join(missing)
            )

        employees["performance_score"] = pd.to_numeric(
            employees["performance_score"],
            errors="coerce",
        )

        employees["years_experience"] = pd.to_numeric(
            employees["years_experience"],
            errors="coerce",
        )

        result = (
            employees
            .groupby("team", as_index=False)
            .agg(
                employees=("employee_id", "nunique"),
                average_performance=(
                    "performance_score",
                    "mean",
                ),
                average_experience=(
                    "years_experience",
                    "mean",
                ),
            )
        )

        result["average_performance"] = (
            result["average_performance"].round(1)
        )

        result["average_experience"] = (
            result["average_experience"].round(1)
        )

        return result.sort_values(
            "average_performance",
            ascending=False,
        )

    def top_performers(self, n=10):

        return (
            self.data.employees
            .sort_values(
                "performance_score",
                ascending=False,
            )
            .head(n)
        )

    def employees_with_skill(self, skill):

        result = self.data.employee_skills[
            self.data.employee_skills["skill"]
            .astype(str)
            .str.lower()
            .eq(skill.lower())
        ].copy()

        result = result.merge(
            self.data.employees,
            on="employee_id",
            how="left",
        )

        result = result.sort_values(
            [
                "skill_score",
                "performance_score",
            ],
            ascending=False,
        )

        columns = [
            "employee_name",
            "job_title",
            "team",
            "skill",
            "skill_level",
            "years_using_skill",
            "performance_score",
            "skill_score",
        ]

        columns = [
            column
            for column in columns
            if column in result.columns
        ]

        return result[columns]

    def skill_inventory(self):

        result = (
            self.data.employee_skills
            .groupby("skill", as_index=False)
            .agg(
                employees=(
                    "employee_id",
                    "nunique",
                ),
                average_skill_score=(
                    "skill_score",
                    "mean",
                ),
                average_years=(
                    "years_using_skill",
                    "mean",
                ),
            )
        )

        return result.sort_values(
            [
                "employees",
                "average_skill_score",
            ],
            ascending=False,
        )

    # ========================================================
    # ORGANIZATION HIERARCHY
    # ========================================================

    def direct_reports(self, employee_id):

        return self.data.employees[
            self.data.employees["manager_id"]
            .fillna("")
            .eq(employee_id)
        ].copy()

    def manager_of(self, employee_id):

        employee = self.data.employees[
            self.data.employees["employee_id"]
            == employee_id
        ]

        if employee.empty:
            return None

        manager_id = employee.iloc[0]["manager_id"]

        if pd.isna(manager_id) or manager_id == "":
            return None

        manager = self.data.employees[
            self.data.employees["employee_id"]
            == manager_id
        ]

        if manager.empty:
            return None

        return manager.iloc[0]

    def hierarchy_table(self):

        result = self.data.employees[
            [
                "employee_id",
                "employee_name",
                "job_title",
                "team",
                "manager_id",
            ]
        ].copy()

        managers = self.data.employees[
            [
                "employee_id",
                "employee_name",
            ]
        ].rename(
            columns={
                "employee_id": "manager_id",
                "employee_name": "manager_name",
            }
        )

        return result.merge(
            managers,
            on="manager_id",
            how="left",
        )

    # ========================================================
    # PROJECT ANALYTICS
    # ========================================================

    def active_projects(self):

        if "status" not in self.data.projects.columns:
            return pd.DataFrame()

        return self.data.projects[
            self.data.projects["status"]
            .astype(str)
            .str.lower()
            .eq("in progress")
        ].copy()

    def completed_projects(self):

        if "status" not in self.data.projects.columns:
            return pd.DataFrame()

        return self.data.projects[
            self.data.projects["status"]
            .astype(str)
            .str.lower()
            .eq("completed")
        ].copy()

    def project_summary(self):

        projects = self.data.get_project_details()

        columns = [
            "project_id",
            "project_name",
            "client_name",
            "service_name",
            "team",
            "project_manager",
            "status",
            "revenue",
            "cost",
            "profit",
            "profit_margin",
            "completion_pct",
        ]

        columns = [
            column
            for column in columns
            if column in projects.columns
        ]

        return projects[columns].sort_values(
            "revenue",
            ascending=False,
        )

    # ========================================================
    # UTILIZATION
    # ========================================================

    def employee_utilization(self):

        staffing = self.data.project_staffing.copy()

        active_project_ids = set(
            self.active_projects()["project_id"]
        )

        staffing = staffing[
            staffing["project_id"].isin(
                active_project_ids
            )
        ]

        utilization = (
            staffing
            .groupby("employee_id", as_index=False)
            .agg(
                current_allocation=(
                    "allocation_pct",
                    "sum",
                ),
                active_projects=(
                    "project_id",
                    "nunique",
                ),
            )
        )

        result = self.data.employees.merge(
            utilization,
            on="employee_id",
            how="left",
        )

        result["current_allocation"] = (
            result["current_allocation"]
            .fillna(0)
        )

        result["available_capacity"] = (
            100 - result["current_allocation"]
        ).clip(lower=0)

        return result.sort_values(
            "current_allocation",
            ascending=False,
        )


# ============================================================
# SKILLS & SERVICE INTELLIGENCE
# ============================================================

class SkillsEngine:
    """
    Connects services to required skills and employees.
    """

    def __init__(self, data: DataManager):
        self.data = data

    def employee_skill_level(
        self,
        employee_id,
        skill,
    ):

        result = self.data.employee_skills[
            (
                self.data.employee_skills["employee_id"]
                == employee_id
            )
            &
            (
                self.data.employee_skills["skill"]
                .astype(str)
                .str.lower()
                == skill.lower()
            )
        ]

        if result.empty:
            return 0

        return int(
            result.iloc[0]["skill_score"]
        )

    def service_requirements(self, service_id):

        result = self.data.service_requirements[
            self.data.service_requirements["service_id"]
            == service_id
        ].copy()

        if result.empty:
            return result

        result["required_score"] = (
            result["required_level"]
            .map(SKILL_LEVEL_SCORE)
            .fillna(0)
            .astype(int)
        )

        return result

    def qualified_employees(self, service_id):

        requirements = self.service_requirements(
            service_id
        )

        if requirements.empty:
            return pd.DataFrame()

        employees = self.data.employees.copy()

        qualified = []

        for _, employee in employees.iterrows():

            employee_id = employee["employee_id"]

            matches = 0

            for _, requirement in requirements.iterrows():

                score = self.employee_skill_level(
                    employee_id,
                    requirement["skill"],
                )

                if score >= requirement["required_score"]:
                    matches += 1

            required_count = len(requirements)

            match_pct = (
                matches / required_count * 100
            )

            if matches == required_count:

                qualified.append(
                    {
                        "employee_id": employee_id,
                        "employee_name": employee[
                            "employee_name"
                        ],
                        "job_title": employee[
                            "job_title"
                        ],
                        "team": employee[
                            "team"
                        ],
                        "performance_score": employee[
                            "performance_score"
                        ],
                        "skill_match_pct": match_pct,
                    }
                )

        return pd.DataFrame(qualified)

    def service_readiness(self, service_id):

        requirements = self.service_requirements(
            service_id
        )

        if requirements.empty:
            return {
                "required_skills": 0,
                "available_skills": 0,
                "readiness": 0,
                "qualified_employees": 0,
            }

        available = 0

        for _, requirement in requirements.iterrows():

            required_score = requirement[
                "required_score"
            ]

            matching = self.data.employee_skills[
                (
                    self.data.employee_skills["skill"]
                    .astype(str)
                    .str.lower()
                    ==
                    str(requirement["skill"]).lower()
                )
                &
                (
                    self.data.employee_skills[
                        "skill_score"
                    ]
                    >= required_score
                )
            ]

            if not matching.empty:
                available += 1

        readiness = (
            available
            / len(requirements)
            * 100
        )

        qualified = self.qualified_employees(
            service_id
        )

        return {
            "required_skills": len(requirements),
            "available_skills": available,
            "readiness": readiness,
            "qualified_employees": len(qualified),
        }

    def service_opportunity_table(self):

        rows = []

        for _, service in self.data.services.iterrows():

            service_id = service["service_id"]

            readiness = self.service_readiness(
                service_id
            )

            rows.append(
                {
                    "service": service[
                        "service_name"
                    ],
                    "required_skills": readiness[
                        "required_skills"
                    ],
                    "available_skills": readiness[
                        "available_skills"
                    ],
                    "readiness": readiness[
                        "readiness"
                    ],
                    "qualified_employees": readiness[
                        "qualified_employees"
                    ],
                }
            )

        result = pd.DataFrame(rows)

        if result.empty:
            return result

        return result.sort_values(
            "readiness",
            ascending=False,
        )


# ============================================================
# MANAGEMENT INSIGHT ENGINE
# ============================================================

class InsightEngine:

    def __init__(
        self,
        analytics: BusinessAnalytics,
        skills: SkillsEngine,
    ):
        self.analytics = analytics
        self.skills = skills

    # --------------------------------------------------------
    # AUTOMATIC INSIGHTS
    # --------------------------------------------------------

    def generate_insights(self):

        insights = []

        financial = (
            self.analytics.financial_summary()
        )

        services = (
            self.analytics.profitability_by_service()
        )

        teams = (
            self.analytics.team_performance()
        )

        clients = (
            self.analytics.client_summary()
        )

        if not services.empty:

            best_service = services.iloc[0]

            insights.append(
                f"**{best_service['service_name']}** "
                f"is currently the most profitable service, "
                f"generating approximately "
                f"**{money(best_service['profit'])}** "
                f"in profit."
            )

        if not teams.empty:

            best_team = teams.iloc[0]

            insights.append(
                f"The **{best_team['team']}** team has "
                f"the highest average employee performance "
                f"at **{best_team['average_performance']:.1f}**."
            )

        if not clients.empty:

            top_client = clients.iloc[0]

            insights.append(
                f"**{top_client['client_name']}** is the "
                f"largest client by revenue, generating "
                f"**{money(top_client['revenue'])}**."
            )

        active_clients = len(
            self.analytics.active_clients()
        )

        insights.append(
            f"The company currently has "
            f"**{active_clients} active clients**."
        )

        insights.append(
            f"Total company profit is approximately "
            f"**{money(financial['profit'])}**, "
            f"with an overall margin of "
            f"**{financial['margin']:.1f}%**."
        )

        return insights

    # --------------------------------------------------------
    # QUESTION ANSWERING
    # --------------------------------------------------------

    def answer(self, question: str):

        q = question.lower().strip()

        financial = (
            self.analytics.financial_summary()
        )

        services = (
            self.analytics.profitability_by_service()
        )

        clients = (
            self.analytics.client_summary()
        )

        teams = (
            self.analytics.team_performance()
        )

        # Revenue

        if "revenue" in q and (
            "total" in q
            or "overall" in q
        ):

            return (
                f"Total company revenue is "
                f"**{money(financial['revenue'])}**."
            )

        # Profit

        if "profit" in q and (
            "total" in q
            or "overall" in q
        ):

            return (
                f"Total company profit is "
                f"**{money(financial['profit'])}**, "
                f"with a profit margin of "
                f"**{financial['margin']:.1f}%**."
            )

        # Best service

        if (
            "best service" in q
            or "most profitable service" in q
            or "highest profit service" in q
        ):

            if services.empty:
                return "There is no service profitability data available."

            row = services.iloc[0]

            return (
                f"The most profitable service is "
                f"**{row['service_name']}**, generating "
                f"**{money(row['profit'])}** profit with a "
                f"margin of **{row['profit_margin']:.1f}%**."
            )

        # Best team

        if (
            "best team" in q
            or "top team" in q
            or "performing team" in q
        ):

            if teams.empty:
                return "There is no team performance data available."

            row = teams.iloc[0]

            return (
                f"The highest-performing team is "
                f"**{row['team']}**, with an average "
                f"performance score of "
                f"**{row['average_performance']:.1f}**."
            )

        # Active clients

        if (
            "active client" in q
            or "active clients" in q
        ):

            active = self.analytics.active_clients()

            if active.empty:
                return "There are currently no active clients."

            names = ", ".join(
                active["client_name"].tolist()
            )

            return (
                f"There are **{len(active)} active clients**: "
                f"{names}."
            )

        # Dormant clients

        if "dormant" in q:

            dormant = (
                self.analytics.dormant_clients()
            )

            if dormant.empty:
                return "There are currently no dormant clients."

            names = ", ".join(
                dormant["client_name"].tolist()
            )

            return (
                f"There are **{len(dormant)} dormant clients**: "
                f"{names}."
            )

        # Top client

        if (
            "top client" in q
            or "largest client" in q
        ):

            if clients.empty:
                return "There is no client data available."

            row = clients.iloc[0]

            return (
                f"The largest client by revenue is "
                f"**{row['client_name']}**, generating "
                f"**{money(row['revenue'])}**."
            )

        # Employee hierarchy

        if (
            "reports to" in q
            or "reporting" in q
        ):

            for _, employee in (
                self.analytics.data.employees.iterrows()
            ):

                name = (
                    str(employee["employee_name"])
                    .lower()
                )

                if name in q:

                    manager = (
                        self.analytics.manager_of(
                            employee["employee_id"]
                        )
                    )

                    if manager is None:

                        return (
                            f"**{employee['employee_name']}** "
                            f"is a senior leader and does not "
                            f"have a manager recorded."
                        )

                    return (
                        f"**{employee['employee_name']}** "
                        f"reports to "
                        f"**{manager['employee_name']}**."
                    )

        # Python skills

        if "python" in q:

            result = (
                self.analytics.employees_with_skill(
                    "Python"
                )
            )

            if result.empty:
                return "No employees with Python skills were found."

            names = ", ".join(
                result["employee_name"]
                .head(5)
                .tolist()
            )

            return (
                f"The strongest Python talent currently "
                f"includes: **{names}**."
            )

        # Default

        return (
            "I can answer questions about **revenue, "
            "profit, services, clients, teams, employees, "
            "skills and projects**.\n\n"
            "Try asking: **Which service is most profitable?**"
        )


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_resource
def load_company_data():

    data = DataManager(DATA_DIR)
    data.load()

    analytics = BusinessAnalytics(data)

    skills = SkillsEngine(data)

    insights = InsightEngine(
        analytics,
        skills,
    )

    return data, analytics, skills, insights


try:

    (
        data,
        analytics,
        skills_engine,
        insight_engine,
    ) = load_company_data()

except Exception as error:

    st.error("Unable to load company data.")

    st.exception(error)

    st.stop()


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title("STRATUM")

st.sidebar.caption(
    "B2B Business Intelligence & Workforce Analytics"
)

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigate",
    [
        "Executive Dashboard",
        "Financial Intelligence",
        "Client Intelligence",
        "Workforce Intelligence",
        "Skills & Service Opportunities",
        "Project Intelligence",
        "Management Assistant",
        "AI Presenter",
    ],
)

st.sidebar.markdown("---")

st.sidebar.info(
    "This platform replaces static management reporting "
    "with interactive, data-driven decision intelligence."
)


# ============================================================
# EXECUTIVE DASHBOARD
# ============================================================

if page == "Executive Dashboard":

    st.title("📊 Stratum Intelligence")

    st.subheader(
        "B2B Business Performance & Workforce Intelligence"
    )

    st.caption(
        "Executive management dashboard"
    )

    financial = analytics.financial_summary()

    active_clients = len(
        analytics.active_clients()
    )

    active_projects = len(
        analytics.active_projects()
    )

    employees = len(
        data.employees
    )

    # --------------------------------------------------------
    # KPI CARDS
    # --------------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Revenue",
        money(financial["revenue"]),
    )

    col2.metric(
        "Total Profit",
        money(financial["profit"]),
    )

    col3.metric(
        "Profit Margin",
        percentage(financial["margin"]),
    )

    col4.metric(
        "Active Clients",
        active_clients,
    )

    st.markdown("---")

    # --------------------------------------------------------
    # CHARTS
    # --------------------------------------------------------

    col1, col2 = st.columns(2)

    revenue_year = analytics.revenue_by_year()

    with col1:

        st.subheader("Revenue Trend")

        fig = px.bar(
            revenue_year,
            x="year",
            y="revenue",
            text_auto=".2s",
            color="revenue",
            color_continuous_scale="Blues",
        )

        fig.update_layout(
            xaxis_title="Year",
            yaxis_title="Revenue",
            coloraxis_showscale=False,
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    with col2:

        st.subheader("Profit by Service")

        services = (
            analytics.profitability_by_service()
        )

        fig = px.bar(
            services,
            x="profit",
            y="service_name",
            orientation="h",
            color="profit_margin",
            color_continuous_scale="Greens",
            text_auto=".2s",
        )

        fig.update_layout(
            yaxis_title="",
            xaxis_title="Profit",
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    # --------------------------------------------------------
    # MANAGEMENT INSIGHTS
    # --------------------------------------------------------

    st.markdown("---")

    st.subheader("💡 Management Insights")

    for insight in insight_engine.generate_insights():

        st.markdown(
            f"• {insight}"
        )

    # --------------------------------------------------------
    # STATUS
    # --------------------------------------------------------

    st.markdown("---")

    st.subheader("Business Status")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Employees",
        employees,
    )

    col2.metric(
        "Active Projects",
        active_projects,
    )

    col3.metric(
        "Services",
        len(data.services),
    )

    col4.metric(
        "Total Projects",
        len(data.projects),
    )


# ============================================================
# FINANCIAL INTELLIGENCE
# ============================================================

elif page == "Financial Intelligence":

    st.title("💰 Financial Intelligence")

    st.caption(
        "Revenue, profitability and service economics"
    )

    years = sorted(
        data.projects["year"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_year = st.selectbox(
        "Select Year",
        ["All Years"] + years,
    )

    projects = data.get_project_details()

    if selected_year != "All Years":

        projects = projects[
            projects["year"] == selected_year
        ]

    revenue = projects["revenue"].sum()
    cost = projects["cost"].sum()
    profit = projects["profit"].sum()

    margin = safe_margin(
        profit,
        revenue,
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Revenue",
        money(revenue),
    )

    col2.metric(
        "Cost",
        money(cost),
    )

    col3.metric(
        "Profit",
        money(profit),
    )

    col4.metric(
        "Margin",
        percentage(margin),
    )

    st.markdown("---")

    # --------------------------------------------------------
    # YEARLY PERFORMANCE
    # --------------------------------------------------------

    st.subheader(
        "Annual Revenue Performance"
    )

    yearly = analytics.revenue_by_year()

    st.dataframe(
        yearly.style.format(
            {
                "revenue": "${:,.0f}",
                "cost": "${:,.0f}",
                "profit": "${:,.0f}",
                "profit_margin": "{:.1f}%",
                "yoy_growth": "{:.1f}%",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=yearly["year"],
            y=yearly["revenue"],
            name="Revenue",
        )
    )

    fig.add_trace(
        go.Bar(
            x=yearly["year"],
            y=yearly["profit"],
            name="Profit",
        )
    )

    fig.update_layout(
        barmode="group",
        title="Revenue vs Profit by Year",
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    # --------------------------------------------------------
    # SERVICE PROFITABILITY
    # --------------------------------------------------------

    st.subheader(
        "Service Profitability"
    )

    service_table = (
        analytics.profitability_by_service()
    )

    st.dataframe(
        service_table.style.format(
            {
                "revenue": "${:,.0f}",
                "cost": "${:,.0f}",
                "profit": "${:,.0f}",
                "profit_margin": "{:.1f}%",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )

    st.subheader(
        "Most Profitable Services"
    )

    fig = px.scatter(
        service_table,
        x="revenue",
        y="profit",
        size="projects",
        color="profit_margin",
        hover_name="service_name",
        color_continuous_scale="Viridis",
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )


# ============================================================
# CLIENT INTELLIGENCE
# ============================================================

elif page == "Client Intelligence":

    st.title("🤝 Client Intelligence")

    st.caption(
        "Client activity, revenue contribution and profitability"
    )

    client_data = analytics.client_summary()

    active = analytics.active_clients()
    dormant = analytics.dormant_clients()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Clients",
        len(data.clients),
    )

    col2.metric(
        "Active Clients",
        len(active),
    )

    col3.metric(
        "Dormant Clients",
        len(dormant),
    )

    col4.metric(
        "Client Revenue",
        money(client_data["revenue"].sum()),
    )

    st.markdown("---")

    st.subheader(
        "Client Profitability"
    )

    st.dataframe(
        client_data.style.format(
            {
                "revenue": "${:,.0f}",
                "cost": "${:,.0f}",
                "profit": "${:,.0f}",
                "profit_margin": "{:.1f}%",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader(
            "Top Clients by Revenue"
        )

        top_clients = client_data.head(10)

        fig = px.bar(
            top_clients,
            x="revenue",
            y="client_name",
            orientation="h",
            color="profit_margin",
            text_auto=".2s",
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    with col2:

        st.subheader(
            "Client Revenue vs Profit"
        )

        fig = px.scatter(
            client_data,
            x="revenue",
            y="profit",
            size="projects",
            color="status",
            hover_name="client_name",
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader(
            "🟢 Active Clients"
        )

        if active.empty:

            st.info("No active clients.")

        else:

            columns = [
                "client_name",
                "industry",
                "region",
                "account_manager",
            ]

            columns = [
                column
                for column in columns
                if column in active.columns
            ]

            st.dataframe(
                active[columns],
                use_container_width=True,
                hide_index=True,
            )

    with col2:

        st.subheader(
            "⚠️ Dormant Clients"
        )

        if dormant.empty:

            st.success(
                "No dormant clients."
            )

        else:

            columns = [
                "client_name",
                "industry",
                "region",
                "account_manager",
            ]

            columns = [
                column
                for column in columns
                if column in dormant.columns
            ]

            st.dataframe(
                dormant[columns],
                use_container_width=True,
                hide_index=True,
            )


# ============================================================
# WORKFORCE INTELLIGENCE
# ============================================================

elif page == "Workforce Intelligence":

    st.title("👥 Workforce Intelligence")

    st.caption(
        "People performance, organization hierarchy and utilization"
    )

    team_data = analytics.team_performance()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Employees",
        len(data.employees),
    )

    col2.metric(
        "Average Performance",
        f"{data.employees['performance_score'].mean():.1f}",
    )

    col3.metric(
        "Average Experience",
        f"{data.employees['years_experience'].mean():.1f} yrs",
    )

    col4.metric(
        "Teams",
        data.employees["team"].nunique(),
    )

    st.markdown("---")

    st.subheader(
        "Team Performance"
    )

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            team_data,
            x="team",
            y="average_performance",
            color="average_performance",
            color_continuous_scale="Blues",
            text_auto=".1f",
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    with col2:

        st.dataframe(
            team_data.style.format(
                {
                    "average_performance": "{:.1f}",
                    "average_experience": "{:.1f}",
                }
            ),
            use_container_width=True,
            hide_index=True,
        )

    st.subheader(
        "🏆 Top Performers"
    )

    top = analytics.top_performers(10)

    columns = [
        "employee_name",
        "job_title",
        "team",
        "location",
        "years_experience",
        "performance_score",
    ]

    st.dataframe(
        top[columns],
        use_container_width=True,
        hide_index=True,
    )

    st.markdown("---")

    st.subheader(
        "🏢 Reporting Structure"
    )

    employees = data.employees

    selected_employee = st.selectbox(
        "Select an employee",
        employees["employee_name"].tolist(),
    )

    selected_row = employees[
        employees["employee_name"]
        == selected_employee
    ].iloc[0]

    manager = analytics.manager_of(
        selected_row["employee_id"]
    )

    reports = analytics.direct_reports(
        selected_row["employee_id"]
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            f"### {selected_employee}"
        )

        st.write(
            f"**Role:** {selected_row['job_title']}"
        )

        st.write(
            f"**Team:** {selected_row['team']}"
        )

        if manager is None:

            st.write(
                "**Manager:** Senior Leadership"
            )

        else:

            st.write(
                f"**Manager:** {manager['employee_name']}"
            )

    with col2:

        st.write(
            "**Direct Reports**"
        )

        if reports.empty:

            st.info(
                "No direct reports."
            )

        else:

            st.dataframe(
                reports[
                    [
                        "employee_name",
                        "job_title",
                        "team",
                    ]
                ],
                use_container_width=True,
                hide_index=True,
            )

    st.markdown("---")

    st.subheader(
        "📈 Workforce Utilization"
    )

    utilization = (
        analytics.employee_utilization()
    )

    st.dataframe(
        utilization[
            [
                "employee_name",
                "team",
                "current_allocation",
                "available_capacity",
            ]
        ].style.format(
            {
                "current_allocation": "{:.0f}%",
                "available_capacity": "{:.0f}%",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )


# ============================================================
# SKILLS & SERVICE OPPORTUNITIES
# ============================================================

elif page == "Skills & Service Opportunities":

    st.title(
        "🧠 Skills & Service Opportunity Engine"
    )

    st.caption(
        "Can the company deliver a service using its existing workforce?"
    )

    service_names = data.services[
        "service_name"
    ].tolist()

    selected_service = st.selectbox(
        "Select a service",
        service_names,
    )

    service_row = data.services[
        data.services["service_name"]
        == selected_service
    ].iloc[0]

    service_id = service_row[
        "service_id"
    ]

    readiness = (
        skills_engine.service_readiness(
            service_id
        )
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Required Skills",
        readiness["required_skills"],
    )

    col2.metric(
        "Available Skills",
        readiness["available_skills"],
    )

    col3.metric(
        "Readiness",
        percentage(readiness["readiness"]),
    )

    col4.metric(
        "Qualified Employees",
        readiness["qualified_employees"],
    )

    st.markdown("---")

    st.subheader(
        f"Required Skills — {selected_service}"
    )

    requirements = (
        skills_engine.service_requirements(
            service_id
        )
    )

    if requirements.empty:

        st.info(
            "No skill requirements have been configured for this service."
        )

    else:

        st.dataframe(
            requirements[
                [
                    "skill",
                    "required_level",
                ]
            ],
            use_container_width=True,
            hide_index=True,
        )

    st.subheader(
        "🎯 Qualified Employees"
    )

    qualified = (
        skills_engine.qualified_employees(
            service_id
        )
    )

    if qualified.empty:

        st.warning(
            "No employee currently satisfies every "
            "required skill at the required level."
        )

    else:

        st.success(
            f"{len(qualified)} employees can potentially "
            f"deliver this service."
        )

        st.dataframe(
            qualified,
            use_container_width=True,
            hide_index=True,
        )

    st.markdown("---")

    st.subheader(
        "📊 Service Delivery Readiness"
    )

    opportunities = (
        skills_engine.service_opportunity_table()
    )

    st.dataframe(
        opportunities.style.format(
            {
                "readiness": "{:.1f}%",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )

    fig = px.bar(
        opportunities,
        x="readiness",
        y="service",
        orientation="h",
        color="readiness",
        color_continuous_scale="RdYlGn",
        range_x=[0, 100],
    )

    fig.update_layout(
        xaxis_title="Delivery Readiness %",
        yaxis_title="",
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.markdown("---")

    st.subheader(
        "Company Skill Inventory"
    )

    skill_inventory = (
        analytics.skill_inventory()
    )

    st.dataframe(
        skill_inventory.style.format(
            {
                "average_skill_score": "{:.1f}",
                "average_years": "{:.1f}",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )


# ============================================================
# PROJECT INTELLIGENCE
# ============================================================

elif page == "Project Intelligence":

    st.title("📁 Project Intelligence")

    st.caption(
        "Project profitability, delivery status and staffing"
    )

    projects = analytics.project_summary()

    active_projects = analytics.active_projects()
    completed_projects = analytics.completed_projects()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Projects",
        len(projects),
    )

    col2.metric(
        "Active Projects",
        len(active_projects),
    )

    col3.metric(
        "Completed Projects",
        len(completed_projects),
    )

    col4.metric(
        "Project Revenue",
        money(projects["revenue"].sum()),
    )

    st.markdown("---")

    st.subheader(
        "Project Portfolio"
    )

    st.dataframe(
        projects.style.format(
            {
                "revenue": "${:,.0f}",
                "cost": "${:,.0f}",
                "profit": "${:,.0f}",
                "profit_margin": "{:.1f}%",
                "completion_pct": "{:.0f}%",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )

    st.subheader(
        "Project Profitability"
    )

    fig = px.scatter(
        projects,
        x="revenue",
        y="profit",
        size="completion_pct",
        color="service_name",
        hover_name="project_name",
        hover_data=[
            "client_name",
            "team",
            "project_manager",
        ],
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.subheader(
        "🚧 Active Projects"
    )

    active_details = (
        data.get_project_details()
        [
            data.get_project_details()["status"]
            .astype(str)
            .str.lower()
            .eq("in progress")
        ]
    )

    if active_details.empty:

        st.success(
            "There are currently no projects marked In Progress."
        )

    else:

        columns = [
            "project_name",
            "client_name",
            "service_name",
            "team",
            "project_manager",
            "revenue",
            "completion_pct",
        ]

        st.dataframe(
            active_details[columns].style.format(
                {
                    "revenue": "${:,.0f}",
                    "completion_pct": "{:.0f}%",
                }
            ),
            use_container_width=True,
            hide_index=True,
        )


# ============================================================
# MANAGEMENT ASSISTANT
# ============================================================

elif page == "Management Assistant":

    st.title("🤖 Management Assistant")

    st.caption(
        "Ask questions about company performance, clients, "
        "services, employees and skills."
    )

    st.info(
        "This version uses the company's actual datasets "
        "as its knowledge base. An LLM can be connected "
        "later to create a more conversational AI presenter."
    )

    st.markdown(
        """
        **Try asking:**

        - Which service is most profitable?
        - What is our total revenue?
        - What is our total profit?
        - Which team is performing best?
        - Which clients are active?
        - Which clients are dormant?
        - Who does Arjun Sharma report to?
        - Who is our largest client?
        - Who has the strongest Python skills?
        """
    )

    st.markdown("---")

    question = st.text_input(
        "Ask management question",
        placeholder=(
            "Example: Which service is most profitable?"
        ),
    )

    if st.button(
        "Ask Stratum Assistant",
        type="primary",
    ):

        if not question.strip():

            st.warning(
                "Please enter a question."
            )

        else:

            answer = insight_engine.answer(
                question
            )

            st.markdown(
                "### 💬 Answer"
            )

            st.markdown(answer)

    st.markdown("---")

    st.subheader(
        "Management Snapshot"
    )

    insights = (
        insight_engine.generate_insights()
    )

    for insight in insights:

        st.markdown(
            f"• {insight}"
        )


# ============================================================
# FOOTER
# ============================================================
# ============================================================
# AI PRESENTER
# ============================================================

elif page == "AI Presenter":

    st.title("🎤 Stratum AI Presenter")

    st.divider()

    # --------------------------------------------------------
    # CONTENT SELECTION
    # --------------------------------------------------------

    st.subheader("Presentation Content")

    col1, col2, col3 = st.columns(3)

    with col1:

        include_financials = st.checkbox(
            "Financial Performance",
            value=True,
        )

        include_services = st.checkbox(
            "Service Performance",
            value=True,
        )

    with col2:

        include_clients = st.checkbox(
            "Client Performance",
            value=True,
        )

        include_workforce = st.checkbox(
            "Workforce Performance",
            value=True,
        )

    with col3:

        include_recommendations = st.checkbox(
            "Management Recommendations",
            value=True,
        )

    st.divider()

    # --------------------------------------------------------
    # GENERATE PRESENTATION
    # --------------------------------------------------------

    st.subheader("Generate Executive Voice")

    if st.button(
        "🎤 Generate Executive Voice",
        type="primary",
        use_container_width=True,
    ):
        with st.spinner("Stratum is preparing your presentation..."):
            try:
                presenter = ManagementPresentation()

                voice_script = presenter.generate_voice_presentation(
                    financial=analytics.financial_summary(),
                    revenue_year=analytics.revenue_by_year(),
                    services=analytics.profitability_by_service(),
                    clients=analytics.client_summary(),
                    teams=analytics.team_performance(),
                    employees=data.employees,
                    projects=analytics.project_summary(),
                    insights=insight_engine.generate_insights(),
                    presentation_type="Executive Annual Review",
                    include_financials=include_financials,
                    include_services=include_services,
                    include_clients=include_clients,
                    include_workforce=include_workforce,
                    include_recommendations=include_recommendations,
                )

                st.success(
                    "Your executive voice briefing has been generated."
                )

                st.caption("Executive AI voice briefing")
                render_executive_voice(voice_script)

            except Exception as error:
                st.error(
                    "Something went wrong while generating "
                    "the presentation."
                )

                st.exception(error)
