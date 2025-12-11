import streamlit as st


def apply_custom_css():
    """Apply Power BI-like CSS styling to the dashboard."""
    st.markdown("""
    <style>
    /* Power BI Color Scheme */
    :root {
        --pbi-dark-grey: #2B2B2B;
        --pbi-sidebar-grey: #323130;
        --pbi-light-grey: #F3F2F1;
        --pbi-white: #FFFFFF;
        --pbi-border: #E1DFDD;
        --pbi-text-dark: #323130;
        --pbi-text-light: #FFFFFF;
        --pbi-text-muted: #605E5C;
    }
    
    /* Main container - Light grey background like Power BI */
    .main .block-container {
        padding-top: 1.5rem;
        padding-bottom: 1.5rem;
        background-color: var(--pbi-light-grey);
    }
    
    /* Overall page background */
    .stApp {
        background-color: var(--pbi-light-grey);
    }
    
    /* Sidebar - Dark grey like Power BI */
    section[data-testid="stSidebar"] {
        background-color: var(--pbi-sidebar-grey) !important;
    }
    
    section[data-testid="stSidebar"] > div {
        background-color: var(--pbi-sidebar-grey) !important;
    }
    
    /* Sidebar text - white */
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] .stMarkdown {
        color: var(--pbi-text-light) !important;
    }
    
    /* Sidebar selectbox and multiselect */
    section[data-testid="stSidebar"] .stSelectbox label,
    section[data-testid="stSidebar"] .stMultiSelect label,
    section[data-testid="stSidebar"] .stDateInput label {
        color: var(--pbi-text-light) !important;
        font-weight: 500;
    }
    
    /* Sidebar divider */
    section[data-testid="stSidebar"] hr {
        border-color: rgba(255, 255, 255, 0.2);
        margin: 1rem 0;
    }
    
    /* KPI Card/Tile styling - Power BI style */
    .kpi-tile {
        background-color: var(--pbi-white);
        padding: 1.5rem;
        border-radius: 2px;
        border: 1px solid var(--pbi-border);
        box-shadow: 0 1.6px 3.6px rgba(0, 0, 0, 0.13), 0 0.3px 0.9px rgba(0, 0, 0, 0.11);
        margin-bottom: 1rem;
        min-height: 120px;
    }
    
    /* Chart containers - White tiles like Power BI */
    .chart-container {
        background-color: var(--pbi-white);
        padding: 1.25rem;
        border-radius: 2px;
        border: 1px solid var(--pbi-border);
        box-shadow: 0 1.6px 3.6px rgba(0, 0, 0, 0.13), 0 0.3px 0.9px rgba(0, 0, 0, 0.11);
        margin: 0.5rem 0;
    }
    
    /* Table containers */
    .table-container {
        background-color: var(--pbi-white);
        padding: 1.25rem;
        border-radius: 2px;
        border: 1px solid var(--pbi-border);
        box-shadow: 0 1.6px 3.6px rgba(0, 0, 0, 0.13), 0 0.3px 0.9px rgba(0, 0, 0, 0.11);
    }
    
    /* Header styling - Power BI style */
    h1 {
        color: var(--pbi-text-dark);
        font-weight: 600;
        font-size: 1.75rem;
        margin-bottom: 1rem;
        border: none;
    }
    
    h2 {
        color: var(--pbi-text-dark);
        font-weight: 600;
        font-size: 1.25rem;
        margin-top: 1.5rem;
        margin-bottom: 0.75rem;
        border: none;
        padding: 0;
    }
    
    h3 {
        color: var(--pbi-text-dark);
        font-weight: 600;
        font-size: 1rem;
        margin-top: 1rem;
    }
    
    /* Metric label styling - Power BI style */
    [data-testid="stMetricLabel"] {
        font-size: 0.875rem;
        font-weight: 400;
        color: var(--pbi-text-muted);
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 400;
        color: var(--pbi-text-dark);
        line-height: 1.2;
    }
    
    [data-testid="stMetricDelta"] {
        font-size: 0.875rem;
        font-weight: 400;
    }
    
    /* Info box styling */
    .stInfo {
        background-color: var(--pbi-white);
        border-left: 3px solid #0078D4;
        border-radius: 2px;
        border: 1px solid var(--pbi-border);
    }
    
    /* Button styling - Power BI style */
    .stButton > button {
        border-radius: 2px;
        border: 1px solid var(--pbi-border);
        background-color: var(--pbi-white);
        color: var(--pbi-text-dark);
        font-weight: 400;
        transition: all 0.2s;
    }
    
    .stButton > button:hover {
        background-color: #F3F2F1;
        border-color: var(--pbi-border);
    }
    
    /* Selectbox and multiselect styling */
    .stSelectbox label, .stMultiSelect label {
        font-weight: 500;
        color: var(--pbi-text-dark);
        font-size: 0.875rem;
    }
    
    /* Divider styling */
    hr {
        border: none;
        height: 1px;
        background-color: var(--pbi-border);
        margin: 1.5rem 0;
    }
    
    /* Dataframe styling - Power BI table style */
    .dataframe {
        border: 1px solid var(--pbi-border);
        border-radius: 2px;
        overflow: hidden;
        background-color: var(--pbi-white);
    }
    
    .dataframe thead {
        background-color: #F3F2F1;
        color: var(--pbi-text-dark);
        font-weight: 600;
    }
    
    .dataframe tbody tr {
        border-bottom: 1px solid var(--pbi-border);
    }
    
    .dataframe tbody tr:hover {
        background-color: #F3F2F1;
    }
    
    /* Slider styling */
    .stSlider label {
        font-weight: 500;
        color: var(--pbi-text-dark);
        font-size: 0.875rem;
    }
    
    /* Remove default Streamlit header */
    header[data-testid="stHeader"] {
        background-color: var(--pbi-sidebar-grey);
    }
    
    /* Main content area styling */
    .main .block-container {
        max-width: 1400px;
    }
    
    /* Power BI tile hover effect */
    .chart-container:hover,
    .table-container:hover,
    .kpi-tile:hover {
        box-shadow: 0 3.2px 7.2px rgba(0, 0, 0, 0.18), 0 0.6px 1.8px rgba(0, 0, 0, 0.13);
        transition: box-shadow 0.2s ease;
    }
    </style>
    """, unsafe_allow_html=True)


def metric_card(label: str, value: str, delta: str = None):
    """Create a styled metric card."""
    delta_html = f'<div style="font-size: 0.8rem; color: #10b981; margin-top: 0.5rem;">{delta}</div>' if delta else ""
    st.markdown(f"""
    <div class="metric-card">
        <div style="color: white; font-size: 0.9rem; font-weight: 600; margin-bottom: 0.5rem;">{label}</div>
        <div style="color: white; font-size: 2rem; font-weight: 700;">{value}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)


def section_header(title: str, icon: str = "📊"):
    """Create a Power BI-style section header."""
    st.markdown(f"""
    <div style="margin: 1.5rem 0 0.75rem 0;">
        <h2 style="color: #323130; font-weight: 600; font-size: 1.25rem; margin: 0; padding: 0;">
            {title}
        </h2>
    </div>
    """, unsafe_allow_html=True)


def info_badge(text: str, color: str = "#0078D4"):
    """Create a Power BI-style info badge."""
    st.markdown(f"""
    <div style="background-color: #FFFFFF; border-left: 3px solid {color}; border: 1px solid #E1DFDD; padding: 0.75rem 1rem; border-radius: 2px; margin: 1rem 0; box-shadow: 0 1.6px 3.6px rgba(0, 0, 0, 0.13), 0 0.3px 0.9px rgba(0, 0, 0, 0.11);">
        <span style="color: #323130; font-size: 0.875rem;">{text}</span>
    </div>
    """, unsafe_allow_html=True)

