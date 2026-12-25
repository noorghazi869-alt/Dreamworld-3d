
import streamlit as st
import plotly.express as px
import pandas as pd
from reporsts import ParkReports
from park_manager import ParkManager
# =====================================
# DREAMWORLD - THEME PARK MANAGEMENT
# =====================================

st.set_page_config(
    page_title="DREAMWORLD | Theme Park",
    page_icon="🎡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: #F7F5FC;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#24143D,#49217D);
}

[data-testid="stSidebar"] * {
    color: white !important;
}
.hero {
    background: linear-gradient(115deg,#32165D,#6735A8,#8856C7);
    padding: 32px;
    border-radius: 22px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px #45236b30;
}

.hero h1 {
    font-size: 35px;
    font-weight: 800;
    margin: 0;
}

.hero p {
    color: #E9DDFB;
    margin-bottom: 0;
}

.metric {
    background: white;
    padding: 22px;
    border-radius: 18px;
    border: 1px solid #EDE6F7;
    box-shadow: 0 5px 20px #45236b0c;
    min-height: 125px;
}

.metric-label {
    color: #82758F;
    font-size: 13px;
}

.metric-value {
    color: #542A8C;
    font-size: 29px;
    font-weight: 800;
    margin-top: 8px;
}

.section-title {
    color: #302044;
    font-size: 22px;
    font-weight: 700;
    margin-top: 25px;
}

.info-card {
    background: white;
    padding: 18px;
    border-radius: 16px;
    border: 1px solid #EEE7F5;
    margin-bottom: 12px;
}

.stButton > button {
    border-radius: 12px;
    border: none;
    background: #6635A5;
    color: white;
    font-weight: 600;
    min-height: 42px;
}

.stButton > button:hover {
    background: #4C237D;
    color: white;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #EDE6F7;
    padding: 15px;
    border-radius: 16px;
}
</style>
""", unsafe_allow_html=True)

# ---------- DEMO DATA ----------
# Temporary sample data until we connect the original OOP classes.

visitors_data = pd.DataFrame({
    "Day": ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
    "Visitors": [45, 65, 52, 90, 75, 120, 105]
})

tickets_data = pd.DataFrame({
    "Type": ["Standard", "VIP", "Family"],
    "Sales": [45, 25, 30]
})

attractions = [
    {"name": "Sky Roller", "category": "Thrill", "price": 15, "status": "Open", "icon": "🎢"},
    {"name": "Magic Wheel", "category": "Family", "price": 10, "status": "Open", "icon": "🎡"},
    {"name": "Splash World", "category": "Water", "price": 12, "status": "Maintenance", "icon": "🌊"},
    {"name": "Mystery House", "category": "Adventure", "price": 8, "status": "Open", "icon": "🏰"}
]

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:20px 0 30px;">
        <div style="font-size:48px;">🎡</div>
        <h2 style="margin:5px 0;letter-spacing:2px;">DREAMWORLD</h2>
        <p style="font-size:11px;color:#D9C7F3;">
            THEME PARK MANAGEMENT
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        [
            "🏠  Dashboard",
            "👥  Visitors",
            "🎟️  Tickets",
            "🎢  Attractions",
            "📅  Bookings",
            "👨‍💼  Staff",
            "📊  Analytics"
        ],
        label_visibility="visible"
    )

    st.markdown("---")
    st.markdown("✨ Your adventure starts here!")

# ---------- HEADER ----------
st.markdown("""
<div class="hero">
    <div style="font-size:13px;letter-spacing:3px;color:#E9DDFB;">
        VIRTUAL THEME PARK
    </div>
    <h1>🎡 DREAMWORLD</h1>
    <p>Where Every Adventure Begins!</p>
</div>
""", unsafe_allow_html=True)

# ---------- DASHBOARD ----------
if "Dashboard" in page:

    st.markdown('<div class="section-title">Park Overview</div>',
                unsafe_allow_html=True)

    cols = st.columns(4)

    metrics = [
        ("👥", "Total Visitors", "128"),
        ("🎟️", "Tickets Sold", "86"),
        ("💰", "Total Revenue", "$2,450"),
        ("🎢", "Active Attractions", "3 / 4")
    ]

    for col, (icon, label, value) in zip(cols, metrics):
        with col:
            st.markdown(f"""
            <div class="metric">
                <div style="font-size:25px;">{icon}</div>
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Park Performance</div>',
                unsafe_allow_html=True)

    left, right = st.columns([1.6, 1])

    with left:
        st.markdown("#### 📈 Weekly Visitors")

        fig = px.area(
            visitors_data,
            x="Day",
            y="Visitors",
            markers=True
        )

        fig.update_traces(
            line_color="#7544B5",
            fillcolor="rgba(117,68,181,0.15)"
        )

        fig.update_layout(
            paper_bgcolor="white",
            plot_bgcolor="white",
            font_color="#55456A",
            margin=dict(l=15, r=15, t=20, b=15),
            height=320
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.markdown("#### 🎟️ Ticket Distribution")

        fig2 = px.pie(
            tickets_data,
            names="Type",
            values="Sales",
            hole=0.62,
            color_discrete_sequence=[
                "#6635A5", "#E5B64E", "#B58BDD"
            ]
        )

        fig2.update_layout(
            paper_bgcolor="white",
            font_color="#55456A",
            margin=dict(l=5, r=5, t=20, b=5),
            height=320,
            legend=dict(orientation="h", y=-0.12)
        )

        st.plotly_chart(fig2, use_container_width=True)

    st.markdown('<div class="section-title">🎢 Featured Attractions</div>',
                unsafe_allow_html=True)

    attraction_cols = st.columns(4)

    for col, item in zip(attraction_cols, attractions):
        with col:
            status_color = "#27865C" if item["status"] == "Open" else "#D17B38"

            st.markdown(f"""
            <div class="info-card">
                <div style="font-size:35px;">{item['icon']}</div>
                <h4 style="color:#39234F;margin:10px 0;">
                    {item['name']}
                </h4>
                <p style="color:#887B96;font-size:12px;">
                    {item['category']}
                </p>
                <b style="color:#6635A5;">${item['price']}</b>
                <p style="color:{status_color};font-size:12px;">
                    ● {item['status']}
                </p>
            </div>
            """, unsafe_allow_html=True)

# ---------- VISITORS ----------
elif "Visitors" in page:
    st.markdown("## 👥 Visitor Management")

    st.info("Visitor records will be connected to the original Visitor class.")

    search = st.text_input("Search visitors", placeholder="Enter visitor name...")

    demo_visitors = pd.DataFrame([
        ["V001", "Ahmed", 22, "Gold", 150],
        ["V002", "Sara", 20, "Silver", 80],
        ["V003", "Omar", 25, "Basic", 20]
    ], columns=["ID", "Name", "Age", "Membership", "Points"])

    if search:
        demo_visitors = demo_visitors[
            demo_visitors["Name"].str.contains(search, case=False)
        ]

    st.dataframe(demo_visitors, use_container_width=True, hide_index=True)

    with st.expander("➕ Register New Visitor"):
        with st.form("visitor_form"):
            name = st.text_input("Full Name")
            age = st.number_input("Age", min_value=1, max_value=100, value=20)
            email = st.text_input("Email")
            submitted = st.form_submit_button("Register Visitor")

            if submitted:
                st.success(f"Visitor {name} submitted! Database integration comes next.")

# ---------- TICKETS ----------
elif "Tickets" in page:
    st.markdown("## 🎟️ Ticket Center")

    ticket_cols = st.columns(3)

    for col, name, price, icon in zip(
        ticket_cols,
        ["Standard", "VIP", "Family"],
        [30, 77, 115],
        ["🎫", "⭐", "👨‍👩‍👧‍👦"]
    ):
        with col:
            st.markdown(f"""
            <div class="info-card" style="text-align:center;">
                <div style="font-size:40px;">{icon}</div>
                <h3 style="color:#542A8C;">{name}</h3>
                <h2 style="color:#D6A33E;">${price}</h2>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("### Purchase a Ticket")

    with st.form("ticket_form"):
        visitor = st.text_input("Visitor ID")
        ticket_type = st.selectbox("Ticket Type", ["Standard", "VIP", "Family"])
        buy = st.form_submit_button("🎟️ Purchase Ticket")

        if buy:
            st.success(f"{ticket_type} ticket request received for {visitor}.")

# ---------- ATTRACTIONS ----------
elif "Attractions" in page:
    st.markdown("## 🎢 Attraction Management")

    for item in attractions:
        with st.container(border=True):
            c1, c2, c3 = st.columns([2, 1, 1])
            c1.markdown(f"### {item['icon']} {item['name']}")
            c2.write(f"**Price:** ${item['price']}")
            c3.write(f"**Status:** {item['status']}")

# ---------- BOOKINGS ----------
elif "Bookings" in page:
    st.markdown("## 📅 Booking Center")

    with st.form("booking_form"):
        visitor_id = st.text_input("Visitor ID")
        ride = st.selectbox(
            "Choose Attraction",
            [item["name"] for item in attractions]
        )
        booking_date = st.date_input("Booking Date")
        submitted = st.form_submit_button("Confirm Booking")

        if submitted:
            st.success(f"Booking request received for {ride}.")

# ---------- STAFF ----------
elif "Staff" in page:
    st.markdown("## 👨‍💼 Staff Management")
    st.info("This section will connect to your original Staff class.")
    st.metric("Staff Members", 1)

# ---------- ANALYTICS ----------
elif "Analytics" in page:
    st.markdown("## 📊 Advanced Analytics")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("### Weekly Visitors")
        fig = px.bar(
            visitors_data,
            x="Day",
            y="Visitors",
            color="Visitors",
            color_continuous_scale=["#D9C6F0", "#542A8C"]
        )
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.markdown("### Ticket Sales")
        fig = px.pie(
            tickets_data,
            names="Type",
            values="Sales",
            hole=0.5
        )
        st.plotly_chart(fig, use_container_width=True)

st.markdown("""
<div style="text-align:center;padding:30px;color:#9889A8;font-size:12px;">
    🎡 DREAMWORLD · Virtual Theme Park Management System<br>
    Where Every Adventure Begins!
</div>
""", unsafe_allow_html=True)
# PARK REPORTS
st.markdown("---")
st.subheader("📊 DREAMWORLD PARK REPORT")

if st.button("Generate Park Report"):
    try:
        park_manager = ParkManager()
        report = ParkReports(park_manager)
        report.display_report()
    except Exception as e:
        st.error(f"Report Error: {e}")
# ==============================
# DREAMWORLD 3D VIRTUAL WORLD
# ==============================

import streamlit.components.v1 as components

st.markdown("""
<style>
.virtual-title {
    background: linear-gradient(120deg, #26004d, #7b2ff7, #ff4ecd);
    padding: 35px;
    border-radius: 25px;
    text-align: center;
    color: white;
    box-shadow: 0 10px 35px #7b2ff755;
}
.virtual-title h1 {
    font-size: 42px;
    font-weight: 900;
}
</style>

<div class="virtual-title">
    <h1>🎡 DREAMWORLD 3D</h1>
    <h3>Enter Your Virtual Theme Park</h3>
    <p>Explore the magic. Discover the adventure.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("## 🌈 Explore Your Virtual Park")

components.html("""
<!DOCTYPE html>
<html>
<head>
<style>
body {
    margin: 0;
    background: linear-gradient(135deg, #16002e, #35006b);
    font-family: Arial;
    color: white;
}
.scene {
    height: 480px;
    position: relative;
    overflow: hidden;
    border-radius: 22px;
    background: linear-gradient(#180044, #6425a8);
    perspective: 900px;
}
.stars {
    position: absolute;
    inset: 0;
    background-image:
      radial-gradient(white 1px, transparent 1px);
    background-size: 35px 35px;
    opacity: .6;
}
.ground {
    position: absolute;
    width: 120%;
    height: 260px;
    left: -10%;
    bottom: -90px;
    background: linear-gradient(90deg, #32105f, #a02be8, #32105f);
    transform: rotateX(58deg);
    border-top: 5px solid #ffb3ff;
}
.ride {
    position: absolute;
    font-size: 85px;
    filter: drop-shadow(0 0 15px #ff4ecd);
    animation: float 3s ease-in-out infinite;
}
.r1 {left: 12%; top: 100px;}
.r2 {left: 43%; top: 65px; animation-delay: .5s;}
.r3 {right: 12%; top: 115px; animation-delay: 1s;}
.label {
    position: absolute;
    bottom: 20px;
    left: 0;
    right: 0;
    text-align: center;
    font-size: 22px;
    font-weight: bold;
    text-shadow: 0 0 12px #ff4ecd;
}
@keyframes float {
    0%,100% {transform: translateY(0) rotateY(0deg);}
    50% {transform: translateY(-18px) rotateY(12deg);}
}
</style>
</head>
<body>
<div class="scene">
    <div class="stars"></div>
    <div class="ground"></div>
    <div class="ride r1">🎡</div>
    <div class="ride r2">🎢</div>
    <div class="ride r3">🎠</div>
    <div class="label">✨ WELCOME TO DREAMWORLD ✨</div>
</div>
</body>
</html>
""", height=500)

st.markdown("### 🎟️ Choose Your Adventure")

c1, c2, c3 = st.columns(3)

with c1:
    st.button("🎡 Ferris Wheel", use_container_width=True)