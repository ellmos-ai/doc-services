# SPDX-License-Identifier: MIT
"""Vertragstests für Repository-Hygiene, CI-Härtung, PEP 621 und Governance."""

from __future__ import annotations

import compileall
import subprocess
import sys
from pathlib import Path

if sys.version_info >= (3, 11):
    import tomllib
else:  # Python 3.10: tomli aus den dev-Extras
    import tomli as tomllib

ROOT = Path(__file__).resolve().parent.parent


def test_gitignore_contains_multihost_and_lock_patterns():
    """Prüft, ob .gitignore vor Multi-Host-Konflikten, Locks und Caches schützt."""
    gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
    pflicht_muster = [
        "LOCK",
        "LOCK.*",
        "LOCK*.txt",
        "uv.lock",
        "* (kopie)*",
        "* (copy)*",
        "*-WORKSTATION*",
        "*-ASUS*",
        "*-LAPTOP*",
        "*-Mac Studio*",
        ".coverage",
        "coverage/",
    ]
    for muster in pflicht_muster:
        assert muster in gitignore, f"Muster '{muster}' fehlt in .gitignore"


def test_ci_workflows_exist_and_are_hardened():
    """CI-Workflows müssen existieren und Timeout- sowie Concurrency-Schutz tragen."""
    workflows_dir = ROOT / ".github" / "workflows"
    assert workflows_dir.is_dir(), ".github/workflows Verzeichnis fehlt"

    erwartete_workflows = ["ci.yml", "stale.yml", "welcome.yml"]
    for wf in erwartete_workflows:
        pfad = workflows_dir / wf
        assert pfad.is_file(), f"Workflow-Datei {wf} fehlt"
        inhalt = pfad.read_text(encoding="utf-8")
        assert "timeout-minutes:" in inhalt, f"Workflow {wf} fehlt 'timeout-minutes'"
        assert "concurrency:" in inhalt, f"Workflow {wf} fehlt 'concurrency'"
        assert "cancel-in-progress: true" in inhalt, f"Workflow {wf} bricht veraltete Läufe nicht ab"


def test_pyproject_pep621_urls_and_pytest_options():
    """pyproject.toml muss PEP 621 Projekt-URLs und verbindliche Pytest-Flags führen."""
    pyproject_pfad = ROOT / "pyproject.toml"
    assert pyproject_pfad.is_file(), "pyproject.toml fehlt"

    with pyproject_pfad.open("rb") as f:
        data = tomllib.load(f)

    project = data.get("project", {})
    urls = project.get("urls", {})
    erwartete_urls = [
        "Repository",
        "Issues",
        "Documentation",
        "German Documentation",
        "Security Policy",
        "Code of Conduct",
        "LLM Context Index",
    ]
    for key in erwartete_urls:
        assert key in urls, f"PEP 621 URL '{key}' fehlt in pyproject.toml [project.urls]"
    assert "Marketing Log" not in urls, "Interne MARKETING-LOG.txt URL gehört nicht in öffentliche Paketmetadaten"

    pytest_opts = data.get("tool", {}).get("pytest", {}).get("ini_options", {})
    addopts = pytest_opts.get("addopts", "")
    assert "-ra" in addopts and "-v" in addopts and "--strict-markers" in addopts, (
        f"pytest addopts unvollständig: {addopts}"
    )
    assert "--basetemp" not in addopts, "Relatives --basetemp ist in addopts verboten (T-20261114-932985855)"
    assert pytest_opts.get("xfail_strict") is True, "xfail_strict=true fehlt in pyproject.toml"
    norecurse = pytest_opts.get("norecursedirs", [])
    for dir_name in [".pytest_temp", ".pytest_tmp", "build", "dist"]:
        assert dir_name in norecurse, f"'{dir_name}' fehlt in pytest norecursedirs"


def test_version_parity_across_manifests():
    """Version 0.1.1 muss über alle Manifeste, Module und Kontextdateien harmonisiert sein."""
    with (ROOT / "pyproject.toml").open("rb") as f:
        pyproject_ver = tomllib.load(f)["project"]["version"]

    import json

    from doc_services import __version__ as init_ver
    with (ROOT / "ellmos-module.json").open(encoding="utf-8") as f:
        m1_ver = json.load(f)["version"]

    with (ROOT / "ellmos-module.v2.json").open(encoding="utf-8") as f:
        m2_ver = json.load(f)["version"]

    llms_text = (ROOT / "llms.txt").read_text(encoding="utf-8")
    assert f"Version: {pyproject_ver}" in llms_text, "Version in llms.txt weicht ab"

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert f"## [{pyproject_ver}]" in changelog, f"Changelog führt Version {pyproject_ver} nicht"

    assert pyproject_ver == init_ver == m1_ver == m2_ver == "0.1.1", (
        f"Versionsinkonsistenz: pyproject={pyproject_ver}, __init__={init_ver}, "
        f"module_v1={m1_ver}, module_v2={m2_ver}"
    )


def test_security_policy_and_sla():
    """SECURITY.md muss vorhanden sein und Kernversprechen sowie die 48h-SLA enthalten."""
    sec_pfad = ROOT / "SECURITY.md"
    assert sec_pfad.is_file(), "SECURITY.md fehlt"
    inhalt = sec_pfad.read_text(encoding="utf-8")
    assert "48 hours" in inhalt or "48 Stunden" in inhalt, "48h SLA fehlt in SECURITY.md"
    assert "Local-First" in inhalt or "Zero Network Egress" in inhalt, "Local-First fehlt in SECURITY.md"
    assert "pypdfium2" in inhalt, "pypdfium2 fehlt in SECURITY.md"


def test_public_gate_intact():
    """PUBLIC.txt muss vorhanden sein und einen bekannten GATE-Zustand tragen
    (Nachfolger von PRIVATE.txt). "conditional" heisst: eine Nutzerentscheidung
    steht noch aus (siehe Inhalt), nicht dass die Datei fehlerhaft waere."""
    gate_pfad = ROOT / "PUBLIC.txt"
    assert gate_pfad.is_file(), "PUBLIC.txt fehlt"
    inhalt = gate_pfad.read_text(encoding="utf-8")
    assert "GATE: lifted" in inhalt or "GATE: conditional" in inhalt, (
        "PUBLIC.txt hat keinen bekannten GATE-Zustand"
    )
    assert not (ROOT / "PRIVATE.txt").is_file(), "PRIVATE.txt haette durch PUBLIC.txt ersetzt werden muessen"


def test_data_gate_and_marketing_log_untracked():
    """Data-Gate (SEC-bach-rescue-tag-2026-11-22): MARKETING-LOG.txt und DBs bleiben lokal/gitignoriert."""
    gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
    for pattern in ["MARKETING-LOG.txt", "*.db", "*.sqlite", ".pytest_temp/", "data/temp/"]:
        assert pattern in gitignore, f"Data-Gate-Muster '{pattern}' fehlt in .gitignore"

    if (ROOT / ".git").exists():
        res = subprocess.run(
            ["git", "-C", str(ROOT), "ls-files", "MARKETING-LOG.txt"],
            capture_output=True,
            text=True,
            check=True,
        )
        assert res.stdout.strip() == "", "MARKETING-LOG.txt darf nicht in Git getrackt sein"


def test_syntax_compilation():
    """doc_services, tests und docs müssen ohne Syntaxfehler kompilieren."""
    erfolg = compileall.compile_dir(str(ROOT / "doc_services"), quiet=1)
    erfolg = erfolg and compileall.compile_dir(str(ROOT / "tests"), quiet=1)
    erfolg = erfolg and compileall.compile_dir(str(ROOT / "docs"), quiet=1)
    assert erfolg, "Syntaxfehler bei compileall gefunden"


def test_ci_matrix_tri_platform_full_python_coverage():
    """CI Matrix muss alle 3 Plattformen und alle Python-Versionen 3.10-3.13 abdecken."""
    ci_yaml = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "macos-latest" in ci_yaml, "macos-latest fehlt in CI Matrix"
    assert "ubuntu-latest" in ci_yaml, "ubuntu-latest fehlt in CI Matrix"
    assert "windows-latest" in ci_yaml, "windows-latest fehlt in CI Matrix"
    for py in ["3.10", "3.11", "3.12", "3.13"]:
        assert f'"{py}"' in ci_yaml, f"Python {py} fehlt in CI Matrix"


def test_dependabot_security_hardening_configured():
    """Dependabot Konfiguration muss vorhanden sein und security-only für pip erzwingen."""
    dep_path = ROOT / ".github" / "dependabot.yml"
    assert dep_path.is_file(), ".github/dependabot.yml fehlt"
    inhalt = dep_path.read_text(encoding="utf-8")
    assert 'package-ecosystem: "pip"' in inhalt or "package-ecosystem: 'pip'" in inhalt
    assert 'package-ecosystem: "github-actions"' in inhalt or "package-ecosystem: 'github-actions'" in inhalt
    assert "open-pull-requests-limit: 0" in inhalt, "pip open-pull-requests-limit muss 0 sein (Security-only)"


def test_pep621_maintainers_and_classifiers():
    """pyproject.toml muss Maintainers und mehrsprachige/plattformunabhängige Classifier deklarieren."""
    with (ROOT / "pyproject.toml").open("rb") as f:
        data = tomllib.load(f)
    project = data.get("project", {})
    maintainers = project.get("maintainers", [])
    assert any(m.get("name") == "Lukas Geiger" for m in maintainers), "Lukas Geiger fehlt in maintainers"
    classifiers = project.get("classifiers", [])
    assert "Operating System :: OS Independent" in classifiers
    assert "Natural Language :: German" in classifiers
    assert "Natural Language :: English" in classifiers


def test_root_conftest_anchors_basetemp():
    """Root-conftest.py verankert basetemp CWD-unabhängig am Repo-Root (T-20261114-932985855)."""
    conftest_path = ROOT / "conftest.py"
    assert conftest_path.is_file(), "Root conftest.py fehlt"
    inhalt = conftest_path.read_text(encoding="utf-8")
    assert "pytest_configure" in inhalt
    assert "config.rootpath" in inhalt
    assert ".pytest_temp" in inhalt


def test_pep639_setuptools_floor_and_no_osi_classifier():
    """PEP 639 license + license-files erfordert setuptools>=77.0.3 ohne License-Classifier."""
    with (ROOT / "pyproject.toml").open("rb") as f:
        data = tomllib.load(f)
    reqs = data.get("build-system", {}).get("requires", [])
    assert any("setuptools>=77.0.3" in r for r in reqs), f"setuptools>=77.0.3 fehlt in build-system: {reqs}"
    classifiers = data.get("project", {}).get("classifiers", [])
    assert not any(c.startswith("License ::") for c in classifiers), (
        "PEP 639 verbietet klassische License-Classifier bei gesetztem SPDX-license"
    )


def test_code_of_conduct_and_issue_templates():
    """CODE_OF_CONDUCT.md, Issue-Templates und welcome.yml Bot-Guard müssen vorhanden sein."""
    coc = ROOT / "CODE_OF_CONDUCT.md"
    assert coc.is_file(), "CODE_OF_CONDUCT.md fehlt"
    coc_text = coc.read_text(encoding="utf-8")
    assert "security@ellmos.ai" in coc_text and "Deutsch" in coc_text

    tpl_dir = ROOT / ".github" / "ISSUE_TEMPLATE"
    assert (tpl_dir / "bug_report.md").is_file(), "bug_report.md Template fehlt"
    assert (tpl_dir / "feature_request.md").is_file(), "feature_request.md Template fehlt"

    welcome_text = (ROOT / ".github" / "workflows" / "welcome.yml").read_text(encoding="utf-8")
    assert "[bot]" in welcome_text, "Bot-Guard fehlt in .github/workflows/welcome.yml"
