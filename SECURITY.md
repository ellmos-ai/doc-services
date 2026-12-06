# Security Policy — doc-services

## Overview

`doc-services` provides document extraction to text and Markdown, AGPL-free OCR, and content-based privacy screening for local LLM pipelines and autonomous agents. Security in `doc-services` focuses on local-first processing, zero external network egress, strict licence compliance (AGPL avoidance), content data protection, and unprivileged user-mode execution.

## Security Architecture & Invariant Guarantees

### 1. Local-First & Zero Network Egress (INV-LOCAL-01)
- All extraction, parsing, OCR rendering, and privacy classification routines execute strictly locally on the host machine.
- `doc-services` opens no network sockets or listening ports, transmits no telemetry, and makes zero outbound HTTP/network requests.

### 2. Unprivileged Execution (INV-LOCAL-02 / `RunAsInvoker`)
- All extractors, OCR bridges, and classification routines operate entirely in standard user space without requiring root or administrator privileges.

### 3. AGPL-Free Licence Integrity (INV-LOCAL-03)
- PDF rendering and rasterization are performed exclusively through `pypdfium2` (BSD-3-Clause / Apache-2.0).
- PyMuPDF (`fitz`, AGPL) and other copyleft libraries are strictly excluded from the package and optional dependencies.
- This constraint is continuously enforced by automated contract tests (`tests/test_no_agpl.py`), protecting downstream proprietary and permissive integrations from unintended copyleft infection.

### 4. Fail-Closed Content-Based Privacy Screening (INV-LOCAL-04)
- The built-in privacy classifier (`darf_weitergegeben_werden()`) inspects actual document contents (such as IBANs, Tax IDs, Social Security numbers, health records, private SSH keys, and API tokens) rather than relying solely on file names or paths.
- Default evaluation is **fail-closed**: RED and YELLOW classifications block dissemination unless explicitly unblocked by intentional configuration.
- Diagnostic reports mask sensitive patterns to avoid leaking secrets in log streams.
- File screening bounds input reading to 2 MiB plus one overflow byte, returning a cautionary YELLOW verdict for oversized files.

### 5. Multi-Device Fleet & Sync Protection (INV-LOCAL-07)
- Hardened `.gitignore` and build rules prevent accidental leakage of sensitive tokens, environment variables, local machine keys, and cloud-sync conflict files.

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 0.1.x   | :white_check_mark: |
| < 0.1.0 | :x:                |

## Reporting a Vulnerability & Security SLA (INV-SLA-10)

If you discover a security vulnerability, privacy leak, or licence entanglement in `doc-services`:

1. **Do not open a public issue.**
2. Report the vulnerability privately via GitHub Security Advisories at [https://github.com/open201miles/doc-services/security/advisories](https://github.com/open201miles/doc-services/security/advisories) or directly by email to:
   - **`security@ellmos.ai`**
   - **`security@open-bricks.org`**
3. Include detailed steps to reproduce, affected files or document types, and observed behavior.
4. **Service Level Agreement (SLA):**
   - **Acknowledgment:** Maintainers acknowledge reports within **48 hours** (48 Stunden).
   - **Triage & Assessment:** Initial technical assessment and triage within **5 business days** (5 Werktagen).
   - **Remediation & Disclosure:** Coordinated bugfixes and automated regression tests prior to public advisory release.
