#!/usr/bin/env python3
"""
Simple deterministic "AI" remediation script for demo purposes.
It reads a Trivy JSON report (config scan) and, if it finds a config that allows
SSH from 0.0.0.0/0, it copies the remediated Terraform manifest into place as
`terraform/main_fixed.tf` and prints a remediation summary.

This is intentionally simple and safe: it doesn't call any external APIs.
"""
import argparse
import json
from pathlib import Path
import shutil


def parse_trivy(trivy_json_path: Path):
    if not trivy_json_path.exists():
        print(f"Trivy report not found at {trivy_json_path}")
        return []
    with trivy_json_path.open() as f:
        data = json.load(f)
    findings = []
    # Trivy config scan JSON structure usually contains 'Results' -> list -> 'Misconfigurations'
    for result in data.get("Results", []):
        for m in result.get("Misconfigurations", []):
            findings.append(m)
    return findings


def remediate(repo_root: Path):
    vulnerable = repo_root / "terraform" / "main_vulnerable.tf"
    remediated = repo_root / "terraform" / "main_remediated.tf"
    fixed = repo_root / "terraform" / "main_fixed.tf"

    if not remediated.exists():
        print("Remediated file not found; cannot apply remediation.")
        return False

    shutil.copy(remediated, fixed)
    print(f"Applied remediation: copied {remediated.name} -> {fixed.name}")
    return True


def main():
    p = argparse.ArgumentParser()
    p.add_argument("report", help="Path to Trivy JSON report produced by `trivy config --format json`")
    args = p.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    report_path = Path(args.report)

    findings = parse_trivy(report_path)
    if not findings:
        print("✅ No findings in Trivy report. Nothing to remediate.")
        return 0

    print(f"Trivy findings: {len(findings)} items")
    vulnerable_ssh = False
    for m in findings:
        title = m.get("Title") or m.get("ID")
        print(f"- {title}: {m.get('Message')}")
        if "0.0.0.0/0" in json.dumps(m):
            vulnerable_ssh = True

    if vulnerable_ssh:
        print("Detected SSH open to 0.0.0.0/0. Applying remediation...")
        ok = remediate(repo_root)
        if ok:
            print("🔧 Remediation applied. Fixed manifest written to terraform/main_fixed.tf.")
            # Exit code 1 indicates remediation applied
            return 1
        else:
            print("❌ Remediation failed.")
            # Exit code 2 indicates remediation attempted but failed
            return 2

    print("⚠️ No auto-remediation rules matched. Manual review required.")
    # Exit code 3 indicates findings present but no auto-remediation rule matched
    return 3

if __name__ == '__main__':
    raise SystemExit(main())
