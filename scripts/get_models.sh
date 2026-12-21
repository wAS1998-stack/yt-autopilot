#!/usr/bin/env bash
# Downloads the free Hindi voice model (Kokoro, Apache 2.0) into models/. About 120 MB, once.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p models
BASE="https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0"
[ -f models/kokoro-v1.0.int8.onnx ] || curl -fL -o models/kokoro-v1.0.int8.onnx "$BASE/kokoro-v1.0.int8.onnx"
[ -f models/voices-v1.0.bin ] || curl -fL -o models/voices-v1.0.bin "$BASE/voices-v1.0.bin"
ls -la models
