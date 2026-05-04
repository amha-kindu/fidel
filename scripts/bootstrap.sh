#!/bin/sh
set -eu

ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)

git -C "$ROOT_DIR" submodule update --init --recursive

mkdir -p "$ROOT_DIR/artifacts/models" "$ROOT_DIR/artifacts/tokenizers"
