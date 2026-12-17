#!/bin/zsh
# trains the chant reader's model with the Python and PyTorch that come with LM Studio (nothing is installed)
A=~/.lmstudio/extensions/backends/vendor/_amphibian; P=$(ls -d $A/cpython3.11-mac-arm64@*/bin/python3 | tail -1); T=$(ls -d $A/framework-torch-mac-arm64@*/lib/python3.11/site-packages | tail -1)
cd "$(dirname "$0")"; PYTHONPATH=$T exec $P chant_train.py ${1:-40}
