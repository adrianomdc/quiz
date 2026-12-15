#!/usr/bin/env bash
# Prepara o ambiente: bibliotecas e o modelo de voz Kokoro (GitHub releases). Fonte: Inter (pacote fonts-inter).
set -e
C="$HOME/.cache/quiz"; mkdir -p "$C"
pip install --break-system-packages -q kokoro-onnx soundfile pillow numpy 2>/dev/null || pip install -q kokoro-onnx soundfile pillow numpy
R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f "$C/voices-v1.0.bin" ] || curl -sL -o "$C/voices-v1.0.bin" "$R/voices-v1.0.bin"
[ -f "$C/kokoro-v1.0.onnx" ] || curl -sL -o "$C/kokoro-v1.0.onnx" "$R/kokoro-v1.0.onnx"
[ -f /usr/share/fonts/opentype/inter/Inter-ExtraBold.otf ] || { apt-get install -y -q fonts-inter >/dev/null || { echo "instale a fonte Inter (fonts-inter)"; exit 1; }; }
which ffmpeg >/dev/null || { echo "ffmpeg não encontrado"; exit 1; }
echo "ambiente pronto"
