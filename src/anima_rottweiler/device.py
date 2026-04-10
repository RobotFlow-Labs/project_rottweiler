"""Dual compute device abstraction — MLX + CUDA mandatory."""
import os

BACKEND = os.environ.get("ANIMA_BACKEND", "auto")

if BACKEND == "auto":
    try:
        import mlx.core as mx
        BACKEND = "mlx"
    except ImportError:
        import torch
        BACKEND = "cuda" if torch.cuda.is_available() else "cpu"

def get_backend():
    return BACKEND

def get_device():
    if BACKEND == "mlx":
        return "mlx"
    elif BACKEND == "cuda":
        import torch
        return torch.device("cuda")
    else:
        import torch
        return torch.device("cpu")
