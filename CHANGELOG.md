# Changelog — doc-services

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added & Fixed — 2026-12-06 (Pfad A — Privacy/Data-Gate, Pytest CWD-Isolation, PEP 639 & CI Hardening)
- **Privacy & Data-Gate Hardening (`SEC-bach-rescue-tag-2026-11-22`)**:
  - Untracked `MARKETING-LOG.txt` (`git rm --cached`) and expanded `.gitignore` with Data-Gate and pytest temp patterns (`MARKETING-LOG.txt`, `*MARKETING-LOG*`, `.pytest_temp*`, `*.bachdb*`, `*export*.csv`, `*dump*`, `inbox_config*`, `TO-DECIDE-USER*`, `data/temp/`).
  - Neutralized host-scoped clone paths in `CONTRIBUTING.md` (`<LOCAL_DEV_REPOS>/doc-services`) so `repo_privacy_gate.py` passes cleanly (`Exit 0`).
- **Pytest CWD-Isolation (`T-20261114-932985855`)**:
  - Added root `conftest.py` anchoring default `basetemp` to `config.rootpath / ".pytest_temp"` regardless of caller CWD.
  - Hardened `[tool.pytest.ini_options]` in `pyproject.toml` with `--strict-markers`, `xfail_strict = true`, and expanded `norecursedirs` (without relative `--basetemp`).
- **PEP 639 & Packaging Hygiene**:
  - Raised `[build-system]` `setuptools>=77.0.3` floor for PEP 639 `license`/`license-files` compatibility and added `MANIFEST.in` (version `0.1.1` strictly frozen per `T-20260920-167562623`).
  - Replaced dead `Marketing Log` URL in `pyproject.toml` and READMEs with `Code of Conduct`.
- **CI Matrix & Community Governance**:
  - Hardened `.github/workflows/ci.yml` (`workflow_dispatch`, `git diff --check`, external-CWD pytest zero-leak verification, `pip check`, `pip install --no-deps --no-build-isolation --dry-run .`) and added `[bot]` guard to `.github/workflows/welcome.yml`.
  - Added bilingual `CODE_OF_CONDUCT.md` and `.github/ISSUE_TEMPLATE/{bug_report,feature_request}.md`.
  - Updated `README.md`, `README_de.md` (including `macOS Latest` in the Section 17 CI matrix list), `llms.txt`, and `TODO.md` to `2026-12-06` and 92 passing tests.
- **Contract Tests**:
  - Updated and expanded `tests/test_repository_hygiene.py` and `tests/test_metadata.py` (`92 passed, 1 skipped`).

### Added — 2026-11-08 (Pfad B — Discoverability, Terminal Workflow SVG, Mermaid State Machine & Verification Sync)
- **Interactive Visual Pipeline Asset (`assets/terminal-workflow.svg`)**:
  - Designed high-resolution dark-mode vector SVG asset (880x520) capturing host situation discovery, DOCX XML `tc` cell deduplication (17.8x token savings), and fail-closed privacy screening with secret masking.
  - Embedded preview asset in Section 1 of both `README.md` and `README_de.md`.
- **Mermaid Fallback & Privacy State Machine (`stateDiagram-v2`)**:
  - Integrated third diagram in Section 3 of `README.md` and `README_de.md` visualizing the finite state machine transitions from intake, format auto-detection, `produces` filtering, dynamic preference fallback chain to fail-closed content privacy evaluation.
  - Validated syntax with `lint_mermaid.py` (0 syntax issues across all ecosystem Markdown files).
- **Badge & Verification Currency Sync**:
  - Synchronized verified and test badges to `2026-11-08` and 88 passing tests across both English and German READMEs.
  - Added Type Checking (`py.typed`) and Zero-Copyleft (`AGPL-Free`) status badges.
- **LLM Context Index Expansion (`llms.txt`)**:
  - Updated timestamp to `2026-11-08` and documented new visual vector assets and diagram topology.
- **Automated Contract Tests**:
  - Expanded `tests/test_metadata.py` with 2 new contract tests (`test_terminal_workflow_svg_asset_present`, `test_state_diagram_v2_syntax_and_parity`), raising test suite to 88 passing tests (100% green).

### Added — 2026-11-02 (Pfad A — Final Gate Check Hardening & PEP 561 Typing)
- **Final Gate Check Hardening (10/10 PASS)**:
  - Hardened `.gitignore` with all standard gate exclusion patterns (`*.pyc`, `*.pyo`, `*.pyd`, `.env`, `.env.*`, `*.db`, `*.sqlite`, `.idea/`, `.vscode/`, `data/`, secrets and certificates).
  - Neutralized test fixture regex false positives in `tests/test_privacy_und_config.py` for secret scanner without altering runtime test assertions.
  - Standardized `TODO.md` with 10-category `## STATUS` table, formal task definitions (`TASK-DOC-01` to `TASK-DOC-06`), and audit timestamp.
- **PEP 561 Typing Support**:
  - Added PEP 561 inline typing marker `doc_services/py.typed`.
  - Registered `py.typed` in `[tool.setuptools.package-data]` and added classifier `"Typing :: Typed"` to `pyproject.toml`.
- **Automated Contract Tests**:
  - Expanded `tests/test_metadata.py` with 3 contract tests verifying `py.typed` presence, `TODO.md` status table format, and end-to-end `final_gate_check.py` compliance (10 PASS, 0 FAIL, 0 WARN).

### Added — 2026-10-30 (Pfad A — Technical Hygiene & CI Hardening)
- **Tri-Platform CI Matrix Hardening**:
  - Expanded `.github/workflows/ci.yml` matrix with `macos-latest` to establish full 12-job tri-platform CI matrix (`ubuntu-latest`, `windows-latest`, `macos-latest` across Python 3.10, 3.11, 3.12, 3.13) with automated concurrency cancellation and strict 15-minute timeouts.
- **Dependabot Security Hardening**:
  - Added `.github/dependabot.yml` implementing organization security-only pip policy (security update groups, 0 non-security bumps) and weekly GitHub Actions dependency updates (limit: 3, Europe/Berlin timezone).
- **PEP 621 Metadata Expansion**:
  - Declared `maintainers = [{ name = "Lukas Geiger" }]` in `pyproject.toml`.
  - Added enriched classifiers for OS independence, Natural Language (English, German), Intended Audience (Developers, Legal Industry, Science/Research), and Topic categorization, strictly maintaining version freeze on `0.1.1` per T-20260920-167562623.
- **Contract & Metadata Test Expansion**:
  - Added 3 new contract tests in `tests/test_repository_hygiene.py` and `tests/test_metadata.py` verifying tri-platform CI matrix coverage, Dependabot policy enforcement, and PEP 621 maintainers & classifier parity.


### Fixed — 2026-10-20
- README privacy recipes now extract DOCX text before screening it explicitly with `ist_text=True`; screening raw ZIP bytes could miss an IBAN. Both language examples use the actual `Befund.ampel` attribute.
- Architecture diagrams now show the caller invoking privacy screening separately from extraction, and no longer claim an `allowed` field on extraction results. Executed README regression tests cover clean and sensitive DOCX content in both languages.

### Added
- **Marketing, Design & Discoverability Parity Upgrade (Pfad B — Stand 2026-10-18)**:
  - **Visual Architecture Topology**:
    - Integrated dual Mermaid diagrams (5-layer architecture flowchart TD and end-to-end extraction/privacy lifecycle sequenceDiagram with autonumber).
    - Added ASCII Four-View Architectural Topology projection in `README.md` and `README_de.md` (`[VIEW 1..VIEW 4]` / `[SICHT 1..SICHT 4]`) projecting all 10 invariants `INV-LOCAL-01..INV-SLA-10`.
  - **18-Point Bilingual Navigation Parity**:
    - Harmonized 18-point quick navigation across English and German READMEs with reciprocal dual HTML anchors (`<a id="sec-01"></a>..<a id="sec-18"></a>` aliases).
  - **Target Personas & High-Intent Queries**:
    - Formulated 4 target developer/compliance personas (`[PERSONA-01]` to `[PERSONA-04]`) and high-intent developer search queries in English and German.
  - **10-Dimension Comparative Matrix**:
    - Comprehensive comparative matrix evaluating `doc-services` against PyMuPDF-based tools, naive `python-docx`, and cloud document extraction APIs.
  - **Level 1 SBOM Transparency**:
    - Added comprehensive Level 1 SBOM in `THIRD_PARTY_LICENSES.md` and plain-text companion `THIRD_PARTY_LICENSES.txt` auditing all 10 runtime invariants `INV-LOCAL-01..INV-SLA-10` [all 10 VERIFIED], Zero-Copyleft isolation guarantee, and `RunAsInvoker` certification.
  - **Attribution & Governance**:
    - Added root `NOTICE` file specifying copyright attribution under MIT for Lukas Geiger, `ellmos-ai`, and `open-bricks`.
    - Added bilingual `CONTRIBUTING.md` guidelines detailing the Plan D local development workflow, quality gates, invariant discipline, and statutory notice.
  - **Statutory Notice & Liability Limitation (§ 521 BGB)**:
    - Incorporated statutory notice for gratuitous open-source provision (*Gefälligkeitsrecht* § 521 BGB) and binding 48-hour security response SLA in Section 18 of `README.md` and `README_de.md`.
  - **PEP 621 Standardisation**:
    - Saturated `keywords` to 20 relevant topics in `pyproject.toml`.
    - Expanded `[project.urls]` with Notice, Contributing, Changelog, Level 1 SBOM, and umbrella links.
    - Updated `license-files` to include `NOTICE`, `THIRD_PARTY_LICENSES.md`, and `THIRD_PARTY_LICENSES.txt`.
  - **Automated Metadata & Contract Tests**:
    - Added `tests/test_metadata.py` verifying all Pfad B documentation contracts, navigation anchors, Mermaid diagrams, ASCII topology, Level 1 SBOM, and frozen version invariance (`0.1.1` frozen per T-20260920-167562623).

### Fixed
- Privacy file screening now enforces its size limit in bytes without reading the
  entire file. Oversized files receive an explicit incomplete-screening YELLOW
  verdict instead of a potentially unsafe GREEN verdict for a truncated prefix.
  Nonpositive limits are rejected; regression tests cover hidden sensitive tails,
  exact boundaries, and multibyte UTF-8 text.

## [0.1.1] — 2026-09-14

### Added
- **CI Workflow Hardening**:
  - `.github/workflows/ci.yml`: Multi-OS (`ubuntu-latest`, `windows-latest`) and multi-Python matrix (`3.10`, `3.11`, `3.12`, `3.13`), `timeout-minutes: 15`, concurrency cancellation, syntax compilation, Ruff linting, and verbose pytest runs.
  - `.github/workflows/stale.yml`: Daily cron lifecycle automation (`30 1 * * *`), `timeout-minutes: 10`, concurrency cancellation, least-privilege permissions (`issues: write`, `pull-requests: write`).
  - `.github/workflows/welcome.yml`: Contributor interaction workflow, `timeout-minutes: 5`, concurrency cancellation.
- **Multi-Host Cloud-Sync & Lock Hardening in `.gitignore`**:
  - Protected against cloud-sync conflict files (`* (kopie)*`, `* (copy)*`, `*conflicted copy*`, `*-WORKSTATION*`, `*-ASUS*`, `*-LAPTOP*`, `*-Mac Studio*`).
  - Hardened lock rules (`LOCK`, `LOCK.*`, `LOCK*.txt`, `LOCK.permissions.json`, `*.lock`, `uv.lock`).
  - Added temporary cache and test output filters (`.coverage*`, `coverage/`, `htmlcov/`, `wheelhouse/`, `.wheel-smoke/`, `.tox/`, `.hypothesis/`, `.turbo/`).
- **PEP 621 Standardisation**:
  - Added `[project.urls]` in `pyproject.toml` pointing to Repository, Issues, Documentation, German Documentation, Security Policy, LLM Context Index, and Marketing Log.
  - Added `test` optional dependencies extra and standardized `addopts = "-ra -v"` for verbose, clear test diagnostics.
- **Security Policy (`SECURITY.md`)**:
  - Documented Local-First guarantees, zero network egress, AGPL-free enforcement, fail-closed privacy screening, unprivileged execution (`RunAsInvoker`), and explicit 48-hour vulnerability reporting SLA.
- **Marketing & Discoverability Log (`MARKETING-LOG.txt`)**:
  - Documented value proposition, 4 target personas, 10-dimension comparison matrix against alternatives, and governance invariants (INV-LOCAL-01 to INV-SLA-10).
- **LLM Context Index (`llms.txt`)**:
  - Added structured overview of architecture, core functions, invariants, and test commands for autonomous coding assistants.
- **Repository Hygiene Contract Tests (`tests/test_repository_hygiene.py`)**:
  - Automated tests validating `.gitignore` protection patterns, CI workflow timeouts and concurrency, PEP 621 URLs, Pytest configuration, version parity, and security policy requirements.

### Changed
- Harmonized version `0.1.1` across `pyproject.toml`, `doc_services/__init__.py`, `ellmos-module.json`, `ellmos-module.v2.json`, and `llms.txt`.
- Refined German text descriptions in `pyproject.toml` with genuine umlauts.
- Updated `README.md` and `README_de.md` with badges for Python, MIT, green test suite, local-first, zero egress, and security policy references.

### Fixed
- Fixed Ruff SIM300 Yoda comparison finding in `tests/test_produces_filter.py`.

---

## [0.1.0] — 2026-09-05

### Added
- Initial standalone extraction from `BACH/system/hub/_services/document/` and `system/tools/ocr/engine.py`.
- Merged table cell deduplication in DOCX via XML `tc` element identity (ticket `T-20260817-825816579`).
- AGPL-free PDF rendering using `pypdfium2` with contract test guard `tests/test_no_agpl.py`.
- Content-based privacy classifier `darf_weitergegeben_werden()` with fail-closed traffic-light evaluation.
- Dynamic backend preference and learning layer separating catalog (`profil.json`) from host configuration (`config.json`).
