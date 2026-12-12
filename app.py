
import streamlit as st
import pandas as pd
from pathlib import Path
from html import escape
from urllib.parse import urlparse

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="CITINEXA | Citizen Service Intelligence",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- DESIGN / CSS ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F5F7FA;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #10263D;
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] .stRadio label {
    padding: 9px 10px;
    border-radius: 8px;
}

/* Brand */
.brand {
    font-family: 'Manrope', sans-serif;
    font-size: 27px;
    font-weight: 800;
    letter-spacing: 1px;
    color: #FFFFFF;
}

.brand span {
    color: #F2B544;
}

.brand-sub {
    color: #B9C8D8;
    font-size: 10px;
    letter-spacing: 2px;
    margin-top: -4px;
}

/* Hero */
.hero {
    background: linear-gradient(120deg, #10263D 0%, #183F60 65%, #24577A 100%);
    padding: 58px 48px;
    border-radius: 22px;
    color: white;
    margin-bottom: 28px;
    border: 1px solid #284B68;
}

.hero-label {
    color: #F2B544;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 18px;
}

.hero h1 {
    font-family: 'Manrope', sans-serif;
    font-size: clamp(34px, 5vw, 53px);
    line-height: 1.15;
    font-weight: 800;
    color: white;
    margin: 0 0 20px 0;
}

.hero p {
    color: #D5E1EB;
    font-size: 16px;
    line-height: 1.8;
    max-width: 650px;
}

/* Section headings */
.section-title {
    font-family: 'Manrope', sans-serif;
    color: #10263D;
    font-size: 25px;
    font-weight: 800;
    margin-top: 30px;
    margin-bottom: 6px;
}

.section-subtitle {
    color: #718096;
    font-size: 14px;
    margin-bottom: 22px;
}

/* Cards */
.info-card {
    background: #FFFFFF;
    border: 1px solid #E5EAF0;
    border-radius: 15px;
    padding: 23px;
    min-height: 170px;
    box-shadow: 0 4px 15px rgba(16,38,61,0.035);
}

.info-card h3 {
    color: #10263D;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 10px;
}

.info-card p {
    color: #718096;
    font-size: 13px;
    line-height: 1.7;
}

.card-icon {
    font-size: 25px;
    margin-bottom: 13px;
}

/* Statistics */
.stat-card {
    background: #FFFFFF;
    border: 1px solid #E5EAF0;
    border-radius: 13px;
    padding: 20px;
    text-align: center;
}

.stat-number {
    color: #163E5D;
    font-family: 'Manrope', sans-serif;
    font-size: 29px;
    font-weight: 800;
}

.stat-label {
    color: #7A8795;
    font-size: 12px;
    margin-top: 5px;
}

/* Service result */
.service-card {
    background: #FFFFFF;
    border: 1px solid #E3E9EF;
    border-left: 4px solid #D9A441;
    padding: 22px;
    border-radius: 12px;
    margin-bottom: 15px;
}

.service-card h3 {
    color: #10263D;
    font-size: 18px;
    margin-bottom: 8px;
}

.service-card p {
    color: #637386;
    font-size: 13px;
    line-height: 1.7;
}

.tag {
    display: inline-block;
    background: #EDF3F8;
    color: #24577A;
    padding: 5px 10px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 700;
    margin-bottom: 10px;
}

/* Buttons */
.stButton > button,
.stLinkButton > a {
    background: #173F5F;
    color: white !important;
    border: none;
    border-radius: 9px;
    font-weight: 600;
    padding: 10px 18px;
}

.stButton > button:hover,
.stLinkButton > a:hover {
    background: #245D83;
    border-color: #245D83;
}

/* Footer */
.footer {
    border-top: 1px solid #E1E7ED;
    padding-top: 22px;
    margin-top: 50px;
    text-align: center;
    color: #8A97A5;
    font-size: 12px;
}

div[data-testid="stForm"] {
    background: #FFFFFF;
    padding: 24px;
    border: 1px solid #E5EAF0;
    border-radius: 15px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- DATA ----------------

STATES = [
    "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar",
    "Chhattisgarh", "Goa", "Gujarat", "Haryana",
    "Himachal Pradesh", "Jharkhand", "Karnataka", "Kerala",
    "Madhya Pradesh", "Maharashtra", "Manipur", "Meghalaya",
    "Mizoram", "Nagaland", "Odisha", "Punjab", "Rajasthan",
    "Sikkim", "Tamil Nadu", "Telangana", "Tripura",
    "Uttar Pradesh", "Uttarakhand", "West Bengal",
    "Andaman and Nicobar Islands", "Chandigarh",
    "Dadra and Nagar Haveli and Daman and Diu",
    "Delhi", "Jammu and Kashmir", "Ladakh",
    "Lakshadweep", "Puducherry"
]

CATEGORIES = [
    "Electricity and Power",
    "Water Supply",
    "Roads and Infrastructure",
    "Garbage and Sanitation",
    "Cybercrime",
    "Police and Public Safety",
    "Consumer",
    "Railway",
    "Bus and Public Transport",
    "Scholarships",
    "Education",
    "Employment",
    "Labour and Wages",
    "Agriculture",
    "Crop Insurance",
    "Ration and Food Supply",
    "Pension",
    "Healthcare",
    "Women and Child Welfare",
    "Land and Property",
    "Revenue and Certificates",
    "Banking",
    "Income Tax",
    "GST",
    "Passport",
    "Housing Schemes",
    "Social Welfare",
    "Telecom and Internet",
    "Environment and Pollution",
    "Irrigation",
    "Municipal Services",
    "Legal Aid",
    "RTI",
    "Fire and Emergency",
    "Tourism",
    "General Public Grievance",
    "Other / Not Listed"
]


@st.cache_data
def load_database():
    file_path = Path(__file__).parent / "government_services.csv"

    if not file_path.exists():
        return None, "government_services.csv was not found."

    try:
        df = pd.read_csv(file_path)
        df.columns = df.columns.str.strip().str.lower()

        required = [
            "scope", "state", "category", "keywords",
            "department", "service_name", "official_url",
            "instructions", "source_url", "last_verified",
            "verification_status"
        ]

        missing = [column for column in required if column not in df.columns]

        if missing:
            return None, "Missing CSV columns: " + ", ".join(missing)

        return df.fillna(""), None

    except Exception as error:
        return None, str(error)


database, database_error = load_database()


# ---------------- SEARCH FUNCTION ----------------

def search_services(issue, category, state):

    if database is None:
        return pd.DataFrame()

    matches = []

    issue_words = issue.lower().split()

    for _, row in database.iterrows():

        scope = str(row["scope"]).strip().upper()
        row_state = str(row["state"]).strip().lower()

        if scope == "STATE" and row_state != state.lower():
            continue

        if scope not in ["STATE", "NATIONAL"]:
            continue

        row_category = str(row["category"]).strip().lower()
        keywords = [
            word.strip().lower()
            for word in str(row["keywords"]).split(";")
            if word.strip()
        ]

        category_match = (
            category.lower() == row_category
            or category.lower() in row_category
        )

        keyword_match = any(
            keyword in issue.lower()
            for keyword in keywords
        )

        if category_match or keyword_match:
            matches.append(row)

    return pd.DataFrame(matches)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("""
    <div style="padding: 12px 5px 28px 5px;">
        <div class="brand">CITI<span>NEXA</span></div>
        <div class="brand-sub">CITIZEN SERVICE INTELLIGENCE</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### NAVIGATION")

    page = st.radio(
        "Navigate",
        [
            "Home",
            "Find a Service",
            "Explore Categories",
            "About CITINEXA"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("### PLATFORM COVERAGE")
    st.markdown("**28 States + 8 Union Territories**")
    st.caption("India-wide service discovery")

    if database is not None:
        st.markdown(f"**{len(database)} database records**")
    else:
        st.markdown("Database unavailable")

    st.markdown("---")
    st.caption("Connecting Citizens. Simplifying Services.")


# ---------------- HOME PAGE ----------------

if page == "Home":

    st.markdown("""
    <div class="hero">
        <div class="hero-label">INDIA-WIDE SERVICE DISCOVERY PLATFORM</div>
        <h1>Your concern.<br>The right direction.</h1>
        <p>
            Discover public services, explore official government
            portals and understand where to begin.
            CITINEXA connects citizens with useful government
            service information in one place.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Statistics
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">36</div>
            <div class="stat-label">STATES AND UNION TERRITORIES</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">37+</div>
            <div class="stat-label">SERVICE CATEGORIES</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        count = len(database) if database is not None else 0
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{count}</div>
            <div class="stat-label">DATABASE RECORDS</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">What can CITINEXA help you with?</div>',
                unsafe_allow_html=True)

    st.markdown('<div class="section-subtitle">Explore common citizen service areas.</div>',
                unsafe_allow_html=True)

    cards = [
        ("⚡", "Electricity & Utilities", "Find information about electricity, water supply and utility services."),
        ("🎓", "Education & Scholarships", "Explore education services, scholarship information and student support."),
        ("🛡️", "Safety & Cybercrime", "Find official information about cybercrime reporting and public safety."),
        ("🏛️", "Government Services", "Discover public services, government departments and official portals."),
        ("🌾", "Agriculture & Welfare", "Explore agricultural services, crop insurance and welfare schemes."),
        ("🚆", "Transport & Railways", "Find railway, public transport and travel-related service information.")
    ]

    columns = st.columns(3)

    for i, (icon, title, description) in enumerate(cards):
        with columns[i % 3]:
            st.markdown(f"""
            <div class="info-card">
                <div class="card-icon">{icon}</div>
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Start your search</div>',
                unsafe_allow_html=True)

    st.write("Tell us what kind of government service you are looking for.")

    if st.button("Find a Government Service →", type="primary"):
        st.session_state["page"] = "Find a Service"
        st.rerun()

    st.markdown("""
    <div class="footer">
        CITINEXA · Citizen Service Intelligence Platform<br>
        Connecting Citizens. Simplifying Services.
    </div>
    """, unsafe_allow_html=True)


# ---------------- FIND A SERVICE ----------------

elif page == "Find a Service":

    st.markdown('<div class="section-title">Find a Government Service</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="section-subtitle">
        Describe your concern and select your location to discover
        relevant government service information.
    </div>
    """, unsafe_allow_html=True)

    with st.form("service_search"):

        col1, col2 = st.columns(2)

        with col1:
            state = st.selectbox(
                "Select your State / Union Territory",
                STATES
            )

        with col2:
            district = st.text_input(
                "District / City",
                placeholder="Example: Pune"
            )

        category = st.selectbox(
            "Select issue category",
            CATEGORIES
        )

        issue = st.text_area(
            "Describe your concern",
            placeholder="Example: I have not received my scholarship amount...",
            height=120
        )

        submitted = st.form_submit_button(
            "Search Government Services",
            type="primary",
            width="stretch"
        )

    if submitted:

        if database is None:
            st.error(database_error)

        elif not issue.strip() and category == "Other / Not Listed":
            st.warning("Please describe your concern or select a specific category.")

        else:
            results = search_services(issue, category, state)

            st.markdown("---")
            st.markdown("### Search Results")

            if results.empty:

                st.warning(
                    "No matching service was found in the current database. "
                    "This does not mean that no government service exists for your issue."
                )

                st.markdown("**You can also explore these official directories:**")
                st.link_button(
                    "India Government Services",
                    "https://www.india.gov.in/services"
                )
                st.link_button(
                    "State Government Services",
                    "https://www.india.gov.in/services/state"
                )

            else:

                st.success(f"{len(results)} possible service record(s) found.")

                st.info(
                    "These are database suggestions, not confirmed complaint "
                    "routes. Check the responsible authority and portal before proceeding."
                )

                for _, row in results.iterrows():

                    service_name = escape(str(row["service_name"]))
                    department = escape(str(row["department"]))
                    instructions = escape(str(row["instructions"]))
                    status = escape(str(row["verification_status"]))
                    verified = escape(str(row["last_verified"]))
                    service_url = str(row["official_url"]).strip()
                    source_url = str(row["source_url"]).strip()

                    st.markdown(f"""
                    <div class="service-card">
                        <div class="tag">{status}</div>
                        <h3>{service_name}</h3>
                        <p><b>Department:</b> {department}</p>
                        <p><b>What to do:</b> {instructions}</p>
                        <p><b>Last verified:</b> {verified or "Not specified"}</p>
                    </div>
                    """, unsafe_allow_html=True)

                    parsed = urlparse(service_url)

                    if parsed.scheme in ("http", "https") and parsed.netloc:
                        st.link_button("Visit Official Service Portal ↗", service_url)

                    parsed_source = urlparse(source_url)

                    if parsed_source.scheme in ("http", "https") and parsed_source.netloc:
                        st.markdown(f"[View source information]({source_url})")

                    st.markdown("")


# ---------------- EXPLORE CATEGORIES ----------------

elif page == "Explore Categories":

    st.markdown('<div class="section-title">Explore Service Categories</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="section-subtitle">
        Explore different areas of public services and government assistance.
    </div>
    """, unsafe_allow_html=True)

    columns = st.columns(3)

    for i, category in enumerate(CATEGORIES):

        with columns[i % 3]:
            st.markdown(f"""
            <div class="info-card" style="min-height:95px; margin-bottom:15px;">
                <h3>{escape(category)}</h3>
                <p>Explore related government service information.</p>
            </div>
            """, unsafe_allow_html=True)


# ---------------- ABOUT PAGE ----------------

elif page == "About CITINEXA":

    st.markdown('<div class="section-title">About CITINEXA</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="hero">
        <div class="hero-label">ABOUT THE PLATFORM</div>
        <h1>Government information.<br>Made easier to discover.</h1>
        <p>
            CITINEXA is a citizen-focused service discovery platform
            designed to help people find relevant government service
            information and official portals.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Our Mission")

    st.write("""
    To simplify the process of discovering public services by bringing
    useful government information, department details and official
    service links together in one accessible platform.
    """)

    st.markdown("### Core Features")

    st.markdown("""
    - State and Union Territory selection.
    - Citizen issue and service category discovery.
    - Government department information.
    - Official portal links.
    - Service instructions and information.
    - Expandable database for future state-wise coverage.
    """)

    st.markdown("### Important Information")

    st.warning("""
    CITINEXA is an independent information-discovery project.
    It is not an official government website and does not represent
    any government department. Service records and links must be
    independently checked with the responsible authority.
    CITINEXA does not submit complaints on behalf of citizens.
    """)


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    <b style="color:#173F5F;">CITINEXA</b><br>
    Citizen Service Intelligence Platform<br>
    Connecting Citizens. Simplifying Services. | India
</div>
""", unsafe_allow_html=True)
