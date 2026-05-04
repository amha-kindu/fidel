#!/bin/sh
set -eu

ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)

sync_env_dir() {
  source_dir=$1
  target_dir=$2

  mkdir -p "$target_dir"
  find "$target_dir" -maxdepth 1 -type f -name '*.env' -delete
  cp "$source_dir"/*.env "$target_dir"/
}

sync_env_dir "$ROOT_DIR/env/staging" "$ROOT_DIR/k8s/overlays/staging/generated"
sync_env_dir "$ROOT_DIR/env/prod" "$ROOT_DIR/k8s/overlays/prod/generated"

echo "Synced Kubernetes env inputs into overlay-local generated directories."
