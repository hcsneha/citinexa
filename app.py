
import streamlit as st
import pandas as pd
from pathlib import Path

# ==========================================
# CITINEXA - INDIA CITIZEN SERVICES
# ==========================================

st.set_page_config(
    page_title="CITINEXA | Citizen Services",
    page_icon="🌐",
    layout="wide"
)

# ==========================================
# DESIGN
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');

.stApp {
    background: #F4F7FA;
    font-family: 'DM Sans', sans-serif;
    color: #20334A;
}

header {visibility:hidden;}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #10263D;
}

[data-testid="stSidebar"] * {
    color: white;
}

.brand {
    font-family: 'Manrope', sans-serif;
    font-size: 28px;
    font-weight: 800;
    letter-spacing: 2px;
}

.brand-sub {
    color: #B4C5D6;
    font-size: 10px;
    letter-spacing: 1.5px;
}

.hero {
    background: linear-gradient(120deg,#10263D,#285273);
    padding: 42px;
    border-radius: 18px;
    margin-bottom: 28px;
}

.hero h1 {
    color: white;
    font-family: 'Manrope',sans-serif;
    font-size: 39px;
}

.hero p {
    color: #D4E0EB;
    font-size: 16px;
    line-height: 1.7;
}

.section-title {
    color: #17334F;
    font-family: 'Manrope',sans-serif;
    font-size: 25px;
    font-weight: 800;
}

.feature {
    background: white;
    border: 1px solid #E3EAF1;
    border-radius: 14px;
    padding: 22px;
    min-height: 145px;
}

.feature h3 {
    color: #17334F;
    font-size: 17px;
}

.feature p {
    color: #718096;
    font-size: 13px;
}

.stButton > button {
    background: #D99136;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 700;
    min-height: 43px;
}

.stButton > button:hover {
    background: #BD7624;
    color: white;
}

.footer {
    border-top: 1px solid #E0E7EF;
    padding-top: 20px;
    text-align: center;
    color: #8190A1;
    font-size: 12px;
    margin-top: 40px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# STATES AND UNION TERRITORIES
# ==========================================

states = [
    "Andhra Pradesh", "Arunachal Pradesh", "Assam",
    "Bihar", "Chhattisgarh", "Goa", "Gujarat",
    "Haryana", "Himachal Pradesh", "Jharkhand",
    "Karnataka", "Kerala", "Madhya Pradesh",
    "Maharashtra", "Manipur", "Meghalaya", "Mizoram",
    "Nagaland", "Odisha", "Punjab", "Rajasthan",
    "Sikkim", "Tamil Nadu", "Telangana", "Tripura",
    "Uttar Pradesh", "Uttarakhand", "West Bengal"
]

union_territories = [
    "Andaman and Nicobar Islands",
    "Chandigarh",
    "Dadra and Nagar Haveli and Daman and Diu",
    "Delhi",
    "Jammu and Kashmir",
    "Ladakh",
    "Lakshadweep",
    "Puducherry"
]

all_regions = states + union_territories


# ==========================================
# ISSUE CATEGORIES
# ==========================================

categories = [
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


# ==========================================
# LOAD GOVERNMENT DATABASE
# ==========================================

DATABASE_FILE = Path(__file__).parent / "government_services.csv"


@st.cache_data
def load_services():

    if not DATABASE_FILE.exists():
        return pd.DataFrame()

    try:
        df = pd.read_csv(DATABASE_FILE)
        df.columns = df.columns.str.strip().str.lower()

        required_columns = [
            "scope", "state", "category", "keywords",
            "department", "service_name", "official_url",
            "instructions", "source_url", "last_verified",
            "verification_status"
        ]

        for column in required_columns:
            if column not in df.columns:
                raise ValueError(
                    f"Missing column in CSV: {column}"
                )

        df = df.fillna("")

        return df

    except Exception as error:
        st.error(f"Database loading error: {error}")
        return pd.DataFrame()


services = load_services()


# ==========================================
# SEARCH FUNCTION
# ==========================================

def search_services(issue, selected_category, selected_state):

    if services.empty:
        return pd.DataFrame()

    issue = issue.lower().strip()

    matches = []

    for _, service in services.iterrows():

        keywords = [
            word.strip().lower()
            for word in str(service["keywords"]).split(";")
            if word.strip()
        ]

        category_match = (
            str(service["category"]).strip().lower()
            == selected_category.strip().lower()
        )

        keyword_match = any(
            keyword in issue for keyword in keywords
        )

        if not category_match and not keyword_match:
            continue

        scope = str(service["scope"]).strip().upper()
        service_state = str(service["state"]).strip().lower()

        is_national = scope == "NATIONAL"

        is_state_match = (
            scope == "STATE"
            and service_state == selected_state.lower()
        )

        if is_national or is_state_match:
            matches.append(service)

    if not matches:
        return pd.DataFrame()

    return pd.DataFrame(matches).drop_duplicates(
        subset=["service_name", "official_url"]
    )


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
        '<div class="brand">CITINEXA</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-sub">CITIZEN SERVICE INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Home",
            "Find a Service",
            "Explore Categories",
            "About"
        ]
    )

    st.divider()

    st.caption("INDIA-WIDE COVERAGE")
    st.write("28 States")
    st.write("8 Union Territories")

    st.divider()

    if not services.empty:
        st.caption(f"{len(services)} database records loaded")
    else:
        st.caption("Database not loaded")


# ==========================================
# HERO
# ==========================================

st.markdown("""
<div class="hero">
    <div style="color:#F0B45D;font-size:11px;
    letter-spacing:2px;font-weight:700;">
        ONE PLATFORM. INDIA-WIDE SERVICE DISCOVERY.
    </div>

    <h1>Your concern.<br>The right direction.</h1>

    <p>
        Discover public services, explore official government
        portals and understand where to begin.
        CITINEXA helps connect citizens with the right information.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    st.markdown(
        '<div class="section-title">Your citizen service workspace</div>',
        unsafe_allow_html=True
    )

    st.write("Navigate public services through one simple platform.")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="feature">
            <h3>01 | Discover</h3>
            <p>Explore services for different citizen issues.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="feature">
            <h3>02 | Identify</h3>
            <p>Find potentially relevant services for your location.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="feature">
            <h3>03 | Connect</h3>
            <p>Continue to official government service websites.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.markdown("### Start here")

    st.write(
        "Tell us about your problem and explore relevant services."
    )

    if st.button("Find a Government Service →"):
        st.session_state["page"] = "Find a Service"
        st.rerun()

    st.divider()

    st.markdown("### Government service directories")

    st.link_button(
        "National Portal – Government Services",
        "https://www.india.gov.in/services"
    )

    st.link_button(
        "State and UT Services",
        "https://www.india.gov.in/services/state"
    )


# ==========================================
# FIND A SERVICE
# ==========================================

if page == "Find a Service" or st.session_state.get("page") == "Find a Service":

    st.session_state["page"] = ""

    st.markdown(
        '<div class="section-title">Find the right government service</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Choose your location and issue category. "
        "Then explain your problem in simple words."
    )

    with st.form("citizen_form"):

        state = st.selectbox(
            "Select your State / Union Territory",
            all_regions
        )

        district = st.text_input(
            "District / City",
            placeholder="Example: Pune, Nagpur, Jaipur"
        )

        category = st.selectbox(
            "Select issue category",
            categories
        )

        issue = st.text_area(
            "Describe your problem",
            placeholder="Example: My electricity bill is incorrect...",
            height=130
        )

        submitted = st.form_submit_button(
            "Search Government Services →",
            use_container_width=True
        )

    if submitted:

        if not issue.strip():
            st.warning("Please describe your problem.")

        else:

            results = search_services(
                issue,
                category,
                state
            )

            st.divider()

            st.markdown("### Search summary")

            st.write("**State / UT:**", state)

            if district.strip():
                st.write("**District / City:**", district)

            st.write("**Issue category:**", category)

            st.markdown("### Potentially relevant services")

            if not results.empty:

                for _, service in results.iterrows():

                    with st.container(border=True):

                        st.markdown(
                            f"### {service['service_name']}"
                        )

                        st.caption(
                            f"{service['department']} | "
                            f"{service['category']}"
                        )

                        st.write(service["instructions"])

                        st.link_button(
                            "Visit Official Website ↗",
                            service["official_url"],
                            width="stretch"
                        )

                        st.caption(
                            f"Source: {service['source_url']}"
                        )

                        st.caption(
                            f"Last verification field: "
                            f"{service['last_verified']} | "
                            f"Status: {service['verification_status']}"
                        )

            else:

                st.warning(
                    "No matching record was found in our current database."
                )

            st.markdown("### Explore your state's government services")

            st.write(
                "The National Portal provides a starting point for "
                "finding services offered by states and Union Territories."
            )

            st.link_button(
                "Open State / UT Government Service Directory ↗",
                "https://www.india.gov.in/services/state",
                width="stretch"
            )

            st.link_button(
                "Explore eligible Central Government Grievances",
                "https://pgportal.gov.in/",
                width="stretch"
            )

            st.info(
                "Recommendations are preliminary. Confirm the "
                "responsible authority, eligibility and jurisdiction "
                "on the official website before submitting information."
            )


# ==========================================
# EXPLORE CATEGORIES
# ==========================================

if page == "Explore Categories":

    st.markdown(
        '<div class="section-title">Explore issue categories</div>',
        unsafe_allow_html=True
    )

    st.write("Browse the issues covered by the platform.")

    for category in categories:

        with st.expander(category):
            st.write(
                "Select this category in Find a Service "
                "to search the current government directory."
            )


# ==========================================
# ABOUT
# ==========================================

if page == "About":

    st.markdown("## About CITINEXA")

    st.write("""
    CITINEXA is an independent citizen-service discovery
    platform designed to simplify access to public-service information.

    Our goal is to help people identify relevant departments,
    discover official portals and understand where to begin.
    """)

    st.markdown("### Our principles")

    st.markdown("""
    - Reliable official information.
    - Clear explanations.
    - State-aware service discovery.
    - Privacy-conscious design.
    - Accessible citizen guidance.
    """)

    st.warning(
        "CITINEXA is an independent project. It is not an official "
        "government website or government-affiliated service."
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    <b>CITINEXA</b><br>
    Connecting Citizens. Simplifying Services.<br><br>
    Independent Citizen Service Intelligence Platform.
</div>
""", unsafe_allow_html=True)
