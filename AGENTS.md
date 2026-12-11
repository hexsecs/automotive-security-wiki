# Maintaining the public automotive security wiki

Follow the [OpenShelf 1.7 spec](https://github.com/OpenNorms/openshelf/blob/1d2465d46c8373eb616f986f134e679afc3dfa74/SPEC.md), [local schema](SCHEMA.md), and [knowledge index](wiki/index.md). The Markdown and its links are the source of truth; the website, backlinks, and graph index are generated views.

## Ingest a source

1. Check the current index, recent daily/Friday briefs, existing source records, durable notes, and open ingestion PRs before writing. Deduplicate by canonical URL, DOI, advisory identifier, and underlying development. Distinct advisories or editions can share a publisher page; don't collapse their identities merely because their URL is shared.
2. Verify the original publisher, edition/version, dates, and scope. Separate requirements, vendor claims, author-reported experiments, independent validation, and inference. If an original cannot be verified, record the gap and do not convert it into an established claim. A quiet briefing is better than padding.
3. Archive what changed in its dated briefing. Don't silently rewrite snapshots or copy restricted/private captures. Keep public source records metadata-only. Record citation retrieval dates when known and distinguish them from publication dates. Keep supporting sources in frontmatter and use relative Markdown links to L3 source files in prose, not wikilinks to the source layer.
4. Update an existing durable note when the source materially changes or strengthens it. Create a new page only for a distinct reader question with enough evidence to sustain it; make the page reachable from the OpenShelf index. Preserve stable page IDs and URLs.

## Maintain connections

Link in the sentence that explains the relationship: what explains a mechanism, constrains a claim, applies to the same evidence, or differs in scope. Do not add arbitrary links, duplicate navigation, or manually maintained backlink lists. Related links are not necessarily independent evidence. Never turn a shared keyword into a graph edge. Keep process commentary and an explanation of what changed in the PR, not in the article.

## Review and publish

- Run `openshelf lint .`, `python -m unittest discover -s tests`, `python scripts/build_site.py`, and `python scripts/check_site_links.py _site`. Use the validator pinned by PR CI. Report new lint warnings rather than inventing metadata to silence them.
- Keep every `summary` to one sentence of at most 160 characters; the pinned validator rejects longer ones.
- `wiki/sources/MANIFEST.sha256` must match the committed bytes of every listed file. After the last edit under `wiki/sources/` (including `index.md`), run `openshelf checksums .`; if it reports drift only for files this change edited on purpose, such as `wiki/sources/index.md`, re-run it with `--force`. Commit the manifest last. If you cannot run commands, compute each hash from the exact final file content, never from an earlier draft.
- Review the diff for factual support, applicability/version boundaries, genuine novelty, meaningful link context, and preservation of archive routes. Structural checks cannot decide whether two sources are independent or a conclusion follows.
- In the PR, state the publication scope, the primary sources checked, affected durable notes, any unverified material omitted, and the validation result. After publication, check the actual Pages entry point and follow a changed link.
