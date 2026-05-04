ifeq ($(OS),Windows_NT)
SHELL := powershell.exe
.SHELLFLAGS := -NoProfile -Command
BOOTSTRAP_CMD := powershell -ExecutionPolicy Bypass -File scripts/bootstrap.ps1
SYNC_ASSETS_CMD := powershell -ExecutionPolicy Bypass -File scripts/sync-model-assets.ps1
SYNC_K8S_ENV_CMD := powershell -ExecutionPolicy Bypass -File scripts/sync-k8s-env.ps1
WAIT_CMD := powershell -ExecutionPolicy Bypass -File scripts/wait-for-stack.ps1
SMOKE_CMD := powershell -ExecutionPolicy Bypass -File scripts/run-smoke.ps1
HELP_CMD := Get-Content Makefile | Where-Object { $$_.Trim() -match '^[a-zA-Z0-9_.-]+:.*## ' } | ForEach-Object { $$parts = $$_.Trim() -split ':.*## ', 2; '{0,-16} {1}' -f $$parts[0], $$parts[1] }
else
SHELL := /bin/sh
.SHELLFLAGS := -ec
BOOTSTRAP_CMD := sh scripts/bootstrap.sh
SYNC_ASSETS_CMD := sh scripts/sync-model-assets.sh
SYNC_K8S_ENV_CMD := sh scripts/sync-k8s-env.sh
WAIT_CMD := sh scripts/wait-for-stack.sh
SMOKE_CMD := sh scripts/run-smoke.sh
HELP_CMD := grep -E '^[a-zA-Z0-9_.-]+:.*##' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*## "}; {printf "%-16s %s\n", $$1, $$2}'
endif

.DEFAULT_GOAL := help

COMPOSE_ENV_FILE ?= env/dev/compose.env

COMPOSE := docker compose --env-file $(COMPOSE_ENV_FILE) -f compose.yaml
COMPOSE_GPU := docker compose --env-file $(COMPOSE_ENV_FILE) -f compose.yaml -f compose.gpu.yaml

.PHONY: help bootstrap sync-assets sync-k8s-env build up down logs wait smoke dev dev-gpu deploy-staging deploy-prod

help: ## Show available targets
	@$(HELP_CMD)

bootstrap: ## Initialize submodules and local scaffolding
	@$(BOOTSTRAP_CMD)

sync-assets: ## Sync model and tokenizer artifacts into ./artifacts
	@$(SYNC_ASSETS_CMD)

sync-k8s-env: ## Copy root env files into overlay-local Kustomize inputs
	@$(SYNC_K8S_ENV_CMD)

build: bootstrap sync-assets ## Build the local development images
	@$(COMPOSE) build

up: ## Start the local development stack
	@$(COMPOSE) up -d

down: ## Stop the local development stack
	@$(COMPOSE) down --remove-orphans

logs: ## Tail logs for the local development stack
	@$(COMPOSE) logs -f

wait: ## Wait for the local stack to become healthy
	@$(WAIT_CMD)

smoke: ## Run the end-to-end smoke suite
	@$(SMOKE_CMD)

dev: build up wait smoke ## Bootstrap, build, run, and verify the CPU stack

dev-gpu: bootstrap sync-assets ## Bootstrap, build, run, and verify the GPU stack
	@$(COMPOSE_GPU) build
	@$(COMPOSE_GPU) up -d
	@$(WAIT_CMD)
	@$(COMPOSE_GPU) run --rm smoke

deploy-staging: sync-k8s-env ## Apply the staging Kubernetes overlay
	kubectl apply -k k8s/overlays/staging

deploy-prod: sync-k8s-env ## Apply the production Kubernetes overlay
	kubectl apply -k k8s/overlays/prod
