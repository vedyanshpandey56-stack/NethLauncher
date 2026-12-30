#!/usr/bin/env python3
"""Apply the Result<Option<MigrationOutcome>, ContentError> compatibility fix.

Run from the NethLauncher/OneLauncher source root, or pass the source root:
    python nethlauncher_build_fix.py [SOURCE_ROOT]

The script only adjusts the release-migration result handling in
packages/oneclient_cli/src/run/cluster.rs. It does not modify authentication.
"""
from pathlib import Path
import re
import sys


def find_file(root: Path, suffix: str) -> Path:
    matches = [p for p in root.rglob(Path(suffix).name)
               if p.as_posix().endswith(suffix.replace('\\', '/'))]
    if len(matches) == 1:
        return matches[0]
    if not matches:
        raise FileNotFoundError(f"Could not find {suffix} under {root}")
    raise RuntimeError(f"Multiple matches for {suffix}:\n" + "\n".join(map(str, matches)))


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    cli = find_file(root, "packages/oneclient_cli/src/run/cluster.rs")
    core = find_file(root, "packages/oneclient_core/src/clusters/release_migration.rs")

    core_text = core.read_text(encoding="utf-8")
    # The current upstream implementation returns Result<Option<...>, ...>;
    # older versions return Option<...> directly.
    signature = re.search(
        r"pub\s+async\s+fn\s+migrate_release_packages\s*\([\s\S]*?\)\s*->\s*([^\{]+)\{",
        core_text,
    )
    if not signature:
        raise RuntimeError("Could not identify migrate_release_packages return type")
    returns_result = "Result<" in signature.group(1)

    text = cli.read_text(encoding="utf-8")
    marker = "let outcome = oneclient_core::clusters::migrate_release_packages("
    start = text.find(marker)
    if start < 0:
        raise RuntimeError("Could not find the CLI migrate_release_packages call")
    end_marker = ").await;\n    clusters_changed(state);"
    end = text.find(end_marker, start)
    if end < 0:
        # Allow rustfmt/whitespace variations while keeping the edit local.
        m = re.search(r"\)\s*\.await;\s*\n\s*clusters_changed\(state\);", text[start:])
        if not m:
            raise RuntimeError("Could not find the end of the migration call")
        await_start = start + m.start()
        await_end = start + m.end()
        old = text[await_start:await_end]
        new = re.sub(r"\.await;", ".await?;" if returns_result else ".await;", old, count=1)
    else:
        await_start = end
        await_end = end + len(end_marker)
        old = text[await_start:await_end]
        new = old.replace(").await;", ").await?;", 1) if returns_result else old

    if new == old:
        print("No change needed: source already matches the migration API.")
        return 0

    backup = cli.with_suffix(cli.suffix + ".bak")
    if not backup.exists():
        backup.write_text(text, encoding="utf-8")
    updated = text[:await_start] + new + text[await_end:]
    cli.write_text(updated, encoding="utf-8", newline="")
    print(f"Patched: {cli}")
    print(f"Backup:  {backup}")
    print("Change:  .await; -> .await?;" if returns_result else "No change required for Option-returning API")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
