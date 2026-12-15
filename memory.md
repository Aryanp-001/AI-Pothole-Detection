# Project memory

## Product intent & audience

- "PotholeVision AI" — AI Pothole Detection & Road Safety Reporting System (EDI Group 13 college project).
- Delivered as a Streamlit Python app (the React/browser-ONNX direction was superseded); original `best.py`/`app.py` Streamlit version is the live product.
- Core value: real YOLO11n inference on uploaded road images via Ultralytics — no fake/simulated results; honest error states for missing model or invalid images.
- Audience: college project judges/demo evaluators; must be visually impressive and technically genuine.

## Brand personality & voice

- Futuristic "AI startup product" tone: confident, technical, polished.
- All-caps section headings and CTAs ("START DETECTION", "POTHOLES DETECTED").
- Tagline: "Building smarter roads for a safer tomorrow."

## Visual design & UX direction

- Dark futuristic theme with neon-green glow accents; road/scan-line motif; theme lives in `assets/style.css`.
- Animated hero with scroll indicator; scroll-triggered animations across features, about, and a 5-step numbered workflow with connecting lines — must be preserved, not redesigned.
- Dashboard: upload with preview (filename, dimensions), confidence slider wired to real inference, Detect/Reset buttons, polished empty states.
- Results: 4 metric cards (total, highest/avg confidence, processing time), before/after comparison, detection table, download of annotated PNG.
- Session history + reset flows; hover effects, animated counters; multi-page app (Home, About, How It Works, Technology) via `st.navigation`; fully responsive.

## Decisions, constraints & rationale

- App verified end-to-end with the user's real `best.pt` (classes `{0: 'pothole'}`); model loads via `@st.cache_resource` with `YOLO("best.pt")` from project root.
- All outputs (counts, confidence, boxes, processing time) derive from actual predictions; slider genuinely affects results (verified 0.10→2, 0.80→0 detections).
- Fixed bugs: hero `st.page_link` crash (replaced with styled anchor-link buttons), detection-result session-state `KeyError` on post-click rerun, missing stored original image for comparison view, stray Node lockfile removed.
- `detection.py` and `sections.py` modular structure; all CSS/asset paths verified; `requirements.txt` covers dependencies.
- No invented names, achievements, or statistics.

## Open questions & assumptions

- User runs locally with `pip install -r requirements.txt` + `streamlit run app.py`, `best.pt` in project root — assumed working since tests passed in harness.
- Assumes current Streamlit design/animations satisfy the original spec; no further parity concerns raised.
- Possible future tuning of animations/sections after user reviews the app.