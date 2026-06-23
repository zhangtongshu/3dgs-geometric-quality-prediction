#!/bin/bash
set -euo pipefail

source /root/miniconda3/etc/profile.d/conda.sh

if ! conda env list | awk '{print $1}' | grep -qx 2dgs; then
  conda create -n 2dgs python=3.10 -y
fi

conda activate 2dgs

pip install torch==2.1.2 torchvision==0.16.2 torchaudio==2.1.2 \
  --index-url https://download.pytorch.org/whl/cu121

pip install open3d mediapy lpips scikit-image tqdm trimesh plyfile opencv-python

conda install -c conda-forge cccl -y

cd /root/autodl-tmp/2d-gaussian-splatting
pip install submodules/diff-surfel-rasterization
pip install submodules/simple-knn

python -c "import torch; print('torch', torch.__version__, torch.version.cuda, torch.cuda.get_device_name())"
python -c "from diff_surfel_rasterization import GaussianRasterizer; print('2DGS rasterizer OK')"

echo INSTALL_2DGS_DONE
