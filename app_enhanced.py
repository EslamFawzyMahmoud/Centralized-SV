import streamlit as st
import json
from pathlib import Path
import streamlit.components.v1 as components

# ============================================================================
# 1. PAGE CONFIGURATION & STYLING
# ============================================================================

st.set_page_config(
    page_title="Centralized Service Disk Dashboards Hub",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Professional Dark Theme CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        color: #e2e8f0;
    }

    footer { visibility: hidden; height: 0px; padding: 0px; }
    div[data-testid="stFooter"] { display: none; }
    
    header[data-testid="stHeader"] { display: none !important; }
    
    .stAppDeployButton, div[data-testid="stToolbar"], #MainMenu { display: none !important; }

    .block-container {
        padding: 2rem 3rem 1rem 3rem !important;
        max-width: 100% !important;
    }

    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    ::-webkit-scrollbar-track {
        background: #1e293b;
    }
    ::-webkit-scrollbar-thumb {
        background: #475569;
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: #64748b;
    }

    /* Main Title */
    .main-title {
        background: linear-gradient(90deg, #60a5fa, #a78bfa, #f472b6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 42px;
        font-weight: 800;
        margin-top: 20px;
        margin-bottom: 8px;
        letter-spacing: -0.5px;
    }

    .welcome-text {
        color: #94a3b8;
        font-size: 18px;
        font-weight: 400;
        margin-bottom: 30px;
    }

    /* Cards */
    .card {
        background: rgba(30, 41, 59, 0.7);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
    }

    .card:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.2), 0 4px 6px -2px rgba(0, 0, 0, 0.1);
        border-color: rgba(255, 255, 255, 0.15);
    }

    .metric-card {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.1), rgba(139, 92, 246, 0.1));
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 16px;
        padding: 24px;
        text-align: center;
        transition: all 0.3s ease;
    }

    .metric-card:hover {
        transform: scale(1.02);
        border-color: rgba(99, 102, 241, 0.4);
    }

    .metric-value {
        font-size: 36px;
        font-weight: 800;
        background: linear-gradient(90deg, #60a5fa, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .metric-label {
        color: #94a3b8;
        font-size: 14px;
        font-weight: 500;
        margin-top: 8px;
    }

    /* Tabs - Custom Styling */
    div[data-baseweb="tab-list"] {
        background-color: rgba(30, 41, 59, 0.8) !important;
        padding: 8px !important;
        border-radius: 16px !important;
        gap: 8px !important;
        border: 1px solid rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(10px);
    }

    button[data-baseweb="tab"] {
        font-size: 14px !important;
        font-weight: 600 !important;
        border-radius: 12px !important;
        padding: 10px 24px !important;
        color: #94a3b8 !important;
        background-color: transparent !important;
        border: none !important;
        transition: all 0.2s ease !important;
    }

    button[data-baseweb="tab"]:hover {
        background-color: rgba(255, 255, 255, 0.05) !important;
        color: #e2e8f0 !important;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        background: linear-gradient(135deg, #3b82f6, #8b5cf6) !important;
        color: white !important;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
    }

    /* Buttons */
    .stButton > button {
        border-radius: 12px;
        font-weight: 600;
        padding: 10px 24px;
        transition: all 0.3s ease;
        border: none;
    }

    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #3b82f6, #8b5cf6) !important;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
    }

    .stButton > button[kind="primary"]:hover {
        transform: translateY(-1px);
        box-shadow: 0 6px 20px rgba(59, 130, 246, 0.4);
    }

    .stButton > button[kind="secondary"] {
        background: rgba(239, 68, 68, 0.1) !important;
        color: #ef4444 !important;
        border: 1px solid rgba(239, 68, 68, 0.3) !important;
    }

    .stButton > button[kind="secondary"]:hover {
        background: rgba(239, 68, 68, 0.2) !important;
    }

    /* Selectbox */
    div[data-testid="stSelectbox"] {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.15), rgba(139, 92, 246, 0.15));
        border-radius: 16px;
        padding: 20px;
        border: 1px solid rgba(99, 102, 241, 0.2);
    }

    div[data-testid="stSelectbox"] label p {
        font-size: 22px !important;
        font-weight: 700 !important;
        color: #e2e8f0 !important;
    }

    /* Input Fields */
    .stTextInput > div > div > input, .stTextInput > div > div > input:focus {
        background-color: rgba(30, 41, 59, 0.8) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        color: #e2e8f0 !important;
        padding: 12px 16px !important;
    }

    .stTextInput > div > div > input:focus {
        border-color: #3b82f6 !important;
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
    }

    /* Multiselect */
    div[data-baseweb="select"] > div {
        background-color: rgba(30, 41, 59, 0.8) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
    }

    /* Radio Buttons */
    .stRadio > div {
        background: rgba(30, 41, 59, 0.5);
        padding: 16px;
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.08);
    }

    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(30, 41, 59, 0.5);
        border-radius: 12px;
        padding: 16px 20px;
        font-weight: 600;
        border: 1px solid rgba(255, 255, 255, 0.08);
    }

    .streamlit-expanderContent {
        background: rgba(15, 23, 42, 0.5);
        border-radius: 0 0 12px 12px;
        padding: 20px;
    }

    /* Alerts */
    .stAlert {
        border-radius: 12px;
        border: none;
        padding: 16px 20px;
    }

    .stAlert[data-baseweb="notification"] {
        background: rgba(30, 41, 59, 0.9) !important;
    }

    /* Divider */
    .stDivider > div > hr {
        border-color: rgba(255, 255, 255, 0.08);
    }

    /* Iframe */
    iframe { 
        border-radius: 16px !important; 
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    }

    /* Login Card */
    .login-card {
        background: rgba(30, 41, 59, 0.8);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 24px;
        padding: 48px;
        max-width: 480px;
        margin: 0 auto;
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
    }

    .login-title {
        font-size: 32px;
        font-weight: 800;
        text-align: center;
        margin-bottom: 8px;
        background: linear-gradient(90deg, #60a5fa, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .login-subtitle {
        text-align: center;
        color: #64748b;
        margin-bottom: 32px;
        font-size: 14px;
    }

    /* User Card in List */
    .user-card {
        background: rgba(30, 41, 59, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 16px;
        padding: 20px;
        margin-bottom: 12px;
        transition: all 0.3s ease;
        border-left: 4px solid #3b82f6;
    }

    .user-card:hover {
        background: rgba(30, 41, 59, 0.8);
        transform: translateX(4px);
        border-left-color: #8b5cf6;
    }

    .user-name {
        font-size: 18px;
        font-weight: 700;
        color: #f1f5f9;
        margin-bottom: 8px;
    }

    .user-meta {
        font-size: 13px;
        color: #64748b;
        line-height: 1.6;
    }

    .user-meta span {
        color: #94a3b8;
        font-weight: 500;
    }

    /* Dashboard Badge */
    .dashboard-badge {
        display: inline-block;
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.15), rgba(139, 92, 246, 0.15));
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 20px;
        padding: 4px 12px;
        font-size: 12px;
        font-weight: 500;
        color: #a5b4fc;
        margin: 2px;
    }

    /* Team Badge */
    .team-badge {
        display: inline-block;
        background: rgba(16, 185, 129, 0.1);
        border: 1px solid rgba(16, 185, 129, 0.2);
        border-radius: 20px;
        padding: 4px 12px;
        font-size: 12px;
        font-weight: 500;
        color: #6ee7b7;
        margin: 2px;
    }

    /* Admin Panel Header */
    .admin-header {
        text-align: center;
        padding: 20px 0 30px 0;
    }

    .admin-title {
        font-size: 36px;
        font-weight: 800;
        background: linear-gradient(90deg, #60a5fa, #a78bfa, #f472b6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    /* Section Title */
    .section-title {
        font-size: 24px;
        font-weight: 700;
        color: #f1f5f9;
        margin-bottom: 20px;
        display: flex;
        align-items: center;
        gap: 12px;
    }

    /* Number Input */
    .stNumberInput > div > div > input {
        background-color: rgba(30, 41, 59, 0.8) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        color: #e2e8f0 !important;
    }

    /* Caption */
    .stCaption {
        color: #64748b !important;
    }

    /* Warning Box */
    .warning-box {
        background: linear-gradient(135deg, rgba(234, 179, 8, 0.1), rgba(234, 179, 8, 0.05));
        border: 1px solid rgba(234, 179, 8, 0.3);
        border-radius: 12px;
        padding: 16px;
        color: #fbbf24;
    }

    /* Info Box */
    .info-box {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.1), rgba(59, 130, 246, 0.05));
        border: 1px solid rgba(59, 130, 246, 0.3);
        border-radius: 12px;
        padding: 16px;
        color: #93c5fd;
    }

    /* Success animation */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .animate-in {
        animation: fadeIn 0.5s ease-out;
    }
    </style>
    """, unsafe_allow_html=True)

# ============================================================================
# 2. DATA LOADING FUNCTIONS
# ============================================================================

def load_teams_config(file_path="teams_config.json"):
    """Load teams, dashboards, and links from external JSON config file"""
    try:
        if not Path(file_path).exists():
            st.error(f"❌ Configuration file '{file_path}' not found!")
            return None
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        st.error(f"Error loading teams config: {e}")
        return None

def load_users_data(file_path="users.json"):
    """Load user accounts from JSON file"""
    try:
        if not Path(file_path).exists():
            return {"admin": {"username": "admin", "password": "admin", "teams": [], "dashboards": []}, "users": []}
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        st.error(f"Error loading users data: {e}")
        return None

def save_users_data(data, file_path="users.json"):
    """Save user accounts to JSON file"""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        st.error(f"Error saving users data: {e}")
        return False

# ============================================================================
# 3. TEAMS & DASHBOARDS FUNCTIONS
# ============================================================================

def get_available_teams():
    """Get all team names from config"""
    config = load_teams_config()
    if config and "teams" in config:
        return [team["name"] for team in config["teams"]]
    return []

def get_team_dashboards(team_name):
    """Get all dashboards for a team from config"""
    config = load_teams_config()
    if config and "teams" in config:
        for team in config["teams"]:
            if team["name"] == team_name:
                return [dash["name"] for dash in team.get("dashboards", [])]
    return []

def get_dashboard_url(team_name, dashboard_name):
    """Get Power BI URL for a dashboard from config"""
    config = load_teams_config()
    if config and "teams" in config:
        for team in config["teams"]:
            if team["name"] == team_name:
                for dashboard in team.get("dashboards", []):
                    if dashboard["name"] == dashboard_name:
                        return dashboard["url"]
    return ""

def get_team_description(team_name):
    """Get team description from config"""
    config = load_teams_config()
    if config and "teams" in config:
        for team in config["teams"]:
            if team["name"] == team_name:
                return team.get("description", "No description")
    return ""

def get_all_dashboards_count():
    """Get total dashboards count"""
    config = load_teams_config()
    count = 0
    if config and "teams" in config:
        for team in config["teams"]:
            count += len(team.get("dashboards", []))
    return count

# ============================================================================
# 4. USER AUTHENTICATION & MANAGEMENT
# ============================================================================

def verify_credentials(username, password, users_data):
    """Verify user login credentials"""
    if not users_data:
        return False, None

    admin = users_data.get("admin", {})
    if admin.get("username") == username and admin.get("password") == password:
        return True, admin

    for user in users_data.get("users", []):
        if user.get("username") == username and user.get("password") == password:
            return True, user

    return False, None

def is_admin(username):
    """Check if user is admin"""
    data = load_users_data()
    if data:
        admin = data.get("admin", {})
        return admin.get("username") == username
    return False

# ============================================================================
# 5. DISPLAY FUNCTIONS
# ============================================================================

def display_report(url):
    """Display Power BI report in iframe using components"""
    if not url or url == "YOUR_URL_HERE" or url == "":
        st.markdown("""
            <div style="text-align: center; padding: 80px 20px; background: rgba(30,41,59,0.5); border-radius: 16px; border: 1px dashed rgba(255,255,255,0.1);">
                <div style="font-size: 48px; margin-bottom: 16px;">📊</div>
                <h3 style="color: #94a3b8; margin-bottom: 8px;">Dashboard Link Unavailable</h3>
                <p style="color: #64748b; font-size: 14px;">The Power BI URL for this dashboard has not been configured yet.</p>
            </div>
        """, unsafe_allow_html=True)
    else:
        sep = "&" if "?" in url else "?"
        full_url = f"{url}{sep}navContentPaneEnabled=true&pageView=fitToWidth"
        components.html(
            f'<iframe src="{full_url}" width="100%" height="800" style="border-radius:16px; border:1px solid rgba(255,255,255,0.1); box-shadow:0 8px 32px rgba(0,0,0,0.3);" allowFullScreen="true"></iframe>',
            height=800
        )

# ============================================================================
# 6. ADMIN PANEL
# ============================================================================

def show_admin_panel():
    st.markdown('<div class="admin-header"><div class="admin-title">⚙️ Admin Control Panel</div></div>', unsafe_allow_html=True)
    st.divider()

    tabs = st.tabs(["👤 Create User", "✏️ Edit User", "🗑️ Delete User", "📊 Users List", "🏢 Manage Teams", "⚙️ Settings"])

    # TAB 1: Create User
    with tabs[0]:
        st.markdown('<div class="section-title">➕ Create New User</div>', unsafe_allow_html=True)

        with st.container():
            col1, col2 = st.columns(2)
            with col1:
                new_username = st.text_input("Username", key="create_user_username", placeholder="Enter username...")
                new_password = st.text_input("Password", type="password", key="create_user_password", placeholder="Enter password...")
            with col2:
                st.markdown("<div style='height: 32px;'></div>", unsafe_allow_html=True)
                confirm_password = st.text_input("Confirm Password", type="password", key="create_user_confirm", placeholder="Confirm password...")

        st.markdown("---")
        st.markdown('<div class="section-title">🔗 Assign Teams & Dashboards</div>', unsafe_allow_html=True)

        available_teams = get_available_teams()

        col_teams, col_dash = st.columns(2)

        with col_teams:
            selected_teams = st.multiselect("Select Teams", available_teams, key="create_select_teams", placeholder="Choose teams...")

        with col_dash:
            if selected_teams:
                all_dashboards = []
                for team in selected_teams:
                    all_dashboards.extend(get_team_dashboards(team))
                # Remove duplicates while preserving order
                seen = set()
                unique_dashboards = []
                for d in all_dashboards:
                    if d not in seen:
                        seen.add(d)
                        unique_dashboards.append(d)
                selected_dashboards = st.multiselect("Select Dashboards", unique_dashboards, key="create_select_dashboards", placeholder="Choose dashboards...")
            else:
                st.info("ℹ️ Select teams first to see available dashboards")
                selected_dashboards = []

        if st.button("✅ Create User", use_container_width=True, type="primary", key="btn_create_user"):
            if not new_username or not new_password or new_password != confirm_password:
                st.error("❌ Invalid input! Please check username and password match.")
            elif not selected_teams or not selected_dashboards:
                st.error("❌ Please select at least one team and one dashboard!")
            else:
                data = load_users_data()
                if any(u.get("username") == new_username for u in data.get("users", [])):
                    st.error(f"❌ User '{new_username}' already exists!")
                else:
                    new_user = {
                        "username": new_username,
                        "password": new_password,
                        "teams": selected_teams,
                        "dashboards": selected_dashboards
                    }
                    data["users"].append(new_user)
                    if save_users_data(data):
                        st.success(f"✅ User '{new_username}' created successfully!")
                        st.balloons()
                        st.rerun()

    # TAB 2: Edit User
    with tabs[1]:
        st.markdown('<div class="section-title">✏️ Edit User</div>', unsafe_allow_html=True)

        data = load_users_data()
        if data and data.get("users"):
            users_list = [u.get("username") for u in data.get("users", [])]
            selected_user = st.selectbox("Select User", users_list, key="edit_select_user")

            if selected_user:
                user_info = next((u for u in data.get("users", []) if u.get("username") == selected_user), None)
                if user_info:
                    st.markdown("---")

                    col1, col2 = st.columns(2)
                    with col1:
                        new_password = st.text_input("New Password (leave blank to keep current)", type="password", key="edit_password", placeholder="Leave blank to keep current")

                    available_teams = get_available_teams()
                    with col2:
                        updated_teams = st.multiselect("Teams", available_teams, default=user_info.get("teams", []), key="edit_teams")

                    all_available_dashboards = []
                    for team in updated_teams:
                        all_available_dashboards.extend(get_team_dashboards(team))
                    # Remove duplicates
                    seen = set()
                    unique_dashboards = []
                    for d in all_available_dashboards:
                        if d not in seen:
                            seen.add(d)
                            unique_dashboards.append(d)

                    updated_dashboards = st.multiselect("Dashboards", unique_dashboards, default=user_info.get("dashboards", []), key="edit_dashboards")

                    if st.button("✅ Save Changes", use_container_width=True, type="primary", key="btn_save_user"):
                        if new_password:
                            user_info["password"] = new_password
                        user_info["teams"] = updated_teams
                        user_info["dashboards"] = updated_dashboards
                        if save_users_data(data):
                            st.success("✅ User updated successfully!")
                            st.rerun()
        else:
            st.info("ℹ️ No users found to edit.")

    # TAB 3: Delete User
    with tabs[2]:
        st.markdown('<div class="section-title">🗑️ Delete User</div>', unsafe_allow_html=True)

        data = load_users_data()
        if data and data.get("users"):
            users_list = [u.get("username") for u in data.get("users", [])]
            selected_user = st.selectbox("Select User to Delete", users_list, key="delete_select_user")

            if selected_user:
                st.markdown(f"""
                    <div class="warning-box">
                        <strong>⚠️ Warning</strong><br>
                        Are you sure you want to delete <strong>{selected_user}</strong>? This action cannot be undone.
                    </div>
                """, unsafe_allow_html=True)

                if st.button("🗑️ Confirm Delete", use_container_width=True, type="secondary", key="btn_delete_user"):
                    data["users"] = [u for u in data.get("users", []) if u.get("username") != selected_user]
                    if save_users_data(data):
                        st.success(f"✅ User '{selected_user}' deleted successfully!")
                        st.rerun()
        else:
            st.info("ℹ️ No users found to delete.")

    # TAB 4: Users List
    with tabs[3]:
        st.markdown('<div class="section-title">📊 All Users</div>', unsafe_allow_html=True)

        data = load_users_data()
        if data and data.get("users"):
            for user in data.get("users", []):
                teams_html = " ".join([f'<span class="team-badge">{t}</span>' for t in user.get("teams", [])])
                dashboards_html = " ".join([f'<span class="dashboard-badge">{d}</span>' for d in user.get("dashboards", [])])

                st.markdown(f"""
                    <div class="user-card animate-in">
                        <div class="user-name">👤 {user.get('username')}</div>
                        <div class="user-meta">
                            <span>Teams:</span> {teams_html}<br>
                            <span>Dashboards:</span> {dashboards_html}
                        </div>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.info("ℹ️ No users found.")

    # TAB 5: MANAGE TEAMS
    with tabs[4]:
        st.markdown('<div class="section-title">🏢 Manage Teams & Dashboards</div>', unsafe_allow_html=True)

        manage_option = st.radio("What would you like to do?", 
                                 ["Add New Team", "Add Dashboard to Team", "Delete Dashboard", "Delete Team", "View All Teams"], 
                                 key="manage_teams_option",
                                 horizontal=True)

        st.markdown("---")

        # ===== ADD NEW TEAM =====
        if manage_option == "Add New Team":
            st.markdown('<div class="section-title">➕ Add New Team</div>', unsafe_allow_html=True)

            col1, col2 = st.columns(2)
            with col1:
                team_name = st.text_input("Team Name", key="new_team_name", placeholder="e.g., Finance Team")
            with col2:
                team_desc = st.text_input("Team Description", key="new_team_desc", placeholder="e.g., Financial reporting")

            st.markdown("---")
            st.markdown('<div class="section-title">📊 Add Initial Dashboards</div>', unsafe_allow_html=True)

            num_dashboards = st.number_input("Number of dashboards", min_value=1, max_value=10, value=1, key="num_initial_dashboards")

            dashboards_list = []
            for i in range(num_dashboards):
                st.markdown(f"**Dashboard {i+1}**")
                col1, col2 = st.columns(2)
                with col1:
                    dash_name = st.text_input(f"Dashboard Name", key=f"new_dash_name_{i}", placeholder="e.g., Revenue Dashboard")
                with col2:
                    dash_url = st.text_input(f"Power BI URL", key=f"new_dash_url_{i}", placeholder="https://app.powerbi.com/...")

                if dash_name and dash_url:
                    dashboards_list.append({"name": dash_name, "url": dash_url})

            if st.button("✅ Create Team", use_container_width=True, type="primary", key="btn_create_team"):
                if not team_name:
                    st.error("❌ Team name is required!")
                elif not dashboards_list:
                    st.error("❌ Add at least one dashboard with valid name and URL!")
                else:
                    config = load_teams_config()
                    if any(t["name"] == team_name for t in config.get("teams", [])):
                        st.error(f"❌ Team '{team_name}' already exists!")
                    else:
                        new_team = {
                            "name": team_name,
                            "description": team_desc,
                            "dashboards": dashboards_list
                        }
                        config["teams"].append(new_team)

                        try:
                            with open("teams_config.json", 'w', encoding='utf-8') as f:
                                json.dump(config, f, ensure_ascii=False, indent=2)
                            st.success(f"✅ Team '{team_name}' created with {len(dashboards_list)} dashboards!")
                            st.balloons()
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Error: {e}")

        # ===== ADD DASHBOARD TO EXISTING TEAM =====
        elif manage_option == "Add Dashboard to Team":
            st.markdown('<div class="section-title">➕ Add Dashboard to Existing Team</div>', unsafe_allow_html=True)

            config = load_teams_config()
            team_names = [t["name"] for t in config.get("teams", [])]

            selected_team = st.selectbox("Select Team", team_names, key="add_dash_team_select")

            if selected_team:
                st.markdown("---")
                col1, col2 = st.columns(2)
                with col1:
                    dash_name = st.text_input("Dashboard Name", key="add_dash_name", placeholder="e.g., New Dashboard")
                with col2:
                    dash_url = st.text_input("Power BI URL", key="add_dash_url", placeholder="https://app.powerbi.com/...")

                if st.button("✅ Add Dashboard", use_container_width=True, type="primary", key="btn_add_dashboard"):
                    if not dash_name or not dash_url:
                        st.error("❌ Name and URL are required!")
                    else:
                        for team in config["teams"]:
                            if team["name"] == selected_team:
                                if any(d["name"] == dash_name for d in team.get("dashboards", [])):
                                    st.error(f"❌ Dashboard '{dash_name}' already exists in this team!")
                                    break

                                team["dashboards"].append({"name": dash_name, "url": dash_url})

                                try:
                                    with open("teams_config.json", 'w', encoding='utf-8') as f:
                                        json.dump(config, f, ensure_ascii=False, indent=2)
                                    st.success(f"✅ Dashboard added to {selected_team}!")
                                    st.rerun()
                                except Exception as e:
                                    st.error(f"❌ Error: {e}")
                                break

        # ===== DELETE DASHBOARD =====
        elif manage_option == "Delete Dashboard":
            st.markdown('<div class="section-title">🗑️ Delete Dashboard from Team</div>', unsafe_allow_html=True)

            config = load_teams_config()
            team_names = [t["name"] for t in config.get("teams", [])]

            col1, col2 = st.columns(2)
            with col1:
                selected_team = st.selectbox("Select Team", team_names, key="delete_dash_team")

            if selected_team:
                team = next((t for t in config["teams"] if t["name"] == selected_team), None)
                if team:
                    dash_names = [d["name"] for d in team.get("dashboards", [])]
                    with col2:
                        selected_dashboard = st.selectbox("Select Dashboard", dash_names, key="delete_dash_select")

                    st.markdown(f"""
                        <div class="warning-box">
                            <strong>⚠️ Warning</strong><br>
                            Delete '<strong>{selected_dashboard}</strong>' from <strong>{selected_team}</strong>?<br>
                            <small>Users with this dashboard will have it removed from their access.</small>
                        </div>
                    """, unsafe_allow_html=True)

                    if st.button("🗑️ Confirm Delete", use_container_width=True, type="secondary", key="btn_delete_dashboard"):
                        team["dashboards"] = [d for d in team["dashboards"] if d["name"] != selected_dashboard]

                        users_data = load_users_data()
                        for user in users_data.get("users", []):
                            if selected_dashboard in user.get("dashboards", []):
                                user["dashboards"].remove(selected_dashboard)

                        try:
                            with open("teams_config.json", 'w', encoding='utf-8') as f:
                                json.dump(config, f, ensure_ascii=False, indent=2)
                            save_users_data(users_data)
                            st.success(f"✅ Dashboard deleted and removed from all users!")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Error: {e}")

        # ===== DELETE TEAM =====
        elif manage_option == "Delete Team":
            st.markdown('<div class="section-title">🗑️ Delete Team</div>', unsafe_allow_html=True)

            config = load_teams_config()
            team_names = [t["name"] for t in config.get("teams", [])]

            selected_team = st.selectbox("Select Team to Delete", team_names, key="delete_team_select")

            if selected_team:
                team = next((t for t in config["teams"] if t["name"] == selected_team), None)
                if team:
                    num_dashboards = len(team.get("dashboards", []))
                    st.markdown(f"""
                        <div class="warning-box">
                            <strong>⚠️ Warning</strong><br>
                            Delete team '<strong>{selected_team}</strong>' with {num_dashboards} dashboards?<br>
                            <small>Users assigned to this team will have it and its dashboards removed.</small>
                        </div>
                    """, unsafe_allow_html=True)

                    if st.button("🗑️ Confirm Delete Team", use_container_width=True, type="secondary", key="btn_delete_team"):
                        config["teams"] = [t for t in config["teams"] if t["name"] != selected_team]

                        users_data = load_users_data()
                        for user in users_data.get("users", []):
                            if selected_team in user.get("teams", []):
                                user["teams"].remove(selected_team)
                                team_dashboards = [d["name"] for d in team.get("dashboards", [])]
                                user["dashboards"] = [d for d in user.get("dashboards", []) if d not in team_dashboards]

                        try:
                            with open("teams_config.json", 'w', encoding='utf-8') as f:
                                json.dump(config, f, ensure_ascii=False, indent=2)
                            save_users_data(users_data)
                            st.success(f"✅ Team '{selected_team}' deleted and removed from all users!")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Error: {e}")

        # ===== VIEW ALL TEAMS =====
        elif manage_option == "View All Teams":
            st.markdown('<div class="section-title">📋 All Teams & Dashboards</div>', unsafe_allow_html=True)

            config = load_teams_config()
            if config and "teams" in config:
                for team in config["teams"]:
                    team_name = team["name"]
                    dashboards = team.get("dashboards", [])
                    description = team.get("description", "No description")

                    with st.expander(f"📌 {team_name} ({len(dashboards)} dashboards)"):
                        st.write(f"**Description:** {description}")
                        st.write("")

                        for i, dashboard in enumerate(dashboards, 1):
                            col1, col2 = st.columns([2, 3])
                            with col1:
                                st.write(f"{i}. **{dashboard['name']}**")
                            with col2:
                                url = dashboard.get("url", "")
                                if url:
                                    st.caption(url[:70] + "..." if len(url) > 70 else url)
                                else:
                                    st.caption("No URL configured")

    # TAB 6: Settings
    with tabs[5]:
        st.markdown('<div class="section-title">⚙️ Settings</div>', unsafe_allow_html=True)

        data = load_users_data()
        config = load_teams_config()

        if data:
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                with st.container():
                    st.markdown("""
                        <div class="metric-card">
                            <div class="metric-value">{}</div>
                            <div class="metric-label">Total Users</div>
                        </div>
                    """.format(len(data.get("users", []))), unsafe_allow_html=True)
            with col2:
                with st.container():
                    st.markdown("""
                        <div class="metric-card">
                            <div class="metric-value">{}</div>
                            <div class="metric-label">Teams in Use</div>
                        </div>
                    """.format(len(set(t for u in data.get("users", []) for t in u.get("teams", [])))), unsafe_allow_html=True)
            with col3:
                with st.container():
                    st.markdown("""
                        <div class="metric-card">
                            <div class="metric-value">{}</div>
                            <div class="metric-label">Dashboards in Use</div>
                        </div>
                    """.format(len(set(d for u in data.get("users", []) for d in u.get("dashboards", [])))), unsafe_allow_html=True)
            with col4:
                with st.container():
                    st.markdown("""
                        <div class="metric-card">
                            <div class="metric-value">{}</div>
                            <div class="metric-label">Total Teams</div>
                        </div>
                    """.format(len(config.get("teams", [])) if config else 0), unsafe_allow_html=True)

        st.markdown("---")

        col_exp1, col_exp2 = st.columns(2)
        with col_exp1:
            if st.button("📥 Export Users Data", use_container_width=True, key="btn_export"):
                st.download_button(
                    label="Download Users Backup",
                    data=json.dumps(data, ensure_ascii=False, indent=2),
                    file_name="users_backup.json",
                    mime="application/json",
                    key="download_btn",
                    use_container_width=True
                )
        with col_exp2:
            if config:
                if st.button("📥 Export Teams Config", use_container_width=True, key="btn_export_teams"):
                    st.download_button(
                        label="Download Teams Backup",
                        data=json.dumps(config, ensure_ascii=False, indent=2),
                        file_name="teams_backup.json",
                        mime="application/json",
                        key="download_teams_btn",
                        use_container_width=True
                    )

    st.divider()
    if st.button("← Back to Dashboard", use_container_width=True, key="btn_back"):
        st.session_state.show_admin_panel = False
        st.rerun()

# ============================================================================
# 7. MAIN DASHBOARD
# ============================================================================

def show_dashboard():
    col_main, col_admin, col_logout = st.columns([6, 1.5, 1.2])

    with col_main:
        st.markdown('<div class="main-title">🏢 Centralized Service Disk Dashboards Hub</div>', unsafe_allow_html=True)
        current_user = st.session_state.get("username", "Guest")
        st.markdown(f'<div class="welcome-text">Welcome, <b>{current_user}</b> 👋</div>', unsafe_allow_html=True)

    with col_admin:
        st.markdown("<div style='height: 55px;'></div>", unsafe_allow_html=True)
        if is_admin(current_user):
            if st.button("⚙️ Admin Panel", use_container_width=True, key="btn_admin"):
                st.session_state.show_admin_panel = True
                st.rerun()

    with col_logout:
        st.markdown("<div style='height: 55px;'></div>", unsafe_allow_html=True)
        if st.button("🚪 Logout", use_container_width=True, key="btn_logout"):
            st.session_state.is_logged_in = False
            st.session_state.show_admin_panel = False
            st.rerun()

    user_teams = st.session_state.user_teams
    user_dashboards = st.session_state.user_dashboards

    if is_admin(current_user):
        user_teams = get_available_teams()
        user_dashboards = ["all"]

    if not user_teams:
        st.markdown("""
            <div style="text-align: center; padding: 60px 20px;">
                <div style="font-size: 64px; margin-bottom: 16px;">🔒</div>
                <h2 style="color: #94a3b8;">No Teams Assigned</h2>
                <p style="color: #64748b;">Please contact your administrator to get access to teams and dashboards.</p>
            </div>
        """, unsafe_allow_html=True)
        return

    team = st.selectbox("📍 Select Team", user_teams, key="select_team")
    st.divider()

    team_dashboards = get_team_dashboards(team)

    if user_dashboards == ["all"]:
        display_dashboards = team_dashboards
    else:
        display_dashboards = [d for d in team_dashboards if d in user_dashboards]

    if display_dashboards:
        # Show team info
        desc = get_team_description(team)
        if desc:
            st.markdown(f"""
                <div class="info-box" style="margin-bottom: 20px;">
                    <strong>📋 {team}</strong> — {desc}
                </div>
            """, unsafe_allow_html=True)

        tabs = st.tabs(display_dashboards)
        for i, dashboard_name in enumerate(display_dashboards):
            with tabs[i]:
                url = get_dashboard_url(team, dashboard_name)
                display_report(url)
    else:
        st.markdown("""
            <div style="text-align: center; padding: 60px 20px;">
                <div style="font-size: 64px; margin-bottom: 16px;">📊</div>
                <h2 style="color: #94a3b8;">No Dashboards Available</h2>
                <p style="color: #64748b;">You don't have access to any dashboards in this team.</p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

# ============================================================================
# 8. LOGIN PAGE
# ============================================================================

def show_login_page():
    st.markdown("""
        <style>
        .login-wrapper {
            min-height: 10vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        </style>
        <div class="login-wrapper">
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        st.markdown("""
            <div class="login-card">
                <div style="text-align: center; margin-bottom: 24px;">
                    <div style="font-size: 56px; margin-bottom: 8px;">🏢</div>
                    <div class="login-title">Dashboards Hub</div>
                    <div class="login-subtitle">Centralized Power BI Platform</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        with st.form("login_form", clear_on_submit=False):
            username = st.text_input("Username", placeholder="Enter your username", key="login_username")
            password = st.text_input("Password", type="password", placeholder="Enter your password", key="login_password")

            submitted = st.form_submit_button("🔐 Login", use_container_width=True)

            if submitted:
                data = load_users_data()
                valid, info = verify_credentials(username, password, data)

                if valid:
                    st.session_state.update({
                        "is_logged_in": True,
                        "username": username,
                        "user_teams": info.get("teams", []),
                        "user_dashboards": info.get("dashboards", [])
                    })
                    st.success("✅ Login successful! Redirecting...")
                    st.rerun()
                else:
                    st.error("❌ Invalid credentials! Please try again.")

    st.markdown("</div>", unsafe_allow_html=True)

# ============================================================================
# 9. MAIN APPLICATION
# ============================================================================

if __name__ == "__main__":
    if "is_logged_in" not in st.session_state:
        st.session_state.is_logged_in = False
    if "show_admin_panel" not in st.session_state:
        st.session_state.show_admin_panel = False

    if st.session_state.is_logged_in:
        if st.session_state.show_admin_panel:
            show_admin_panel()
        else:
            show_dashboard()
    else:
        show_login_page()
