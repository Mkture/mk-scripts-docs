# MK Scripts — GitBook design setup

This file is for the site owner and is intentionally **not** linked in `SUMMARY.md`.

## Goal

Recreate the clean Origen-style GitBook hierarchy while keeping a distinct MK identity. GitBook does not allow arbitrary CSS/JS injection, so the design uses native Site Customization settings plus the included branding assets.

## Assets included

- `assets/mk-scripts-logo.svg` — header/logo asset
- `assets/mk-icon.svg` — site icon/favicon
- `assets/mk-docs-cover.svg` — home cover/hero

## Recommended Site Customization

### Identity
- Site title: **MK Scripts**
- Description: **FiveM scripts — installation, configuration and integrations.**
- Logo: `assets/mk-scripts-logo.svg`
- Icon: `assets/mk-icon.svg`

### Theme
- Default appearance: **Dark**
- Primary/accent: **#02DEB2**
- Header background (dark): **#0A0D0F**
- Link/accent (dark): **#02DEB2**
- Header background (light): **#FFFFFF**
- Link/accent (light): **#008F74**
- Keep the page body neutral and let GitBook's native typography/layout handle readability.

### Header
Keep it sparse:
- Documentation / Home
- Store
- Discord
- Changelog

### Footer
- `© 2026 MK Scripts`
- Documentation
- Support
- Store

### Navigation
`SUMMARY.md` already mirrors the Origen pattern:
- Info
- Scripts
  - resource
    - Dependencies
    - Installation
    - Configuration
    - Custom
    - Exports
- Legacy & Add-ons

## Apply the design in GitBook

1. Open your published Docs Site in GitBook.
2. Open **Customization**.
3. Upload the included logo and icon.
4. Apply the dark/light colors above.
5. Configure header links and footer.
6. Publish the site.

The Markdown repository controls content/navigation. Branding settings live in GitBook's Site Customization panel and are not stored in `.gitbook.yaml`.
