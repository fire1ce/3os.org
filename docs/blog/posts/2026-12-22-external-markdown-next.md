---
date: 2026-12-22
title: Advancing the external Markdown plugin
description: The next contribution to Fire1ce's MkDocs external-Markdown plugin is being built from its public source and real 3os.org pages.
categories:
  - Open source
  - MkDocs
---

# Advancing the external Markdown plugin

By Stas Yakobov.

The [MkDocs Embed External Markdown](https://github.com/fire1ce/mkdocs-embed-external-markdown) plugin began as a small way to reuse maintained Markdown without copying it into every website. It now powers external sections across 3os.org and has received contributions from the wider community.

The next contribution keeps that public language while tightening its native boundaries: bounded network reads, deterministic source receipts, safer credential routing, offline reproduction and broader parser coverage. The work also follows [issue 19](https://github.com/fire1ce/mkdocs-embed-external-markdown/issues/19), where relative images from a private repository need an owner-aware route instead of a broken public URL.

The plugin's native package number remains a compatibility fact. The 3os build additionally records the exact Git source coordinate, commit and content roots as a Z tuple, so a website can name the bytes it actually consumed.

Only selected public work enters this repository. Private research can inform a contribution, but private data, identities and control surfaces remain outside the public plugin and website.

This post records [draft pull request 20](https://github.com/fire1ce/mkdocs-embed-external-markdown/pull/20).
A package or production-site release remains a separate event and will be linked here after its native owner publishes it.

The shared public guide lives at
[3os.org/projects/mkdocs-embed-external-markdown/](../../projects/mkdocs-embed-external-markdown.md).
The repository remains the source and contribution owner; 3os.org is its
reader-facing documentation surface.
