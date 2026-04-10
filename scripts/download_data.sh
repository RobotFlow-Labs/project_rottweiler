#!/bin/bash
# Download datasets for this project
# Checks shared volume first, only downloads what's missing
set -euo pipefail

SHARED="/Volumes/AIFlowDev/RobotFlowLabs/datasets"

echo "Checking shared volume at ${SHARED}..."
if [ ! -d "${SHARED}" ]; then
    echo "WARNING: Shared volume not mounted at ${SHARED}"
    echo "Mount the external drive first, or set DATASET_DIR env var"
    exit 1
fi

# Add paper-specific dataset downloads below
# Format: check_and_download "dataset_name" "url" "expected_size"

echo "Dataset check complete."
