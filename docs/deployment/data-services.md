# Data Services

## Purpose

Explain how Fidel handles database and cache infrastructure across environments.

## Local Development

- Postgres runs in Compose
- Redis runs in Compose

## Staging

- Postgres is managed by CloudNativePG
- Redis is managed by OT-CONTAINER-KIT Redis Operator

## Production

- Postgres is external
- Redis is external

## Why This Split Exists

- staging benefits from a self-contained realistic cluster topology
- production usually requires separately managed data services, backups, and HA policies

