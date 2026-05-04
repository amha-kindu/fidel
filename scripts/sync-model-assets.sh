#!/bin/sh
set -eu

ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
INFERENCE_ENV_FILE="${INFERENCE_ENV_FILE:-$ROOT_DIR/env/dev/inference.env}"

if [ -f "$INFERENCE_ENV_FILE" ]; then
  set -a
  # shellcheck disable=SC1090
  . "$INFERENCE_ENV_FILE"
  set +a
fi

MODEL_ID=${MODEL_ID:-fidel-chat-v1-125M}
TOKENIZER_PATH=${TOKENIZER_PATH:-tokenizers/amharic-bpe-tokenizer-25k.model}
TOKENIZER_FILE=$(basename "$TOKENIZER_PATH")

MODEL_SOURCE=""
for candidate in \
  "$ROOT_DIR/fidel-gpt/models/$MODEL_ID" \
  "$ROOT_DIR/fidel-inference/app/models/$MODEL_ID"
do
  if [ -d "$candidate" ]; then
    MODEL_SOURCE=$candidate
    break
  fi
done

if [ -z "$MODEL_SOURCE" ]; then
  echo "Unable to locate model assets for $MODEL_ID" >&2
  exit 1
fi

TOKENIZER_SOURCE=""
for candidate in \
  "$ROOT_DIR/fidel-gpt/$TOKENIZER_PATH" \
  "$ROOT_DIR/fidel-gpt/tokenizers/$TOKENIZER_FILE" \
  "$ROOT_DIR/fidel-inference/app/$TOKENIZER_PATH"
do
  if [ -f "$candidate" ]; then
    TOKENIZER_SOURCE=$candidate
    break
  fi
done

if [ -z "$TOKENIZER_SOURCE" ]; then
  echo "Unable to locate tokenizer asset for $TOKENIZER_PATH" >&2
  exit 1
fi

MODEL_TARGET="$ROOT_DIR/artifacts/models/$MODEL_ID"
TOKENIZER_TARGET="$ROOT_DIR/artifacts/tokenizers"
MODEL_LIST_SOURCE="$ROOT_DIR/fidel-inference/app/models/list.json"
TOKENIZER_VOCAB_SOURCE="${TOKENIZER_SOURCE%.model}.vocab"

rm -rf "$MODEL_TARGET"
mkdir -p "$MODEL_TARGET" "$TOKENIZER_TARGET"
cp -R "$MODEL_SOURCE"/. "$MODEL_TARGET/"

if [ -f "$MODEL_LIST_SOURCE" ]; then
  cp "$MODEL_LIST_SOURCE" "$ROOT_DIR/artifacts/models/list.json"
fi

cp "$TOKENIZER_SOURCE" "$TOKENIZER_TARGET/$TOKENIZER_FILE"

if [ -f "$TOKENIZER_VOCAB_SOURCE" ]; then
  cp "$TOKENIZER_VOCAB_SOURCE" "$TOKENIZER_TARGET/$(basename "$TOKENIZER_VOCAB_SOURCE")"
fi

echo "Synced model assets for $MODEL_ID"
