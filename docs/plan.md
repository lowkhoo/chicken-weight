# Chicken Weight Estimation – Plan

## Goal
Estimate chicken weight from normal camera footage using:
- YOLOv8 for detection
- SAM for segmentation
- MiDaS for depth
- A regression model from visual features → weight

## Month 1 – Foundations
- Week 1: Environment, tools, repo, folder structure.
- Week 2: Get chicken images/videos, run YOLO, check detection quality.
- Week 3: Apply SAM on YOLO boxes to get clean chicken masks.
- Week 4: Run MiDaS on images, explore relationships between mask size, depth, and apparent size.

## Month 2 – Weight Model
- Engineer features from detection + segmentation + depth.
- Collect/label data with known weights.
- Train simple regression models (linear regression, random forest, etc.).
- Evaluate error (MAE, RMSE).

## Month 3 – End-to-end System
- Build a pipeline: input video → per-chicken weight estimate.
- Visualize results (boxes + predicted weights overlaid on video).
- Prepare a short demo + slides to present to industry partners.
