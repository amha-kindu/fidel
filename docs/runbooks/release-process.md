# Release Process

## Purpose

Define a lightweight release path for Fidel stack changes.

## Recommended Flow

1. Validate local bring-up and smoke checks.
2. Render staging manifests.
3. Publish environment-appropriate images.
4. Deploy to staging.
5. Validate staging health and chat flow.
6. Promote production images and apply the prod overlay.

## Release Inputs

- updated submodule revisions when needed
- stack manifest changes
- config changes
- environment-specific WebUI image builds when required

