<p align="right"><strong>English</strong> · <a href="./README_CN.md">中文</a></p>

# Skills

Small, composable agent skills for decisions, reviews, verified delivery, local-session recovery, and creative workflows.

This repository borrows the useful shape of [mattpocock/skills](https://github.com/mattpocock/skills): skills are grouped by purpose, each skill is individually discoverable, required companions are stated explicitly, and the root documentation acts as the catalog. Package release machinery, plugin metadata, ADRs, and other infrastructure are intentionally omitted until this collection needs them.

## Install

Browse and install from the repository:

```bash
npx skills@latest add wufei-png/skills
```

Install one skill non-interactively:

```bash
npx skills@latest add wufei-png/skills --skill grilling -g -y --agent codex
```

For Codex scheduling, see the [install and upgrade guide](./skills/productivity/codex-native-scheduler/references/setup.md).

## Prompt templates

Browse the [bilingual prompt index](./docs/prompts/README.md) or copy the [English upstream planning prompt](./docs/prompts/research.md#全面调研并生成贡献任务).

## Choose a workflow

[Read the Chinese usage guide](./docs/usage-guide.md) for examples, combinations and stopping points. See the [catalog](#catalog) for every installable skill.

To trace design decisions, check retries or edit English PR drafts, see the [pstack guide for Codex](./docs/pstack.md) (Chinese).

| Task | Start here |
| --- | --- |
| Decide or implement | Use `grilling` for genuine tradeoffs. For authorized local commits, use `implement-in-stages`, or `review-gated-implementation` for independent stage and final reviews. |
| Challenge a requirement or design | Use `first-principles` to assess necessity, shared root causes and the simplest sufficient design. |
| Simplify or review code | `code-simplifier` preserves behavior. `delegated-change-review` runs one independent review and fixes accepted findings. `review-loop` can repeat. |
| Simplify current changes | `simplify-changes` combines code, documentation, and test simplification. |
| Prepare deliverables | Use `prepare-artifacts` for English prose or `prepare-artifacts-cn` for Chinese prose. |
| Assess feedback already received | `review-feedback` checks the supplied comments or report. It edits only when authorized. |
| Address PR feedback | `address-pr-feedback` commits and pushes scoped fixes, updates the PR description as needed, replies to reviewers, and resolves settled threads. |
| Resolve merge conflicts | `resolve-pr-conflicts` resolves PR or MR conflicts and pushes the verified result. |
| Check tests | `review-tests` fixes confirmed defects by default. Ask for a read-only review to get findings only. |
| Contribute upstream | Use `discover-upstream-contributions` to find opportunities, `grounded-contributions` to assess a change, `plan-upstream-contributions` to plan tasks, and `create-github-pr` to prepare a PR and publish on request. |
| Commit changes | Use `commit-by-intent` for known changes. Start with `worktree-triage` when their purpose is unclear. |
| Reclaim space | Use `cleanup-merged-worktrees` after a merge or `disk-cleanup` to investigate disk usage and reclaim space on request. |
| Hand work off | Use `codex-session-recovery` for earlier work, `codex-thread-report` for a handoff and `codex-chat-dispatch` for verified delivery. |
| Review creative work | Try `game-experience-review` for play and design, `image-quality-control` for artwork, `suno-song-review` before generation and `suno-take-review` after listening. |

### Companion skills

Install `commit-by-intent` to commit changes with `worktree-triage`. To remove merged worktrees with `disk-cleanup`, also install `cleanup-merged-worktrees`.

Install these three skills together, then invoke `$address-pr-feedback` to handle PR feedback.

```bash
npx skills@latest add wufei-png/skills \
  --skill address-pr-feedback \
  --skill review-feedback \
  --skill karpathy-guidelines \
  -g -y --agent codex
```

Install both skills for discovery. For a standalone idea or PR assessment, install only `grounded-contributions`.

```bash
npx skills@latest add wufei-png/skills \
  --skill discover-upstream-contributions \
  --skill grounded-contributions \
  -g -y --agent codex
```

Choose one command to install or update the entry point and its companions together. Invoke only the first skill listed. Code reviews also require a host-provided `review-agent`.

```bash
npx skills@latest add wufei-png/skills \
  --skill review-loop --skill delegated-change-review \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill review-gated-grilling --skill grilling --skill delegated-change-review \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill review-gated-implementation \
  --skill implement-in-stages --skill delegated-change-review \
  -g -y --agent codex
```

Choose `grilling`, `implement-in-stages` or `review-feedback` on its own, or add `--skill first-principles` to the install command to challenge engineering assumptions, scope and proposed fixes.

Install the simplification entry point with its three companions:

```bash
npx skills@latest add wufei-png/skills \
  --skill simplify-changes \
  --skill code-simplifier --skill prune-docs --skill prune-tests \
  -g -y --agent codex
```

Install a workflow with its companions. Both review options require a host-provided `review-agent`.

```bash
npx skills@latest add wufei-png/skills \
  --skill review-and-simplify --skill delegated-change-review-and-simplify \
  --skill delegated-change-review --skill commit-by-intent --skill simplify-changes \
  --skill code-simplifier --skill prune-docs --skill prune-tests \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill prepare-pr --skill commit-by-intent --skill create-github-pr \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill plan-contributions --skill discover-upstream-contributions --skill grounded-contributions \
  --skill plan-upstream-contributions \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill triage-open-prs --skill grounded-contributions --skill code-simplifier \
  --skill prune-docs --skill prune-tests --skill codex-chat-dispatch \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill grill-and-implement --skill grilling --skill implement-in-stages \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill refine-image-prompt --skill reference-image-prompt --skill image-quality-control \
  -g -y --agent codex
```

For Chinese deliverables, install [humanizer-zh](https://github.com/op7418/Humanizer-zh) separately. The English workflow uses the bundled editor. If you already have a skill with the same name, choose which version to keep.

```bash
npx skills@latest add wufei-png/skills \
  --skill prepare-artifacts --skill humanizer --skill sanitize-artifacts \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill prepare-artifacts-cn --skill sanitize-artifacts \
  -g -y --agent codex
```

`suno-music-explorer` delegates each submission to `suno-create`, so install them together:

```bash
npx skills@latest add wufei-png/skills \
  --skill suno-music-explorer \
  --skill suno-create \
  -g -y --agent codex
```

Connect [Suno MCP](https://suno.com/mcp) to your client for `suno-create`. Its offline batch ledger uses Node.js 22+.

`suno-studio-download` requires Python 3.11+ and an authenticated [paperfoot/suno-cli](https://github.com/paperfoot/suno-cli).

`suno-preference-analysis` and `suno-archive-organizer` work offline with Python 3.11+ and local files. [Examples](./docs/prompts/music-library.md)

### Suno review dependencies

Install the skills for the passes you use.

| Pass | External skills |
| --- | --- |
| Review an arrangement | `mc-melody` and `mc-arrangement-arch`. Use `mc-vocal-direction` for delivery, or `mc-workflow` with `mc-render-compile` for a detailed arrangement spec. [Music Composition Skills](https://github.com/jtydhr88/music-composition-skills) |
| Review lyrics | Choose the guide for the sung language when available, including `lw-mandarin`, `lw-cantonese`, `lw-english`, `lw-japanese` and `lw-korean`. Use `lw-rhyme` for rhyme schemes or `lw-song-intent` when drafting. [Lyric Writing Skills](https://github.com/jtydhr88/lyric-writing-skills) |
| Draft a song or rewrite a hook | [`suno-songwriter`](https://github.com/regiellis/suno-songwriter-agent-skill) |
| Review Suno settings | [`suno-style-prompt-builder`](https://github.com/zarlor/suno-band-manager/tree/v5.0.0/src/skills/suno-style-prompt-builder) |
| Review a recorded take | [`suno-feedback-elicitor`](https://github.com/zarlor/suno-band-manager/tree/v5.0.0/src/skills/suno-feedback-elicitor). Add the Builder for prompt or control changes. Use this collection's `suno-song-review` if the passage needs arrangement or lyric work. |

Feedback Elicitor v5.0.0 declares `suno-style-prompt-builder` and `suno-band-profile-manager` as package dependencies. Take review uses `--no-write` for diagnosis. [Upstream manifest](https://github.com/zarlor/suno-band-manager/blob/v5.0.0/src/skills/suno-feedback-elicitor/bmod.toml)

To edit a batch of songs and review lyric diffs only for uncertain changes, use the [optional project prompt](./docs/prompts/music-review.md).

## Validate

See [Build, Test, and Development Commands](./AGENTS.md#build-test-and-development-commands) for test dependencies and validation commands.

Keep `disable-model-invocation: true` paired with `policy.allow_implicit_invocation: false`. The frontmatter field is a host extension outside the Agent Skills base specification; OpenAI's `quick_validate.py` and the Agent Skills [reference validator](https://github.com/agentskills/agentskills/tree/main/skills-ref) reject it, so neither is a pass/fail gate for this cross-host catalog.

## Catalog

### Workflows

- [`prepare-artifacts`](./skills/workflows/prepare-artifacts/SKILL.md) — Prepare English deliverables with `humanizer` and `sanitize-artifacts`.
- [`prepare-artifacts-cn`](./skills/workflows/prepare-artifacts-cn/SKILL.md) — Prepare Chinese deliverables with `humanizer-zh` and `sanitize-artifacts`.
- [`simplify-changes`](./skills/workflows/simplify-changes/SKILL.md) — Simplify current code, documentation, and tests. Requires `code-simplifier`, `prune-docs`, and `prune-tests`.
- [`review-and-simplify`](./skills/workflows/review-and-simplify/SKILL.md) — Review a PR, MR or local change yourself, commit fixes, then simplify.
- [`delegated-change-review-and-simplify`](./skills/workflows/delegated-change-review-and-simplify/SKILL.md) — Delegate a PR, MR or local review, commit fixes, then simplify.
- [`triage-open-prs`](./skills/workflows/triage-open-prs/SKILL.md) — Review open PRs by date or list. With authorization, close PRs or resume their original chats.
- [`plan-contributions`](./skills/workflows/plan-contributions/SKILL.md) — Research a repository and turn the findings into ranked tasks and prompts.
- [`grill-and-implement`](./skills/workflows/grill-and-implement/SKILL.md) — Resolve design tradeoffs, then implement and commit in stages.
- [`refine-image-prompt`](./skills/workflows/refine-image-prompt/SKILL.md) — Refine an image prompt using visual feedback.
- [`prepare-pr`](./skills/workflows/prepare-pr/SKILL.md) — Commit pending PR changes and prepare a GitHub PR.

### Productivity

- [`humanizer`](./skills/productivity/humanizer/SKILL.md) — Polish English prose while preserving voice and meaning.
- [`anti-defensive-writing`](./skills/productivity/anti-defensive-writing/SKILL.md) — Cut unnecessary caveats while preserving the limits of the evidence.
- [`wait-what`](./skills/productivity/wait-what/SKILL.md) — Re-explain an unclear point with the missing context, following the conversation's main language.
- [`grilling`](./skills/productivity/grilling/SKILL.md) — Resolve a decision through dependency-ordered questions about genuine tradeoffs.
- [`review-gated-grilling`](./skills/productivity/review-gated-grilling/SKILL.md) — Review each candidate question with fresh, read-only subagents before asking it.
- [`codex-memory-curator`](./skills/productivity/codex-memory-curator/SKILL.md) — Review local Codex memories and propose what to keep, merge or retire.
- [`codex-session-recovery`](./skills/productivity/codex-session-recovery/SKILL.md) — Find local Codex sessions read-only and produce CLI-first recovery steps. Reading `.jsonl.zst` requires Python 3.14+ with `compression.zstd` or the `zstd` CLI.
- [`codex-native-scheduler`](./skills/productivity/codex-native-scheduler/SKILL.md) — Schedule CLI jobs on macOS, Linux or Windows. Queue prompts in existing chats on macOS or Linux, with optional self-pause.
- [`codex-chat-dispatch`](./skills/productivity/codex-chat-dispatch/SKILL.md) — Send messages to Codex Desktop and verify the destination, delivery, and effective settings.
- [`codex-thread-report`](./skills/productivity/codex-thread-report/SKILL.md) — Summarize relevant findings for an existing Codex thread and send them on explicit request.
- [`opencode-session-toolkit`](./skills/productivity/opencode-session-toolkit/SKILL.md) — Inspect, search, diagnose, and export local sessions in the legacy OpenCode SQLite schema.
- [`disk-cleanup`](./skills/productivity/disk-cleanup/SKILL.md) — Analyze disk usage and reclaim space on request. Uses `cleanup-merged-worktrees` for merged Git worktrees.
- [`sanitize-artifacts`](./skills/productivity/sanitize-artifacts/SKILL.md) — Remove prompt, conversation, and production residue from selected deliverables without hiding material audience information.
- [`skill-manual-only`](./skills/productivity/skill-manual-only/SKILL.md) — Set and verify host-specific manual-only metadata, report conflicts, and fill required OpenAI plugin interface fields when needed.

### Engineering

- [`commit-by-intent`](./skills/engineering/commit-by-intent/SKILL.md) — Split existing changes into focused commits while preserving unrelated work and staging.
- [`cleanup-merged-worktrees`](./skills/engineering/cleanup-merged-worktrees/SKILL.md) — Remove local worktrees, branches, and temporary build artifacts after a PR or MR merges.
- [`worktree-triage`](./skills/engineering/worktree-triage/SKILL.md) — Assess unexplained changes and use `commit-by-intent` when asked to organize the working tree.
- [`discover-upstream-contributions`](./skills/engineering/discover-upstream-contributions/SKILL.md) — Find, verify, and rank contribution opportunities in a Markdown shortlist. Requires `grounded-contributions`.
- [`grounded-contributions`](./skills/engineering/grounded-contributions/SKILL.md) — Assess whether an idea, issue, or PR is worth contributing upstream and guide implementation and review.
- [`plan-upstream-contributions`](./skills/engineering/plan-upstream-contributions/SKILL.md) — Check contribution candidates against current upstream work, prioritize them, and write prompts for follow-up sessions.
- [`create-github-pr`](./skills/engineering/create-github-pr/SKILL.md) — Prepare a GitHub PR from committed changes with evidence and repository-specific conventions, and publish it when requested.
- [`godot-silent-review`](./skills/engineering/godot-silent-review/SKILL.md) — Inspect Godot Web screenshots and motion keyframes without desktop windows; requires a compatible project-local runner and documents the Uncounted profile.
- [`docmate`](./skills/engineering/docmate/SKILL.md) — Answer questions across configured documentation repositories, verify implementation details, and prepare authorized doc repairs. [Install or upgrade](./skills/engineering/docmate/references/setup.md).
- [`docs-context-curator`](./skills/engineering/docs-context-curator/SKILL.md) — Organize current documentation and searchable history with optional read-only checks; preserve current rules and repair necessary migration references.
- [`improve-code-comments`](./skills/engineering/improve-code-comments/SKILL.md) — Audit and improve comments and docstrings without changing executable code.
- [`karpathy-guidelines`](./skills/engineering/karpathy-guidelines/SKILL.md) — Think before coding, keep solutions simple, make surgical changes, and define verifiable goals.
- [`first-principles`](./skills/engineering/first-principles/SKILL.md) — Question requirements, identify shared root causes, and derive the simplest sufficient design.
- [`code-simplifier`](./skills/engineering/code-simplifier/SKILL.md) — Simplify changed code while preserving behavior. Test individual removals when asked to shrink a PR.
- [`review-feedback`](./skills/engineering/review-feedback/SKILL.md) — Assess existing comments, reports or linked GitHub feedback. Recommend a disposition for each claim and fix accepted items when authorized.
- [`address-pr-feedback`](./skills/engineering/address-pr-feedback/SKILL.md) — Handle outstanding PR feedback, push fixes, and reply to reviewers. Requires `review-feedback` and `karpathy-guidelines`.
- [`resolve-pr-conflicts`](./skills/engineering/resolve-pr-conflicts/SKILL.md) — Resolve GitHub PR or GitLab MR conflicts, verify and push the result, and update the description as needed.
- [`review-tests`](./skills/engineering/review-tests/SKILL.md) — Fix defects in the selected or affected tests. Add only essential regression coverage.
- [`prune-docs`](./skills/engineering/prune-docs/SKILL.md) — Trim documentation changed in the current task. Preserve essential instructions, constraints and design rationale.
- [`prune-tests`](./skills/engineering/prune-tests/SKILL.md) — Remove redundant cases from affected tests. Specify the full suite to prune it across the project.
- [`review-loop`](./skills/engineering/review-loop/SKILL.md) — Run a bounded review-and-fix loop with fresh, read-only reviewer subagents.
- [`delegated-change-review`](./skills/engineering/delegated-change-review/SKILL.md) — Run one independent review, verify findings and fix accepted issues. Used by `review-loop` and `review-gated-implementation`.
- [`review-gated-implementation`](./skills/engineering/review-gated-implementation/SKILL.md) — Check, review and commit each authorized stage, then review the complete change.
- [`implement-in-stages`](./skills/engineering/implement-in-stages/SKILL.md) — Execute an authorized change as dependency-ordered stages, committing each after its checks pass.

### Creative

- [`ai-image-orders`](./skills/creative/ai-image-orders/SKILL.md) — Find AI image commissions on Upwork and Xiaohongshu, review buyer leads from Xianyu, and draft or follow up on outreach with user approval.
- [`reference-image-prompt`](./skills/creative/reference-image-prompt/SKILL.md) — Develop prompts from reference images and, when requested, test and refine them using generated or supplied images. Use `image-quality-control` separately for detailed visual review.
- [`image-quality-control`](./skills/creative/image-quality-control/SKILL.md) — Review generated or edited raster artwork for distracting detail and drift while preserving intended style. Usable independently of `reference-image-prompt`.
- [`procedural-animation`](./skills/creative/procedural-animation/SKILL.md) — Animate illustrations with code, time actions to music and review changes shot by shot. [Preview and revision prompts](./docs/prompts/procedural-animation.md)
- [`game-experience-review`](./skills/creative/game-experience-review/SKILL.md) — Review gameplay or compare builds with three independent reviewers by default. Plan playtests directly.
- [`suno-preference-analysis`](./skills/creative/suno-preference-analysis/SKILL.md) — Compare likes and listening notes with local, clip-linked settings to identify patterns and propose directions.
- [`suno-music-explorer`](./skills/creative/suno-music-explorer/SKILL.md) — Explore blank or bounded Suno directions through capped hypotheses, real listening, and human final selection. Requires `suno-create`.
- [`suno-song-review`](./skills/creative/suno-song-review/SKILL.md) prepares or reviews arrangements, lyrics and Suno settings before generation. [Dependencies](#suno-review-dependencies)
- [`suno-take-review`](./skills/creative/suno-take-review/SKILL.md) compares takes and prepares a focused revision from listening notes. [Dependencies](#suno-review-dependencies)
- [`suno-create`](./skills/creative/suno-create/SKILL.md) — Submit approved songs through official Suno MCP, track batch limits and receipts, and reconcile interrupted attempts. Verify unsupported settings on the web or hand off.
- [`suno-studio-download`](./skills/creative/suno-studio-download/SKILL.md) — Download selected Studio WAVs with per-song counter checks. Resume named batches and reuse verified files.
- [`suno-archive-organizer`](./skills/creative/suno-archive-organizer/SKILL.md) — Group local audio, covers, lyrics and metadata by album and work, preserve variants and verify deduplicated assets.

### Upstream-derived skills

Locally maintained, simplified editions of upstream Lark and Meegle skills. See the [compatibility and maintenance notes](./skills/upstream/README.md).

- [`lark-contact`](./skills/upstream/lark-contact/SKILL.md) — Resolve Lark contacts and bot identities
- [`lark-doc`](./skills/upstream/lark-doc/SKILL.md) — Read, create and edit Lark cloud documents
- [`lark-drive`](./skills/upstream/lark-drive/SKILL.md) — Find, organize and manage Lark cloud files
- [`lark-im`](./skills/upstream/lark-im/SKILL.md) — Search, read and manage Lark chat messages
- [`lark-openapi-explorer`](./skills/upstream/lark-openapi-explorer/SKILL.md) — Discover and call official Lark OpenAPI endpoints
- [`lark-shared`](./skills/upstream/lark-shared/SKILL.md) — Manage Lark authentication, scopes and safety
- [`lark-wiki`](./skills/upstream/lark-wiki/SKILL.md) — Find and manage Lark knowledge base nodes
- [`meegle`](./skills/upstream/meegle/SKILL.md) — Query and manage Meegle project work items

## Review workflows

| Entry point | Companion skills | When reviews happen |
| --- | --- | --- |
| `review-loop` | `delegated-change-review` | Once per round. Repeat only after accepting a P0–P2 finding and only if rounds remain. |
| `review-gated-grilling` | `grilling`, `delegated-change-review` | Before each question or batch. The interview uses only the [disagreement guide](./skills/engineering/delegated-change-review/references/disagreements.md) from `delegated-change-review`. |
| `review-gated-implementation` | `implement-in-stages`, `delegated-change-review` | Before each stage commit and once more for the complete change. |

When a disagreement affects a decision, the agent checks the facts and compares evidence with the original reviewer for up to two rounds. If a material disagreement remains, the agent explains the options and asks you to decide.

Reviewers are read-only. Code reviews use `$review-agent`. Unconfirmed risks never trigger fixes or another round.

## Manual invocation

Catalog skills carry manual-only metadata for supported hosts: `disable-model-invocation: true` for Claude Code, Pi, VS Code Copilot, Cursor, and OpenCode 2, and `policy.allow_implicit_invocation: false` for Codex. Keep both fields in sync. Other hosts can ignore these extensions; for example, [OpenCode 1](https://opencode.ai/v1/docs/skills/) does not use them to control automatic selection. Host settings can also conflict, so verify behavior in the target host when needed.

## External projects

These skill-backed projects remain in their own repositories because their skills evolve atomically with dedicated CLIs, installers, services, tests, or runtime assets. They are linked here for discovery rather than copied into this lightweight catalog.

### Standalone skill products

- [`AgentRepoRouter`](https://github.com/wufei-png/AgentRepoRouter) — Routes coding tasks across repositories, project skills and agents, and native coding CLIs while keeping repository scanning, generated mappings, multi-host installation, and symlink management in one product.
- [`animated-sticker-maker`](https://github.com/wufei-png/animated-sticker-maker) — Turns a static reference image and motion prompt into a validated transparent animated sticker.

### Skill-driven systems

- [`obsidian-vault-pr`](https://github.com/wufei-png/obsidian-vault-pr) — Provides safe, agent-driven change management for existing Git-managed Obsidian vaults through a dedicated CLI and review workflow.
- [`reviewworthy`](https://github.com/wufei-png/reviewworthy) — Provides policy-aware, maintainer-first workflows for human-owned, AI-assisted open-source contributions.
- [`git-evidence`](https://github.com/wufei-png/git-evidence) — Produces evidence-first engineering activity reports across GitHub, GitLab, and Gitee.
- [`review-agent-flow`](https://github.com/wufei-png/review-agent-flow) — Orchestrates GitLab human and AI review with local agent support and its own durable execution workflow.
- [`AI-Codereview-Gitlab-Opencode`](https://github.com/wufei-png/AI-Codereview-Gitlab-Opencode) — Runs multi-platform AI code review with an OpenCode Agent Review backend.

## Sources

`first-principles` draws on the requirement deletion approach of [danyuchn/first-principles-skill](https://github.com/danyuchn/first-principles-skill), the module design principles of [mattpocock/codebase-design](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md), and [YAGNI](https://martinfowler.com/bliki/Yagni.html). Its instructions are original.

`code-simplifier` builds on the local behavior-preserving workflow (source SKILL.md SHA-256 `9b44a0a8fd01e4e25283122306e9cf158f8dbfd5e0536bcd10dc7d767a32761d`). Its optional removal checks draw on [antfu-simplify](https://github.com/antfu/skills/blob/4d26183aa3b91563455ad335ddaecd110711b59c/skills/antfu-simplify/SKILL.md) and its handling of fallbacks on [ai-slop-cleaner](https://github.com/Yeachan-Heo/oh-my-codex/blob/604c4b879656e0e3227ee4a5d03ac3bff5c930cb/skills/ai-slop-cleaner/SKILL.md).

`review-feedback` draws on [review-triage](https://github.com/alannkl/skills/blob/db21686870aa8c375e42ccdca81f5e2055750cac/review-triage/SKILL.md) for separating validity from action and [pr-address-feedback](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/skills/pr-address-feedback/SKILL.md) for GitHub feedback sources. Both skills use original instructions with no vendored upstream files.

| Imported content              | Source snapshot                                                                                                                                                                                                                                                           |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `humanizer` | Condensed from [blader/humanizer@a7d8ee0](https://github.com/blader/humanizer/blob/a7d8ee075f06e624024beac0d4485b179a5e16ab/SKILL.md) · [MIT](./LICENSES/humanizer-MIT.txt) |
| `anti-defensive-writing` | Condensed from [Kiterlin/anti-defensive-writing@f516147](https://github.com/Kiterlin/anti-defensive-writing/blob/f516147d017a3fe43ae99192cb89d8261b0c8679/SKILL.md) · [MIT](./LICENSES/anti-defensive-writing-MIT.txt) |
| `prune-tests` | Adapts the failure detection criterion from [sorrycc/skills@de5ab15](https://github.com/sorrycc/skills/tree/de5ab15197014935539a1a4229f5add2625315eb/skills/prune-tests) for scoped cleanup with optional mutation testing. [MIT notice](./LICENSES/sorrycc-skills-MIT.txt) |
| `worktree-triage` | Adapts intent grouping from `git-intent-audit` and adds decisions about unexplained changes. The upstream MIT notice ships with the skill. [`async/auto-git@0f11d52`](https://github.com/async/auto-git/tree/0f11d52b4a91ea504f07a19a957d4b18f3a9c227/skills/git-intent-audit) · [MIT notice](./LICENSES/auto-git-MIT.txt) |
| `create-github-pr` | Adapts PR preparation and reviewer evidence from `antfu-create-pr` and commit tree verification from `pr-polish.md`. Both upstream MIT notices ship with the skill. [`antfu/skills@0ecc25a`](https://github.com/antfu/skills/tree/0ecc25a6dcc805074133f7315fb6965450c70990/skills/antfu-create-pr) · [`mblode/agent-skills@d548dde`](https://github.com/mblode/agent-skills/blob/d548dde71e28e06857f555d3d4bbb6c1d0322869/skills/pr-creator/references/pr-polish.md) · [Anthony Fu MIT notice](./LICENSES/antfu-skills-MIT.txt) · [Matthew Blode MIT notice](./LICENSES/mblode-agent-skills-MIT.txt) |
| `reference-image-prompt` | Condenses six Unimage guides into two references on visual fidelity and spatial layout. The upstream MIT notice ships with the skill. [`huanmu-team/unimage@db916e7`](https://github.com/huanmu-team/unimage/tree/db916e7ea2764e99e8c379adcb63a8c32f06e7ee) · [Archived source record](./docs/archive/reference-image-prompt/VENDOR.md) · [MIT notice](./LICENSES/unimage-MIT.txt) |
| `image-quality-control` | Adapted from the project-local `ai_images` skill at `b039f14` (source entrypoint SHA-256 `4c7efabb6349ac0ccd89c8217b28e355f707e378b5d611e41ac1967b28d883ee`), with manual-only metadata and generalized material and review guidance. |
| `karpathy-guidelines` | Adapted from [`multica-ai/andrej-karpathy-skills@2c60614`](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/skills/karpathy-guidelines/SKILL.md), based on [Karpathy’s original post](https://x.com/karpathy/status/2015883857489522876). Keeps all four principles and revises the first to ask for clarification only when the available evidence leaves a question that affects the work. [MIT declaration](./LICENSES/andrej-karpathy-skills-MIT.txt) |
| `wait-what`                   | Adapted from [`mattpocock/skills@6fd9479`: `skills/productivity/wait-what/SKILL.md`](https://github.com/mattpocock/skills/blob/6fd947921b935b7e1e69293a200400f0fdd5c15f/skills/productivity/wait-what/SKILL.md). Replaces the instruction to use Simplified Technical English with the conversation's main language and writing principles distilled from [ASD-STE100](https://www.asd-ste100.org/STE_faq.html); this adaptation does not claim full STE compliance. The upstream MIT notice is retained in `LICENSES/mattpocock-skills-MIT.txt`. |
| `grilling`                    | [`wufei-png/grilling@64853fe`](https://github.com/wufei-png/grilling/tree/64853fedfc2d02f53013bb8c1666c6316760d289)                                                                                                                                                       |
| `review-loop`                 | Based on [`wufei-png/agent-review-skills@df3a8e6`](https://github.com/wufei-png/agent-review-skills/tree/df3a8e6c76cab0433d10529b50cc6dae573eb9c0), with the manual-only invocation field restored                                                                        |
| `delegated-change-review`     | `SKILL.md` from local user-skill snapshot, SHA-256 `e6266516eacc80eb6fdd1859a0d52e457edb2fa3f2c499655a713fd2e92fea44`; UI metadata updated to remove the standalone commit request                                                                                        |
| `review-gated-implementation` | Local user-skill snapshot, SHA-256 `3e9f33b12e135d8491a0d31b70413c576f4ba0582c90713894e646c89d31608a`                                                                                                                                                                     |
| `improve-code-comments`       | [`wufei-png/improve-code-comments@f8d0199`](https://github.com/wufei-png/improve-code-comments/tree/f8d019954c05b458c2fef11b3f6e555f5af733ed); installable files copied directly, with manual-only metadata added. Its plain-language cleanup rules are adapted from [`vintasoftware/vinta-ai-workflows@f80a8e0`: `skills/vinta-derive-skills/resources/foundation-skills/deslop-comments/SKILL.md`](https://github.com/vintasoftware/vinta-ai-workflows/blob/f80a8e08f3df73ac6ecbae747733b95f440d94a5/skills/vinta-derive-skills/resources/foundation-skills/deslop-comments/SKILL.md), with the upstream MIT notice retained in `LICENSES/`. |
| `sanitize-artifacts`          | Substantially revised from [`kotek-7/dotfiles@bdad3ce`: `dot_agents/skills/sanitize-artifacts/SKILL.md`](https://github.com/kotek-7/dotfiles/blob/bdad3cefc3fb96842ecb4c6b4ae77d2f40ae1c0b/dot_agents/skills/sanitize-artifacts/SKILL.md), with artifact scope, hidden-content checks, preservation rules, and current manual-only metadata added. No license file was present in the source repository at this revision. |
| `codex-native-scheduler`     | Runtime and tests from [`wufei-png/codex-native-scheduler`](https://github.com/wufei-png/codex-native-scheduler). The MIT notice lives under `LICENSES/` and in the installed skill. |
| `docmate`                    | Skill, installer, and tests from [`wufei-png/DocMate@b22b125`](https://github.com/wufei-png/DocMate/tree/b22b125269713cd69100e959f9a2cd25cdfc420d). The [MIT notice](./LICENSES/docmate-MIT.txt) ships with the installed skill. |
| `codex-session-recovery`      | [`wufei-png/codex-session-recovery@17fb753`](https://github.com/wufei-png/codex-session-recovery/tree/17fb75369d51173279989b9d0a0d6779a954ac71) with compressed transcript support added here. |
| `opencode-session-toolkit`    | English runtime and tests from [`wufei-png/opencode-session-toolkit@6fb12aa`](https://github.com/wufei-png/opencode-session-toolkit/tree/6fb12aa0a25667964ce1b1090e872194f9bb88c9); the Chinese package and independent release machinery were intentionally not migrated |
| `suno-music-explorer`         | Generalized from [`wufei-png/suno-band-manager-lab@d4e985c`](https://github.com/wufei-png/suno-band-manager-lab/tree/d4e985c1bb55c85f4b61e6fc7ccb95db3f0b7a60/.agents/skills/autonomous-music-explorer) with bounded grants, durable recovery, and human final selection                       |
| `suno-create`                 | Generalized from [`wufei-png/suno-band-manager-lab@d4e985c`](https://github.com/wufei-png/suno-band-manager-lab/tree/d4e985c1bb55c85f4b61e6fc7ccb95db3f0b7a60/.agents/skills/suno-create) with official MCP routing, bounded batches and submission reconciliation |

`reference-image-prompt` was generalized from the project-local workflow in `ai_images`. The related [`image-quality-control`](./skills/creative/image-quality-control/SKILL.md) skill is available separately; neither skill requires the other. The original workflow also used the host-provided `imagegen` skill (local `SKILL.md` SHA-256 `681ddb4ad6d06a2acc78a3535b583f8d0c1ea800ecda3d56370d3310fd2cd4ba`). [OpenAI's public imagegen skill](https://github.com/openai/skills/blob/main/skills/.system/imagegen/SKILL.md) is a related public reference; the checked host snapshot did not match that file byte-for-byte. Available generation and quality workflows depend on the host and target project.

The original repository documentation is retained under [`docs/archive`](./docs/archive/) as historical source material; the current policy is documented above. Public source repositories and their histories are linked above. `improve-code-comments`, `codex-session-recovery`, and `opencode-session-toolkit` are frozen distribution sources after this consolidation: future development and installation use this repository, with no independent installer, version, release archive, or ClawHub publishing flow maintained here.

`review-tests` is an original synthesis informed by the defect-first contract in [OpenAI Codex `review-agent@83a4187`](https://github.com/openai/codex/blob/83a418783707f4446aa832b2799d6cacfef75011/codex-rs/skills/src/assets/samples/review-agent/SKILL.md), the portfolio evidence rules in [levnikolaevich/claude-code-skills@ac4f240](https://github.com/levnikolaevich/claude-code-skills/blob/ac4f240070065a8fcebb8ada19a93e07cdd12266/plugins/codebase-audit-suite/skills/ln-23-test-suite-auditor/SKILL.md), the test-design review areas in [posit-dev/skills@6d48d6b](https://github.com/posit-dev/skills/blob/6d48d6bef92ff3f2194d5b00e61974e61125711e/posit-dev/review-testing/SKILL.md), and the independent-oracle guidance in [obra/superpowers@caa1826](https://github.com/obra/superpowers/blob/caa1826cbadeb88f88c7ad7b3f66178cba01e57d/skills/test-driven-development/writing-good-tests.md). No upstream files were imported.

The review step in `review-gated-grilling` is informed by [Liang et al.'s multi-agent debate](https://aclanthology.org/2024.emnlp-main.992/), [Zhu et al.'s analysis of confidence and diversity](https://aclanthology.org/2026.findings-acl.1694/), [Baltaji et al.'s conformity findings](https://aclanthology.org/2024.c3nlp-1.2/), and [gstack's fresh-context second-opinion workflow](https://github.com/garrytan/gstack/blob/main/office-hours/SKILL.md). No upstream files were imported.

The planning and execution steps in `implement-in-stages` originated in `review-gated-implementation`.

`docs-context-curator` is an original synthesis informed by [daymade's documentation governance](https://github.com/daymade/claude-code-skills/blob/48a374e9d810960f76c690b6e17aa5bdfe016f7e/daymade-docs/docs-cleaner/SKILL.md), [progressive disclosure](https://github.com/daymade/claude-code-skills/blob/48a374e9d810960f76c690b6e17aa5bdfe016f7e/daymade-claude-code/claude-md-progressive-disclosurer/SKILL.md), and [Driftlock's archive boundaries](https://github.com/KairosSignal/driftlock-agent-docs/tree/c51bca5c0904e0b0f8bd38e86430f4c9214e3678). It uses optional scoped checks instead of a persistent documentation graph or lock. No upstream files were imported. Its manual reading-path cases do not establish token savings until actually run and measured.

`godot-silent-review` was adapted from the project-local Uncounted skill. Its project-specific commands and checkpoints live in an optional reference; the capture runner, engine, browser, fonts, game assets and run evidence remain outside this repository.

`game-experience-review` is an original synthesis informed by [AlterLab's structured playtest workflow](https://github.com/AlterLab-IEU/AlterLab_GameForge/blob/5f5148d61986b32299070e87fcd4a1ab3718eacf/skills/workflows/game-playtest/SKILL.md) and [Yuki001's design-review approach](https://github.com/Yuki001/game-dev-skills/blob/f0885d41a2db45e2a97eede248f6e94a0f786a8b/skills/game-design-review/SKILL.md). No upstream files were imported. Capture tools and game-specific commands remain in the target projects; synthetic evaluation cases do not establish real-player experience.

## License

This repository, including the consolidated `wufei-png` skills above, is released under the [MIT License](./LICENSE). Imported MIT-0 and upstream MIT notices are retained under [`LICENSES`](./LICENSES/).
