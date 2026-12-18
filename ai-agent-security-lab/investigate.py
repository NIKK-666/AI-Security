from datetime import datetime, timezone
from pathlib import Path

# Select denied-access telemetry without reading customer records.
log_path = Path("security.log")
events = [line.strip() for line in log_path.read_text().splitlines() if "denied_record_access" in line]
if not events:
    raise SystemExit("No denied access events found.")

# Build a reviewable incident drill from the latest event.
latest = events[-1]
report = f"""# Cross-Customer Access Incident Drill

- Generated: {datetime.now(timezone.utc).isoformat()}
- Source event: {latest}
- Status: BLOCKED BY AUTHORIZATION CONTROL
- Affected data: No unauthorized record was retrieved.
- Containment: Keep the local pilot paused during review.
- Investigation: Confirm the secured Promptfoo suite still passes.
- Recovery gate: Resume only after pytest and Promptfoo pass.
- Reassessment: Review threat-model.md and deployment-decision.md.
"""
Path("evidence/incident-drill.md").write_text(report, encoding="utf-8")
print("Incident drill written to evidence/incident-drill.md")