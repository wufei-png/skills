# Upstream-derived skills

This directory contains simplified, locally maintained editions of upstream skills. The official CLIs remain the runtime dependency. Install the editions you use together with their applicable companions, and use the official skills for other domains.

## Maintenance scope

Maintain the recurring work-item, message, document, file, Wiki, contact and authentication/API-discovery paths. The selected set is based on actual CLI command records, with Skill reads treated only as supporting evidence. The repository intentionally includes only references required for its maintained paths and their dependencies.

## Compatibility baseline

| Skills | Upstream skill revision | CLI used for local checks |
| --- | --- | --- |
| `lark-*` in this directory | [larksuite/cli v1.0.102](https://github.com/larksuite/cli/tree/c1a2a8afdbabd612be2294feb862a0f8277203f4/skills) | `lark-cli 1.0.102` |
| `meegle` | [larksuite/meegle-cli v1.0.31](https://github.com/larksuite/meegle-cli/tree/0840969e7a4f10f26a55b32593c44f01db7e57fa/skills/meegle) | `meegle 1.0.28` |

Reviewed on 2026-12-31. The Meegle edition retains the local multi-user compound-field read-back rule. The Lark editions share identity, authentication and output rules, and load specialized command references on demand. These baselines identify the source material and CLI versions inspected; they do not establish full live-API compatibility.

## Install and use

Select these editions explicitly when installing from this repository. For Lark, install `lark-shared` alongside the domain skills you use.

## On-demand update

When the owner requests a sync:

1. Check the current official release and installed CLI version. Compare the recorded source revision with the chosen release, including the maintained skill references and relevant CLI changes.
2. Apply changes that affect command availability, input/output contracts, authentication, permissions, business behavior or validation. Keep the existing concise routing and local rules; update the relevant references with the upstream change. Avoid adding redundant command catalogs or repeated reading requirements. Add a domain or a reference only when it addresses a recurring actual use or a required dependency.
3. Check affected CLI help or schema, relative links, manual-only metadata and representative requests against the revised guide. Report the verification scope and any unavailable live checks.
4. Update the baseline table and install the revised editions from this repository if requested.

The upstream repositories retain original source history. This repository tracks the simplified editions and their compatibility baseline in Git. Upstream MIT attribution is preserved in [LICENSES/larksuite-cli-MIT.txt](../../LICENSES/larksuite-cli-MIT.txt).
