---
disable-model-invocation: true
name: lark-doc
description: Read, create and edit Lark cloud documents, including block-level updates and media.
metadata:
  requires:
    bins: ["lark-cli"]
    skills: ["lark-shared"]
  cliHelp: "lark-cli docs --help;lark-cli mindnotes --help"
---

# Lark Docs

Use `--as user` for personal documents. Read only the reference for the requested operation, once per task. Route Docx/Wiki URLs by path and token, including doubao.com.

- Read or summarize: [`+fetch`](references/lark-doc-fetch.md).
- Create or import content: [`+create`](references/lark-doc-create.md).
- Edit existing content: [`+update`](references/lark-doc-update.md). Locate exact block IDs and verify the edited blocks with a follow-up fetch.
- Parse URL/token or prepare XML: [`+script`](references/lark-doc-script.md).
- Insert, preview or download media: [`+media-insert`](references/lark-doc-media-insert.md), [`+media-preview`](references/lark-doc-media-preview.md), [`+media-download`](references/lark-doc-media-download.md).

For XML or Markdown writes, use the corresponding [XML](references/lark-doc-xml.md) or [Markdown](references/lark-doc-md.md) format reference. Resolve `@file` paths under the working directory first; XML-relative resources can fall back to the source XML directory only if the working-directory path is absent. Inline/stdin content has no source directory. Follow resource-specific routing in fetch.

Search files, standalone comments and permissions via [lark-drive](../lark-drive/SKILL.md). Copy existing documents with the Drive copy flow, preserving document structure. For embedded comments use `docs +fetch`. For authentication or scope errors use [lark-shared](../lark-shared/SKILL.md) and retry with the same identity.
