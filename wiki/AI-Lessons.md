# AI Lessons Learned — Linked Lists in Python

This page captures what I learned while building, modernizing, and testing **single-linked-list** with AI coding tools.

## Key Takeaways

- Having AI systematically test head/tail/prev/next pointer invariants exposed subtle bugs in edge cases like removing the only node or deleting at boundaries.
- Keeping the implementations small and dependency-free makes every pointer update easy to trace by hand.
- Pairing data-structure exercises with CI tests turns learning code into a reliable reference.

## Workflow Notes

- I keep verification automated (unit tests, linters, or offline checks) so AI-assisted changes are validated objectively rather than by eye.
- I review security-sensitive paths—credentials, proxy headers, serialization, and file I/O—explicitly before publishing a repository.
