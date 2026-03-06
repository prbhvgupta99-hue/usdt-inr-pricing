# AI-Native Development Workflow Implementation

This document defines a production-grade development workflow integrating Linear issue management, GitHub repository workflows, AI-assisted development, CI/CD pipelines, reproducible environments, and domain-specific validation for data science, quantitative systems, and backend services.

---

## Configuration

The workflow is configured via `ai-wrokflow.yaml`:

```yaml
repository:
  organization: prbhvgupta99-hue
  default_branch: main

linear:
  workspace: prabhav-experiments
  project: usdt-inr-vwap-vs-ds-price
  states:
    backlog: Backlog
    in_progress: In Progress
    review: In Review
    done: Done

branching:
  pattern: feature/<ISSUE-ID>-<slug>

specs:
  directory: specs/

ci:
  run_on_pr: true
  required_checks:
    - lint
    - typecheck
    - unit_tests
    - integration_tests
    - security_scan

deployment:
  environments:
    - name: staging
      branch: main
    - name: production
      branch: release

domains:
  data_science:
    dataset_validation: true
    experiment_tracking: true
  quant:
    deterministic_tests: true
    regression_backtests: true
  backend:
    api_contract_tests: true
```

---

## Workflow Phases

### Phase 0: Repository Setup (One-time)

Create the following files to standardize development practices:

#### 0.1 CONTRIBUTING.md

Define contribution guidelines including:
- Development environment setup
- Coding standards
- Pull request process
- Commit message conventions

#### 0.2 CLAUDE.md

Define AI agent conventions:
- Branch naming: `feature/<ISSUE-ID>-<slug>` (e.g., `feature/USDT-123-add-price-validation`)
- Issue ID format from Linear
- Specification file location: `specs/`
- Default branch: `main`
- Release branch: `release`

#### 0.3 README.md

Include:
- Environment bootstrapping instructions
- Dependency installation
- Local development setup
- Running tests locally

#### 0.4 Issue Templates

Create `.github/ISSUE_TEMPLATE/`:
- `bug_report.md` - Bug reports
- `feature_request.md` - Feature requests
- `task.md` - General tasks

#### 0.5 Pull Request Templates

Create `.github/PULL_REQUEST_TEMPLATE.md`:
- Implementation summary
- Test results
- Checklist for required checks
- Links to Linear issue

#### 0.6 Release and Rollback Playbook

Document:
- Deployment procedures
- Rollback commands
- Hotfix process
- Incident response

---

### Phase 1: Issue to Specification Generation

When a Linear issue is received, execute the following:

#### 1.1 Retrieve Linear Issue

Use the Linear MCP tool to fetch the issue:
- Issue ID (e.g., `USDT-123`)
- Issue title
- Description
- Parent issue (if exists)
- Labels
- Assignee
- Priority

#### 1.2 Load Referenced Resources

If the issue references specification files:
- Load files from the `specs/` directory
- Parse any linked external resources
- Extract requirements and constraints

#### 1.3 Resolve Parent Issue Context

If a parent issue exists:
- Load parent issue details
- Incorporate parent context into implementation

#### 1.4 Generate Implementation Specification

Create a spec file at `specs/<ISSUE-ID>.md`:

```markdown
# Specification: <ISSUE-ID> - <Title>

## Problem Statement
<Clear description of the problem being solved>

## Implementation Outline
<High-level implementation approach>

## Acceptance Criteria
- [ ] Criterion 1
- [ ] Criterion 2

## Unit Test Requirements
- List of unit tests to write

## Integration Test Requirements
- List of integration tests to write

## Performance Expectations
- Performance benchmarks if applicable
```

---

### Phase 2: Branch Creation and Scaffolding

#### 2.1 Create Feature Branch

Create a branch following the pattern from `CLAUDE.md`:
```
feature/<ISSUE-ID>-<slug>
```

Example: `feature/usdt-123-add-price-validation`

#### 2.2 Scaffold Implementation Files

Create necessary files based on the development stack:

**Python Package:**
- `pyproject.toml` or `setup.py`
- `src/<package>/__init__.py`
- `tests/`
- `poetry.lock`

**Node.js Service:**
- `package.json`
- `src/index.ts`
- `tests/`
- `package-lock.json`

**Data Pipeline:**
- `dags/<pipeline>.py` (Airflow)
- `notebooks/<analysis>.ipynb`
- `requirements.txt`

**Research Notebook:**
- `notebooks/<research>.ipynb`
- `src/<module>.py`
- `data/` directory structure

#### 2.3 Setup Reproducible Environment

Ensure environment is reproducible:

- **Docker**: `Dockerfile` and `docker-compose.yml`
- **Devcontainers**: `.devcontainer/devcontainer.json`
- **Lockfiles**: `poetry.lock`, `package-lock.json`, or `bun.lockb`

---

### Phase 3: Local Development Checks

Before pushing changes, run local validation:

#### 3.1 Formatting

| Language | Tool | Config |
|----------|------|--------|
| Python | Black | `pyproject.toml` |
| JavaScript/TypeScript | Prettier | `.prettierrc` |

#### 3.2 Linting

| Language | Tool | Config |
|----------|------|--------|
| Python | flake8 | `.flake8` |
| JavaScript/TypeScript | eslint | `.eslintrc` |

#### 3.3 Type Checking

| Language | Tool | Config |
|----------|------|--------|
| Python | mypy | `mypy.ini` |
| TypeScript | tsc | `tsconfig.json` |

#### 3.4 Unit Tests

| Language | Tool |
|----------|------|
| Python | pytest |
| JavaScript/TypeScript | jest |

#### 3.5 Pre-commit Hooks

Configure `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/psf/black
    hooks:
      - id: black
  - repo: https://github.com/pycqa/flake8
    hooks:
      - id: flake8
  - repo: https://github.com/pre-commit/mirrors-mypy
    hooks:
      - id: mypy
```

---

### Phase 4: CI Pipeline (Authoritative Gate)

Every pull request triggers the CI pipeline defined in the configuration.

#### 4.1 Required Checks

The following checks must pass (per `ai-wrokflow.yaml`):

1. **lint** - Linting validation
2. **typecheck** - Static type checking
3. **unit_tests** - Unit test execution
4. **integration_tests** - Integration test execution
5. **security_scan** - Security vulnerability scanning

#### 4.2 Pipeline Steps

```yaml
# .github/workflows/ci.yml
name: CI

on:
  pull_request:
    branches: [main, release]

jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: <lint-command>
      - run: <typecheck-command>

  unit-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: <install-deps>
      - run: <unit-test-command>

  integration-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: <setup-services>
      - run: <integration-test-command>

  security-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: <security-scan-command>
```

#### 4.3 Merge Requirements

Merge to `main` is blocked unless:
- All CI checks pass
- Required reviewers approve
- No merge conflicts exist

---

### Phase 5: AI-Assisted Pre-PR Review

Before creating a pull request, analyze the diff against `main`:

#### 5.1 Code Analysis

Check for:
- Unused imports
- Dead code
- Missing error handling
- Empty exception blocks
- Security risks (SQL injection, XSS, etc.)
- Unnecessary complexity

#### 5.2 Issue Categorization

| Category | Description | Action |
|----------|-------------|--------|
| Critical | Security漏洞, 严重bug | Must fix before push |
| Warning | Code smells, 性能问题 | Should fix |
| Nit | 格式化, 风格问题 | Optional |

#### 5.3 Critical Issue Handling

Critical issues must be fixed before pushing:
1. Identify critical issues in the diff
2. Fix each critical issue
3. Re-run local checks
4. Only push when no critical issues remain

---

### Phase 6: Pull Request Creation

After successful local validation:

#### 6.1 Push Branch

```bash
git push -u origin feature/<ISSUE-ID>-<slug>
```

#### 6.2 Create Pull Request

Create PR with:
- Title: `[<ISSUE-ID>] <Title>`
- Description template from PR template
- Link to Linear issue

#### 6.3 Update Linear Issue

Update issue status to **In Review** using Linear MCP:
- Set state to `review` (mapped to "In Review" in config)

---

### Phase 7: Protected Merge

Pull requests can be merged only when:

#### 7.1 Requirements

- [ ] CI pipeline passes (all 5 checks)
- [ ] Required approvals present
- [ ] No merge conflicts
- [ ] All discussions resolved

#### 7.2 Auto-merge (Optional)

Enable auto-merge when:
- All checks pass
- Required approvals received
- Branch is up-to-date with target

---

### Phase 8: Deployment and Observability

When changes are merged to `main`:

#### 8.1 Build Production Artifact

```bash
# Build container image
docker build -t <image>:<tag> .

# Or build package
poetry build  # Python
npm publish   # Node.js
```

#### 8.2 Deploy to Environments

Per `ai-wrokflow.yaml`:

| Environment | Branch | Description |
|-------------|--------|-------------|
| staging | main | Pre-production testing |
| production | release | Live production deployment |

#### 8.3 Post-Deployment Validation

Run:
- Health checks
- Smoke tests
- System metric monitoring

#### 8.4 Automated Rollback

If deployment fails:
1. Detect failure via health check
2. Trigger rollback to previous version
3. Notify on-call team
4. Create incident issue

---

### Phase 9: Post-Merge Automation

After successful deployment:

#### 9.1 Update Linear Issue

Set issue status to **Done**:
- Use Linear MCP to update state to `done` (mapped to "Done")
- Attach PR reference
- Attach commit SHAs

#### 9.2 Generate Release Notes

Auto-generate from:
- PR titles and descriptions
- Commit messages
- Issue tags

---

## Domain-Specific Validation

### Data Science Projects

When `domains.data_science.enabled: true`:

#### Dataset Validation
- Schema validation for input data
- Data quality checks (nulls, duplicates, outliers)
- Distribution consistency tests

#### Experiment Tracking
- Log parameters and metrics
- Track model versions
- Store artifacts in registry

#### Model Artifact Versioning
- Version control for models
- Tag releases with metadata
- Ensure reproducibility

#### PR Pipeline Integration
- Run lightweight smoke training (not full training)
- Full training runs on separate infrastructure
- Report training smoke test results in PR

---

### Quantitative Systems

When `domains.quant.enabled: true`:

#### Deterministic Testing
- Seed all random number generators
- Compare outputs against known expected values
- Use fixed datasets for regression

#### Seeded Randomness
- Document seed values in tests
- Store seeds in version control
- Verify reproducibility

#### Regression Backtests
- Run backtests on historical data
- Compare against baseline performance
- Fail if results deviate beyond threshold

#### Performance Benchmarking
- Measure execution time
- Track memory usage
- Set performance budgets

---

### Backend Services

When `domains.backend.enabled: true`:

#### API Contract Tests
- Validate request/response schemas
- Test edge cases and error conditions
- Use OpenAPI/GraphQL schema validation

#### Integration Tests
- Test service-to-service communication
- Test database interactions
- Use test containers for dependencies

#### Ephemeral Review Environments
- Deploy preview environment per PR
- Full-stack validation before merge
- Auto-cleanup after merge

---

## Failure Handling

### Command Execution

All bash commands must have explicit failure handling:

```bash
set -e  # Exit on error
set -u  # Exit on undefined variable
set -o pipefail  # Exit on pipe failure

# Example
if ! command -- "$1" >/dev/null 2>&1; then
  echo "Error: Command $1 not found"
  exit 1
fi
```

### Error Recovery

| Phase | Failure | Action |
|-------|---------|--------|
| Spec Generation | Issue not found | Report error, stop workflow |
| Branch Creation | Branch exists | Abort with error |
| Local Checks | Check fails | Fix and retry |
| CI Pipeline | Check fails | Do not merge |
| Deployment | Deploy fails | Trigger rollback |
| Post-Merge | Update fails | Manual intervention |

---

## Agent Workflow Summary

```
1. Receive Linear Issue
       ↓
2. Generate Spec (specs/<ISSUE-ID>.md)
       ↓
3. Create Branch (feature/<ISSUE-ID>-<slug>)
       ↓
4. Scaffold Implementation
       ↓
5. Run Local Checks (format, lint, typecheck, test)
       ↓
6. Run Pre-PR Review (analyze diff)
       ↓
7. Fix Critical Issues
       ↓
8. Push Branch & Create PR
       ↓
9. Update Linear Issue (In Review)
       ↓
10. Wait for CI & Approvals
       ↓
11. Merge to Main
       ↓
12. Deploy to Staging
       ↓
13. Deploy to Production
       ↓
14. Update Linear Issue (Done)
```

---

## Configuration Reference

| Config Key | Value | Source |
|------------|-------|--------|
| Repository Org | `prbhvgupta99-hue` | `ai-wrokflow.yaml` |
| Default Branch | `main` | `ai-wrokflow.yaml` |
| Linear Workspace | `prabhav-experiments` | `ai-wrokflow.yaml` |
| Branch Pattern | `feature/<ISSUE-ID>-<slug>` | `ai-wrokflow.yaml` |
| Spec Directory | `specs/` | `ai-wrokflow.yaml` |
| CI Checks | lint, typecheck, unit_tests, integration_tests, security_scan | `ai-wrokflow.yaml` |
| Staging Branch | `main` | `ai-wrokflow.yaml` |
| Production Branch | `release` | `ai-wrokflow.yaml` |

---

This implementation provides a deterministic, production-grade workflow that enables AI agents to reliably execute development tasks across multiple domains while maintaining quality gates and observability.

---

## Workflow Diagram

```mermaid
graph TD
    A["Pick Linear Issue"] --> B["Generate Spec"]
    B --> C["Create Branch: feature/<ISSUE-ID>-<slug>"]
    C --> D["Implement & Write Tests"]
    D --> E["Local Checks: black, flake8, mypy, pytest"]
    E --> F["Pre-PR Review: AI analyzes diff"]
    F --> G{"Critical Issues?"}
    G -- Yes --> D
    G -- No --> H["Push & Create PR"]
    H --> I["Link PR to Linear Issue"]
    I --> J["CI Pipeline: lint, typecheck, unit_tests, integration_tests, security_scan"]
    J --> K{"CI Pass?"}
    K -- No --> J
    K -- Yes --> L["Code Review & Approval"]
    L --> M{"Approved?"}
    M -- No --> L
    M -- Yes --> N["Merge to Main"]
    N --> O["Deploy: Staging"]
    O --> P{"Deploy OK?"}
    P -- No --> O
    P -- Yes --> Q["Deploy: Production"]
    Q --> R["Update Linear Issue: Done"]
```
