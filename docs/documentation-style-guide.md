# Documentation Style Guide

Use this guide to keep the repo readable, consistent, accessible, and public-safe as it grows.

## Standard Page Shape

1. **Title:** one clear subject.
2. **Purpose:** one or two sentences explaining why the page exists.
3. **At a glance:** a short table, diagram, or callout when it helps orientation.
4. **Main content:** task-focused sections with descriptive headings.
5. **Safety and limits:** what the reader should not assume, expose, or copy blindly.
6. **Related docs:** a short list of the next useful pages.

Not every page needs every section. Prefer the smallest structure that answers the reader's question.

## Writing Rules

- Lead with the outcome or idea, then explain the implementation.
- Keep paragraphs short and use lists for genuinely parallel items.
- Use tables for comparisons and repeated fields, not long prose.
- Define unfamiliar terms or link to the [Glossary](glossary.md).
- Separate verified current behavior from recommendations and examples.
- Use sentence case for headings and descriptive link text instead of “click here.”

## Callouts

Use GitHub callouts sparingly: `NOTE` for context, `TIP` for a clearer path, `IMPORTANT` for a requirement, `WARNING` for meaningful risk, and `CAUTION` for possible loss or exposure.

## Diagrams and Images

- Give each diagram one primary question.
- Provide useful alt text that describes the relationship shown.
- Keep the shared palette documented in the [Diagram Index](../diagrams/README.md).
- Commit the page, Mermaid source, SVG, PNG, and Excalidraw scene together.
- Check rendered output at full size before publishing.
- Follow the [Screenshot Policy](screenshots-policy.md) for captured interfaces.

## Code and Examples

- Label fenced code blocks with the correct language.
- Use fictional domains, addresses, users, tokens, and identifiers.
- Explain what a command changes before asking a reader to run it.
- Keep destructive or security-sensitive examples out of beginner quickstarts.
- Never present a sanitized template as a production-ready configuration.

## Public-Safety Review

Before publishing, check for live addresses, private domains, usernames, emails, credentials, keys, certificate material, tunnel identifiers, personal data, and raw exports. Run the repo checks and complete the [Pre-Publish Review](pre-publish-review.md).

## Maintenance

- Update links and neighboring index pages when adding or renaming a page.
- Regenerate every diagram artifact when its source changes.
- Record meaningful reader-facing changes in the changelog.
- Prefer improving an existing canonical page over creating a competing explanation.

## Related Docs

- [Documentation Index](docs-index.md)
- [How To Read Service Pages](how-to-read-service-pages.md)
- [Visual Assets Guide](visual-assets-guide.md)
- [Contributing](../CONTRIBUTING.md)
