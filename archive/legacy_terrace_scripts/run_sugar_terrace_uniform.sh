#!/usr/bin/env bash
set -euo pipefail

export PATH=/root/autodl-tmp/conda-envs/sugar/bin:$PATH
cd /root/autodl-tmp/SuGaR

DATA=/root/autodl-tmp/eth3d/eth3d_terrace_sugar_uniform
LOG=/root/autodl-tmp/logs/sugar_terrace_uniform_official.log

echo "[$(date --iso-8601=seconds)] Starting official SuGaR terrace experiment"
echo "Dataset: $DATA"
echo "Git commit: $(git rev-parse HEAD)"
nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv,noheader

python train_full_pipeline.py \
  -s "$DATA" \
  -r dn_consistency \
  --high_poly True \
  --export_obj True \
  2>&1 | tee "$LOG"

echo "[$(date --iso-8601=seconds)] SuGaR pipeline completed"
