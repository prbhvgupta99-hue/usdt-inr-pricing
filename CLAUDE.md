# AI Agent Instructions

This file defines conventions for AI agents working on this repository.

## Branching

- **Pattern**: `feature/<ISSUE-ID>-<slug>`
- **Example**: `feature/USDT-123-add-price-validation`
- **Default branch**: `main`
- **Release branch**: `release`

## Specifications

- **Specs directory**: `specs/`
- **Spec file format**: `specs/<ISSUE-ID>.md`

## Linear Integration

- **Workspace**: prabhav-experiments
- **Project**: usdt-inr-vwap-vs-ds-price
- **Issue states**:
  - Backlog → In Progress → In Review → Done

## CI Required Checks

1. lint
2. typecheck
3. unit_tests
4. integration_tests
5. security_scan
