# Release Notes Generation Prompt


> **WARNING**: this prompt is work-in-progress. DO NOT USE directly the results in the release notes.
>  For now you can use it as a draft helper.

## Purpose

This prompt will help you generate comprehensive, well-structured release notes from a list of commit messages and PR links.

## Instructions

Given a list of commit messages under "What's Changed" section with PR links:

1. Analyze each commit message and its associated PR link.
2. Group related changes by functional area (e.g., Frontend, public API, Performance, Security, User Management, etc.).
3. For each functional area:
   - State the behaviour the platform delivers now, in the present tense
   - Name the benefit to the user, never the mechanism behind it
   - Put PR link references in parentheses at the end of the point
   - Keep developer names out of the summary
   - Leave out maintenance, script, CI and test changes

4. Order the highlights by what a user gains, strongest gain first:
   - New features (✨)
   - Breaking changes (⚠️, 🚨) — with the steps to adapt
   - Everyday correctness and reliability (🐛, ⚡, 🎨, ♻️)
   - Security and access-rights hardening (🔒) — one closing section, see "Announce, never confess"

   When a release carries no new feature, lead with what stopped going wrong for the
   user, phrased as what works now. Hardening never becomes the theme of the release just
   because it is the biggest group of merged PRs.

5. Format the output as follows:

   ```markdown
   ### Highlights

   - **[Functional Area 1]**: Concise description of major changes and their benefits to users ([#PR-number](PR-link))

   - **[Functional Area 2]**: Concise description of major changes and their benefits to users ([#PR-number](PR-link), [#PR-number](PR-link))

   <details>
   <summary>Show detailed release notes</summary>

   ## What's Changed
   [Original commit messages with PR links]
   </details>
   ```

6. Ensure the highlights section is readable by non-technical users and focuses on the "what" and "why" rather than the "how".

7. For significant changes, consider adding a brief explanation of how to use new features or migrate from previous behavior.

## Announce, never confess

The reader is a customer who never saw the previous behaviour. Write each point as what
the platform does **now**; the story of what it did before, and which internal part was
involved, reads as an admission rather than as diligence.

| confesses | announces |
|---|---|
| "The second step of sign-in is resolved against the account your own session is logging in to, never against an address supplied with the request" | "Every sign-in code is checked against the session that requested it" |
| "Credentials such as registry passwords and SMTP or API tokens can no longer end up in logs or in validation error messages" | "Credentials stay out of logs and error messages" |
| "Copying a study with data works again — it used to fail with `403 Forbidden`" | "Copying a study with data gives you a study that runs on its own copy of the files" |
| "Expired API keys are refused instead of keeping working until a cleanup task removed them" | "Expired API keys are refused" |

Two tests bind every point:

- **Would it read the same had the old behaviour never existed?** If it explains a gap,
  rewrite it as the behaviour or drop it.
- **Does it name something no user can see** — an endpoint, a queue, a credential type, a
  database column? Name the class of thing, or say nothing.

Security hardening gets one closing section: real, credited with its PR links, delivered
quietly. A reader who wants the detail has the links and the collapsed list.

## Example

For a commit message like:
* 🎨 web-server: accelerate `input:match` via caching rest client call by @pcrespov in https://github.com/ITISFoundation/osparc-simcore/pull/7802

The highlight might be:
- **Performance Improvements**: Port compatibility checks answer faster, so wiring a service into an analysis feels immediate ([#7802](https://github.com/ITISFoundation/osparc-simcore/pull/7802))
