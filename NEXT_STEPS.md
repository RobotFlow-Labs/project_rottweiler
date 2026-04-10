# ROTTWEILER — Execution Ledger

Resume rule: Read this file COMPLETELY before writing any code.
This project covers exactly ONE paper: Strong Baseline: Multi-UAV Tracking via YOLOv12 with BoT-SORT-ReID.

## 1. Working Rules
- Work only inside `project_rottweiler/`
- This wave has 33 parallel projects, 33 papers, 33 agents
- Prefix every commit with `[ROTTWEILER]`
- Stage only `project_rottweiler/` files
- Do NOT start dataset downloads until download gate is opened
- VERIFY THE PAPER BEFORE BUILDING ANYTHING
- YOLO26 REBASE MANDATORY — no outdated YOLO versions

## 2. The Paper
- **Title**: Strong Baseline: Multi-UAV Tracking via YOLOv12 with BoT-SORT-ReID
- **Date**: 2026-04-10
- **ArXiv**: https://arxiv.org/abs/2503.17237
- **Repo**: https://github.com/wish44165/YOLOv12-BoT-SORT-ReID
- **Compute**: GPU-NEED
- **Defense Score**: 41/50
- **Verification status**: PENDING

## 3. Datasets

### Required for this paper
| Dataset | Size | URL | Format | Phase Needed |
|---------|------|-----|--------|-------------|
| 1.8M Mega UAV | ~1.8M imgs | Internal | YOLO format | Phase 2-3 |
| VisDrone | ~10K imgs | github.com/VisDrone | COCO | Phase 2 |
| UAVDT | ~80K frames | uavdt.github.io | MOT | Phase 2 |

### Check shared volume first
/Volumes/AIFlowDev/RobotFlowLabs/datasets/
Many datasets are shared across projects. Check before downloading.

### Download
`bash scripts/download_data.sh`

## 4. Hardware
- **Mac Studio M-series**: MLX development
- **GPU Server (Vast.ai)**: CUDA training
- **ZED 2i**: Stereo perception
- **Unitree L2 LiDAR**: 3D fusion

## 5. Infrastructure
- **Datasets**: /Volumes/AIFlowDev/RobotFlowLabs/datasets/
- **ROS2 Bridge**: anima-ros2-bridge
- **Simulator**: anima-Ros2-Gazebo (`docker compose up`)
- **GPU Server**: Vast.ai RTX 4090

## 6. Active Execution Backlog
- [ ] Read paper completely
- [ ] Check reference repo (clone, deps, test run)
- [ ] Verify reported metrics are plausible
- [ ] Check for independent reproductions
- [ ] Identify required datasets
- [ ] Check shared dataset volume for existing data
- [ ] Write download_data.sh
- [ ] Design module architecture (update PRD.md)
- [ ] Implement Phase 1: scaffold + synthetic tests
- [ ] Implement Phase 2: reproduce on reference dataset
- [ ] Implement Phase 3: adapt to our hardware
- [ ] Implement Phase 4: integration (ROS2 + Simulator + Docker)

## 7. Session Log
| Date | Agent | What happened | Next |
|------|-------|---------------|------|
| 2026-04-10 | ANIMA Research Agent | Project scaffolded, mandatory docs created | Read paper, verify, clone repo |
