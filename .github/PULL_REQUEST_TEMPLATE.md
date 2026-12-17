## Summary
Describe the config, script, or documentation change cleanly.

## Checklist
- [ ] Line endings preserved as Unix **LF** (`\n`) for all `.prop`, `.rc`, `.sh`, `.conf`, `.ini` files under `configs/system/`
- [ ] Validated with `python3 -m py_compile scripts/*.py`
- [ ] Updated `CHANGELOG.md` and `docs/` if system behavior or debloat lists changed
- [ ] Verified no large binary blobs (`.apk`, `.img`, `builds/`) staged for commit
