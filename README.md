# PotholeVision AI — Streamlit Application

**AI-Based Pothole Detection and Road Safety Reporting System**
**EDI Group 13 · EDI college project**

A premium, dark-futuristic Streamlit app that runs **genuine YOLO11n inference** with your trained `best.pt` weights. Every pothole count, confidence score and bounding box comes from the actual model — nothing is simulated.

---

## Project structure

```
EDI_Group13/
├── app.py                  # Main Streamlit application (all pages + dashboard)
├── detection.py            # Cached YOLO11n loading + real inference + box drawing
├── sections.py             # Hero, features, about, workflow, technology, footer
├── requirements.txt        # Python dependencies
├── best.pt                 # ← YOUR trained YOLO11n weights (place here)
├── README.md
├── assets/
│   ├── style.css           # Dark neon theme, animations, widget styling
│   └── images/             # Landing page visuals
└── .streamlit/
    └── config.toml         # Streamlit theme
```

## 1. Setup — Windows laptop with VS Code

1. Install **Python 3.10–3.12** from python.org (tick *"Add Python to PATH"*).
2. Open the project folder in **VS Code** (File → Open Folder).
3. Open a terminal in VS Code (`Ctrl + ~`) and run:

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

4. Add your model: copy your trained **`best.pt`** into the project root, next to `app.py`.

5. Run the app:

```bat
streamlit run app.py
```

The dashboard opens at `http://localhost:8501`. To deactivate the virtual environment later, run `deactivate`.

## 2. Setup — Google Colab

```python
!pip install -q streamlit ultralytics opencv-python-headless pillow numpy pandas

# Your trained weights live in Drive:
from google.colab import drive
drive.mount('/content/drive')

# detection.py automatically falls back to:
#   /content/drive/MyDrive/EDI_Group13/runs/pothole_yolo11n/weights/best.pt
# Or copy it next to app.py:
# !cp /content/drive/MyDrive/EDI_Group13/runs/pothole_yolo11n/weights/best.pt .

!wget -qO- ipv4.icanhazip.com   # note the IP shown, you'll use it as the tunnel password

!streamlit run app.py & npx localtunnel --port 8501
```

Open the `https://…loca.lt` URL, paste the IP from the previous step as the tunnel password.

## 3. Model configuration

The model is loaded **once** via `@st.cache_resource` — never reloaded between reruns.

- Default path: `best.pt` in the app root (`model = YOLO("best.pt")` behavior).
- Custom location: set the `POTHOLE_MODEL_PATH` environment variable, e.g.
  `set POTHOLE_MODEL_PATH=D:\models\best.pt` (Windows) or `export POTHOLE_MODEL_PATH=…` (Colab/Linux).
- If `best.pt` is missing, the app shows a clear **MODEL MISSING** state and the dashboard stays disabled — it never shows fake results.

## 4. Using the dashboard

1. **Detection Dashboard** in the sidebar navigation.
2. Upload a road photo (JPG / JPEG / PNG, up to 15 MB) — preview shows name and dimensions.
3. Adjust the **confidence threshold** slider (applied to real model output).
4. Click **DETECT POTHOLES** — a scanning animation runs while the model processes.
5. Review the four stat cards (total potholes, highest / average confidence, processing time), the original-vs-detected comparison, and the per-detection table with real confidence values.
6. **DOWNLOAD DETECTED IMAGE** saves the annotated PNG with actual boxes.
7. **RESET** clears the current image; **Session History** keeps real results from this session with individual download buttons.

## 5. Notes

- All inference happens on your machine; images are never uploaded anywhere.
- Works in Colab, local VS Code, and any machine where the dependencies install.
- `detection.py` handles the PIL → NumPy/OpenCV conversions and draws YOLO-style labeled boxes.
