# AMBALANDIA website source

This repository contains the static AMBALANDIA institutional website preview. It includes the homepage, nine section pages, shared styles and navigation behavior, supplied image assets, and the pre-launch content confirmation register.

## Source layout

- `scripts/build_site.py` generates the pages in `dist/`.
- `dist/` contains the deployable HTML, CSS, JavaScript, and image assets.
- `content-confirmation.md` tracks copy, rights, editorial, contact, and launch items that still need confirmation.
- `.openai/hosting.json` preserves the original ChatGPT Sites project configuration for the private design preview.

## Build locally

```bash
python3 scripts/build_site.py
```

The generated site is static. Serve the `dist/` directory with any static web server for local review.

## Current preview setup

The public review URL is `https://promptobook.com/ambalandia`. It is a preview route on the PromptToBook domain, not the AMBALANDIA production domain. The permanent production domain and launch readiness remain subject to owner confirmation and technical setup.

The pages currently include `noindex, nofollow` metadata and a pre-launch notice. Do not treat the preview as a public launch. Confirm editorial copy, publication records and rights, contact routes, privacy terms, and operational ownership before launch.
