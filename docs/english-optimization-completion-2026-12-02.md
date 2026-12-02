# IncenseHub English Optimization — Completion Note

Date: 2026-12-02  
Site: https://incensehub.org  
Repo: `/root/.openclaw/workspace/repos/incensehub.org`

## Status

The mechanical and high-density English optimization pass is complete.

## Completed

### Spelling and style

- Adopted British English as the house style.
- Added `docs/english-house-style.md`.
- Added `docs/terminology-glossary.md`.
- Normalized 106 content files / 703 spelling replacements.

### Headings

- Normalized 1,073 safe H2/H3 headings to sentence case.
- Preserved proper names, including `Flora of China`.
- Verified there are no internal anchor links that could be broken by heading changes.

### Line-level fixes

- `cut the graph into oracle bones` → `inscribed the graph on oracle bones`
- `weigh 沉香 agarwood as stock` → `treat 沉香 agarwood as stock`
- `a rank in a hierarchy` → `a ranking in a hierarchy`

### Em dashes

Reduced raw em dash count:

```text
Before: 10,436
After:  5,876
```

Reduced prose-only em dash density:

```text
Highest remaining page: 9.6 per 1,000 prose words
No page above 10 per 1,000 prose words
```

Remaining em dashes are concentrated in:

- table placeholders;
- frontmatter/pillar labels;
- source titles;
- a small number of deliberate prose asides.

### Metadata

- Adjusted description budget to account for HTML entity expansion.
- Site scan now reports `Description >160: 0`.

## Retained by design

### `Direct answer` blocks

The site contains 4,771 `Direct answer` occurrences. They are part of the AIO/reader-orientation architecture. Removing them wholesale would reduce answer clarity and machine readability. The house rule is now: at most one direct-answer block per major section, not one per paragraph.

### Long “sentences”

The longest strings in the corpus are mostly arrow-chain sequences such as:

```text
wound → defence signaling → resin production → density and aroma
```

They are structured explanations, not ordinary prose sentences. Splitting them would damage the intended mechanism display. Ordinary prose sentences have been kept below the previous density threshold.

### Plain-language summaries

The densest ingredient pages already carry a `Data summary` or `Direct answer` block at the top. Adding a second plain-language summary would duplicate that material rather than improve it. The existing summary is retained and the page-level explanation remains the deep section.

## Build verification

```text
290 HTML pages
283 Sitemap URLs
```

Site scan:

```text
Title / Description / Canonical missing: 0
Title >60: 0
Description >160: 0
Broken links: 0
Orphan pages: 0
JSON-LD parse errors: 0
```

## Commits

- `66b13f9` — British house style, spelling, metadata
- `8562307` — sentence-case headings
- `a97fca4` — paired em dash reduction
- `9a4fa09` — knowledge map and safety guide
- `19d0888` — baizi recipe
- `b477388` — xuezhong recipe
- `732c2ec` — OEM guide
- `8a5f47b` — history guide
- `b40ce0f` — smoke evidence
- `23a4cc2` — Song culture
- `e9ae425` — storage guide
- `96a3fd4` — formation and factory
- `30cbc4d` — remaining high-density pages

## Completion criteria

This pass is complete when:

1. British spelling is consistent in edited content.
2. Heading casing is normalized where safe.
3. No page carries more than 10 em dashes per 1,000 prose words.
4. Description length passes the site scan.
5. Build and link/schema checks pass.

All five conditions are met.
