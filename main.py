
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import pandas as pd
import json

# =============================================================================
# PAGE CONFIGURATION
# =============================================================================
st.set_page_config(
    page_title="ILOE Insurance UAE | The Definitive Guide 2026",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =============================================================================
# CUSTOM CSS - Glassmorphism, Neon Accents, Animations
# =============================================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');

html, body, [class*="css"] {
font-family: 'Inter', sans-serif;
}

/* Animated Gradient Background for Hero */
.hero-bg {
background: linear-gradient(-45deg, #0f0c29, #302b63, #24243e, #1a1a2e, #16213e);
background-size: 400% 400%;
animation: gradientBG 15s ease infinite;
padding: 3rem 2rem;
border-radius: 20px;
margin-bottom: 2rem;
position: relative;
overflow: hidden;
border: 1px solid rgba(255,255,255,0.1);
box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
}

@keyframes gradientBG {
0% { background-position: 0% 50%; }
50% { background-position: 100% 50%; }
100% { background-position: 0% 50%; }
}

/* Floating particles effect */
.particle {
position: absolute;
border-radius: 50%;
background: rgba(0, 255, 255, 0.3);
animation: float 20s infinite linear;
pointer-events: none;
}

@keyframes float {
0% { transform: translateY(0) translateX(0); opacity: 0; }
10% { opacity: 1; }
90% { opacity: 1; }
100% { transform: translateY(-100vh) translateX(50px); opacity: 0; }
}

/* Glassmorphism Cards */
.glass-card {
background: rgba(255, 255, 255, 0.05);
backdrop-filter: blur(16px);
-webkit-backdrop-filter: blur(16px);
border: 1px solid rgba(255, 255, 255, 0.1);
border-radius: 16px;
padding: 1.5rem;
transition: all 0.3s ease;
box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
}

.glass-card:hover {
transform: translateY(-5px);
border-color: rgba(0, 255, 255, 0.5);
box-shadow: 0 10px 40px rgba(0, 255, 255, 0.1);
}

/* Gradient Text */
.gradient-text {
background: linear-gradient(135deg, #00f5ff 0%, #7c3aed 100%);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
background-clip: text;
font-weight: 800;
}

/* Neon Glow Button */
.stButton>button {
background: linear-gradient(135deg, #00f5ff, #7c3aed);
color: white;
border: none;
border-radius: 12px;
padding: 0.75rem 2rem;
font-weight: 600;
transition: all 0.3s ease;
box-shadow: 0 0 20px rgba(0, 245, 255, 0.3);
}

.stButton>button:hover {
transform: scale(1.05);
box-shadow: 0 0 40px rgba(0, 245, 255, 0.6);
}

/* Timeline Styles */
.timeline-container {
position: relative;
padding-left: 30px;
}

.timeline-line {
position: absolute;
left: 10px;
top: 0;
bottom: 0;
width: 2px;
background: linear-gradient(to bottom, #00f5ff, #7c3aed);
}

.timeline-dot {
position: absolute;
left: 3px;
width: 16px;
height: 16px;
border-radius: 50%;
background: #00f5ff;
border: 3px solid #1a1a2e;
box-shadow: 0 0 10px rgba(0, 245, 255, 0.5);
}

.timeline-content {
margin-left: 20px;
margin-bottom: 2rem;
padding: 1rem;
background: rgba(255,255,255,0.03);
border-radius: 12px;
border-left: 3px solid #00f5ff;
}

/* Custom Metric Cards */
.metric-card {
background: linear-gradient(135deg, rgba(0,245,255,0.1), rgba(124,58,237,0.1));
border: 1px solid rgba(0,245,255,0.2);
border-radius: 16px;
padding: 1.5rem;
text-align: center;
transition: transform 0.3s ease;
}

.metric-card:hover {
transform: scale(1.02);
}

.metric-value {
font-size: 2.5rem;
font-weight: 800;
background: linear-gradient(135deg, #00f5ff, #7c3aed);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
}

.metric-label {
color: #a0a0a0;
font-size: 0.9rem;
margin-top: 0.5rem;
}

/* Progress Bar Customization */
.stProgress > div > div > div > div {
background: linear-gradient(90deg, #00f5ff, #7c3aed);
}

/* Expander Styling */
.streamlit-expanderHeader {
background: rgba(255,255,255,0.03);
border-radius: 12px;
border: 1px solid rgba(255,255,255,0.1);
}

/* Sidebar styling */
.css-1d391kg {
background: linear-gradient(180deg, #0f0c29, #302b63);
}

/* Warning/Info boxes */
.custom-info {
background: rgba(0, 245, 255, 0.1);
border-left: 4px solid #00f5ff;
padding: 1rem;
border-radius: 0 12px 12px 0;
margin: 1rem 0;
}

.custom-warning {
background: rgba(255, 193, 7, 0.1);
border-left: 4px solid #ffc107;
padding: 1rem;
border-radius: 0 12px 12px 0;
margin: 1rem 0;
}

.custom-danger {
background: rgba(244, 67, 54, 0.1);
border-left: 4px solid #f44336;
padding: 1rem;
border-radius: 0 12px 12px 0;
margin: 1rem 0;
}

/* Tab styling */
.stTabs [data-baseweb="tab-list"] {
gap: 8px;
}

.stTabs [data-baseweb="tab"] {
background: rgba(255,255,255,0.05);
border-radius: 12px 12px 0 0;
border: 1px solid rgba(255,255,255,0.1);
border-bottom: none;
padding: 10px 20px;
}

.stTabs [aria-selected="true"] {
background: linear-gradient(135deg, rgba(0,245,255,0.2), rgba(124,58,237,0.2)) !important;
border-color: rgba(0,245,255,0.5) !important;
}

/* Table styling */
.custom-table {
width: 100%;
border-collapse: collapse;
margin: 1rem 0;
}

.custom-table th {
background: linear-gradient(135deg, rgba(0,245,255,0.2), rgba(124,58,237,0.2));
padding: 12px;
text-align: left;
border-bottom: 2px solid rgba(0,245,255,0.3);
font-weight: 600;
}

.custom-table td {
padding: 12px;
border-bottom: 1px solid rgba(255,255,255,0.05);
}

.custom-table tr:hover td {
background: rgba(255,255,255,0.03);
}

/* Scrollbar */
::-webkit-scrollbar {
width: 8px;
}
::-webkit-scrollbar-track {
background: #0f0c29;
}
::-webkit-scrollbar-thumb {
background: linear-gradient(180deg, #00f5ff, #7c3aed);
border-radius: 4px;
}
</style>
""", unsafe_allow_html=True)

# =============================================================================
# SESSION STATE INITIALIZATION
# =============================================================================
if 'eligibility_step' not in st.session_state:
    st.session_state.eligibility_step = 0
if 'claim_progress' not in st.session_state:
    st.session_state.claim_progress = 0
if 'calculated_premium' not in st.session_state:
    st.session_state.calculated_premium = None

# =============================================================================
# SIDEBAR NAVIGATION
# =============================================================================
with st.sidebar:
    st.markdown("<div style='text-align:center; margin-bottom:2rem;'>", unsafe_allow_html=True)
    st.markdown("<h1 style='font-size:3rem;'>🛡️</h1>", unsafe_allow_html=True)
    st.markdown("<h2 style='background: linear-gradient(135deg, #00f5ff, #7c3aed); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>ILOE UAE</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color:#888; font-size:0.8rem;'>Involuntary Loss of Employment<br>Comprehensive Digital Guide</p>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    nav = st.radio("Navigate", [
        "🏠 Home & Overview",
        "📜 History & Legislation", 
        "📊 Premium Calculator",
        "✅ Eligibility Wizard",
        "📑 Claims Process",
        "⚖️ Compliance & Penalties",
        "🌍 Global Comparison",
        "🔮 Future Roadmap",
        "📚 Legal Framework Deep Dive",
        "❓ FAQ & Resources"
    ], label_visibility="collapsed")

    st.markdown("---")
    st.markdown("""
<div style='background:rgba(0,245,255,0.1); padding:1rem; border-radius:12px; border:1px solid rgba(0,245,255,0.3);'>
<h4 style='color:#00f5ff; margin:0;'>⚡ Quick Fact</h4>
<p style='font-size:0.85rem; color:#ccc; margin:0.5rem 0 0 0;'>
As of 2026, over <b>AED 350 Million</b> has been paid in ILOE compensation benefits to eligible claimants across the UAE.
</p>
</div>
""", unsafe_allow_html=True)

    st.markdown("<div style='position:fixed; bottom:20px; font-size:0.7rem; color:#666;'>v2.6.0 | Updated May 2026</div>", unsafe_allow_html=True)

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================
def create_radar_chart():
    categories = ['Funding<br>Sustainability', 'Claim<br>Duration', 'Replacement<br>Rate', 'Digital<br>Integration', 'Coverage<br>Breadth', 'Fiscal<br>Neutrality']

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=[9, 4, 6, 9, 7, 10],
        theta=categories,
        fill='toself',
        name='UAE ILOE',
        line_color='#00f5ff',
        fillcolor='rgba(0, 245, 255, 0.2)'
    ))

    fig.add_trace(go.Scatterpolar(
        r=[6, 8, 8, 7, 9, 4],
        theta=categories,
        fill='toself',
        name='Germany',
        line_color='#7c3aed',
        fillcolor='rgba(124, 58, 237, 0.2)'
    ))

    fig.add_trace(go.Scatterpolar(
        r=[5, 6, 5, 8, 6, 5],
        theta=categories,
        fill='toself',
        name='Singapore',
        line_color='#f472b6',
        fillcolor='rgba(244, 114, 182, 0.2)'
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 10], gridcolor='rgba(255,255,255,0.1)', tickfont=dict(color='#888')),
            angularaxis=dict(gridcolor='rgba(255,255,255,0.1)', tickfont=dict(color='#ccc'))
        ),
        showlegend=True,
        legend=dict(font=dict(color='white'), bgcolor='rgba(0,0,0,0.3)'),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=500,
        margin=dict(l=80, r=80, t=40, b=40)
    )
    return fig

def create_timeline_chart():
    years = ['2020', '2022', '2023', '2025', '2026', '2028', '2030']
    events = ['COVID-19 Exposes Gap', 'Decree-Law 13/2022', 'ILOE Launch', '90% Enrollment', 'Active Enforcement', 'Predicted: Full Integration', 'Predicted: Gig Economy Cover']

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=years,
        y=[1, 2, 3, 4, 5, 6, 7],
        mode='markers+text+lines',
        marker=dict(size=25, color=['#f472b6', '#fbbf24', '#00f5ff', '#34d399', '#a78bfa', '#7c3aed', '#00f5ff'],
                    line=dict(width=3, color='white')),
        text=events,
        textposition='top center',
        textfont=dict(size=11, color='#ccc'),
        line=dict(color='rgba(255,255,255,0.3)', width=2)
    ))

    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=400,
        xaxis=dict(showgrid=False, tickfont=dict(color='#888'), tickcolor='rgba(255,255,255,0.2)'),
        yaxis=dict(showgrid=False, showticklabels=False, zeroline=False),
        margin=dict(l=20, r=20, t=60, b=20)
    )
    return fig

def create_benefit_flow():
    fig = go.Figure()

    nodes = ['Employee', 'ILOE Pool', 'Claim Review', 'Bank Transfer', 'Employee Account']
    x_pos = [0.1, 0.3, 0.5, 0.7, 0.9]
    y_pos = [0.5, 0.5, 0.5, 0.5, 0.5]

    for i, (node, x, y) in enumerate(zip(nodes, x_pos, y_pos)):
        fig.add_trace(go.Scatter(
            x=[x], y=[y],
            mode='markers+text',
            marker=dict(size=50, color=['#00f5ff', '#7c3aed', '#fbbf24', '#34d399', '#00f5ff'][i],
                       line=dict(width=3, color='white')),
            text=[node],
            textposition='bottom center',
            textfont=dict(size=12, color='white'),
            name=node
        ))

    # Arrows
    for i in range(len(x_pos)-1):
        fig.add_annotation(
            x=x_pos[i+1]-0.08, y=0.5,
            ax=x_pos[i]+0.08, ay=0.5,
            xref='x', yref='y', axref='x', ayref='y',
            showarrow=True,
            arrowhead=2,
            arrowsize=1.5,
            arrowwidth=2,
            arrowcolor='rgba(255,255,255,0.5)'
        )

    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=250,
        xaxis=dict(showgrid=False, showticklabels=False, zeroline=False, range=[0, 1]),
        yaxis=dict(showgrid=False, showticklabels=False, zeroline=False, range=[0.2, 0.8]),
        showlegend=False,
        margin=dict(l=20, r=20, t=20, b=20)
    )
    return fig

# =============================================================================
# HOME & OVERVIEW SECTION
# =============================================================================
if nav == "🏠 Home & Overview":
    # Hero Section
    st.markdown("""
<div class="hero-bg">
<div class="particle" style="width:10px; height:10px; left:10%; animation-duration:25s; animation-delay:0s;"></div>
<div class="particle" style="width:6px; height:6px; left:20%; animation-duration:30s; animation-delay:5s;"></div>
<div class="particle" style="width:8px; height:8px; left:35%; animation-duration:22s; animation-delay:2s;"></div>
<div class="particle" style="width:12px; height:12px; left:50%; animation-duration:28s; animation-delay:7s;"></div>
<div class="particle" style="width:5px; height:5px; left:65%; animation-duration:35s; animation-delay:3s;"></div>
<div class="particle" style="width:9px; height:9px; left:80%; animation-duration:20s; animation-delay:6s;"></div>
<div class="particle" style="width:7px; height:7px; left:90%; animation-duration:32s; animation-delay:1s;"></div>

<div style="position:relative; z-index:2; text-align:center;">
<h1 style="font-size:3.5rem; margin-bottom:0.5rem; letter-spacing:-2px;">
<span class="gradient-text">ILOE Insurance UAE</span>
</h1>
<p style="font-size:1.3rem; color:#a0a0a0; max-width:700px; margin:0 auto 2rem auto; line-height:1.6;">
The definitive interactive guide to the <b>Involuntary Loss of Employment</b> scheme — 
from legislative genesis to future evolution. Navigate history, calculate premiums, 
verify eligibility, and master the claims process.
</p>
<div style="display:flex; justify-content:center; gap:1rem; flex-wrap:wrap;">
<span style="background:rgba(0,245,255,0.15); color:#00f5ff; padding:0.5rem 1rem; border-radius:20px; font-size:0.85rem; border:1px solid rgba(0,245,255,0.3);">Federal Decree-Law No. 13/2022</span>
<span style="background:rgba(124,58,237,0.15); color:#a78bfa; padding:0.5rem 1rem; border-radius:20px; font-size:0.85rem; border:1px solid rgba(124,58,237,0.3);">Operational Since Jan 2023</span>
<span style="background:rgba(52,211,153,0.15); color:#34d399; padding:0.5rem 1rem; border-radius:20px; font-size:0.85rem; border:1px solid rgba(52,211,153,0.3);">90% Workforce Enrolled</span>
</div>
</div>
</div>
""", unsafe_allow_html=True)

    # Metrics Row
    cols = st.columns(4)
    metrics = [
        ("AED 350M+", "Total Compensation Paid", "💰"),
        ("90%", "Workforce Enrollment Rate", "📈"),
        ("60%", "Salary Replacement Rate", "🔄"),
        ("3 Months", "Max Benefit Duration", "⏱️")
    ]

    for col, (val, label, icon) in zip(cols, metrics):
        with col:
            st.markdown(f"""
<div class="metric-card">
<div style="font-size:2rem; margin-bottom:0.5rem;">{icon}</div>
<div class="metric-value">{val}</div>
<div class="metric-label">{label}</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # What is ILOE - Expandable deep dive
    with st.container():
        st.markdown("<h2 style='text-align:center; margin-bottom:2rem;'><span class='gradient-text'>What is ILOE Insurance?</span></h2>", unsafe_allow_html=True)

        c1, c2 = st.columns([1, 1])

        with c1:
            st.markdown("""
<div class="glass-card">
<h3 style="color:#00f5ff; margin-top:0;">🎯 The Core Concept</h3>
<p style="color:#ccc; line-height:1.8;">
The <b>Involuntary Loss of Employment (ILOE)</b> scheme is the UAE's first mandatory 
unemployment insurance system for the private and public sectors. Unlike traditional 
European welfare models funded by taxation, the UAE adopted a <b>self-funded contributory 
insurance pool</b> model where employees pay modest monthly premiums to insure against 
sudden job loss.
</p>
<p style="color:#ccc; line-height:1.8;">
Administered by <b>Dubai Insurance Company</b> with nine participating national insurers, 
the scheme represents a paradigm shift from the previous gratuity-only exit model to a 
structured social protection framework.
</p>
</div>
""", unsafe_allow_html=True)

        with c2:
            st.markdown("""
<div class="glass-card">
<h3 style="color:#7c3aed; margin-top:0;">⚙️ How It Works in 30 Seconds</h3>
<ol style="color:#ccc; line-height:2; padding-left:1.2rem;">
<li>Employee subscribes directly via <b>iloe.ae</b> or partner channels</li>
<li>Pays monthly premium (AED 5 or AED 10 + VAT based on salary tier)</li>
<li>Maintains continuous subscription for <b>minimum 12 months</b></li>
<li>Upon involuntary termination, submits claim within <b>30 days</b></li>
<li>Receives <b>60% of average basic salary</b> for up to 3 months</li>
<li>Lifetime cap: <b>12 monthly benefits</b> maximum</li>
</ol>
</div>
""", unsafe_allow_html=True)

    # The Insurance Pool Detail
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
<div class="glass-card">
<h3 style="color:#fbbf24; margin-top:0;">🏛️ The Insurance Pool Structure</h3>
<p style="color:#ccc; line-height:1.8;">
The ILOE scheme operates through a unique <b>public-private insurance pool</b>. Dubai Insurance Company 
serves as the lead administrator, with risk shared across nine national insurance companies. This 
structure ensures actuarial sustainability while leveraging private-sector operational efficiency.
</p>
<div style="display:flex; gap:1rem; flex-wrap:wrap; margin-top:1rem;">
<span style="background:rgba(251,191,36,0.15); color:#fbbf24; padding:0.4rem 0.8rem; border-radius:8px; font-size:0.8rem;">Dubai Insurance Co. (Lead)</span>
<span style="background:rgba(251,191,36,0.15); color:#fbbf24; padding:0.4rem 0.8rem; border-radius:8px; font-size:0.8rem;">Orient Insurance</span>
<span style="background:rgba(251,191,36,0.15); color:#fbbf24; padding:0.4rem 0.8rem; border-radius:8px; font-size:0.8rem;">Abu Dhabi National Takaful</span>
<span style="background:rgba(251,191,36,0.15); color:#fbbf24; padding:0.4rem 0.8rem; border-radius:8px; font-size:0.8rem;">Oman Insurance Co.</span>
<span style="background:rgba(251,191,36,0.15); color:#fbbf24; padding:0.4rem 0.8rem; border-radius:8px; font-size:0.8rem;">+5 Additional National Insurers</span>
</div>
</div>
""", unsafe_allow_html=True)

# =============================================================================
# HISTORY & LEGISLATION
# =============================================================================
elif nav == "📜 History & Legislation":
    st.markdown("<h1 style='text-align:center; margin-bottom:2rem;'><span class='gradient-text'>Genesis to Present</span></h1>", unsafe_allow_html=True)

    # Timeline visualization
    st.plotly_chart(create_timeline_chart(), use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Detailed Timeline Cards
    timeline_events = [
        {
            "year": "2020–2021",
            "title": "The Catalyst: COVID-19 Pandemic",
            "color": "#f472b6",
            "content": """
The global pandemic exposed critical vulnerabilities in the UAE labor market. With no formal 
unemployment safety net for expatriates (who constitute ~85% of the workforce), mass layoffs 
in hospitality, aviation, and retail sectors revealed the absence of income protection. 
<br><br>
<b>Key Realizations:</b>
<ul>
<li>End-of-service gratuity alone was insufficient for immediate income replacement</li>
<li>Residency visa dependencies created acute distress for terminated workers</li>
<li>The need for a structured, non-welfare insurance mechanism became evident</li>
<li>Global best practices from Germany's Arbeitslosenversicherung and Singapore's models were studied</li>
</ul>
"""
        },
        {
            "year": "2022",
            "title": "Legislative Architecture",
            "color": "#fbbf24",
            "content": """
<b>Federal Decree-Law No. 13 of 2022</b> concerning Involuntary Loss of Employment was issued, 
establishing the legal foundation. This was supplemented by:
<br><br>
<ul>
<li><b>Cabinet Resolution No. 97 of 2022:</b> Operationalized the decree into enforceable rules</li>
<li><b>Ministerial Decision No. 604 of 2022:</b> Defined premium structures, eligibility criteria, and claim procedures</li>
<li><b>MOHRE Circulars:</b> Mandated integration with work permit databases</li>
</ul>
<br>
The legislation deliberately chose an <b>employee-funded contributory model</b> to maintain 
fiscal neutrality and employer competitiveness, distinguishing it from tax-funded European systems.
"""
        },
        {
            "year": "January 2023",
            "title": "Operational Launch",
            "color": "#00f5ff",
            "content": """
The scheme went live on <b>1 January 2023</b>, marking a historic first for the GCC region. 
Initial challenges included:
<br><br>
<ul>
<li>Low initial awareness among blue-collar workers</li>
<li>Employer confusion about their non-financial but informational obligations</li>
<li>Technical integration delays with some free zone authorities</li>
<li>Processing bottlenecks during the first quarter as systems stabilized</li>
</ul>
<br>
Despite this, the digital-first approach (9 subscription channels, mobile apps, kiosks) 
achieved faster penetration than traditional paper-based social security rollouts.
"""
        },
        {
            "year": "2024–2025",
            "title": "Maturation & Scale",
            "color": "#34d399",
            "content": """
By end-2025, the scheme reached <b>~90% enrollment</b> among the targeted workforce. 
Key milestones:
<br><br>
<ul>
<li><b>AED 350+ million</b> disbursed in cumulative compensation benefits</li>
<li>Free zone alignment reached majority coverage (DMCC, DIFC, JAFZA, ADGM integrated)</li>
<li>Claim processing time reduced from initial 30 days to <b>14 working days</b></li>
<li>Automated MOHRE compliance checks began cross-referencing ILOE status with work permits</li>
</ul>
"""
        },
        {
            "year": "2026",
            "title": "Active Enforcement Era",
            "color": "#a78bfa",
            "content": """
The current phase is defined by <b>automated, non-negotiable compliance</b>:
<br><br>
<ul>
<li>Non-subscription fines (AED 400) are auto-flagged within weeks of permit issuance</li>
<li>Unpaid premiums beyond 3 months trigger additional AED 200 fines + arrears recovery</li>
<li>ILOE liabilities can now be <b>deducted from end-of-service entitlements</b></li>
<li>Work permit renewals and new visa applications are <b>blocked</b> for non-compliant employees</li>
<li>MOHRE arbitration no longer accepts "ignorance of requirement" as a valid defense</li>
</ul>
"""
        }
    ]

    for event in timeline_events:
        with st.container():
            st.markdown(f"""
<div style="border-left:4px solid {event['color']}; padding-left:1.5rem; margin-bottom:2rem; background:rgba(255,255,255,0.02); padding:1.5rem; border-radius:0 16px 16px 0;">
<div style="display:flex; align-items:center; gap:1rem; margin-bottom:0.5rem;">
<span style="background:{event['color']}; color:#0f0c29; padding:0.3rem 0.8rem; border-radius:8px; font-weight:700; font-size:0.9rem;">{event['year']}</span>
<h3 style="margin:0; color:{event['color']};">{event['title']}</h3>
</div>
<div style="color:#bbb; line-height:1.8;">
{event['content']}
</div>
</div>
""", unsafe_allow_html=True)

# =============================================================================
# PREMIUM CALCULATOR
# =============================================================================
elif nav == "📊 Premium Calculator":
    st.markdown("<h1 style='text-align:center; margin-bottom:2rem;'><span class='gradient-text'>Smart Premium Calculator</span></h1>", unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("💼 Input Your Details")

        basic_salary = st.number_input("Monthly Basic Salary (AED)", min_value=0, max_value=100000, value=8000, step=500)
        policy_duration = st.radio("Policy Duration", ["1 Year", "2 Years"], horizontal=True)
        vat_rate = 0.05  # 5% VAT

        # Auto-calculate tier
        if basic_salary <= 16000:
            tier = "A"
            monthly_premium = 5
            max_benefit = 10000
        else:
            tier = "B"
            monthly_premium = 10
            max_benefit = 20000

        months = 12 if policy_duration == "1 Year" else 24
        total_base = monthly_premium * months
        vat_amount = total_base * vat_rate
        total_with_vat = total_base + vat_amount

        monthly_comp = min(basic_salary * 0.60, max_benefit)
        max_total_claim = monthly_comp * 3  # 3 months per claim
        lifetime_cap = monthly_comp * 12 if monthly_comp * 12 <= max_benefit * 12 else max_benefit * 12

        st.session_state.calculated_premium = {
            "tier": tier,
            "monthly_premium": monthly_premium,
            "total": total_with_vat,
            "monthly_benefit": monthly_comp,
            "max_claim": max_total_claim
        }

        st.markdown("</div>", unsafe_allow_html=True)

        # Visual Breakdown
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("📋 Cost Breakdown")

        breakdown_data = pd.DataFrame({
            "Component": ["Base Premium", "VAT (5%)", "Total Payable"],
            "Amount (AED)": [total_base, vat_amount, total_with_vat]
        })

        fig = px.bar(breakdown_data, x="Component", y="Amount (AED)", 
                     color="Component", color_discrete_map={
                         "Base Premium": "#00f5ff",
                         "VAT (5%)": "#7c3aed",
                         "Total Payable": "#34d399"
                     })
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            showlegend=False,
            height=300
        )
        fig.update_xaxes(gridcolor='rgba(255,255,255,0.1)')
        fig.update_yaxes(gridcolor='rgba(255,255,255,0.1)')
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='glass-card' style='border-color:rgba(0,245,255,0.5);'>", unsafe_allow_html=True)
        st.subheader("🎯 Your Coverage Summary")

        st.markdown(f"""
<div style="text-align:center; margin:2rem 0;">
<div style="font-size:4rem; font-weight:800; background:linear-gradient(135deg, #00f5ff, #7c3aed); -webkit-background-clip:text; -webkit-text-fill-color:transparent;">
AED {monthly_comp:,.0f}
</div>
<div style="color:#888; margin-top:0.5rem;">Monthly Compensation if Claimed</div>
</div>

<table class="custom-table" style="margin-top:1rem;">
<tr><td style="color:#888;">Tier Classification</td><td style="text-align:right; font-weight:600; color:#00f5ff;">Category {tier}</td></tr>
<tr><td style="color:#888;">Monthly Premium</td><td style="text-align:right; font-weight:600;">AED {monthly_premium} + VAT</td></tr>
<tr><td style="color:#888;">Policy Duration</td><td style="text-align:right; font-weight:600;">{policy_duration}</td></tr>
<tr><td style="color:#888;">Total Premium (incl. VAT)</td><td style="text-align:right; font-weight:600; color:#34d399;">AED {total_with_vat:.2f}</td></tr>
<tr><td style="color:#888;">Max Per Claim (3 months)</td><td style="text-align:right; font-weight:600;">AED {max_total_claim:,.0f}</td></tr>
<tr><td style="color:#888;">Lifetime Cap</td><td style="text-align:right; font-weight:600; color:#fbbf24;">AED {max_benefit * 12:,.0f}</td></tr>
<tr><td style="color:#888;">Replacement Rate</td><td style="text-align:right; font-weight:600;">60% of Basic Salary</td></tr>
</table>
""", unsafe_allow_html=True)

        st.markdown("""
<div class="custom-info" style="margin-top:1.5rem;">
<b>💡 Pro Tip:</b> If your basic salary crosses AED 16,000 due to a promotion, 
upgrade to Category B immediately. Staying on Category A permanently caps your payout at AED 10,000/month 
regardless of actual salary.
</div>
""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # Salary vs Benefit Visualization
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("📈 Salary vs. Benefit Visualization")

    salaries = list(range(2000, 50001, 1000))
    benefits = [min(s * 0.6, 10000) if s <= 16000 else min(s * 0.6, 20000) for s in salaries]
    tiers = ["A" if s <= 16000 else "B" for s in salaries]

    df_viz = pd.DataFrame({"Salary": salaries, "Monthly Benefit": benefits, "Tier": tiers})

    fig2 = px.line(df_viz, x="Salary", y="Monthly Benefit", color="Tier",
                   color_discrete_map={"A": "#00f5ff", "B": "#7c3aed"})
    fig2.add_vline(x=16000, line_dash="dash", line_color="#fbbf24", annotation_text="Tier Threshold")
    fig2.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        height=400,
        xaxis_title="Monthly Basic Salary (AED)",
        yaxis_title="Monthly ILOE Benefit (AED)"
    )
    fig2.update_xaxes(gridcolor='rgba(255,255,255,0.1)')
    fig2.update_yaxes(gridcolor='rgba(255,255,255,0.1)')
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# =============================================================================
# ELIGIBILITY WIZARD
# =============================================================================
elif nav == "✅ Eligibility Wizard":
    st.markdown("<h1 style='text-align:center; margin-bottom:2rem;'><span class='gradient-text'>Eligibility & Exemption Wizard</span></h1>", unsafe_allow_html=True)

    st.markdown("""
<div class="custom-info">
<b>How to use:</b> Answer the following questions honestly. The wizard will determine your status: 
<b>Mandatory</b>, <b>Exempt</b>, or <b>Conditional</b>. This is for guidance only—always verify with MOHRE.
</div>
""", unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("🔍 Status Assessment")

        q1 = st.radio("1. Are you an employee (not an owner/investor) in the UAE?", ["Yes", "No", "I own the company I work for"])
        q2 = st.radio("2. What is your age?", ["Under 18", "18–60", "Over 60 / Retired with pension"])
        q3 = st.radio("3. What is your contract type?", ["Full-time permanent", "Temporary/Project-based", "Domestic worker (maid/nanny/driver)", "Commission-based only"])
        q4 = st.radio("4. Have you maintained ILOE subscription for 12+ consecutive months?", ["Yes", "No / Less than 12 months", "I have gaps >3 months"])
        q5 = st.radio("5. If terminated, was it involuntary (not resignation)?", ["Yes, redundancy/dismissal", "No, I resigned", "Mutual separation", "Don't know yet"])

        if st.button("🚀 Analyze My Status", type="primary"):
            # Logic tree
            if q1 == "I own the company I work for":
                result = "EXEMPT"
                color = "#fbbf24"
                msg = "Investors and business owners are explicitly exempt from ILOE under Article 3 of Ministerial Decision 604/2022."
            elif q2 == "Under 18":
                result = "EXEMPT"
                color = "#fbbf24"
                msg = "Juvenile workers (under 18) are exempt from mandatory ILOE subscription."
            elif q2 == "Over 60 / Retired with pension":
                result = "EXEMPT"
                color = "#fbbf24"
                msg = "Retirees receiving a pension who have taken up new employment are exempt."
            elif q3 == "Domestic worker (maid/nanny/driver)":
                result = "EXEMPT"
                color = "#fbbf24"
                msg = "Domestic helpers are explicitly excluded from the ILOE mandate."
            elif q3 == "Temporary/Project-based":
                result = "EXEMPT"
                color = "#fbbf24"
                msg = "Workers on temporary contracts are exempt from mandatory ILOE."
            elif q4 == "No / Less than 12 months" or q4 == "I have gaps >3 months":
                result = "NOT ELIGIBLE TO CLAIM"
                color = "#f44336"
                msg = "You must have 12 consecutive months of paid subscription without gaps exceeding 3 months to claim benefits."
            elif q5 == "No, I resigned" or q5 == "Mutual separation":
                result = "NOT ELIGIBLE TO CLAIM"
                color = "#f44336"
                msg = "Voluntary resignation or mutual separation disqualifies you from ILOE benefits. The termination must be involuntary per MOHRE records."
            elif q1 == "Yes" and q2 == "18–60" and q3 in ["Full-time permanent", "Commission-based only"] and q4 == "Yes" and q5 == "Yes, redundancy/dismissal":
                result = "ELIGIBLE"
                color = "#34d399"
                msg = "You meet all mandatory criteria. Ensure you file within 30 days of termination and maintain UAE residency during the claim period."
            else:
                result = "CONDITIONAL"
                color = "#00f5ff"
                msg = "Your status requires manual review. Commission-based workers may choose either tier. Ensure your termination reason in MOHRE system is not coded as 'resignation'."

            st.session_state.eligibility_result = {"result": result, "color": color, "msg": msg}

        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='glass-card' style='min-height:400px;'>", unsafe_allow_html=True)
        st.subheader("📊 Assessment Result")

        if 'eligibility_result' in st.session_state:
            res = st.session_state.eligibility_result
            st.markdown(f"""
<div style="text-align:center; padding:3rem 1rem;">
<div style="font-size:3rem; font-weight:800; color:{res['color']}; text-shadow: 0 0 20px {res['color']}80;">
{res['result']}
</div>
<div style="margin-top:2rem; color:#ccc; line-height:1.8; font-size:1.1rem;">
{res['msg']}
</div>
</div>
""", unsafe_allow_html=True)

            if res['result'] == "ELIGIBLE":
                st.markdown("""
<div class="custom-info">
<b>Next Steps:</b><br>
1. Gather last 6 months of bank statements showing basic salary<br>
2. Obtain MOHRE termination certificate<br>
3. Prepare IBAN and Emirates ID copies<br>
4. File claim at iloe.ae within 30 days<br>
5. Remain in UAE during processing
</div>
""", unsafe_allow_html=True)
            elif res['result'] == "NOT ELIGIBLE TO CLAIM":
                st.markdown("""
<div class="custom-danger">
<b>Action Required:</b><br>
If not yet subscribed, enroll immediately via iloe.ae. If you have gaps, you cannot claim now but should resume payments to reset your 12-month clock for future protection.
</div>
""", unsafe_allow_html=True)
        else:
            st.markdown("""
<div style="text-align:center; padding:4rem 1rem; color:#666;">
<div style="font-size:3rem; margin-bottom:1rem;">🔮</div>
<p>Complete the assessment on the left and click <b>Analyze</b> to see your status.</p>
</div>
""", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

    # Detailed Exemption Table
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("📋 Complete Exemption & Eligibility Matrix")

    exemption_df = pd.DataFrame({
        "Category": [
            "Private Sector Employees (Expat)",
            "Private Sector Employees (Emirati)",
            "Federal Government Employees",
            "Free Zone Employees",
            "Investors / Business Owners",
            "Domestic Helpers",
            "Temporary Contract Workers",
            "Juveniles (< 18 years)",
            "Retirees with Pension (new job)",
            "Commission-Only Workers"
        ],
        "ILOE Status": [
            "✅ Mandatory",
            "✅ Mandatory",
            "✅ Mandatory",
            "✅ Mandatory (most zones)",
            "❌ Exempt",
            "❌ Exempt",
            "❌ Exempt",
            "❌ Exempt",
            "❌ Exempt",
            "⚠️ Optional (choose tier)"
        ],
        "Legal Basis": [
            "Federal Decree-Law 13/2022 Art. 2",
            "Federal Decree-Law 13/2022 Art. 2",
            "Cabinet Resolution 97/2022",
            "MOHRE-Free Zone Agreements 2024-25",
            "Ministerial Decision 604/2022 Art. 3",
            "Ministerial Decision 604/2022 Art. 3",
            "Ministerial Decision 604/2022 Art. 3",
            "Ministerial Decision 604/2022 Art. 3",
            "Ministerial Decision 604/2022 Art. 3",
            "MOHRE Circular on Variable Income"
        ]
    })

    st.dataframe(exemption_df, use_container_width=True, hide_index=True)
    st.markdown("</div>", unsafe_allow_html=True)

# =============================================================================
# CLAIMS PROCESS
# =============================================================================
elif nav == "📑 Claims Process":
    st.markdown("<h1 style='text-align:center; margin-bottom:2rem;'><span class='gradient-text'>The Claims Command Center</span></h1>", unsafe_allow_html=True)

    # Flow visualization
    st.plotly_chart(create_benefit_flow(), use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Interactive Step-by-Step
    steps = [
        ("Step 1: Immediate Actions (Day 1–3)", "#00f5ff", [
            "Obtain official termination letter from employer",
            "Verify MOHRE cancellation reason is NOT 'resignation' or 'mutual agreement'",
            "Check ILOE subscription status: 12+ months continuous, no gaps >3 months",
            "Calculate expected benefit: 60% of average basic salary (last 6 months)",
            "Do NOT sign any document stating 'voluntary resignation' if termination was involuntary"
        ]),
        ("Step 2: Document Compilation (Day 3–7)", "#7c3aed", [
            "Emirates ID (front and back copies)",
            "Valid passport copy with residence visa page",
            "MOHRE termination certificate / labor dispute resolution document",
            "Bank statements for last 6 months showing basic salary credits",
            "Active UAE bank account IBAN (must remain valid during claim period)",
            "Proof of ILOE subscription continuity (payment receipts from iloe.ae)",
            "Any disciplinary records (if employer claims misconduct—you must rebut)"
        ]),
        ("Step 3: Digital Filing (Day 7–14)", "#fbbf24", [
            "Log in to iloe.ae using UAE Pass or registered credentials",
            "Navigate to 'Submit Claim' → Select 'Involuntary Loss of Employment'",
            "Upload all documents in PDF/JPG format (max file sizes apply)",
            "Enter correct IBAN—errors here are the #1 cause of payment delays",
            "Review pre-filled salary data; dispute if it doesn't match your records",
            "Submit and obtain claim reference number (save screenshot)"
        ]),
        ("Step 4: Review & Verification (Day 14–28)", "#34d399", [
            "Insurance pool reviews claim within 14 working days",
            "MOHRE database cross-checks termination reason and subscription history",
            "Bank verification of IBAN and salary history",
            "Possible request for additional documents (respond within 48 hours)",
            "If rejected, appeal window is 15 days with formal grievance to MOHRE"
        ]),
        ("Step 5: Payment & Continuation (Day 28+)", "#a78bfa", [
            "First payment deposited within 2 weeks of approval",
            "Subsequent monthly payments require confirmation of continued unemployment",
            "Recipient must remain in UAE; exiting suspends remaining payments",
            "If re-employed, benefits cease immediately (pro-rata for partial month)",
            "Lifetime cap reduced by number of months claimed"
        ])
    ]

    for i, (title, color, items) in enumerate(steps):
        with st.expander(title, expanded=(i==0)):
            st.markdown(f"""
<div style="border-left:4px solid {color}; padding-left:1rem;">
""", unsafe_allow_html=True)
            for item in items:
                st.markdown(f"<div style='margin:0.5rem 0; color:#ddd;'>✓ {item}</div>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

    # Critical Timeline Warning
    st.markdown("""
<div class="custom-danger" style="margin-top:2rem;">
<h4 style="color:#f44336; margin-top:0;">⏰ CRITICAL DEADLINE</h4>
<p style="margin:0;">
Claims must be submitted within <b>30 days</b> of termination date OR within 30 days of labor dispute resolution 
(if termination was contested). Missing this window is <b>irreversible</b>—no exceptions, no extensions. 
File on Day 1, not Day 28.
</p>
</div>
""", unsafe_allow_html=True)

    # Document Checklist Interactive
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("📦 Interactive Document Checklist")

    docs = [
        "Emirates ID (valid)",
        "Passport with residence visa",
        "MOHRE Termination Certificate",
        "6 Months Bank Statements (basic salary)",
        "Active UAE Bank IBAN",
        "ILOE Subscription Receipts (12 months)",
        "Employer Termination Letter",
        "Labor Dispute Resolution (if applicable)"
    ]

    cols = st.columns(4)
    checked_count = 0
    for idx, doc in enumerate(docs):
        with cols[idx % 4]:
            checked = st.checkbox(doc, key=f"doc_{idx}")
            if checked:
                checked_count += 1

    progress = checked_count / len(docs)
    st.progress(progress, text=f"Document Readiness: {int(progress*100)}%")

    if progress == 1.0:
        st.success("🎉 All documents ready! You can file immediately upon termination.")
    elif progress >= 0.75:
        st.warning("⚠️ Almost there. Gather the remaining documents before termination occurs.")
    else:
        st.info("ℹ️ Start collecting documents now. Do not wait for termination.")

    st.markdown("</div>", unsafe_allow_html=True)

# =============================================================================
# COMPLIANCE & PENALTIES
# =============================================================================
elif nav == "⚖️ Compliance & Penalties":
    st.markdown("<h1 style='text-align:center; margin-bottom:2rem;'><span class='gradient-text'>Compliance & Enforcement Engine</span></h1>", unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("💰 Penalty Calculator")

        months_unsubscribed = st.number_input("Months Without Subscription", min_value=0, max_value=24, value=6)
        salary_tier = st.selectbox("Your Salary Tier", ["Category A (≤AED 16,000)", "Category B (>AED 16,000)"])

        base_fine = 400
        monthly_premium = 5 if "A" in salary_tier else 10

        if months_unsubscribed > 3:
            additional_fine = 200
            recovery_months = months_unsubscribed - 3
        else:
            additional_fine = 0
            recovery_months = 0

        premium_recovery = recovery_months * monthly_premium
        total_penalty = base_fine + additional_fine + premium_recovery

        st.markdown(f"""
<table class="custom-table" style="margin-top:1rem;">
<tr><td style="color:#888;">Base Non-Subscription Fine</td><td style="text-align:right; font-weight:600;">AED {base_fine}</td></tr>
<tr><td style="color:#888;">Additional Fine (>3 months unpaid)</td><td style="text-align:right; font-weight:600;">AED {additional_fine}</td></tr>
<tr><td style="color:#888;">Premium Recovery ({recovery_months} months × AED {monthly_premium})</td><td style="text-align:right; font-weight:600;">AED {premium_recovery}</td></tr>
<tr style="border-top:2px solid rgba(255,255,255,0.2);"><td style="color:#f44336; font-weight:700;">TOTAL PENALTY</td><td style="text-align:right; font-weight:800; color:#f44336; font-size:1.2rem;">AED {total_penalty}</td></tr>
</table>
""", unsafe_allow_html=True)

        st.markdown("""
<div class="custom-warning" style="margin-top:1rem;">
<b>Enforcement Update 2026:</b> Unresolved penalties are now automatically deducted from 
end-of-service gratuity or wage protection system settlements. They also block new work permit applications.
</div>
""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("🚫 What Triggers Rejection")

        rejection_reasons = [
            ("Voluntary Resignation", "Employer codes termination as 'resignation' in MOHRE system. This is the #1 rejection cause."),
            ("Disciplinary Dismissal", "Termination under Labor Law No. 33 of 2021 Articles 44–47 (assault, fraud, breach of trust)."),
            ("Premium Gap >3 Months", "Any gap exceeding 3 consecutive months resets the 12-month qualifying period entirely."),
            ("Late Filing (>30 days)", "Absolute deadline. Day 31 = automatic rejection regardless of merit."),
            ("Residency Violation", "Claimant exits UAE or visa expires during the claim review period."),
            ("Fraudulent Employment", "Using a fictitious employer or forged documents to obtain subscription."),
            ("Labor Dispute Active", "Unresolved absence complaint or ongoing disciplinary proceeding at time of claim."),
            ("Non-Peaceful Protest", "Termination due to participation in unauthorized strikes or disruptive labor actions.")
        ]

        for reason, detail in rejection_reasons:
            with st.expander(f"❌ {reason}"):
                st.markdown(f"<p style='color:#ccc;'>{detail}</p>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

    # Enforcement Evolution
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("📅 Enforcement Evolution Timeline")

    enforcement_data = pd.DataFrame({
        "Period": ["2023 (Launch)", "2024 (Awareness)", "2025 (Integration)", "2026 (Active Enforcement)", "2027+ (Predicted)"],
        "Enforcement Level": [2, 4, 6, 9, 10],
        "Description": [
            "Voluntary enrollment, minimal penalties",
            "Fine issuance begins, manual checks",
            "Automated database cross-referencing",
            "Permit blocking, gratuity deduction, zero tolerance",
            "Predicted: Real-time payroll integration"
        ]
    })

    fig = px.bar(enforcement_data, x="Period", y="Enforcement Level", 
                 text="Description", color="Enforcement Level",
                 color_continuous_scale=["#00f5ff", "#7c3aed", "#f44336"])
    fig.update_traces(textposition='outside', textfont=dict(color='white', size=10))
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        height=400,
        showlegend=False,
        yaxis=dict(showticklabels=False, showgrid=False, zeroline=False),
        xaxis=dict(gridcolor='rgba(255,255,255,0.1)')
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# =============================================================================
# GLOBAL COMPARISON
# =============================================================================
elif nav == "🌍 Global Comparison":
    st.markdown("<h1 style='text-align:center; margin-bottom:2rem;'><span class='gradient-text'>Global Unemployment Insurance Models</span></h1>", unsafe_allow_html=True)

    st.plotly_chart(create_radar_chart(), use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Detailed Comparison Table
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("📊 Detailed Model Comparison")

    comparison_data = pd.DataFrame({
        "Feature": [
            "Funding Source",
            "Employee Contribution",
            "Employer Contribution",
            "Government Contribution",
            "Max Benefit Duration",
            "Replacement Rate",
            "Qualifying Period",
            "Claim Processing Time",
            "Coverage of Expatriates",
            "Digital-First Architecture"
        ],
        "UAE ILOE": [
            "Insurance Pool (Private)",
            "100% (AED 5/10 monthly)",
            "0%",
            "0% (Fiscal Neutral)",
            "3 months per claim",
            "60% of basic salary",
            "12 months continuous",
            "14 working days",
            "✅ Mandatory",
            "✅ Native digital"
        ],
        "Germany": [
            "Federal Agency",
            "~1.2% of gross salary",
            "~1.2% of gross salary",
            "Subsidies during crises",
            "6–24 months",
            "60–67% of net salary",
            "12 months in 30 months",
            "3–6 weeks",
            "✅ After qualifying period",
            "⚠️ Hybrid"
        ],
        "UK (UC)": [
            "General Taxation",
            "0% (via income tax)",
            "0%",
            "100%",
            "Up to 6 months",
            "~20–30% of earnings",
            "None (immediate)",
            "5+ weeks",
            "✅ Subject to residency",
            "⚠️ Legacy systems"
        ],
        "Singapore (EIS)": [
            "Insurance Fund",
            "Employee + Employer",
            "Employer matches",
            "0%",
            "6 months",
            "50–80% of salary",
            "12 months in 24 months",
            "3–4 weeks",
            "✅ Citizens/PRs",
            "✅ Modern digital"
        ],
        "France": [
            "Social Security",
            "Employee + Employer",
            "Significant portion",
            "Subsidies",
            "24 months",
            "57–75% of salary",
            "4 months in 28 months",
            "2–4 weeks",
            "⚠️ EU citizens prioritized",
            "⚠️ Bureaucratic"
        ]
    })

    st.dataframe(comparison_data, use_container_width=True, hide_index=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # UAE Unique Advantages
    st.markdown("<br>", unsafe_allow_html=True)
    cols = st.columns(3)
    advantages = [
        ("⚡", "Fiscal Neutrality", "Zero burden on government budget or employer payroll. Pure insurance mechanics."),
        ("🌐", "Expat Inclusive", "Unlike most global systems, ILOE explicitly covers the expatriate majority from Day 1."),
        ("📱", "Digital Native", "Built as a mobile-first, API-driven system—not a paper process digitized later.")
    ]

    for col, (icon, title, desc) in zip(cols, advantages):
        with col:
            st.markdown(f"""
<div class="glass-card" style="text-align:center; height:100%;">
<div style="font-size:3rem; margin-bottom:1rem;">{icon}</div>
<h4 style="color:#00f5ff; margin:0;">{title}</h4>
<p style="color:#888; font-size:0.9rem; margin-top:0.5rem;">{desc}</p>
</div>
""", unsafe_allow_html=True)

# =============================================================================
# FUTURE ROADMAP
# =============================================================================
elif nav == "🔮 Future Roadmap":
    st.markdown("<h1 style='text-align:center; margin-bottom:2rem;'><span class='gradient-text'>2026–2030 Strategic Roadmap</span></h1>", unsafe_allow_html=True)

    roadmap = [
        {
            "year": "2026",
            "title": "Active Enforcement & AI Claims",
            "progress": 85,
            "details": [
                "Full automation of compliance checks via MOHRE-Tawteen API integration",
                "AI-driven document verification reducing claim review to 7 working days",
                "Real-time premium deduction from WPS (Wage Protection System) salaries",
                "Cross-border GCC portability discussions initiated"
            ]
        },
        {
            "year": "2027",
            "title": "Sectoral Differentiation",
            "progress": 60,
            "details": [
                "Introduction of sector-specific risk tiers (construction vs. tech vs. hospitality)",
                "Premium adjustments for high-volatility industries",
                "Integration with Nafis program for Emirati workforce upskilling",
                "Employer co-contribution pilots in strategic sectors"
            ]
        },
        {
            "year": "2028",
            "title": "Gig & Platform Economy",
            "progress": 40,
            "details": [
                "Mandatory ILOE coverage for freelance permit holders (Dubai Freelance Visa, etc.)",
                "Proportional premium model for variable-income workers",
                "Integration with platform economy payroll APIs (Careem, Deliveroo, etc.)",
                "Micro-claim options for partial income loss"
            ]
        },
        {
            "year": "2029",
            "title": "Regional Harmonization",
            "progress": 25,
            "details": [
                "GCC-wide ILOE portability agreement (UAE contributions recognized in KSA, Qatar, etc.)",
                "Unified claim standards across Gulf jurisdictions",
                "Arabic-English multilingual AI claims assistant",
                "Blockchain-verified employment history for cross-border claims"
            ]
        },
        {
            "year": "2030",
            "title": "Predictive Protection",
            "progress": 15,
            "details": [
                "Predictive analytics identifying at-risk sectors before mass layoffs",
                "Preventive interventions: mandatory upskilling triggers when sectoral risk exceeds threshold",
                "Dynamic premium pricing based on individual career trajectory",
                "Full integration with UAE's Digital Identity and Tawteen platforms"
            ]
        }
    ]

    for item in roadmap:
        with st.container():
            st.markdown(f"""
<div style="background:rgba(255,255,255,0.03); border-radius:16px; padding:1.5rem; margin-bottom:1.5rem; border:1px solid rgba(255,255,255,0.05);">
<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:1rem;">
<div>
<span style="background:linear-gradient(135deg, #00f5ff, #7c3aed); color:white; padding:0.3rem 0.8rem; border-radius:8px; font-weight:700; font-size:0.9rem;">{item['year']}</span>
<span style="margin-left:1rem; font-size:1.2rem; font-weight:600; color:white;">{item['title']}</span>
</div>
<div style="color:#888; font-size:0.9rem;">Implementation: {item['progress']}%</div>
</div>
<div style="margin-bottom:1rem;">
  <div style="width:100%; background:rgba(255,255,255,0.1); border-radius:8px; overflow:hidden; height:8px;">
    <div style="width:{item['progress']}%; background:linear-gradient(90deg, #00f5ff, #7c3aed); height:100%;"></div>
  </div>
</div>
<ul style="color:#bbb; line-height:1.8; margin:0;">
""", unsafe_allow_html=True)
            for detail in item['details']:
                st.markdown(f"<li>{detail}</li>", unsafe_allow_html=True)
            st.markdown("</ul></div>", unsafe_allow_html=True)

    # Vision Statement
    st.markdown("""
<div class="glass-card" style="text-align:center; padding:3rem; margin-top:2rem; border-color:rgba(0,245,255,0.3);">
<h2 style="background:linear-gradient(135deg, #00f5ff, #7c3aed); -webkit-background-clip:text; -webkit-text-fill-color:transparent; margin-bottom:1rem;">
The 2030 Vision
</h2>
<p style="color:#ccc; font-size:1.1rem; line-height:1.8; max-width:800px; margin:0 auto;">
By 2030, ILOE will evolve from a reactive unemployment safety net into a <b>predictive workforce resilience platform</b>. 
Rather than merely compensating job loss, the system will anticipate displacement, trigger preventive upskilling, 
and ensure zero-income-gap transitions through real-time labor market integration. The UAE model—fiscally neutral, 
digitally native, and expatriate-inclusive—will serve as the blueprint for next-generation social protection in 
knowledge economies worldwide.
</p>
</div>
""", unsafe_allow_html=True)

# =============================================================================
# LEGAL FRAMEWORK DEEP DIVE
# =============================================================================
elif nav == "📚 Legal Framework Deep Dive":
    st.markdown("<h1 style='text-align:center; margin-bottom:2rem;'><span class='gradient-text'>Legislative Architecture</span></h1>", unsafe_allow_html=True)

    tabs = st.tabs(["📖 Decree-Law 13/2022", "⚖️ Cabinet Resolution 97", "📋 Ministerial Decision 604", "🔗 Labor Law 33/2021", "🏛️ Insurance Pool Structure"])

    with tabs[0]:
        st.markdown("""
<div class="glass-card">
<h3 style="color:#00f5ff;">Federal Decree-Law No. 13 of 2022</h3>
<p style="color:#ccc; line-height:1.8;">
The foundational legislation establishing ILOE as mandatory unemployment insurance across the UAE. 
Issued by HH Sheikh Khalifa bin Zayed Al Nahyan (may his soul rest in peace) and effective upon publication 
in the Official Gazette.
</p>
<h4 style="color:#7c3aed; margin-top:1.5rem;">Key Provisions:</h4>
<ul style="color:#bbb; line-height:1.8;">
<li><b>Article 1:</b> Definitions of 'Insured', 'Involuntary Loss of Employment', 'Basic Salary', and 'Insurance Pool'</li>
<li><b>Article 2:</b> Mandatory subscription requirement for all employees in private and federal sectors</li>
<li><b>Article 3:</b> Establishment of the Insurance Pool under MOHRE supervision</li>
<li><b>Article 4:</b> Premium collection mechanics and policy duration (1 or 2 years)</li>
<li><b>Article 5:</b> Benefit calculation methodology (60% of average basic salary)</li>
<li><b>Article 6:</b> Maximum benefit duration (3 consecutive months per claim)</li>
<li><b>Article 7:</b> Lifetime aggregate cap (12 monthly benefits)</li>
<li><b>Article 8:</b> Exemption categories (investors, domestic workers, juveniles, temporary workers, retirees)</li>
<li><b>Article 9:</b> Grounds for benefit suspension or forfeiture</li>
<li><b>Article 10:</b> MOHRE enforcement powers and penalty framework</li>
<li><b>Article 11:</b> Dispute resolution and grievance procedures</li>
<li><b>Article 12:</b> Relationship with other labor rights (end-of-service gratuity remains separate and additive)</li>
</ul>
</div>
""", unsafe_allow_html=True)

    with tabs[1]:
        st.markdown("""
<div class="glass-card">
<h3 style="color:#00f5ff;">Cabinet Resolution No. 97 of 2022</h3>
<p style="color:#ccc; line-height:1.8;">
Operationalizes Decree-Law 13/2022 into executable government policy. This resolution translates 
legislative principles into administrative procedures.
</p>
<h4 style="color:#7c3aed; margin-top:1.5rem;">Operational Mandates:</h4>
<ul style="color:#bbb; line-height:1.8;">
<li>Designation of Dubai Insurance Company as Pool Administrator</li>
<li>Approval of nine participating national insurance companies</li>
<li>MOHRE's role as regulatory supervisor and compliance enforcer</li>
<li>Integration with work permit (Tawteen) and Wage Protection System databases</li>
<li>Standardization of claim forms and digital submission protocols</li>
<li>Establishment of the 30-day claim filing deadline</li>
<li>Cross-border coordination protocols for employees transferring between GCC countries</li>
</ul>
</div>
""", unsafe_allow_html=True)

    with tabs[2]:
        st.markdown("""
<div class="glass-card">
<h3 style="color:#00f5ff;">Ministerial Decision No. 604 of 2022</h3>
<p style="color:#ccc; line-height:1.8;">
The granular implementation rules. This is the document employees and HR professionals interact with most directly.
</p>
<h4 style="color:#7c3aed; margin-top:1.5rem;">Detailed Rules:</h4>
<ul style="color:#bbb; line-height:1.8;">
<li><b>Article 3 (Exemptions):</b> Precise definitions of exempt categories including 'investor', 'domestic helper', 'temporary worker', 'juvenile', and 'retiree with pension'</li>
<li><b>Article 5 (Premium Tiers):</b> Category A (≤AED 16,000 basic salary, AED 5/month) and Category B (>AED 16,000, AED 10/month)</li>
<li><b>Article 6 (VAT):</b> Application of 5% VAT to first installment; subsequent installments VAT-exempt if paid annually</li>
<li><b>Article 7 (Subscription Channels):</b> Nine approved channels including iloe.ae, mobile app, Tasheel, ATMs, exchange houses, bank apps, SMS, and BOTIM</li>
<li><b>Article 9 (Claim Conditions):</b> 12-month continuous subscription, no gaps >3 months, involuntary termination only, no disciplinary dismissal, presence in UAE</li>
<li><b>Article 10 (Documentation):</b> Emirates ID, passport, visa, MOHRE termination certificate, 6-month bank statements, IBAN, subscription receipts</li>
<li><b>Article 12 (Penalties):</b> AED 400 for non-subscription; AED 200 for premium arrears beyond 3 months; recovery of unpaid premiums</li>
<li><b>Article 14 (Appeals):</b> 15-day window to appeal rejection to MOHRE; mandatory reconsideration by Insurance Pool within 14 days</li>
</ul>
</div>
""", unsafe_allow_html=True)

    with tabs[3]:
        st.markdown("""
<div class="glass-card">
<h3 style="color:#00f5ff;">Labor Law No. 33 of 2021 (Interaction)</h3>
<p style="color:#ccc; line-height:1.8;">
ILOE does not replace Labor Law protections—it complements them. Understanding the intersection is critical.
</p>
<h4 style="color:#7c3aed; margin-top:1.5rem;">Critical Intersections:</h4>
<ul style="color:#bbb; line-height:1.8;">
<li><b>Article 44 (Disciplinary Dismissal):</b> If terminated under Labor Law Article 44 (assault, fraud, breach of trust, intoxication), ILOE claim is automatically rejected</li>
<li><b>Article 45 (Termination Notice):</b> Minimum 30-day notice period; ILOE claim clock starts from actual last working day, not notice period start</li>
<li><b>Article 51 (End-of-Service Gratuity):</b> ILOE is paid <b>in addition to</b> gratuity, not instead. Employee receives both</li>
<li><b>Article 54 (Arbitrary Dismissal):</b> If termination is contested as arbitrary, ILOE claim is held pending labor court resolution. Once resolved, 30-day claim window opens</li>
<li><b>Article 65 (Working Hours):</b> Basic salary (used for ILOE calculation) must exclude overtime and allowances per Labor Law definitions</li>
</ul>
<div class="custom-warning">
<b>Key Insight:</b> A termination that is 'arbitrary' under Labor Law 33/2021 is still 'involuntary' for ILOE purposes. 
The employee can claim both labor court compensation AND ILOE benefits simultaneously.
</div>
</div>
""", unsafe_allow_html=True)

    with tabs[4]:
        st.markdown("""
<div class="glass-card">
<h3 style="color:#00f5ff;">Insurance Pool Governance</h3>
<p style="color:#ccc; line-height:1.8;">
The ILOE pool is not a government department—it is a regulated insurance consortium with unique risk-sharing mechanics.
</p>
<h4 style="color:#7c3aed; margin-top:1.5rem;">Pool Mechanics:</h4>
<ul style="color:#bbb; line-height:1.8;">
<li><b>Lead Administrator:</b> Dubai Insurance Company (DIC) handles claims processing, customer service, and MOHRE liaison</li>
<li><b>Risk Sharing:</b> Nine national insurers share claims liability proportionally based on market share</li>
<li><b>Reinsurance:</b> Excess-of-loss reinsurance protects the pool against catastrophic sectoral layoffs (e.g., airline industry collapse)</li>
<li><b>Actuarial Reserve:</b> Minimum 20% of annual premiums held in reserve per Central Bank insurance regulations</li>
<li><b>Surplus Distribution:</b> If claims are lower than projected, surplus is reinvested into premium stabilization (not profit distribution to insurers)</li>
<li><b>MOHRE Audit:</b> Annual actuarial review by MOHRE and UAE Central Bank to ensure solvency</li>
</ul>
<div class="custom-info">
<b>Participating Insurers (2026):</b> Dubai Insurance Co., Orient Insurance, Abu Dhabi National Takaful, 
Oman Insurance Co., Emirates Insurance Co., National General Insurance, Al Dhafra Insurance, 
Insurance House, and Union Insurance.
</div>
</div>
""", unsafe_allow_html=True)

# =============================================================================
# FAQ & RESOURCES
# =============================================================================
elif nav == "❓ FAQ & Resources":
    st.markdown("<h1 style='text-align:center; margin-bottom:2rem;'><span class='gradient-text'>Knowledge Base & Resources</span></h1>", unsafe_allow_html=True)

    faqs = [
        ("Can my employer pay my ILOE premium?", 
         "No. The law explicitly places the subscription obligation on the employee. Employers may inform staff about ILOE but cannot be compelled to pay premiums. Some employers choose to reimburse premiums as a benefit, but this is voluntary and not legally required."),
        ("What happens if I switch jobs?",
         "Your ILOE subscription continues uninterrupted as long as premiums are paid. Changing employers does not reset your 12-month qualifying period. Ensure your new employer's payroll system does not cause a gap in your subscription."),
        ("Does ILOE cover end-of-contract non-renewal?",
         "Yes. If your fixed-term contract expires and is not renewed by the employer (not due to your refusal), this constitutes involuntary loss of employment. You must still meet the 12-month subscription requirement and file within 30 days of contract expiry."),
        ("Can I claim if my company goes bankrupt?",
         "Absolutely. Company bankruptcy or liquidation is a classic involuntary termination trigger. In fact, ILOE was partly designed to protect workers in exactly this scenario, as gratuity payments from insolvent employers may be delayed or unavailable."),
        ("Is the 60% calculated on gross or basic salary?",
         "Basic salary only. Allowances (housing, transport, utility, phone, commissions, overtime) are excluded from the calculation. Review your MOHRE contract and payslips carefully—discrepancies between declared basic salary and actual basic salary can reduce your benefit."),
        ("What if my employer reports my basic salary lower than reality?",
         "ILOE benefits are based on the basic salary registered in MOHRE's system and reflected in your WPS records. If your employer under-declares your basic salary to save on gratuity or other liabilities, your ILOE benefit will be proportionally lower. This is a labor law violation—report it to MOHRE."),
        ("Can I subscribe if I'm currently unemployed?",
         "No. ILOE requires an active employment relationship at the time of subscription. You cannot retroactively insure yourself after termination. The 12-month clock starts from your first employed subscription month."),
        ("What is the 'lifetime cap' exactly?",
         "Over your entire working life in the UAE, you can receive a maximum of 12 monthly ILOE benefits, regardless of how many separate jobs or claims you have. If you claim 3 months in 2024, you have 9 months remaining for future claims. The cap resets only if you permanently exit and re-enter the UAE labor market under specific conditions (rare)."),
        ("Are free zone employees treated differently?",
         "Mostly no. Major free zones (DMCC, DIFC, JAFZA, ADGM, SHAMS, RAKEZ) have aligned with MOHRE and require ILOE for work permit issuance. However, some smaller free zones may have transitional arrangements. Always verify with your free zone authority."),
        ("What is the relationship between ILOE and EOS gratuity?",
         "They are completely separate and additive. Upon involuntary termination after 12+ months of service, you receive: (1) Statutory end-of-service gratuity from your employer per Labor Law 33/2021, AND (2) ILOE monthly benefits from the insurance pool. One does not reduce the other."),
        ("Can I claim ILOE if I take a new lower-paying job?",
         "No. ILOE benefits cease immediately upon commencement of new employment, regardless of salary level. The scheme is designed to bridge unemployment gaps, not subsidize underemployment."),
        ("What if my visa is cancelled before I file?",
         "You must maintain valid UAE residency during the entire claim period. If your visa is cancelled and you exit the country, remaining payments are suspended. Some insurers allow a 30-day grace period for visa renewal, but this is discretionary."),
        ("How is 'disciplinary dismissal' defined for ILOE rejection?",
         "Per Labor Law 33/2021 Articles 44–47, this includes: physical assault on employer/supervisor, fraudulent documentation, breach of trust (theft, embezzlement), disclosure of trade secrets, intoxication at work, and willful damage to employer property. The employer must prove this in MOHRE records—not merely allege it."),
        ("Can I pay premiums in advance for multiple years?",
         "Yes. You can purchase a 2-year policy upfront. This is recommended to avoid accidental lapses. The total is AED 120 (Cat A) or AED 240 (Cat B) plus 5% VAT on the first installment only."),
        ("What happens to my ILOE if I leave the UAE permanently?",
         "Your subscription terminates. If you return and rejoin the UAE workforce, you must restart the 12-month qualifying period from zero. Unused lifetime cap months remain reserved but cannot be claimed while outside the UAE labor market.")
    ]

    for question, answer in faqs:
        with st.expander(question):
            st.markdown(f"<p style='color:#ccc; line-height:1.8;'>{answer}</p>", unsafe_allow_html=True)

    # Official Resources
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("🔗 Official Resources & Contact")

    resources = [
        ("🌐 ILOE Official Portal", "https://iloe.ae", "Primary subscription, claims, and status checking"),
        ("📱 ILOE Mobile App", "iOS & Android", "Download via App Store / Google Play"),
        ("🏢 MOHRE Contact Centre", "80060", "Labor disputes, compliance issues, grievances"),
        ("📧 ILOE Support", "support@iloe.ae", "Technical issues, claim status inquiries"),
        ("📍 Tasheel / Tawjeeh", "Nationwide", "In-person subscription and document assistance"),
        ("🏦 Partner Banks", "Emirates NBD, ADCB, FAB, etc.", "Mobile banking integration for premium payment")
    ]

    for name, link, desc in resources:
        st.markdown(f"""
<div style="display:flex; justify-content:space-between; align-items:center; padding:1rem; background:rgba(255,255,255,0.03); border-radius:12px; margin-bottom:0.5rem; border:1px solid rgba(255,255,255,0.05);">
<div>
<div style="font-weight:600; color:white;">{name}</div>
<div style="font-size:0.85rem; color:#888;">{desc}</div>
</div>
<div style="color:#00f5ff; font-weight:600;">{link}</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # Disclaimer
    st.markdown("""
<div style="text-align:center; padding:2rem; color:#666; font-size:0.8rem; margin-top:2rem;">
<hr style="border-color:rgba(255,255,255,0.1); margin-bottom:1rem;">
<p>This application is an educational guide based on Federal Decree-Law No. 13/2022 and subsequent resolutions as of May 2026.</p>
<p>It does not constitute legal advice. Always verify current regulations with MOHRE (www.mohre.gov.ae) and the official ILOE portal (iloe.ae).</p>
<p>Legislation is subject to amendment. Last updated: May 2026.</p>
</div>
""", unsafe_allow_html=True)

# =============================================================================
# FOOTER (Always visible)
# =============================================================================
st.markdown("""
<style>
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)