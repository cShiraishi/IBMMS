import streamlit as st
import base64
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="1st Bragança Molecular Modeling Symposium",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Function to load and encode images
def get_base64_image(image_path):
    """Convert image to base64 for embedding in CSS"""
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except:
        return ""

# Load images
hero_bg_path = Path("assets/images/braganca_hero.png")
hero_bg_base64 = get_base64_image(hero_bg_path) if hero_bg_path.exists() else ""

# Custom CSS - Converted from styles.css
st.markdown(f"""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    /* Root variables */
    :root {{
        --primary-color: #2196F3;
        --secondary-color: #00BCD4;
        --accent-color: #FF4081;
        --dark-bg: #0F172A;
        --card-bg: rgba(255, 255, 255, 0.05);
        --text-primary: #F1F5F9;
        --text-secondary: #94A3B8;
        --glass-border: rgba(255, 255, 255, 0.1);
        --glass-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
        --transition-speed: 0.3s;
    }}
    
    /* Hide Streamlit default elements */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
    
    /* Global styles */
    .stApp {{
        background-color: var(--dark-bg);
        font-family: 'Inter', sans-serif;
    }}
    
    /* Remove default padding */
    .block-container {{
        padding-top: 0 !important;
        padding-bottom: 0 !important;
        max-width: 100% !important;
    }}
    
    /* Navigation Bar */
    .navbar {{
        position: fixed;
        top: 0;
        width: 100%;
        z-index: 1000;
        padding: 1.5rem 2rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: rgba(15, 30, 50, 0.95);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.5);
    }}
    
    .nav-brand {{
        font-size: 1.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }}
    
    .nav-links {{
        display: flex;
        gap: 2rem;
        list-style: none;
        margin: 0;
        padding: 0;
    }}
    
    .nav-link {{
        font-weight: 500;
        color: var(--text-secondary);
        text-decoration: none;
        transition: color 0.3s;
    }}
    
    .nav-link:hover {{
        color: var(--primary-color);
    }}
    
    .navbar-btn {{
        padding: 0.6rem 1.2rem !important;
        font-size: 0.9rem;
        white-space: nowrap;
    }}
    
    /* Hero Section */
    .hero {{
        height: 100vh;
        width: 100%;
        position: relative;
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: hidden;
        margin-top: 0;
    }}
    
    .hero-bg-img {{
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        object-fit: cover;
        object-position: center;
        z-index: 0;
        filter: brightness(0.6);
        animation: zoomSlow 20s infinite alternate;
    }}
    
    @keyframes zoomSlow {{
        from {{ transform: scale(1.05); }}
        to {{ transform: scale(1.15); }}
    }}
    
    .hero-content {{
        text-align: center;
        padding: 2rem;
        max-width: 800px;
        z-index: 10;
        position: relative;
    }}
    
    .hero-title {{
        font-size: 3.5rem;
        line-height: 1.2;
        margin-bottom: 1rem;
        color: #ffffff !important;
        text-shadow: 0 2px 10px rgba(0, 0, 0, 0.8), 0 4px 20px rgba(0, 0, 0, 0.6);
        font-weight: 700;
    }}
    
    .hero-date {{
        font-size: 1.5rem;
        color: var(--secondary-color);
        margin-bottom: 2rem;
        font-weight: 500;
        letter-spacing: 2px;
        text-transform: uppercase;
    }}
    
    .hero-location {{
        font-size: 1.2rem;
        margin-bottom: 2rem;
        color: #cbd5e1;
    }}
    
    .hero-buttons {{
        display: flex;
        gap: 1rem;
        justify-content: center;
        flex-wrap: wrap;
    }}
    
    .btn-primary {{
        background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
        color: white;
        padding: 0.75rem 1.5rem;
        border-radius: 50px;
        font-weight: 600;
        border: none;
        cursor: pointer;
        box-shadow: 0 4px 15px rgba(33, 150, 243, 0.4);
        transition: transform 0.2s, box-shadow 0.2s;
        text-decoration: none;
        display: inline-block;
    }}
    
    .btn-primary:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(33, 150, 243, 0.6);
    }}
    
    .btn-secondary {{
        background: transparent;
        border: 1px solid var(--primary-color);
        color: white;
        padding: 0.75rem 1.5rem;
        border-radius: 50px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.2s;
        text-decoration: none;
        display: inline-block;
    }}
    
    .btn-secondary:hover {{
        background: rgba(33, 150, 243, 0.1);
        transform: translateY(-2px);
    }}
    
    /* Section Styles */
    .section {{
        padding: 6rem 2rem;
        max-width: 1200px;
        margin: 0 auto;
    }}
    
    .section-alt {{
        background: rgba(255,255,255,0.02);
    }}
    
    .section-title {{
        font-size: 2.5rem;
        margin-bottom: 3rem;
        text-align: center;
        color: white;
        font-weight: 700;
        position: relative;
    }}
    
    .section-title::after {{
        content: '';
        display: block;
        width: 60px;
        height: 4px;
        background: var(--secondary-color);
        margin: 10px auto 0;
        border-radius: 2px;
    }}
    
    /* Card Grid */
    .card-grid {{
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 2rem;
        margin-top: 2rem;
    }}
    
    .card {{
        background: var(--card-bg);
        border: 1px solid var(--glass-border);
        padding: 2rem;
        border-radius: 16px;
        backdrop-filter: blur(5px);
        transition: transform 0.3s, background 0.3s;
    }}
    
    .card:hover {{
        transform: translateY(-5px);
        background: rgba(255, 255, 255, 0.08);
    }}
    
    .card-icon {{
        font-size: 2rem;
        color: var(--secondary-color);
        margin-bottom: 1rem;
    }}
    
    .card h3 {{
        color: white;
        margin-bottom: 1rem;
        font-weight: 600;
    }}
    
    .card p {{
        color: var(--text-secondary);
        line-height: 1.6;
    }}
    
    /* Speaker Card */
    .speaker-card {{
        text-align: center;
    }}
    
    .speaker-avatar {{
        width: 100px;
        height: 100px;
        background: #334155;
        border-radius: 50%;
        margin: 0 auto 1rem;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2rem;
        color: #64748b;
    }}
    
    .speaker-affiliation {{
        color: var(--secondary-color);
        margin-bottom: 0.5rem;
    }}
    
    /* Schedule */
    .schedule-grid {{
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 2rem;
        margin-top: 2rem;
    }}
    
    .day-title {{
        text-align: center;
        margin-bottom: 2rem;
        color: var(--secondary-color);
        font-weight: 600;
    }}
    
    .timeline {{
        position: relative;
    }}
    
    .timeline-item {{
        padding: 1rem 2rem;
        border-left: 2px solid var(--glass-border);
        position: relative;
        margin-bottom: 2rem;
    }}
    
    .timeline-item::before {{
        content: '';
        position: absolute;
        left: -9px;
        top: 1.5rem;
        width: 16px;
        height: 16px;
        border-radius: 50%;
        background: var(--primary-color);
        border: 3px solid var(--dark-bg);
    }}
    
    .time {{
        color: var(--secondary-color);
        font-size: 0.9rem;
        margin-bottom: 0.5rem;
    }}
    
    .timeline-item h4 {{
        color: white;
        font-weight: 600;
    }}
    
    /* Location */
    .location-content {{
        display: flex;
        flex-direction: column;
        align-items: center;
        text-align: center;
    }}
    
    .location-details {{
        margin-bottom: 2rem;
        font-size: 1.2rem;
        color: var(--text-primary);
    }}
    
    .map-placeholder {{
        width: 100%;
        max-width: 800px;
        height: 300px;
        background: rgba(0,0,0,0.3);
        border-radius: 16px;
        display: flex;
        align-items: center;
        justify-content: center;
        border: 1px solid var(--glass-border);
        color: var(--text-secondary);
    }}
    
    /* Registration */
    .register-card {{
        max-width: 600px;
        margin: 0 auto;
        background: linear-gradient(135deg, rgba(33, 150, 243, 0.1), rgba(0, 188, 212, 0.1));
        border: 1px solid var(--glass-border);
        padding: 3rem;
        border-radius: 16px;
        text-align: center;
    }}
    
    .register-card h2 {{
        color: white;
        margin-bottom: 1rem;
        font-weight: 700;
    }}
    
    .register-card p {{
        margin-bottom: 2rem;
        color: var(--text-secondary);
    }}
    
    .register-form {{
        display: flex;
        flex-direction: column;
        gap: 1rem;
    }}
    
    .register-input {{
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid var(--glass-border);
        background: rgba(255,255,255,0.05);
        color: white;
        font-family: 'Inter', sans-serif;
    }}
    
    .register-input::placeholder {{
        color: var(--text-secondary);
    }}
    
    /* Footer */
    .footer {{
        background: #020617;
        padding: 4rem 2rem;
        text-align: center;
        color: var(--text-secondary);
        border-top: 1px solid var(--glass-border);
    }}
    
    .footer h3 {{
        color: white;
        margin-bottom: 0.5rem;
    }}
    
    .footer-date {{
        font-size: 1rem;
        margin-top: 0.5rem;
        color: var(--secondary-color);
    }}
    
    .social-links {{
        margin: 2rem 0;
        font-size: 1.5rem;
    }}
    
    .social-links a {{
        margin: 0 1rem;
        color: var(--text-secondary);
        transition: color 0.3s;
    }}
    
    .social-links a:hover {{
        color: var(--primary-color);
    }}
    
    .copyright {{
        color: var(--text-secondary);
        font-size: 0.9rem;
    }}
    
    /* Mobile Responsive */
    @media (max-width: 768px) {{
        .hero-title {{
            font-size: 2.5rem;
        }}
        
        .nav-links {{
            display: none;
        }}
        
        .schedule-grid {{
            grid-template-columns: 1fr;
        }}
        
        .card-grid {{
            grid-template-columns: 1fr;
        }}
    }}
</style>
""", unsafe_allow_html=True)

# Navigation Bar
st.markdown("""
<div class="navbar">
    <a href="#" class="nav-brand">BMMS 2025</a>
    <ul class="nav-links">
        <li><a href="#home" class="nav-link">Home</a></li>
        <li><a href="#about" class="nav-link">About</a></li>
        <li><a href="#speakers" class="nav-link">Speakers</a></li>
        <li><a href="#schedule" class="nav-link">Schedule</a></li>
        <li><a href="#location" class="nav-link">Location</a></li>
    </ul>
    <a href="#register" class="btn-primary navbar-btn">Register Now</a>
</div>
""", unsafe_allow_html=True)

# Hero Section
st.markdown(f"""
<div class="hero" id="home">
    <img src="data:image/png;base64,{hero_bg_base64}" class="hero-bg-img" alt="Bragança">
    <div class="hero-content">
        <h1 class="hero-title">1st Bragança Molecular<br>Modeling Symposium</h1>
        <p class="hero-date"><i class="far fa-calendar-alt"></i> June 4th and 5th</p>
        <p class="hero-location">Bragança, Portugal</p>
        <div class="hero-buttons">
            <a href="#register" class="btn-primary">Register Participation</a>
            <a href="#about" class="btn-secondary">Learn More</a>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# About Section
st.markdown("""
<div class="section" id="about">
    <h2 class="section-title">About The Symposium</h2>
    <div class="card-grid">
        <div class="card">
            <div class="card-icon"><i class="fas fa-atom"></i></div>
            <h3>Molecular Dynamics</h3>
            <p>Explore the latest advancements in molecular dynamics simulations and their applications in drug discovery and materials science.</p>
        </div>
        <div class="card">
            <div class="card-icon"><i class="fas fa-dna"></i></div>
            <h3>Biomolecular Interactions</h3>
            <p>Understand complex biomolecular interactions through cutting-edge modeling techniques and structural biology insights.</p>
        </div>
        <div class="card">
            <div class="card-icon"><i class="fas fa-laptop-code"></i></div>
            <h3>Computational Chemistry</h3>
            <p>Workshops and talks on quantum chemistry methods, DFT, and hybrid QM/MM approaches for solving chemical problems.</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Speakers Section
st.markdown("""
<div class="section section-alt" id="speakers">
    <h2 class="section-title">Keynote Speakers</h2>
    <div class="card-grid">
        <div class="card speaker-card">
            <div class="speaker-avatar">
                <i class="fas fa-user"></i>
            </div>
            <h3>Dr. Scientist Name</h3>
            <p class="speaker-affiliation">University of Science</p>
            <p>Topic: Advanced Force Fields</p>
        </div>
        <div class="card speaker-card">
            <div class="speaker-avatar">
                <i class="fas fa-user"></i>
            </div>
            <h3>Prof. Researcher One</h3>
            <p class="speaker-affiliation">Institute of Technology</p>
            <p>Topic: Protein Folding AI</p>
        </div>
        <div class="card speaker-card">
            <div class="speaker-avatar">
                <i class="fas fa-user"></i>
            </div>
            <h3>Dr. Expert Person</h3>
            <p class="speaker-affiliation">National Lab</p>
            <p>Topic: Drug Design 2.0</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Schedule Section
st.markdown("""
<div class="section" id="schedule">
    <h2 class="section-title">Program Overview</h2>
    <div class="schedule-grid">
        <div>
            <h3 class="day-title">June 4th - Day 1</h3>
            <div class="timeline">
                <div class="timeline-item">
                    <div class="time">09:00 - 10:00</div>
                    <h4>Registration & Opening</h4>
                </div>
                <div class="timeline-item">
                    <div class="time">10:00 - 11:30</div>
                    <h4>Session 1: Fundamentals</h4>
                </div>
                <div class="timeline-item">
                    <div class="time">14:00 - 16:00</div>
                    <h4>Poster Session</h4>
                </div>
            </div>
        </div>
        <div>
            <h3 class="day-title">June 5th - Day 2</h3>
            <div class="timeline">
                <div class="timeline-item">
                    <div class="time">09:30 - 11:00</div>
                    <h4>Session 2: Applications</h4>
                </div>
                <div class="timeline-item">
                    <div class="time">11:30 - 13:00</div>
                    <h4>Keynote Lecture</h4>
                </div>
                <div class="timeline-item">
                    <div class="time">15:00 - 16:00</div>
                    <h4>Closing Ceremony</h4>
                </div>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Location Section
st.markdown("""
<div class="section section-alt" id="location">
    <h2 class="section-title">Location</h2>
    <div class="location-content">
        <p class="location-details">
            The symposium will be held in the historic city of <strong>Bragança, Portugal</strong>.<br>
            Venue details will be announced soon to registered participants.
        </p>
        <div class="map-placeholder">
            <span><i class="fas fa-map-marked-alt"></i> Map Placeholder</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Registration Section
st.markdown("""
<div class="section" id="register">
    <div class="register-card">
        <h2>Join the Symposium</h2>
        <p>Registration is open for students and researchers. Submit your abstract and secure your spot today.</p>
        <div class="register-form">
            <input type="email" placeholder="Enter your email address" class="register-input">
            <button class="btn-primary">Notify Me When Registration Opens</button>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer">
    <h3>1st Bragança Molecular Modeling Symposium</h3>
    <p class="footer-date">June 4th and 5th 2025</p>
    <div class="social-links">
        <a href="#"><i class="fab fa-twitter"></i></a>
        <a href="#"><i class="fab fa-linkedin"></i></a>
        <a href="#"><i class="fas fa-envelope"></i></a>
    </div>
    <p class="copyright">&copy; 2025 Bragança Molecular Modeling Symposium. All rights reserved.</p>
</div>
""", unsafe_allow_html=True)

# Add Font Awesome
st.markdown("""
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
""", unsafe_allow_html=True)
