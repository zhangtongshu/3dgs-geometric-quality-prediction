#!/usr/bin/env bash
set -euo pipefail

export PATH=/root/autodl-tmp/conda-envs/sugar/bin:$PATH
cd /root/autodl-tmp/SuGaR

DATA=/root/autodl-tmp/eth3d/eth3d_terrace_sugar_uniform
GS=/root/autodl-tmp/SuGaR/output/vanilla_gs/eth3d_terrace_sugar_uniform/
LOG=/root/autodl-tmp/logs/sugar_terrace_uniform_resume.log

echo "[$(date --iso-8601=seconds)] Restarting official SuGaR from saved 7k 3DGS"
echo "Dataset: $DATA"
echo "3DGS checkpoint: $GS"
echo "Git commit: $(git rev-parse HEAD)"
nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv,noheader

python train.py \
  -s "$DATA" \
  -c "$GS" \
  -i 7000 \
  -r dn_consistency \
  --high_poly True \
  --refinement_time long \
  --project_mesh_on_surface_points True \
  --export_ply True \
  -t True \
  --postprocess_mesh False \
  --eval True \
  --gpu 0 \
  2>&1 | tee "$LOG"

echo "[$(date --iso-8601=seconds)] SuGaR pipeline completed"
