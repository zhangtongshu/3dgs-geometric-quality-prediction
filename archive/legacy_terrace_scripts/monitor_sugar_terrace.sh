#!/usr/bin/env bash
set -u

PRIMARY_LOG=/root/autodl-tmp/logs/sugar_terrace_uniform_official.log
RESUME_LOG=/root/autodl-tmp/logs/sugar_terrace_uniform_resume.log
STATUS=/root/autodl-tmp/logs/sugar_terrace_uniform_status.txt

while true; do
  if pgrep -f "python train.py.*eth3d_terrace_sugar_uniform" >/dev/null &&
     [ -f "$RESUME_LOG" ]; then
    LOG=$RESUME_LOG
  else
    LOG=$PRIMARY_LOG
  fi

  {
    echo "updated=$(date --iso-8601=seconds)"

    if pgrep -f "train_full_pipeline.py.*eth3d_terrace_sugar_uniform" >/dev/null ||
       pgrep -f "python train.py.*eth3d_terrace_sugar_uniform" >/dev/null; then
      echo "pipeline=RUNNING"
    else
      echo "pipeline=NOT_RUNNING"
    fi

    if grep -q "SuGaR pipeline completed" "$LOG" 2>/dev/null; then
      stage=COMPLETED
    elif grep -q "Extracting textured mesh" "$LOG" 2>/dev/null; then
      stage=TEXTURE_EXPORT
    elif grep -q "Starting refined training" "$LOG" 2>/dev/null; then
      stage=REFINEMENT
    elif grep -q "Starting mesh extraction" "$LOG" 2>/dev/null; then
      stage=MESH_EXTRACTION
    elif grep -q "Starting regularization" "$LOG" 2>/dev/null; then
      stage=COARSE_SUGAR
    elif grep -q "Training progress:" "$LOG" 2>/dev/null; then
      stage=VANILLA_3DGS
    else
      stage=STARTING
    fi
    echo "stage=$stage"

    last_iteration=$(grep "Iteration:" "$LOG" 2>/dev/null | tail -n 1 | tr -d '\r')
    last_loss=$(grep "^loss:" "$LOG" 2>/dev/null | tail -n 1 | tr -d '\r')
    echo "iteration=${last_iteration:-not_available}"
    echo "loss=${last_loss:-not_available}"

    error_count=$(grep -Ec "Traceback|RuntimeError|CUDA out of memory" "$LOG" 2>/dev/null || true)
    echo "errors=$error_count"

    gpu=$(nvidia-smi \
      --query-gpu=utilization.gpu,memory.used,memory.free,temperature.gpu,power.draw \
      --format=csv,noheader 2>/dev/null)
    echo "gpu=$gpu"
    echo "disk=$(df -h /root/autodl-tmp | tail -n 1)"
    echo "log_bytes=$(stat -c %s "$LOG" 2>/dev/null || echo 0)"
  } > "$STATUS.tmp"

  mv "$STATUS.tmp" "$STATUS"
  sleep 30
done
