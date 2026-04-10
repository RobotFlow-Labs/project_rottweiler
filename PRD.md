# ROTTWEILER: Strong Baseline: Multi-UAV Tracking via YOLOv12 with BoT-SORT-ReID — Implementation PRD
## ANIMA Wave-10 WARDOG Module #2

**Status:** Scaffold
**Version:** 0.1
**Date:** 2026-04-10
**Paper:** Strong Baseline: Multi-UAV Tracking via YOLOv12 with BoT-SORT-ReID
**ArXiv:** https://arxiv.org/abs/2503.17237
**Repo:** https://github.com/wish44165/YOLOv12-BoT-SORT-ReID
**Compute:** GPU-NEED
**Defense Score:** 41/50
**Tier:** T1

## 1. Executive Summary
YOLOv12 detector + BoT-SORT tracker + ReID module for thermal IR multi-UAV tracking. REBASE TO YOLO26.

Key result: 4th place Anti-UAV Challenge, thermal IR multi-UAV tracking

This module is part of Wave-10 WARDOG, focused on UAV/drone defense for the Shenzhen Robot Fair demo.
This module MUST use YOLO26 (Ultralytics Jan 2026) as the detection backbone.

## 2. Paper Verification Status
- [ ] Paper read completely
- [ ] Reference repo cloned and tested
- [ ] Datasets confirmed accessible
- [ ] Metrics appear reproducible
- [ ] No red flags found
- **Verdict:** PENDING

## 3. What We Take From The Paper
YOLOv12 detector + BoT-SORT tracker + ReID module for thermal IR multi-UAV tracking. REBASE TO YOLO26.

## 4. What We Skip
- Components not relevant to UAV/drone defense
- Non-edge-deployable architectures (unless for server-side only)
- Proprietary dataset dependencies

## 5. What We Adapt
- Integrate with YOLO26 base detector (Ultralytics Jan 2026)
- Train on 1.8M mega UAV dataset + VisDrone + UAVDT
- Dual compute: MLX (Apple Silicon) + CUDA (Vast.ai GPU)
- Edge deployment path for Shenzhen demo

## 6. Architecture
- **Input**: UAV imagery / sensor data
- **Backbone**: YOLO26 (mandatory rebase)
- **Output**: Detection / tracking / classification results
- **Config**: Pydantic schema in configs/default.toml

## 7. Implementation Phases

### Phase 1 — Scaffold + Verification
- Project structure, configs, synthetic test fixtures
- Clone reference repo, run their demo
- Verify paper claims on their benchmark

### Phase 2 — Reproduce on Reference Dataset
- Implement core method
- Train/eval on paper's dataset
- Match paper metrics (±5%)

### Phase 3 — Adapt to Our Hardware
- Swap data pipeline for 1.8M UAV dataset
- Rebase detector to YOLO26 to MLX
- Real sensor inference tests

### Phase 4 — ANIMA Integration
- ROS2 bridge node
- Simulator integration
- Docker container
- API endpoints for stack composition

## 8. Datasets
| Dataset | Size | URL | Phase Needed |
|---------|------|-----|-------------|
| 1.8M Mega UAV | ~1.8M images | Internal | Phase 2-3 |
| VisDrone | ~10K images | github.com/VisDrone | Phase 2 |
| UAVDT | ~80K frames | uavdt.github.io | Phase 2 |

## 9. Dependencies on Other Wave Projects
| Needs output from | What it provides |
|------------------|------------------|
| YOLO26-UAV base | Fine-tuned YOLO26m on 1.8M dataset |

## 10. Success Criteria
- Reproduce paper metrics within ±5%
- Run on both MLX and CUDA backends
- Edge inference <100ms on target hardware
- Integration with ROS2 pipeline

## 11. Risk Assessment
- Paper may not reproduce (fallback: use as benchmark only)
- Code available
- Dataset access may be restricted
