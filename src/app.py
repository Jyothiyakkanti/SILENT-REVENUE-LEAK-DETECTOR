import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Silent Revenue Leak Detector",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "role" not in st.session_state:
    st.session_state.role = None


# ---------------- LOGIN PAGE ----------------
def login_page():
    st.title("🔐 Login – Silent Revenue Leak Detector")
    st.write("Internal analytics dashboard for business teams.")

    role = st.selectbox(
        "Select Role",
        ["Analyst", "Manager", "Ops Team"]
    )

    if st.button("Login"):
        st.session_state.logged_in = True
        st.session_state.role = role
        st.rerun()


# ---------------- DASHBOARD ----------------
def dashboard():
    # Sidebar info
    st.sidebar.success(f"Logged in as: {st.session_state.role}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.role = None
        st.rerun()

    # Header
    st.title("💸 Silent Revenue Leak Detector")
    st.subheader("Real-time Revenue Leakage Analytics Dashboard")

    # -------- LOAD DATA --------
    transactions = pd.read_csv("data/transactions.csv")
    behavior = pd.read_csv("data/user_behavior.csv")
    users = pd.read_csv("data/users.csv")

    merged = transactions.merge(users, on="user_id")

    # -------- FILTERS --------
    st.sidebar.header("🔎 Filters")

    user_type_filter = st.sidebar.selectbox(
        "User Type",
        ["All"] + sorted(users["user_type"].unique())
    )

    device_filter = st.sidebar.selectbox(
        "Device",
        ["All"] + sorted(users["device"].unique())
    )

    city_filter = st.sidebar.selectbox(
        "City",
        ["All"] + sorted(users["city"].unique())
    )

    st.sidebar.header("📅 Date Range")

    start_date = st.sidebar.date_input(
        "Start Date",
        pd.to_datetime(transactions["order_date"]).min()
    )

    end_date = st.sidebar.date_input(
        "End Date",
        pd.to_datetime(transactions["order_date"]).max()
    )

    # -------- APPLY FILTERS --------
    filtered_data = merged.copy()

    if user_type_filter != "All":
        filtered_data = filtered_data[filtered_data["user_type"] == user_type_filter]

    if device_filter != "All":
        filtered_data = filtered_data[filtered_data["device"] == device_filter]

    if city_filter != "All":
        filtered_data = filtered_data[filtered_data["city"] == city_filter]

    filtered_data = filtered_data[
        (pd.to_datetime(filtered_data["order_date"]) >= pd.to_datetime(start_date)) &
        (pd.to_datetime(filtered_data["order_date"]) <= pd.to_datetime(end_date))
    ]

    if filtered_data.empty:
        st.warning("No data available for selected filters.")
        return

    # -------- METRICS --------
    total_orders = len(filtered_data)
    failed_orders = len(filtered_data[filtered_data["payment_status"] == "Failed"])
    failure_rate = (failed_orders / total_orders) * 100

    lost_revenue = filtered_data[
        filtered_data["payment_status"] == "Failed"
    ]["order_value"].sum()

    filtered_user_ids = set(filtered_data["user_id"])

    checkout_users = set(
        behavior[
            (behavior["event"] == "checkout") &
            (behavior["user_id"].isin(filtered_user_ids))
        ]["user_id"]
    )

    purchased_users = set(
        behavior[
            (behavior["event"] == "purchase") &
            (behavior["user_id"].isin(filtered_user_ids))
        ]["user_id"]
    )

    abandoned_users = checkout_users - purchased_users
    abandonment_rate = (len(abandoned_users) / len(checkout_users)) * 100 if checkout_users else 0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Orders", total_orders)
    col2.metric("Payment Failure Rate", f"{failure_rate:.2f}%")
    col3.metric("Revenue Lost", f"₹ {lost_revenue:,.0f}")
    col4.metric("Cart Abandonment Rate", f"{abandonment_rate:.2f}%")

    # -------- BUSINESS INSIGHTS --------
    st.divider()
    st.subheader("🧠 Key Business Insights")

    if failure_rate > 20:
        st.error("🚨 High payment failure rate detected.")
    elif abandonment_rate > 30:
        st.warning("⚠️ Significant cart abandonment observed.")
    else:
        st.success("✅ System operating within healthy limits.")

    # -------- RECOMMENDED ACTIONS (HIGHLIGHT FEATURE) --------
    st.divider()
    st.subheader("🛠 Recommended Actions")

    if failure_rate > 15:
        st.write("• Investigate payment gateway failures")
        st.write("• Enable automatic retry for failed payments")

    if abandonment_rate > 30:
        st.write("• Simplify checkout flow")
        st.write("• Offer limited-time discounts to reduce drop-offs")

    if failure_rate <= 15 and abandonment_rate <= 30:
        st.write("• No immediate action required. Continue monitoring.")

    # -------- COST OF INACTION (VERY IMPRESSIVE) --------
    st.divider()
    st.subheader("💰 Cost of Inaction")

    estimated_monthly_loss = lost_revenue * 4
    st.metric(
        "Estimated Monthly Revenue Loss (if unresolved)",
        f"₹ {estimated_monthly_loss:,.0f}"
    )

    # -------- ROLE CONTEXT --------
    if st.session_state.role == "Manager":
        st.info("Manager View: Revenue risk & financial impact summary.")
    elif st.session_state.role == "Ops Team":
        st.info("Ops View: Operational failures & recovery focus.")
    else:
        st.info("Analyst View: Detailed segmentation & trend analysis.")

    # -------- TABLE --------
    st.divider()
    st.subheader("🔍 Failed Transactions")

    st.dataframe(
        filtered_data[filtered_data["payment_status"] == "Failed"]
        [["order_id", "user_id", "order_value", "device", "city"]]
    )

    # -------- CHARTS --------
    st.divider()
    st.subheader("📊 Failure Rate by User Type")
    st.bar_chart(
        filtered_data.groupby("user_type")["payment_status"]
        .apply(lambda x: (x == "Failed").mean() * 100)
    )

    st.subheader("📱 Failure Rate by Device")
    st.bar_chart(
        filtered_data.groupby("device")["payment_status"]
        .apply(lambda x: (x == "Failed").mean() * 100)
    )

    st.subheader("🌍 Revenue Loss by City")
    st.bar_chart(
        filtered_data[filtered_data["payment_status"] == "Failed"]
        .groupby("city")["order_value"].sum()
    )

    # -------- EXPORT --------
    st.divider()
    st.subheader("📥 Export Report")

    st.download_button(
        "Download Filtered Revenue Report",
        filtered_data.to_csv(index=False),
        file_name="silent_revenue_leak_report.csv",
        mime="text/csv"
    )


# ---------------- APP FLOW ----------------
if st.session_state.logged_in:
    dashboard()
else:
    login_page()
