# Contributing Guide

## Getting Started

1. Clone the repository
2. Install dependencies
3. Create a feature branch

## Development Workflow

1. Pick an issue from Linear
2. Create a branch: `feature/<ISSUE-ID>-<slug>`
3. Implement the changes
4. Run local checks: `pre-commit run --all-files`
5. Create a pull request
6. Wait for CI to pass
7. Get code review approval
8. Merge

## Coding Standards

- Format code before committing (Black/Prettier)
- Run linters (flake8/eslint)
- Run type checkers (mypy/tsc)
- Write unit tests

## Commit Messages

Use conventional commits:
- `feat: add new feature`
- `fix: resolve bug`
- `docs: update documentation`
- `test: add tests`
