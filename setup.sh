#!/usr/bin/env bash
# Prepara o ambiente: bibliotecas, fontes IM Fell (npm) e modelo de voz Kokoro (GitHub releases).
set -e
C="$HOME/.cache/tinta"; mkdir -p "$C/fonts"
pip install --break-system-packages -q kokoro-onnx soundfile pillow numpy 2>/dev/null || pip install -q kokoro-onnx soundfile pillow numpy
if [ ! -f "$C/fonts/mao.woff" ]; then
  T=$(mktemp -d); cd "$T"
  npm pack @fontsource/im-fell-english-sc @fontsource/im-fell-english @fontsource/patrick-hand --silent >/dev/null
  for t in *.tgz; do mkdir -p "${t%.tgz}"; tar xzf "$t" -C "${t%.tgz}"; done
  cp fontsource-im-fell-english-[0-9]*/package/files/im-fell-english-latin-400-normal.woff "$C/fonts/fell.woff"
  cp fontsource-im-fell-english-[0-9]*/package/files/im-fell-english-latin-400-italic.woff "$C/fonts/fell-i.woff"
  cp fontsource-im-fell-english-sc-*/package/files/im-fell-english-sc-latin-400-normal.woff "$C/fonts/fellsc.woff"
  cp fontsource-patrick-hand-*/package/files/patrick-hand-latin-400-normal.woff "$C/fonts/mao.woff"
  cd - >/dev/null; rm -rf "$T"
fi
R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f "$C/voices-v1.0.bin" ] || curl -sL -o "$C/voices-v1.0.bin" "$R/voices-v1.0.bin"
[ -f "$C/kokoro-v1.0.onnx" ] || curl -sL -o "$C/kokoro-v1.0.onnx" "$R/kokoro-v1.0.onnx"
which ffmpeg >/dev/null || { echo "ffmpeg não encontrado"; exit 1; }
echo "ambiente pronto"

# Causo de Pescador: fonte de desenho animado (Luckiest Guy, licença OFL)
if [ ! -f ~/.cache/tinta/fonts/LuckiestGuy.ttf ]; then
  (cd /tmp && npm pack @fontsource/luckiest-guy --silent >/dev/null && tar xzf fontsource-luckiest-guy-*.tgz && \
   python3 -c "from fontTools.ttLib import TTFont; f=TTFont('package/files/luckiest-guy-latin-400-normal.woff'); f.flavor=None; f.save('$HOME/.cache/tinta/fonts/LuckiestGuy.ttf')")
fi

# Causo de Pescador: voz Chatterbox Multilingual (modelo aberto; precisa de huggingface.co e *.hf.co liberados na rede)
if [ ! -x ~/.cache/tinta/cbx/bin/python ]; then
  python3 -m venv ~/.cache/tinta/cbx && ~/.cache/tinta/cbx/bin/pip install -q chatterbox-tts "setuptools<81"
fi
