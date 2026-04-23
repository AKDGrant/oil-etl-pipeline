#!/bin/bash
echo "--- Starting Pipeline at $(date) ---"
python extract.py
docker run -v $(pwd)/data:/app/data oil-transformer
python generate_report.py
echo "--- Pipeline Finished ---"
