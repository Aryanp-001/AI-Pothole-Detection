"""
PotholeVision AI — AI-Based Pothole Detection and Road Safety Reporting System
EDI Group 13 · EDI college project.

Run:  streamlit run app.py
"""

import io
import os
import time

import streamlit as st
from PIL import Image

import detection
import sections

# ---------------------------------------------------------------- page setup
st.set_page_config(
    page_title="PotholeVision AI — EDI Group 13",
    page_icon="🕳️",
    layout="wide",
    initial_sidebar_state="expanded",
)

APP_DIR = os.path.dirname(os.path.abspath(__file__))
CSS_PATH = os.path.join(APP_DIR, "assets", "style.css")
with open(CSS_PATH, encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Brief animated intro overlay (pure CSS, does not block functionality).
st.markdown(
    """
    <div class="intro-overlay">
        <div style="font-size:40px;">🕳️</div>
        <div class="t1">POTHOLE<span class="glow-text">VISION</span> AI</div>
        <div class="t2">EDI Group 13 &middot; Initializing neural engine</div>
        <div class="bar"><span></span></div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------- model
@st.cache_resource(show_spinner="Loading YOLO11n model…")
def get_model():
    """Load the trained best.pt exactly once per session/server run."""
    return detection.load_model()


model = None
model_error = None
try:
    model = get_model()
except Exception as e:  # missing file, corrupt weights, import failure…
    model_error = str(e)


# ---------------------------------------------------------------- navigation
with st.sidebar:
    st.markdown(
        """
        <div style="font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:18px;margin-bottom:4px;">
            POTHOLE<span class="glow-text">VISION</span>
        </div>
        <p style="color:#5e6a5c;font-family:'JetBrains Mono',monospace;font-size:11px;
                  letter-spacing:.15em;margin:0 0 18px;">EDI GROUP 13</p>
        """,
        unsafe_allow_html=True,
    )
    page = st.radio(
        "Navigation",
        ["Home", "Detection Dashboard", "About Project", "How It Works", "Technology"],
        label_visibility="collapsed",
    )
    st.markdown("---")
    if model is not None:
        st.markdown(
            '<span class="hero-badge"><span class="dot"></span>&nbsp;MODEL READY</span>',
            unsafe_allow_html=True,
        )
        st.caption("YOLO11n · best.pt loaded and cached")
    else:
        st.markdown(
            '<span class="hero-badge" style="border-color:rgba(255,84,112,.5);'
            'background:rgba(255,84,112,.08);color:#ff8fa3;">'
            '<span class="dot" style="background:#ff5470;box-shadow:0 0 8px #ff5470;"></span>'
            '&nbsp;MODEL MISSING</span>',
            unsafe_allow_html=True,
        )
        st.caption("Place best.pt next to app.py — see README.")

    st.markdown(
        '<p style="color:#5e6a5c;font-family:\'JetBrains Mono\',monospace;font-size:11px;'
        'line-height:1.8;margin-top:26px;">Building smarter roads<br/>for a safer tomorrow.</p>',
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------- session state
if "history" not in st.session_state:
    # Real session history: entries are appended only after actual inference runs.
    st.session_state.history = []


def render_history_thumbs():
    """Show thumbnails of every detection performed in this session."""
    st.subheader("Session History")
    st.caption("Actual results from detections run in this session (most recent first).")
    cols = st.columns(min(4, len(st.session_state.history)))
    for i, entry in enumerate(reversed(st.session_state.history[:8])):
        col = cols[i % len(cols)]
        with col:
            st.image(entry["annotated"], use_container_width=True)
            st.markdown(
                f"""
                <div class="history-chip">
                    <div class="meta"><b>{entry['count']}</b> found &nbsp;·&nbsp;
                        {entry['avg'] * 100:.0f}% avg &nbsp;·&nbsp; {entry['ms']:.0f} ms</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            buf = io.BytesIO()
            entry["annotated"].save(buf, format="PNG")
            st.download_button(
                "Download",
                buf.getvalue(),
                file_name=entry["download_name"],
                key=f"dl_hist_{entry['id']}",
                use_container_width=True,
            )
    if st.button("Clear history", use_container_width=True):
        st.session_state.history = []
        st.rerun()


# ================================================================ PAGES
if page == "Home":
    sections.hero()
    st.subheader("Computer vision that keeps roads accountable")
    sections.feature_cards()
    sections.about_section()
    st.subheader("From a road photo to a documented report — in five steps")
    sections.how_it_works()
    st.subheader("Built on a proven stack")
    sections.technology_section()
    sections.footer()

elif page == "About Project":
    st.markdown('<span class="eyebrow">About the Project</span>', unsafe_allow_html=True)
    st.subheader("AI-Based Pothole Detection and Road Safety Reporting System")
    sections.about_section()
    sections.footer()

elif page == "How It Works":
    st.markdown('<span class="eyebrow">Workflow</span>', unsafe_allow_html=True)
    st.subheader("How it works")
    sections.how_it_works()
    sections.footer()

elif page == "Technology":
    st.markdown('<span class="eyebrow">Technology Stack</span>', unsafe_allow_html=True)
    st.subheader("Built on a proven stack")
    sections.technology_section()
    sections.footer()

else:  # ------------------------------------------------------ Detection Dashboard
    st.markdown('<span class="eyebrow">Detection Dashboard</span>', unsafe_allow_html=True)
    st.subheader("Run the model")
    st.caption("Upload a road image and run genuine YOLO11n inference — every box and score "
               "below comes from the neural network itself.")

    if model_error:
        st.error(f"**Model could not be loaded.** {model_error}", icon="⚠️")
        st.info(
            "**How to fix:** place your trained `best.pt` in the same folder as `app.py`, "
            "or set the `POTHOLE_MODEL_PATH` environment variable to its full path. "
            "The dashboard below stays disabled until a valid model is found — no fake "
            "results are ever shown.",
            icon="💡",
        )
        sections.footer()
        st.stop()

    left, right = st.columns([0.52, 0.48], gap="large")

    with left:
        st.markdown("#### Road Image")
        uploaded = st.file_uploader(
            "Upload a road image",
            type=["jpg", "jpeg", "png"],
            help="Drag & drop or browse. JPG, JPEG and PNG up to 15 MB.",
        )

        original_image: Image.Image | None = None
        if uploaded is None:
            st.markdown(
                """
                <div class="glass" style="padding:56px 24px;text-align:center;">
                    <div style="font-size:46px;margin-bottom:14px;">📤</div>
                    <div style="font-family:'Space Grotesk',sans-serif;font-weight:600;font-size:16px;">
                        Upload a road image</div>
                    <p style="color:#9aa896;font-size:13.5px;max-width:340px;margin:8px auto 0;">
                        Drag &amp; drop an image above, or click Browse files.
                        JPG, JPEG and PNG supported.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            if uploaded.size > 15 * 1024 * 1024:
                st.error("Image is too large. Please upload an image under 15 MB.", icon="⚠️")
            else:
                try:
                    original_image = Image.open(uploaded).convert("RGB")
                    original_image.load()
                except Exception:
                    st.error(
                        "This image appears to be corrupted or unreadable. "
                        "Please upload a valid JPG, JPEG or PNG file.",
                        icon="⚠️",
                    )

        if original_image is not None:
            st.caption(
                f"**{uploaded.name}** · {original_image.width} × {original_image.height} px · "
                f"{uploaded.size / 1024:.0f} KB"
            )
            st.image(original_image, use_container_width=True)

    with right:
        st.markdown("#### Detection Settings")
        conf_threshold = st.slider(
            "Confidence threshold",
            min_value=0.05,
            max_value=0.95,
            value=0.40,
            step=0.05,
            help="Lower values surface more candidate potholes (more false positives); "
                 "higher values keep only the most certain detections. Applied directly "
                 "to the model's raw output.",
        )

        col_a, col_b = st.columns(2)
        run_clicked = col_a.button(
            "Detect Potholes", type="primary", use_container_width=True,
            disabled=original_image is None,
        )
        reset_clicked = col_b.button(
            "Reset", use_container_width=True, disabled=original_image is None,
        )

        st.markdown(
            """
            <p style="color:#9aa896;font-size:13.5px;line-height:1.65;margin-top:14px;">
                Detection runs the trained model on the uploaded photo, draws bounding
                boxes around each pothole, and reports every confidence score it produced.
                Results appear below when processing finishes.</p>
            """,
            unsafe_allow_html=True,
        )

    # ---- reset
    if reset_clicked:
        st.session_state.pop("last_result", None)
        st.rerun()

    # ---- run real inference
    result = st.session_state.get("last_result")
    if run_clicked and original_image is not None:
        with st.spinner("Running YOLO11n neural network…"):
            res = detection.run_detection(model, original_image, conf_threshold)
        result = {
            "result": res,
            "name": uploaded.name,
            "conf": conf_threshold,
            "original": original_image.copy(),
        }
        st.session_state.last_result = result

    # ---- render results
    if result is not None:
        res = result["result"]
        st.markdown("---")
        found = res["count"] > 0
        if found:
            st.success(f"**POTHOLES DETECTED** — {res['count']} instance(s) above the "
                       f"{result['conf']:.2f} confidence threshold.", icon="✅")
        else:
            st.warning(f"**NO POTHOLES DETECTED** above the {result['conf']:.2f} threshold. "
                       "Try lowering the confidence threshold and running detection again.",
                       icon="🔍")

        st.markdown("#### Analysis Results")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Total Potholes Detected", str(res["count"]))
        m2.metric("Highest Confidence", f"{res['highest'] * 100:.1f}%")
        m3.metric("Average Confidence", f"{res['average'] * 100:.1f}%")
        m4.metric("Processing Time", f"{res['elapsed_ms']:.0f} ms")

        c_orig, c_det = st.columns(2, gap="medium")
        with c_orig:
            st.markdown('<div class="compare-label">Original Image</div>',
                        unsafe_allow_html=True)
            st.image(result["original"], use_container_width=True)
        with c_det:
            st.markdown('<div class="compare-label">AI-Detected Image</div>',
                        unsafe_allow_html=True)
            st.image(res["annotated"], use_container_width=True)

        st.markdown("#### Detection Information")
        if found:
            import pandas as pd  # local import keeps startup light

            table = pd.DataFrame(
                [
                    {
                        "Detection": f"#{i + 1:02d}",
                        "Class": b["class"],
                        "Confidence": f"{b['confidence'] * 100:.1f}%",
                        "X-min": round(b["xyxy"][0], 1),
                        "Y-min": round(b["xyxy"][1], 1),
                        "X-max": round(b["xyxy"][2], 1),
                        "Y-max": round(b["xyxy"][3], 1),
                    }
                    for i, b in enumerate(res["boxes"])
                ]
            )
            st.dataframe(table, use_container_width=True, hide_index=True)
        else:
            st.info("The model produced no detections above the selected threshold.", icon="ℹ️")

        # Download button — the PNG contains the real boxes drawn above.
        buf = io.BytesIO()
        res["annotated"].save(buf, format="PNG")
        stem = os.path.splitext(result["name"])[0]
        st.download_button(
            "DOWNLOAD DETECTED IMAGE",
            buf.getvalue(),
            file_name=f"pothole_detection_{stem}.png",
            mime="image/png",
            type="primary",
            use_container_width=True,
        )

        # Record this genuine result into session history (once per run).
        entry_id = f"{result['name']}_{res['elapsed_ms']:.2f}_{time.time()}"
        st.session_state.history.append(
            {
                "id": entry_id,
                "annotated": res["annotated"],
                "count": res["count"],
                "avg": res["average"],
                "ms": res["elapsed_ms"],
                "download_name": f"pothole_detection_{stem}.png",
            }
        )

    if st.session_state.history:
        st.markdown("---")
        render_history_thumbs()

    sections.footer()
