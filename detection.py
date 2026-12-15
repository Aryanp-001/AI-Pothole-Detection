"""
Real YOLO11n inference engine for PotholeVision AI (EDI Group 13).

Every detection, confidence score and bounding box comes from the actual
trained `best.pt` model. Nothing here is simulated.
"""

import os
import time

import cv2
import numpy as np
from PIL import Image
from ultralytics import YOLO

MODEL_PATH = os.environ.get("POTHOLE_MODEL_PATH", "best.pt")
CLASS_NAME = "pothole"
NMS_IOU = 0.45


def find_model() -> str | None:
    """Return the model path if it exists, checking the root dir and Drive paths."""
    if os.path.exists(MODEL_PATH):
        return MODEL_PATH
    # Common Google Drive / Colab location used during training.
    colab_path = "/content/drive/MyDrive/EDI_Group13/runs/pothole_yolo11n/weights/best.pt"
    if os.path.exists(colab_path):
        return colab_path
    return None


def load_model() -> YOLO:
    """Load the trained YOLO11n model once, cached by @st.cache_resource in app.py."""
    path = find_model()
    if path is None:
        raise FileNotFoundError(
            "Model file `best.pt` was not found in the application root directory. "
            "Place your trained YOLO11n weights next to app.py (or set POTHOLE_MODEL_PATH)."
        )
    return YOLO(path)


def run_detection(model: YOLO, image: Image.Image, conf_threshold: float) -> dict:
    """
    Run genuine YOLO11n inference on a PIL image.

    Returns a dict with the annotated image plus real counts/scores:
        annotated  -> PIL.Image with bounding boxes drawn by the model
        boxes      -> list of {class, confidence, xyxy} from raw predictions
        count      -> number of potholes detected
        highest    -> highest confidence (0.0 when nothing detected)
        average    -> mean confidence (0.0 when nothing detected)
        elapsed_ms -> inference time in milliseconds
    """
    frame = cv2.cvtColor(np.array(image.convert("RGB")), cv2.COLOR_RGB2BGR)

    t0 = time.perf_counter()
    results = model.predict(frame, conf=conf_threshold, iou=NMS_IOU, verbose=False)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    result = results[0]
    boxes = []
    for b in result.boxes:
        boxes.append(
            {
                "class": result.names.get(int(b.cls.item()), CLASS_NAME),
                "confidence": float(b.conf.item()),
                "xyxy": [float(v) for v in b.xyxy[0].tolist()],
            }
        )
    # Highest-confidence first for the detection table.
    boxes.sort(key=lambda x: x["confidence"], reverse=True)

    confidences = [b["confidence"] for b in boxes]
    annotated_bgr = cv2.cvtColor(
        draw_custom_boxes(frame, boxes), cv2.COLOR_BGR2RGB
    )

    return {
        "annotated": Image.fromarray(annotated_bgr),
        "boxes": boxes,
        "count": len(boxes),
        "highest": max(confidences) if confidences else 0.0,
        "average": float(np.mean(confidences)) if confidences else 0.0,
        "elapsed_ms": elapsed_ms,
    }


def draw_custom_boxes(frame_bgr: np.ndarray, boxes: list[dict]) -> np.ndarray:
    """Draw neon-green bounding boxes with confidence labels, YOLO-plot style."""
    out = frame_bgr.copy()
    h, w = out.shape[:2]
    line_w = max(2, round(min(h, w) / 300))
    font_scale = max(0.45, min(h, w) / 1400)
    accent = (20, 255, 57)  # BGR neon green

    for i, b in enumerate(boxes):
        x1, y1, x2, y2 = [int(v) for v in b["xyxy"]]
        cv2.rectangle(out, (x1, y1), (x2, y2), accent, line_w)

        label = f"{CLASS_NAME} {b['confidence'] * 100:.0f}%"
        (tw, th), baseline = cv2.getTextSize(
            label, cv2.FONT_HERSHEY_SIMPLEX, font_scale, max(1, line_w // 2)
        )
        ly = y1 - th - baseline - 6
        if ly < 0:
            ly = y1 + line_w
        cv2.rectangle(out, (x1, ly), (x1 + tw + 8, ly + th + baseline + 6), accent, -1)
        cv2.putText(
            out,
            label,
            (x1 + 4, ly + th + 2),
            cv2.FONT_HERSHEY_SIMPLEX,
            font_scale,
            (4, 16, 4),
            max(1, line_w // 2),
            cv2.LINE_AA,
        )
    return out
