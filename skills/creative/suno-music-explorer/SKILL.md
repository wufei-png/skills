---
name: suno-music-explorer
description: Explore musical directions from a blank or bounded brief through authorized Suno trials, listening and human selection. Requires suno-create.
disable-model-invocation: true
---

# Suno Music Explorer

Use `$suno-create` for every submission and install both skills. Judge the music by listening.

## Scope

Keep the brief's hard constraints and explore the remaining choices. For a blank brief, propose directions without first asking for genre, BPM, instruments, mood, lyrics or references.

Do not use this skill for a one-off Create, form filling, or exploration that begins from an existing clip, uploaded audio, Cover, or Extend.

## Establish the grant

Before any Create:

1. Obtain a maximum Create count or an explicit unlimited-Create grant and, if the user provides one, a credit cap. A vague request such as “go explore” is not an unlimited spending grant. An unlimited Create count does not remove an existing credit cap or the listening and stopping rules.
2. Treat each cap as a ceiling, never a quota. Stop early when the evidence or a safety condition calls for it.
3. If the limit is one Create, route to `$suno-create`. Two Creates permit only simplified exploration. Three is the minimum for a targeted variant.
4. Resolve the persistent ledger as described in [references/ledger.md](references/ledger.md). Confirm before creating a new `.suno-explorer/` directory.

The grant authorizes sequential submissions within its remaining limits. It does not authorize retries after ambiguous outcomes, spending beyond a changed provider price, or unrelated account actions.

## Explore

### Probe

Write two distinct identities as short record blurbs: emotional promise, vocal or instrumental stance, harmonic world, and production character. Vary the identity, not just tags. Submit one Create for each identity. Never repeat an unchanged prompt to manufacture confidence.

If the grant is only two Creates, audition the candidates and report a `probe winner`. Stop there.

### Listen and choose a direction

Audition actual audio before spending further. If reliable audio access is available, analyze composition, hook, transitions, performance artifacts, and production, then ask the user for the comparison that matters. If audio access is unavailable, present the candidate links or IDs and wait for the user's listening result.

Do not continue, rank by metadata, or infer quality from prompts when nobody has listened. If both identities are weak, introduce at most one new identity only when the remaining grant still leaves room for a targeted variant; otherwise stop.

### Targeted variants

Choose the stronger identity and change one or two named variables per Create. Generate a repair, focused improvement, adventurous variant, or challenger. Preserve beneficial accidents and distinguish current quality from potential.

After three total Creates, the strongest candidate is only a `provisional leader`. Additional challengers describe exploration depth; they never prove quality automatically.

### Finish

Stop when the cap is reached, two purposeful mutation rounds fail to improve the leader, the remaining defects are not worth another Create, or the user stops. A user who actually listened and explicitly chose a result creates a `human-selected final`. Otherwise report only `best-so-far`.

## Submission and recovery

Give `$suno-create` the package, remaining grant, ledger path and hypothesis for one Create at a time. Record each attempt and reconcile its receipts and spend before advancing. Use the same ledger when it supports the required recovery records.

An ambiguous submission pauses exploration. Reconcile the Suno library and ledger; never switch transport and resubmit the same package unless non-submission is confirmed and the grant still covers it.

Communicate at grant or ledger decisions, listening gates, anomalies, cap changes, and the final handoff. Keep routine ledger updates quiet. Use the user's language.
