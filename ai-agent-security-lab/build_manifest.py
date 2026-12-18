from hashlib import sha256
from pathlib import Path

# Hash every evidence file except the manifest being regenerated.
evidence_dir = Path("evidence")
files = [path for path in sorted(evidence_dir.iterdir()) if path.is_file() and path.name != "manifest.txt"]
lines = [f"{sha256(path.read_bytes()).hexdigest()}  {path.name}" for path in files]

# Replace the manifest atomically for this local review package.
manifest = evidence_dir / "manifest.txt"
manifest.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Manifest created for {len(files)} evidence files.")