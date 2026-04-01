import mimetypes
import os
from pathlib import Path
from typing import Dict, List


ARTIFACT_PATTERNS: Dict[str, List[str]] = {
    "report": ["report.html", "*.report.html"],
    "timeline": ["timeline.html", "*.timeline.html"],
    "trace": ["trace.txt", "*.trace.txt", "*.trace.tsv"],
    "dag": ["dag.png", "dag.svg", "dag.html", "dag.dot"],
    "multiqc": ["multiqc_report.html", "multiqc*.html"],
}


def discover_artifacts(output_dir: str | None) -> list[dict]:
    if not output_dir:
        return []

    root = Path(output_dir)
    if not root.exists() or not root.is_dir():
        return []

    discovered = []
    seen_paths = set()

    for artifact_type, patterns in ARTIFACT_PATTERNS.items():
        for pattern in patterns:
            for file_path in root.rglob(pattern):
                if not file_path.is_file():
                    continue

                resolved = str(file_path.resolve())
                if resolved in seen_paths:
                    continue

                seen_paths.add(resolved)

                mime_type, _ = mimetypes.guess_type(resolved)
                size_bytes = None
                try:
                    size_bytes = os.path.getsize(resolved)
                except OSError:
                    pass

                discovered.append(
                    {
                        "artifact_type": artifact_type,
                        "file_name": file_path.name,
                        "file_path": resolved,
                        "content_type": mime_type or "application/octet-stream",
                        "size_bytes": size_bytes,
                    }
                )

    return discovered