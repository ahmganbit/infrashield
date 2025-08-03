import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
import os
import time

# Page configuration
st.set_page_config(
    page_title="InfraShield Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Configuration
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

# Session state initialization
if "access_token" not in st.session_state:
    st.session_state.access_token = None
if "user_info" not in st.session_state:
    st.session_state.user_info = None

def make_api_request(endpoint, method="GET", data=None, params=None):
    """Make authenticated API request"""
    headers = {}
    if st.session_state.access_token:
        headers["Authorization"] = f"Bearer {st.session_state.access_token}"
    
    url = f"{API_BASE_URL}{endpoint}"
    
    try:
        if method == "GET":
            response = requests.get(url, headers=headers, params=params)
        elif method == "POST":
            headers["Content-Type"] = "application/json"
            response = requests.post(url, headers=headers, json=data)
        else:
            st.error(f"Unsupported HTTP method: {method}")
            return None
        
        if response.status_code == 401:
            st.session_state.access_token = None
            st.session_state.user_info = None
            st.error("Session expired. Please login again.")
            st.rerun()
        
        return response
    except requests.exceptions.RequestException as e:
        st.error(f"API request failed: {str(e)}")
        return None

def login_user(username, password):
    """Authenticate user"""
    data = {"username": username, "password": password}
    response = requests.post(f"{API_BASE_URL}/token", data=data)
    
    if response.status_code == 200:
        token_data = response.json()
        st.session_state.access_token = token_data["access_token"]
        
        # Get user info
        user_response = make_api_request("/users/me")
        if user_response and user_response.status_code == 200:
            st.session_state.user_info = user_response.json()
            return True
    
    return False

def logout_user():
    """Logout user"""
    st.session_state.access_token = None
    st.session_state.user_info = None
    st.rerun()

def render_login_page():
    """Render login page"""
    st.title("🛡️ InfraShield Login")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("### Welcome to InfraShield")
        st.markdown("Infrastructure monitoring and payment processing platform")
        
        with st.form("login_form"):
            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            submit_button = st.form_submit_button("Login", use_container_width=True)
            
            if submit_button:
                if username and password:
                    with st.spinner("Authenticating..."):
                        if login_user(username, password):
                            st.success("Login successful!")
                            st.rerun()
                        else:
                            st.error("Invalid username or password")
                else:
                    st.error("Please enter both username and password")
        
        st.markdown("---")
        st.markdown("**Demo Credentials:**")
        st.markdown("Username: `admin`")
        st.markdown("Password: `admin123`")

def render_sidebar():
    """Render sidebar navigation"""
    with st.sidebar:
        st.title("🛡️ InfraShield")
        
        if st.session_state.user_info:
            st.markdown(f"**Welcome, {st.session_state.user_info['username']}!**")
            st.markdown(f"Email: {st.session_state.user_info['email']}")
            
            if st.button("Logout", use_container_width=True):
                logout_user()
            
            st.markdown("---")
            
            # Navigation
            page = st.selectbox(
                "Navigate to:",
                ["Dashboard", "Infrastructure Monitoring", "Payment Processing", "History", "Settings"]
            )
            
            return page
        
        return None

def render_dashboard():
    """Render main dashboard"""
    st.title("📊 Dashboard Overview")
    
    # Get recent monitoring data
    monitoring_response = make_api_request("/monitor/history", params={"limit": 10})
    payment_response = make_api_request("/payments/history", params={"limit": 10})
    
    # Metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Monitors", "5", "2")
    
    with col2:
        st.metric("Online Services", "4", "1")
    
    with col3:
        st.metric("Avg Response Time", "245ms", "-12ms")
    
    with col4:
        st.metric("Total Payments", "12", "3")
    
    st.markdown("---")
    
    # Charts row
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Monitoring Status")
        if monitoring_response and monitoring_response.status_code == 200:
            monitoring_data = monitoring_response.json()
            if monitoring_data:
                df = pd.DataFrame(monitoring_data)
                status_counts = df['status'].value_counts()
                
                fig = px.pie(
                    values=status_counts.values,
                    names=status_counts.index,
                    title="Service Status Distribution"
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No monitoring data available")
        else:
            st.error("Failed to load monitoring data")
    
    with col2:
        st.subheader("💳 Payment Status")
        if payment_response and payment_response.status_code == 200:
            payment_data = payment_response.json()
            if payment_data:
                df = pd.DataFrame(payment_data)
                status_counts = df['status'].value_counts()
                
                fig = px.bar(
                    x=status_counts.index,
                    y=status_counts.values,
                    title="Payment Status Distribution"
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No payment data available")
        else:
            st.error("Failed to load payment data")
    
    # Recent activity
    st.subheader("🕒 Recent Activity")
    
    tab1, tab2 = st.tabs(["Recent Monitors", "Recent Payments"])
    
    with tab1:
        if monitoring_response and monitoring_response.status_code == 200:
            monitoring_data = monitoring_response.json()
            if monitoring_data:
                df = pd.DataFrame(monitoring_data)
                df['timestamp'] = pd.to_datetime(df['timestamp'])
                st.dataframe(
                    df[['target', 'status', 'response_time', 'timestamp']],
                    use_container_width=True
                )
            else:
                st.info("No recent monitoring activity")
        else:
            st.error("Failed to load monitoring data")
    
    with tab2:
        if payment_response and payment_response.status_code == 200:
            payment_data = payment_response.json()
            if payment_data:
                df = pd.DataFrame(payment_data)
                df['created_at'] = pd.to_datetime(df['created_at'])
                st.dataframe(
                    df[['payment_id', 'gateway', 'amount', 'currency', 'status', 'created_at']],
                    use_container_width=True
                )
            else:
                st.info("No recent payment activity")
        else:
            st.error("Failed to load payment data")

def render_monitoring_page():
    """Render infrastructure monitoring page"""
    st.title("🔍 Infrastructure Monitoring")
    
    # Monitor new target
    st.subheader("Monitor New Target")
    
    col1, col2, col3 = st.columns([3, 1, 1])
    
    with col1:
        target = st.text_input(
            "Target URL or IP",
            placeholder="https://example.com or 8.8.8.8",
            help="Enter a URL (http/https) or IP address to monitor"
        )
    
    with col2:
        timeout = st.number_input("Timeout (seconds)", min_value=1, max_value=30, value=5)
    
    with col3:
        st.markdown("<br>", unsafe_allow_html=True)  # Spacing
        if st.button("Monitor Now", use_container_width=True):
            if target:
                with st.spinner("Monitoring target..."):
                    data = {"target": target, "timeout": timeout}
                    response = make_api_request("/monitor", method="POST", data=data)
                    
                    if response and response.status_code == 200:
                        result = response.json()
                        
                        # Display result
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            status_color = {
                                "online": "🟢",
                                "warning": "🟡",
                                "offline": "🔴",
                                "error": "⚫"
                            }.get(result["status"], "⚪")
                            st.metric("Status", f"{status_color} {result['status'].title()}")
                        
                        with col2:
                            if result["response_time"]:
                                st.metric("Response Time", f"{result['response_time']:.2f}s")
                            else:
                                st.metric("Response Time", "N/A")
                        
                        with col3:
                            st.metric("Target", result["target"])
                        
                        # Show details
                        if result.get("details"):
                            st.subheader("Details")
                            st.json(result["details"])
                    else:
                        st.error("Failed to monitor target")
            else:
                st.error("Please enter a target to monitor")
    
    st.markdown("---")
    
    # Monitoring history
    st.subheader("📊 Monitoring History")
    
    # Filters
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        filter_target = st.text_input("Filter by target (optional)")
    
    with col2:
        limit = st.number_input("Number of records", min_value=10, max_value=1000, value=100)
    
    with col3:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Refresh", use_container_width=True):
            st.rerun()
    
    # Get monitoring history
    params = {"limit": limit}
    if filter_target:
        params["target"] = filter_target
    
    response = make_api_request("/monitor/history", params=params)
    
    if response and response.status_code == 200:
        data = response.json()
        if data:
            df = pd.DataFrame(data)
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            
            # Display data
            st.dataframe(
                df[['target', 'status', 'response_time', 'timestamp']],
                use_container_width=True
            )
            
            # Response time chart
            if len(df) > 1:
                st.subheader("📈 Response Time Trend")
                fig = px.line(
                    df,
                    x='timestamp',
                    y='response_time',
                    color='target',
                    title="Response Time Over Time"
                )
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No monitoring history available")
    else:
        st.error("Failed to load monitoring history")

def render_payment_page():
    """Render payment processing page"""
    st.title("💳 Payment Processing")
    
    # Payment form
    st.subheader("Process New Payment")
    
    with st.form("payment_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            gateway = st.selectbox(
                "Payment Gateway",
                ["nowpayments", "flutterwave"],
                help="Choose payment gateway"
            )
            
            amount = st.number_input(
                "Amount",
                min_value=0.01,
                value=10.00,
                step=0.01,
                format="%.2f"
            )
            
            currency = st.selectbox(
                "Currency",
                ["USD", "EUR", "GBP", "NGN", "KES", "GHS"],
                help="Select currency"
            )
        
        with col2:
            email = st.text_input(
                "Customer Email",
                value=st.session_state.user_info.get("email", "") if st.session_state.user_info else "",
                help="Customer email address"
            )
            
            if gateway == "nowpayments":
                cryptocurrency = st.selectbox(
                    "Cryptocurrency",
                    ["BTC", "ETH", "LTC", "XRP", "ADA", "DOT"],
                    help="Select cryptocurrency for payment"
                )
            else:
                payment_options = st.text_input(
                    "Payment Options",
                    value="card,banktransfer,ussd",
                    help="Comma-separated payment options"
                )
                
                customer_name = st.text_input(
                    "Customer Name",
                    help="Customer full name"
                )
        
        submit_payment = st.form_submit_button("Process Payment", use_container_width=True)
        
        if submit_payment:
            if email and amount > 0:
                with st.spinner("Processing payment..."):
                    payment_method = {
                        "id": f"pm_{int(time.time())}",
                        "email": email
                    }
                    
                    if gateway == "nowpayments":
                        payment_method["cryptocurrency"] = cryptocurrency
                    else:
                        payment_method["payment_options"] = payment_options
                        payment_method["name"] = customer_name or "Customer"
                    
                    data = {
                        "gateway": gateway,
                        "amount": amount,
                        "currency": currency,
                        "payment_method": payment_method
                    }
                    
                    response = make_api_request("/payments/process", method="POST", data=data)
                    
                    if response and response.status_code == 200:
                        result = response.json()
                        
                        st.success("Payment created successfully!")
                        
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            st.metric("Payment ID", result["payment_id"])
                        
                        with col2:
                            st.metric("Status", result["status"].title())
                        
                        with col3:
                            st.metric("Amount", f"{result['amount']} {result['currency']}")
                        
                        if result.get("payment_url"):
                            st.markdown(f"**Payment URL:** [Click here to pay]({result['payment_url']})")
                    else:
                        st.error("Failed to process payment")
            else:
                st.error("Please fill in all required fields")
    
    st.markdown("---")
    
    # Payment history
    st.subheader("📊 Payment History")
    
    response = make_api_request("/payments/history", params={"limit": 50})
    
    if response and response.status_code == 200:
        data = response.json()
        if data:
            df = pd.DataFrame(data)
            df['created_at'] = pd.to_datetime(df['created_at'])
            
            st.dataframe(
                df[['payment_id', 'gateway', 'amount', 'currency', 'status', 'created_at']],
                use_container_width=True
            )
            
            # Payment analytics
            col1, col2 = st.columns(2)
            
            with col1:
                gateway_counts = df['gateway'].value_counts()
                fig = px.pie(
                    values=gateway_counts.values,
                    names=gateway_counts.index,
                    title="Payments by Gateway"
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                currency_amounts = df.groupby('currency')['amount'].sum()
                fig = px.bar(
                    x=currency_amounts.index,
                    y=currency_amounts.values,
                    title="Total Amount by Currency"
                )
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No payment history available")
    else:
        st.error("Failed to load payment history")

def render_history_page():
    """Render history page"""
    st.title("📜 Activity History")
    
    tab1, tab2 = st.tabs(["Monitoring History", "Payment History"])
    
    with tab1:
        st.subheader("🔍 Monitoring History")
        
        # Filters
        col1, col2, col3 = st.columns(3)
        
        with col1:
            target_filter = st.text_input("Filter by target")
        
        with col2:
            status_filter = st.selectbox("Filter by status", ["All", "online", "warning", "offline", "error"])
        
        with col3:
            limit = st.number_input("Records to show", min_value=10, max_value=1000, value=100)
        
        params = {"limit": limit}
        if target_filter:
            params["target"] = target_filter
        
        response = make_api_request("/monitor/history", params=params)
        
        if response and response.status_code == 200:
            data = response.json()
            if data:
                df = pd.DataFrame(data)
                df['timestamp'] = pd.to_datetime(df['timestamp'])
                
                # Apply status filter
                if status_filter != "All":
                    df = df[df['status'] == status_filter]
                
                st.dataframe(df, use_container_width=True)
                
                # Download button
                csv = df.to_csv(index=False)
                st.download_button(
                    label="Download CSV",
                    data=csv,
                    file_name=f"monitoring_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv"
                )
            else:
                st.info("No monitoring history available")
        else:
            st.error("Failed to load monitoring history")
    
    with tab2:
        st.subheader("💳 Payment History")
        
        response = make_api_request("/payments/history", params={"limit": 100})
        
        if response and response.status_code == 200:
            data = response.json()
            if data:
                df = pd.DataFrame(data)
                df['created_at'] = pd.to_datetime(df['created_at'])
                
                st.dataframe(df, use_container_width=True)
                
                # Download button
                csv = df.to_csv(index=False)
                st.download_button(
                    label="Download CSV",
                    data=csv,
                    file_name=f"payment_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv"
                )
            else:
                st.info("No payment history available")
        else:
            st.error("Failed to load payment history")

def render_settings_page():
    """Render settings page"""
    st.title("⚙️ Settings")
    
    st.subheader("🔧 API Configuration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.text_input("API Base URL", value=API_BASE_URL, disabled=True)
        st.text_input("Current User", value=st.session_state.user_info.get("username", ""), disabled=True)
    
    with col2:
        st.text_input("User Email", value=st.session_state.user_info.get("email", ""), disabled=True)
        st.text_input("User ID", value=str(st.session_state.user_info.get("id", "")), disabled=True)
    
    st.markdown("---")
    
    st.subheader("🔐 Security")
    
    if st.button("Logout from all devices"):
        logout_user()
    
    st.markdown("---")
    
    st.subheader("ℹ️ About")
    
    st.markdown("""
    **InfraShield Dashboard v1.0.0**
    
    A comprehensive platform for infrastructure monitoring and payment processing.
    
    **Features:**
    - Real-time infrastructure monitoring
    - Multi-gateway payment processing
    - Comprehensive analytics and reporting
    - Secure authentication and authorization
    
    **Support:**
    - Documentation: [docs.infrashield.com](https://docs.infrashield.com)
    - Support: support@infrashield.com
    - GitHub: [github.com/infrashield](https://github.com/infrashield)
    """)

def main():
    """Main application"""
    # Check if user is logged in
    if not st.session_state.access_token:
        render_login_page()
        return
    
    # Render sidebar and get selected page
    page = render_sidebar()
    
    if not page:
        return
    
    # Render selected page
    if page == "Dashboard":
        render_dashboard()
    elif page == "Infrastructure Monitoring":
        render_monitoring_page()
    elif page == "Payment Processing":
        render_payment_page()
    elif page == "History":
        render_history_page()
    elif page == "Settings":
        render_settings_page()

if __name__ == "__main__":
    main()

