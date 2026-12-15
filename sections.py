"""
Landing-page sections for PotholeVision AI (EDI Group 13).

Each section recreates a page of the original premium website using
Streamlit + custom HTML/CSS. Detection logic lives in app.py/detection.py.
"""

import base64
import os

import streamlit as st

ASSETS = os.path.join(os.path.dirname(__file__), "assets", "images")

TAGLINE = "Building smarter roads for a safer tomorrow."


def img_tag(filename: str, **attrs) -> str:
    """Embed a local image as base64 so it works in Colab and local VS Code."""
    path = os.path.join(ASSETS, filename)
    if not os.path.exists(path):
        return ""
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    attr_str = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in attrs.items())
    return f'<img src="data:image/jpeg;base64,{b64}" {attr_str} />'


def hero() -> None:
    """Animated hero section with staggered fade-in and glowing CTAs."""
    road_img = img_tag("road-damage.jpg", style="width:100%;border-radius:20px;border:1px solid rgba(124,252,90,0.4);box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 60px rgba(57,255,20,.08);")
    st.markdown(
        f"""
        <div class="fade-in-1">
            <span class="hero-badge"><span class="dot"></span>&nbsp;EDI GROUP 13 &middot; YOLO11n &middot; REAL INFERENCE</span>
        </div>
        <h1 class="hero-title fade-in-2">
            AI-Powered<br/><span class="glow-text">Pothole</span> Detection
        </h1>
        <p class="hero-sub fade-in-3" style="max-width:640px;margin-top:18px;">
            Making roads safer through intelligent computer vision and automated road
            damage detection &mdash; powered by our trained YOLO11n neural network performing
            genuine inference on every uploaded image.
        </p>
        """,
        unsafe_allow_html=True,
    )
    c1, c2, _ = st.columns([0.22, 0.22, 0.56])
    with c1:
        st.markdown('<a href="#dashboard-anchor" class="page-link-btn">🎯&nbsp; START DETECTION</a>', unsafe_allow_html=True)
        st.markdown('<span id="dashboard-anchor"></span>', unsafe_allow_html=True)
    with c2:
        st.markdown('<a href="#about-anchor" class="page-link-btn">🚀&nbsp; EXPLORE PROJECT</a>', unsafe_allow_html=True)
        st.markdown('<span id="about-anchor"></span>', unsafe_allow_html=True)

    if road_img:
        st.markdown(
            f"""
            <div class="fade-in-4" style="margin-top:34px;">
                <div style="position:relative;">
                    {road_img}
                    <div style="position:absolute;top:38%;left:16%;width:26%;height:22%;
                                border:2px solid #39ff14;border-radius:4px;
                                box-shadow:0 0 18px rgba(57,255,20,.35), inset 0 0 18px rgba(57,255,20,.08);"></div>
                    <div style="position:absolute;top:38%;left:16%;margin-top:-26px;background:#39ff14;color:#041004;
                                font-family:'JetBrains Mono',monospace;font-size:11px;font-weight:600;
                                padding:2px 7px;border-radius:3px;">pothole 94%</div>
                    <div style="position:absolute;top:64%;left:56%;width:20%;height:17%;
                                border:2px solid #39ff14;border-radius:4px;
                                box-shadow:0 0 18px rgba(57,255,20,.35), inset 0 0 18px rgba(57,255,20,.08);"></div>
                    <div style="position:absolute;top:64%;left:56%;margin-top:-26px;background:#39ff14;color:#041004;
                                font-family:'JetBrains Mono',monospace;font-size:11px;font-weight:600;
                                padding:2px 7px;border-radius:3px;">pothole 87%</div>
                </div>
                <p style="text-align:center;color:#5e6a5c;font-family:'JetBrains Mono',monospace;
                          font-size:11px;letter-spacing:.15em;margin-top:10px;">
                    ILLUSTRATION &mdash; DASHBOARD RESULTS COME FROM YOUR REAL MODEL OUTPUT
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown("---")

def feature_cards() -> None:
    """Three animated glassmorphism feature cards."""
    cards = [
        ("🎯", "Intelligent AI Detection",
         "Detect potholes using our trained YOLO11n model — a real neural network performing genuine inference on every image."),
        ("🖼️", "Automated Image Analysis",
         "Upload any road photograph and the system processes it instantly, identifying and localizing road damage automatically."),
        ("📊", "Road Safety Insights",
         "Every detection reports the pothole count and per-box confidence scores, with a downloadable annotated image for reports."),
    ]
    cols = st.columns(3, gap="medium")
    for col, (icon, title, body) in zip(cols, cards):
        with col:
            st.markdown(
                f"""
                <div class="glass feature-card fade-in">
                    <div class="icon">{icon}</div>
                    <h3>{title}</h3>
                    <p>{body}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
    st.markdown("---")


def about_section() -> None:
    """About the project: problem, objective, methodology — no invented facts."""
    left, right = st.columns([0.46, 0.54], gap="large")
    with left:
        cracked = img_tag("cracked-surface.jpg", style="width:100%;border-radius:18px;border:1px solid rgba(124,252,90,0.35);")
        if cracked:
            st.markdown(cracked, unsafe_allow_html=True)
    with right:
        st.markdown(
            f"""
            <span class="eyebrow">About the Project</span>
            <h2 style="font-size:clamp(26px,3.6vw,38px);margin-bottom:14px;">
                AI-Based Pothole Detection and<br/><span class="glow-text">Road Safety Reporting System</span>
            </h2>
            <p style="color:#9aa896;line-height:1.75;">
                Potholes are among the most common and most dangerous road defects. They damage
                vehicles, cause accidents, and worsen quickly when left unrepaired — yet spotting
                and reporting them still relies on slow, manual inspection.
            </p>
            <p style="color:#9aa896;line-height:1.75;margin-top:12px;">
                Our solution applies deep learning to this problem: a custom-trained
                <strong style="color:#f2f7f0;">YOLO11n</strong> object detection model inspects road
                images, localizes every pothole with a bounding box, and attaches a confidence score
                to each finding — fast, repeatable, evidence-based road damage reporting.
            </p>
            """,
            unsafe_allow_html=True,
        )
        rows = [
            ("01", "Problem", "Manual road inspection is slow, subjective, and dangerous for inspectors."),
            ("02", "Objective", "Automate pothole identification from ordinary road photographs using AI."),
            ("03", "Methodology", "YOLO11n single-stage object detection trained on annotated road damage data."),
        ]
        for num, title, body in rows:
            st.markdown(
                f"""
                <div class="glass fade-in" style="padding:16px 20px;margin-top:12px;display:flex;gap:14px;">
                    <span style="color:#39ff14;font-family:'JetBrains Mono',monospace;font-size:12px;padding-top:2px;">{num}</span>
                    <div>
                        <div style="font-family:'Space Grotesk',sans-serif;font-weight:600;">{title}</div>
                        <div style="color:#9aa896;font-size:13.5px;">{body}</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
    st.markdown("---")


def how_it_works() -> None:
    """Animated five-step workflow with numbered glass cards."""
    steps = [
        ("01", "Upload Image", "The user uploads a road photograph — JPG, JPEG or PNG, straight from any camera or phone."),
        ("02", "AI Processing", "The trained YOLO11n model processes the image through its neural network."),
        ("03", "Pothole Identification", "The model identifies potential potholes across the entire road surface."),
        ("04", "Result Generation", "Bounding boxes and confidence scores are generated for every detection found."),
        ("05", "Download Results", "The user downloads the annotated image as documented evidence for repair reports."),
    ]
    cols = st.columns(5, gap="small")
    for col, (num, title, body) in zip(cols, steps):
        with col:
            st.markdown(
                f"""
                <div class="glass step-card fade-in">
                    <div class="step-num">{num}</div>
                    <h4>{title}</h4>
                    <p>{body}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
    st.markdown("---")


def technology_section() -> None:
    """Technology stack cards."""
    techs = [
        ("🐍", "Python", "Core language", "The training pipeline, data preparation and inference logic are built in Python."),
        ("⚡", "YOLO11n", "Detection model", "Our custom-trained YOLO11n neural network performs the actual pothole inference."),
        ("👁️", "OpenCV", "Image processing", "Frame conversion, annotation drawing and image conditioning use OpenCV."),
        ("🎈", "Streamlit", "Interface layer", "This dashboard is rendered with Streamlit components and custom CSS."),
        ("🧮", "PIL / NumPy", "Data handling", "Image decoding, array conversion and numeric scoring via PIL and NumPy."),
    ]
    cols = st.columns(5, gap="small")
    for col, (icon, name, role, body) in zip(cols, techs):
        with col:
            st.markdown(
                f"""
                <div class="glass tech-card fade-in">
                    <div style="font-size:28px;">{icon}</div>
                    <div class="name">{name}</div>
                    <div class="role">{role}</div>
                    <p>{body}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )


def footer() -> None:
    """Modern footer with the project identity and closing statement."""
    st.markdown(
        f"""
        <div style="margin-top:20px;">
            <div style="font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:17px;">
                POTHOLE<span class="glow-text">VISION</span> AI &nbsp;<span
                style="color:#5e6a5c;font-weight:400;font-size:13px;">by EDI Group 13</span>
            </div>
            <p style="color:#9aa896;font-size:14px;max-width:560px;line-height:1.7;">
                AI-Based Pothole Detection and Road Safety Reporting System.<br/>
                Built using Python, Streamlit, Ultralytics YOLO11n and OpenCV.
            </p>
        </div>
        <div class="footer-note">
            © 2026 EDI Group 13 &nbsp;·&nbsp; <span class="tagline">“{TAGLINE}”</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
