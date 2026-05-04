# Fidel Documentation

This directory holds the long-form documentation for Fidel as a product and for `fidel-stack` as
the integration and deployment entry point.

## Audience Paths

- Product and system overview:
  [architecture/overview.md](/l:/dev/Fidel/docs/architecture/overview.md)
- Developers starting locally:
  [development/local-setup.md](/l:/dev/Fidel/docs/development/local-setup.md)
- Operators deploying to clusters:
  [deployment/overview.md](/l:/dev/Fidel/docs/deployment/overview.md)
- Maintainers handling incidents and releases:
  [runbooks/troubleshooting.md](/l:/dev/Fidel/docs/runbooks/troubleshooting.md)
- Decision history:
  [adr/0001-submodules.md](/l:/dev/Fidel/docs/adr/0001-submodules.md)

## Structure

```text
docs/
  architecture/    # system shape, runtime flow, environment topology
  development/     # local setup, config, GPU workflows, smoke validation
  deployment/      # staging/prod deployment guides and infra notes
  runbooks/        # troubleshooting, rollback, and release operations
  adr/             # architecture decision records
```

## Reading Order

1. Read [architecture/overview.md](/l:/dev/Fidel/docs/architecture/overview.md) to understand the
   product shape.
2. Read [development/local-setup.md](/l:/dev/Fidel/docs/development/local-setup.md) to run Fidel locally.
3. Read [deployment/overview.md](/l:/dev/Fidel/docs/deployment/overview.md) before working on staging or prod.
4. Use [runbooks/troubleshooting.md](/l:/dev/Fidel/docs/runbooks/troubleshooting.md) during operational work.

