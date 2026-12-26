---
title: Native publication triangle
description: How one open-source plugin joins its public package and website without merging their ownership.
hide:
  - navigation
---

# Native publication triangle

Stas Yakobov's open-source work uses three distinct public capabilities:

1. **Plugin source:** [`fire1ce/mkdocs-embed-external-markdown`](https://github.com/fire1ce/mkdocs-embed-external-markdown) owns its Python package, MIT licence, contributors and MkDocs entry point.
2. **Public publication:** [`fire1ce/3os.org`](https://github.com/fire1ce/3os.org) owns public navigation, blog posts, presentation and the external sources it chooses to embed.
3. **Distribution:** GitHub, PyPI and later public platforms own their repository, package and release receipts.

Each public repository can keep its documentation beside its code and expose a
selected rendered page under `3os.org/projects/<repository>/`. The repository
remains the writer. 3os.org remains the reader and public renderer.

The connection is a signed Git relation, not copied source. Each build records:

```text
(repository, Z, commit) + package artifact hash + selected source hash + rendered output hash
```

The package's native release number remains its compatibility coordinate. Z identifies the exact source and build observation that a consumer used; it does not rename the upstream release.

Concepts can be explored privately before publication. Only a deliberately
selected open-source contribution enters this public triangle; no private
playground state, credential or control surface enters 3os.org.

Credentials remain with the public consumer that needs them. A public website
build does not receive a private source token by default, and a plugin never
grants publication authority to a website.

## History pole

`3os.org` selects the modern public build. The predecessor source is pinned at
[`fire1ce/3os.org@327d38a4`](https://github.com/fire1ce/3os.org/tree/327d38a4ad797a6418654d049b4c7f057e31b767).
Its byte-equal built tree is the source for the planned read-only
`history.3os.org` surface. DNS, TLS and hosting remain native publication
effects and do not follow from this documentation row alone.
