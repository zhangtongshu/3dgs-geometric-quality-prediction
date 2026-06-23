#!/usr/bin/env bash
set -euo pipefail

export PATH=/root/autodl-tmp/conda-envs/sugar/bin:$PATH

exec tensorboard \
  --logdir /root/autodl-tmp/SuGaR/output \
  --host 0.0.0.0 \
  --port 6006 \
  2>&1
