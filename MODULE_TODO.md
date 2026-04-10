# ROTTWEILER — Design & Implementation TODO

Paper: Strong Baseline: Multi-UAV Tracking via YOLOv12 with BoT-SORT-ReID (2026-04-10)
ArXiv: https://arxiv.org/abs/2503.17237
Defense Score: 41/50 | Tier: T1

## Paper Verification
- [ ] Read paper fully
- [ ] Clone reference repo (if exists): https://github.com/wish44165/YOLOv12-BoT-SORT-ReID
- [ ] Run reference repo demo/tests
- [ ] Identify gaps vs our hardware
- [ ] Document: take / skip / adapt
- [ ] Verdict: VERIFIED or KILLED

## Architecture Design
- [ ] Define input/output interfaces
- [ ] Map dependencies to other wave modules
- [ ] Choose backbone models (YOLO26 mandatory)
- [ ] Design config schema (Pydantic)
- [ ] Draw architecture diagram

## Phase 1 — Scaffold
- [x] pyproject.toml with dependencies
- [x] src/anima_rottweiler/ package structure
- [x] Config loading (TOML + Pydantic)
- [ ] Synthetic test fixtures
- [ ] Unit test skeleton
- [ ] Docker setup verification

## Phase 2 — Paper Reproduction
- [ ] Download reference dataset
- [ ] Implement core method
- [ ] Rebase detector to YOLO26 (Ultralytics)
- [ ] Train on reference dataset (GPU)
- [ ] Train on 1.8M mega UAV dataset
- [ ] Eval: match paper metrics (±5%)
- [ ] Document results in NEXT_STEPS.md

## Phase 3 — Hardware Adaptation
- [ ] Sensor data pipeline (ZED 2i / Unitree LiDAR)
- [ ] MLX port (Apple Silicon)
- [ ] CUDA optimization (Vast.ai GPU)
- [ ] Live inference test
- [ ] Performance benchmarks (FPS, latency, memory)

## Phase 4 — Integration
- [ ] ROS2 node (topic pub/sub)
- [ ] Simulator bridge (Gazebo)
- [ ] Docker container (extends wave10 base image)
- [ ] API endpoints for stack composition
- [ ] Integration tests
- [ ] README.md finalized
- [ ] Shenzhen demo ready
