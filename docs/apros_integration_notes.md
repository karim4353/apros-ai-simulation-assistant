# Apros Integration Notes (adapter template)

This file documents a connector design for Fortum Apros. It is a template only — do not run against production without approvals.

Adapter design (file-exchange):
- Write case input file (JSON/YAML) to an agreed folder.
- Invoke Apros via CLI using $[APROS_PATH] (placeholder).
- Wait for output file (or poll a status file).
- Parse outputs (time-series CSV) and return to AI modules.

Placeholders:
- $[APROS_PATH]
- $[FORTUM_CONTACT]
- $[LICENSE_PLACEHOLDER]

This is a connector template and does not include any production control logic.
