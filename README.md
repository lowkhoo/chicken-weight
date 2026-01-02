# Chicken Weight Estimation from VDO

Goal: Estimate chicken weight using only standard camera footage (no physical weighing devices), by combining detection (YOLO), segmentation (SAM), and depth estimation (MiDaS).

## Texg Stack

- Python 3.10
- Conda for environmenr management
- PyTorck
- YOLOv8 (Ultralytics) for chicken detection
- OpenCV for image/video processing
- Segment Anything Model (SAM) for segmentation
- MiDaS for monocular depth estimation

## Project Structure

- data/` – raw and processed images/videos
- notebooks/` – experiment notebooks
- src/` – main code (pipelines, models)
- docs/` – design docs, notes
- experiments/` – results and logs

## Status

Week 1:
- Environment created (`chicken-vision`)
- Core libraries installed (YOLO, OpenCV, SAM, MiDaS)
- Project structure initialized