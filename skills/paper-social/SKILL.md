---
name: paper-social
description: Post generated docxology paper bundles to Bluesky, Mastodon, LinkedIn, or X with a dry-run-first, credentials-in-environment workflow. Use when turning a PaperBundle or social-bundles.json entry into a ready-to-post update, reviewing text length, links, hashtags, and alt text, or sending an approved post to Bluesky or Mastodon. LinkedIn and X stay manual copy-paste or intent-URL flows.
---

# Post a paper bundle to social media

`code/orchestrators/post_social.py` reads a generated PaperBundle and prints the
exact text, character count, attachment paths, alt text, and copy/intent
instructions. Dry-run is the default. Only `--send` with `--platform bsky` or
`--platform mastodon` makes a network request. LinkedIn and X never do.

## Workflow

1. **Read the bundle.** Entries live in `data/social-bundles.json`
   (`SocialBundles.v1`, keyed by `citation_key`) or in
   `papers/<folder>/bundle.json`. Do not hand-write replacement copy: the
   bundle's `social.short_post` / `social.post` holds the approved 1–4 sentence
   summary.
2. **Choose one platform** for the first pass.
3. **Run the dry-run** and read the output: text, count, links, cover, alt text.
4. **Review before sending.** Confirm the summary is unchanged, the primary link
   resolves, no `null` link was invented, hashtags are acceptable, and every
   attachment has meaningful alt text. Shorten the *bundle* text if it exceeds
   the platform limit; the tool does not truncate.
5. **Send only with the user's approval.** Re-run with `--send`, then record the
   returned post URL in the paper's publication log or release notes. Do not add
   new bundle fields just to store it.

## Commands

```bash
# Discover works and the platforms each one has text for
uv run --no-sync python3 code/orchestrators/post_social.py --list

# Full dry-run for every platform the bundle supports
uv run --no-sync python3 code/orchestrators/post_social.py --work 2026_SilverLine

# One platform, one direct bundle file
uv run --no-sync python3 code/orchestrators/post_social.py \
  --work 2026_SilverLine --platform bsky \
  --bundle papers/2026_SilverLine/bundle.json --dry-run

# Validate length and links without printing the full post
uv run --no-sync python3 code/orchestrators/post_social.py \
  --work 2026_SilverLine --platform mastodon --check

# Send — only Bluesky or Mastodon, only after approval
export BSKY_HANDLE="example.bsky.social"
export BSKY_APP_PASSWORD="xxxx-xxxx-xxxx-xxxx"   # app password, never the account password
uv run --no-sync python3 code/orchestrators/post_social.py \
  --work 2026_SilverLine --platform bsky --send

export MASTODON_INSTANCE="https://mastodon.social"
export MASTODON_TOKEN="..."
uv run --no-sync python3 code/orchestrators/post_social.py \
  --work 2026_SilverLine --platform mastodon --send
```

`BSKY_PDS` is optional and defaults to `https://bsky.social`.

## Bundle contract

| Section | Fields used |
|---|---|
| `work` | `citation_key`, `title` |
| `links` | `work_page`, `codebase`, `pdf` (any may be `null`) |
| `social` | `platforms.bluesky`, `platforms.mastodon`, `platforms.linkedin`, `platforms.x`, `short_post`, `post`, `alt_text`, `hashtags` |
| `media` | `attachments[]`, `cover {path, alt}`, `highlights[]` |

Missing fields are absent; the tool never invents text, links, hashtags, or alt
text. Per-platform text wins, then `social.post`, then `social.short_post`. The
tool appends one primary link (`work_page`, else `pdf`, else `codebase`) only
when it is absent from the text and still fits the platform limit; hashtags are
added only when the whole tag line fits, otherwise they are omitted as optional
garnish. A `null` link is omitted.

Media order is cover, then highlights, then explicit attachments, deduplicated
and capped at four images (Bluesky's limit). Alt text falls back to the
matching path in a `social.alt_text` mapping (or to a string `social.alt_text`)
when an item has none.

## Platform behavior

| Platform | Flag | Limit | Mode | Credentials |
|---|---|---|---|---|
| Bluesky | `--platform bsky` | 300 characters | auto-post | `BSKY_HANDLE`, `BSKY_APP_PASSWORD`, optional `BSKY_PDS` |
| Mastodon | `--platform mastodon` | 500 characters | auto-post | `MASTODON_INSTANCE` (https URL), `MASTODON_TOKEN` |
| LinkedIn | `--platform linkedin` | 3000 characters | manual copy-paste | none |
| X | `--platform x` | 280 characters | intent URL | none |

Bluesky signs in with `com.atproto.server.createSession`, uploads each image as
`image/webp` through `com.atproto.repo.uploadBlob`, embeds
`app.bsky.embed.images` with alt text, and creates the post with
`com.atproto.repo.createRecord` under a TID `rkey`. Mastodon uploads through
`/api/v2/media` and posts `/api/v1/statuses`. Credentials are validated before
any network call; a missing variable exits 2 with its name.

## LinkedIn manual flow

Run the dry-run with `--platform linkedin`. It prints the bundle's LinkedIn
text, the work URL, the cover path, and step-by-step instructions. Then:

1. Open `https://www.linkedin.com/feed/` and start a post.
2. Paste the printed text unchanged.
3. Attach the printed cover image.
4. Add the printed work URL.
5. Publish, then record the post URL.

`--send --platform linkedin` is safe: it prints the same manual instructions,
exits 0, and makes no request.

## X intent flow

The X dry-run prints an intent URL:
`https://twitter.com/intent/tweet?text=<quoted text>`. Open it, attach the cover
if it fits, review the 280-character text, post, and record the URL. The intent
URL only prefills text; nothing is posted automatically.

## Safety rules

- Never commit credentials; keep them in the shell environment or a secret
  store. The tool never prints tokens, passwords, or authorization headers.
- Do not run `--send` without explicit user approval.
- Do not rewrite the bundle summary while reviewing. Fix the bundle and
  regenerate rather than editing the printed text.
- Do not post the same text to several networks without checking each
  platform's limit and link formatting.
- Record the returned post URL; it is the only durable proof of publication.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `no social bundles found` | No `data/social-bundles.json` and no `papers/*/bundle.json` | Generate the bundle or pass `--bundle PATH` |
| `unknown work '...'` | Citation key mismatch | Run `--list` and use the printed key |
| `has no bsky text` | Platform text, `post`, and `short_post` are all missing | Add the platform text to the bundle |
| `text is 312 characters; limit is 300` | Bundle text plus hashtags/link exceeds the limit | Shorten `short_post` in the bundle |
| `missing required environment variable(s)` | Env vars not exported in this shell | Export the named variables and retry |
| `MASTODON_INSTANCE must be an https URL` | Missing scheme or `http://` | Use e.g. `https://mastodon.social` |
| `HTTP 401` / `HTTP 403` | Expired app password or token | Rotate the credential; never paste it into chat |
| `HTTP 422` on Mastodon media | Upload still processing or rejected | Retry once; check format/size and alt text |
| `attachment not found` | Path is relative to the bundle or repo and does not exist | Fix the bundle media path |
| LinkedIn/X printed instructions instead of posting | Expected: no auto-post path | Use the manual or intent flow |
