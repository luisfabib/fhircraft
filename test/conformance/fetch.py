"""Download the pinned conformance corpora."""

import sys
import urllib.error
import zipfile

from .corpora import fetch_corpus, load_manifest


def main() -> int:
    try:
        for corpus in load_manifest():
            print(f"Checking {corpus.name} ({corpus.version})...", flush=True)
            changed = fetch_corpus(corpus)
            print("  Downloaded and verified." if changed else "  Already verified.")
    except (OSError, ValueError, zipfile.BadZipFile, urllib.error.URLError) as exc:
        print(f"Corpus acquisition failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
