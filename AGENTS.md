# Repository Guidelines

## Project Structure & Module Organization

Installable skills live in `skills/productivity/`, `skills/engineering/`, `skills/creative/`, and `skills/workflows/`. Put entry points that only combine other skills in `workflows/`. Keep domain rules, scripts, and references with the skill that owns them. Each skill directory contains a `SKILL.md` entrypoint and an `agents/openai.yaml` metadata file. Add local fixtures only as needed. Python regression suites are grouped by product under `tests/<skill-name>/`. `docs/archive/` preserves upstream or historical documentation, while `README.md` and `README_CN.md` are the current catalog. Keep license provenance in `LICENSES/`.

## Build, Test, and Development Commands

This repository has no build step or runtime package manifest. The main CI workflow uses Python 3.11 and Node.js 22. Run local checks from the repository root.

```bash
python3 -m pip install --disable-pip-version-check -r requirements-test.txt
python3 -m unittest discover -s tests/repository-contract -p 'test_*.py' -v
python3 tests/repository-contract/verify_installer.py --package skills@1.9.0
python3 tests/repository-contract/verify_installer.py --package skills@latest
python3 -m unittest discover -s tests/docmate -p 'test_*.py' -v
python3 -m unittest discover -s tests/docs-context-curator -p 'test_*.py' -v
python3 skills/engineering/docs-context-curator/scripts/doc_checks.py links --root . --path README.md --path README_CN.md --path AGENTS.md --path skills --path docs
python3 -m unittest discover -s tests/codex-native-scheduler -p 'test_*.py' -v
python3 -m unittest discover -s tests/codex-session-recovery -p 'test_*.py' -v
python3 -m unittest discover -s tests/codex-chat-dispatch -p 'test_*.py' -v
python3 -m unittest discover -s tests/opencode-session-toolkit -p 'test_*.py' -v
python3 -m unittest discover -s tests/suno-music-explorer -p 'test_*.py' -v
python3 -m unittest discover -s tests/suno-song-review -p 'test_*.py' -v
python3 -m unittest discover -s tests/suno-preference-analysis -p 'test_*.py' -v
python3 -m unittest discover -s tests/suno-archive-organizer -p 'test_*.py' -v
python3 -m unittest discover -s tests/suno-studio-download -p 'test_*.py' -v
node --test tests/procedural-animation/*.test.mjs tests/suno-create/*.test.mjs
python3 -m pip install --disable-pip-version-check ruff==0.16.5
ruff check skills scripts tests
ruff format --check .
git diff --check
```

The contract tests compare the skill tree with the independent `EXPECTED_SKILLS` set and validate entrypoints, metadata, unique names, and manual-only flags. The flags must use canonical YAML 1.2 booleans (`true`/`false`). YAML 1.1 aliases (`yes`/`no`/`on`/`off`) and quoted strings are rejected. Both installer checks compare discovery with the skill tree and expected set.

`git diff --check` is a local whitespace check. See [repository CI](./.github/workflows/ci.yml) and [scheduler CI](./.github/workflows/codex-native-scheduler.yml) for automated checks and triggers.

## Coding Style & Naming Conventions

Use kebab-case for skill directories and keep the frontmatter `name` identical to the directory name. All current skills are manual-only: pair `disable-model-invocation: true` in `SKILL.md` with `policy.allow_implicit_invocation: false` in `agents/openai.yaml`. Keep paired variants described in the root README behaviorally parallel except for their stated difference.

Python targets 3.11; skill scripts use the standard library, and contract tests use the pinned PyYAML dependency. Ruff 0.16.5 checks `skills`, `scripts` and `tests`. Test fixtures under `tests/**/fixtures/**` are excluded from lint but still formatted, and archived documents under `docs/archive/` are excluded from formatting.

## Skill Authoring

Assume the model knows the domain and standard procedures. Keep only instructions that change how it acts, including user preferences, decision criteria, essential steps, limits on actions, tool contracts, and required outputs.

Build recurring preferences into the skill that owns the behavior. Keep task-specific choices and authorization in the user's prompt. Rely on clear authorization already given. Remove requests for clarification or confirmation when the model can decide independently.

Keep descriptions and default prompts focused on the task and its consequential actions. Leave execution details in the skill body. Use English for shared skills. Keep instructions, interface text and templates in the same language for each locale. Write templates as finished prompts with placeholders for task details.

Before adding a skill, try expressing the task with an existing skill and a short prompt. Keep a separate entry point when it changes a recurring decision or action.

Include a dependency only when its behavior is part of the task. Leave optional follow-up work to the caller.

Put shared rules in the skill that owns them. A workflow can simply name its dependencies in order. Add instructions only where the handoff matters, such as reusing fresh research, committing fixes before simplification or combining reports. Review the full chain for repeated work.

Write in the order the work happens. Use short, direct sentences. Say what to do and keep only constraints that affect decisions or actions. Let the task determine the length and structure. A few sentences can be a complete skill. Use emphasis sparingly for decision criteria that are easy to overlook.

Apply the same standard to references. Inline short rules. Keep specialized knowledge, tool contracts and reusable templates in `references/` and load them as needed. Use `scripts/` for repetitive, error-prone operations.

For each instruction, picture a real request where removing it would change the result. Apply this to required steps and output formats as well as prohibitions. Keep the smallest rule that preserves the intended behavior.

After a substantial rewrite, compare the old and new instructions against representative requests. Check what the agent would do, what it would deliver and where it would stop. For instance, a local PR draft and a published draft PR require different actions.

## Testing Guidelines

Tests use `unittest`. Keep fixtures deterministic and independent of real user databases or home directories. Keep tests for repository packaging, CI and critical script behavior. Do not test skill wording or model responses.

## Commit & Pull Request Guidelines

Recent history uses short Conventional Commit-style subjects such as `feat:`, `docs:`, `refactor:`, `chore:`, and `ci:`. Use an imperative, lowercase summary and keep each commit to one intent. Pull requests should identify affected skills, explain catalog or paired-variant impact, list validation commands and results, and link an issue when applicable. Include screenshots only for visual documentation changes.
