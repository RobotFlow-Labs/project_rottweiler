# ANIMA ROTTWEILER — Wave 10 WARDOG

> **Paper**: Strong Baseline: Multi-UAV Tracking via YOLOv12 with BoT-SORT-ReID
> **ArXiv**: https://arxiv.org/abs/2503.17237
> **GitHub**: https://github.com/wish44165/YOLOv12-BoT-SORT-ReID
> **Defense Score**: 41/50 | **Tier**: T1
> **Wave**: 10 — WARDOG (War Dog Breeds)
> **Focus**: UAV/Drone Defense for Shenzhen Robot Fair

## Overview

YOLOv12 detector + BoT-SORT tracker + ReID module for thermal IR multi-UAV tracking. REBASE TO YOLO26.

**Key Result**: 4th place Anti-UAV Challenge, thermal IR multi-UAV tracking

## Quick Start

```bash
# Install dependencies
uv pip install -e ".[dev]"

# Run with auto-detected backend (MLX or CUDA)
python -m anima_rottweiler

# Explicit backend
ANIMA_BACKEND=mlx python -m anima_rottweiler
ANIMA_BACKEND=cuda python -m anima_rottweiler
```

## Project Structure

```
project_rottweiler/
├── src/anima_rottweiler/   # Source code
├── tests/                   # Unit tests
├── configs/                 # Configuration files
├── scripts/                 # Utility scripts
├── papers/                  # Paper PDF
├── docker/                  # Docker setup
├── CLAUDE.md               # Agent instructions
├── PRD.md                  # Production requirements
├── NEXT_STEPS.md           # Execution ledger
└── MODULE_TODO.md          # Implementation checklist
```

## Dual Compute

All code runs on both MLX (Apple Silicon) and CUDA (GPU server).
See `src/anima_rottweiler/device.py` for the abstraction layer.

## License

Research use only. See paper for original license terms.
