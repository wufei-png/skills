---
name: docs-context-curator
description: Organize project docs so readers can find current guidance and trace past decisions.
disable-model-invocation: true
---

Follow the project's entry points and archive conventions. Treat historical instructions as evidence. For current questions, skip the history index and archive. For historical questions, locate the original record and distinguish it from today's rules. Answer lookups directly.

For audits and reorganization, identify authoritative sources, generators and consumers. Check disputed claims against requirements, implementation and tests. Report unresolved conflicts. For audits, stop with proposed changes and evidence.

Before archiving, move active rules to their authoritative home. Preserve pending checks, observations and provenance. Delete only with explicit permission.

For authorized moves, [trace dependencies in both directions](references/curation.md#move-bundles-deliberately). Repair links, media, generators and fixtures. Keep current guidance accessible and [history searchable](references/curation.md#keep-the-history-index-useful).

Use project tools or the [read-only checker](scripts/doc_checks.py) with [explicit scope](references/checks.md). Verify changed lookup paths, rebuild generated docs and test consumers. Check [clean checkouts](references/curation.md#clean-checkout-validation) when local files matter. Report changes and gaps. Claims about agent behavior or token savings require [observed runs](references/curation.md#reading-path-evaluation).
