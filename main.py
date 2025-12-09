import streamlit as st

# Set page configuration
st.set_page_config(
    page_title="AceMyInterview", 
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

def inject_global_css():
    """Inject global CSS theme for AceMyInterview"""
    CSS = """
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    :root {
        --bg-primary: #0d1117;
        --text-primary: #ffffff;
        --text-muted: #9ca3af;
        --accent-blue: #1EA0F2;
        --accent-blue-light: #4CC3FF;
        --border: rgba(255, 255, 255, 0.08);
        --gradient-blue: linear-gradient(135deg, #1EA0F2 0%, #4CC3FF 100%);
    }
    
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    body {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        background: var(--bg-primary);
        color: var(--text-primary);
        line-height: 1.6;
    }
    
    /* Layout helpers */
    .page-shell {
        max-width: 1200px;
        margin: 0 auto;
        padding: 0 1.5rem;
    }

    /* Navbar */
    .navbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 1rem 0;
        background: var(--bg-primary);
        border-bottom: 1px solid var(--border);
        position: sticky;
        top: 0;
        z-index: 1000;
        margin: 0 auto 1.5rem auto;
    }
    
    .navbar-logo {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        font-size: 1.35rem;
        font-weight: 700;
        color: var(--text-primary);
        letter-spacing: -0.02em;
    }
    
    .navbar-logo-text {
        background: linear-gradient(135deg, #1EA0F2 0%, #4CC3FF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .navbar-links {
        display: flex;
        gap: 2rem;
        align-items: center;
    }
    
    .nav-link {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.5rem 0;
        color: var(--text-muted);
        text-decoration: none;
        font-weight: 500;
        font-size: 0.95rem;
        border-bottom: 2px solid transparent;
        transition: all 0.2s ease;
        position: relative;
    }
    
    .nav-link:hover {
        color: var(--accent-blue);
    }
    
    .nav-link.active {
        color: var(--accent-blue);
        border-bottom-color: var(--accent-blue);
    }
    
    .nav-icon {
        font-size: 1.1rem;
    }
    
    /* Navbar button styling */
    .navbar-button-container {
        display: contents;
    }
    
    .navbar-button-container .stButton {
        width: auto !important;
    }
    
    .navbar-button-container .stButton > button {
        background: transparent !important;
        color: var(--text-muted) !important;
        border: none !important;
        border-radius: 0 !important;
        padding: 0.5rem 1rem !important;
        box-shadow: none !important;
        font-weight: 500 !important;
        font-size: 0.95rem !important;
        border-bottom: 2px solid transparent !important;
        transition: all 0.2s ease !important;
        width: auto !important;
    }
    
    .navbar-button-container .stButton > button:hover {
        background: transparent !important;
        color: var(--accent-blue) !important;
        border-bottom-color: var(--accent-blue) !important;
        transform: none !important;
        box-shadow: none !important;
    }
    
    /* Hero Section */
    .hero-section {
        text-align: center;
        padding: 3.5rem 1.5rem 2.5rem;
        max-width: 900px;
        margin: 0 auto;
    }
    
    .hero-title {
        font-size: clamp(4rem, 8vw, 5.5rem);
        font-weight: 800;
        background: linear-gradient(135deg, #1EA0F2 0%, #4CC3FF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 2rem;
        line-height: 1.1;
        letter-spacing: -0.03em;
        display: block;
    }
    
    .hero-subtitle {
        font-size: 19px;
        color: #9ca3af;
        max-width: 650px;
        margin: 0 auto 3rem;
        line-height: 1.6;
        font-weight: 400;
        text-align: center;
        display: block;
    }
    
    .cta-button-wrapper {
        display: flex;
        justify-content: center;
        margin: 2.5rem 0;
    }
    
    /* Feature Cards */
    .features-container {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
        gap: 1.75rem;
        max-width: 1100px;
        margin: 3rem auto;
        padding: 0 1.5rem;
    }
    
    .feature-card {
        background: rgba(15, 23, 42, 0.9);
        border: 1px solid rgba(148, 163, 184, 0.35);
        border-radius: 18px;
        padding: 1.75rem 1.9rem;
        text-align: center;
        transition: all 0.18s ease-out;
        box-shadow: 0 16px 40px rgba(15, 23, 42, 0.6);
        min-height: 280px;
        display: flex;
        flex-direction: column;
    }
    
    .feature-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 24px 50px rgba(15, 23, 42, 0.85);
        border-color: rgba(30, 160, 242, 0.5);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1.5rem;
        transition: transform 0.2s ease;
    }
    
    .feature-card:hover .feature-icon {
        transform: scale(1.1);
    }
    
    .feature-card h3 {
        color: var(--text-primary);
        font-size: 1.25rem;
        font-weight: 600;
        margin-bottom: 1rem;
        font-family: 'Inter', sans-serif;
    }
    
    .feature-card p {
        color: var(--text-muted);
        font-size: 0.95rem;
        line-height: 1.7;
        margin-top: auto;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 3rem 2rem;
        margin-top: 6rem;
        color: #6b7280;
        font-size: 0.75rem;
        border-top: 1px solid var(--border);
    }
    
    /* Streamlit Overrides */
    .stButton > button {
        background: var(--gradient-blue) !important;
        color: #0b1120 !important;
        font-weight: 600 !important;
        border: none !important;
        border-radius: 999px !important;
        padding: 0.8rem 2.6rem !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 2px 8px rgba(30, 160, 242, 0.2) !important;
        font-family: 'Inter', sans-serif !important;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #4CC3FF 0%, #1EA0F2 100%) !important;
        box-shadow: 0 4px 12px rgba(30, 160, 242, 0.3) !important;
    }
    
    /* Hide Streamlit defaults */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stApp > header {display: none;}
    
    /* Responsive */
    @media (max-width: 768px) {
        .navbar {
            flex-direction: column;
            gap: 1rem;
            padding: 1rem;
        }
        
        .navbar-links {
            width: 100%;
            justify-content: center;
            gap: 1rem;
        }
        
        .hero-section {
            padding: 4rem 1rem 3rem;
        }
        
        .features-container {
            grid-template-columns: 1fr;
            gap: 1.5rem;
        }
    }
    """
    st.markdown(f'<style>{CSS}</style>', unsafe_allow_html=True)

# Inject global CSS
inject_global_css()

# Navbar
st.markdown('<div class="page-shell">', unsafe_allow_html=True)
st.markdown("""
<div class="navbar">
    <div class="navbar-logo">
        <span>🎯</span>
        <span class="navbar-logo-text">AceMyInterview</span>
    </div>
    <div class="navbar-links navbar-button-container">
""", unsafe_allow_html=True)

nav_col1, nav_col2, nav_col3 = st.columns([1, 1, 1])
with nav_col1:
    st.page_link("main.py", label="🏠 Home", use_container_width=True)
with nav_col2:
    st.page_link("pages/1_Candidate_Details.py", label="📄 Candidate Details", use_container_width=True)
with nav_col3:
    st.page_link("pages/2_Interview.py", label="🎤 Interview", use_container_width=True)

st.markdown("</div></div>", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# Hero Section
st.markdown("""
<div class="hero-section">
    <h1 class="hero-title">AceMyInterview</h1>
    <p class="hero-subtitle">
        Prepare, practice, and ace your interviews with your AI-powered mock interview coach.
    </p>
    <div class="cta-button-wrapper"></div>
</div>
""", unsafe_allow_html=True)

# Single CTA Button - Centered
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("Get Started", use_container_width=True, key="get_started_main"):
        st.switch_page("pages/1_Candidate_Details.py")

# Feature Cards
st.markdown("""
<div class="features-container">
    <div class="feature-card">
        <div class="feature-icon">✨</div>
        <h3>AI-Powered Questions</h3>
        <p>Get tailored interview questions based on your role and experience.</p>
    </div>
    <div class="feature-card">
        <div class="feature-icon">🎤</div>
        <h3>Speech Recognition</h3>
        <p>Practice verbal responses with real-time transcription.</p>
    </div>
    <div class="feature-card">
        <div class="feature-icon">📊</div>
        <h3>Detailed Feedback</h3>
        <p>Receive structured feedback on strengths and areas to improve.</p>
    </div>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer">
    <p>© 2025 AceMyInterview — Mini Project</p>
</div>
""", unsafe_allow_html=True)
