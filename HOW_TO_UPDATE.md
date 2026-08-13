# How to update MK Scripts Docs

## Recommended workflow: GitHub → GitBook Git Sync

### Edit an existing script

1. Open the GitHub repository.
2. Go to `scripts/<resource>/`.
3. Edit the relevant Markdown file:
   - `README.md` overview
   - `dependencies.md`
   - `installation.md`
   - `configuration.md`
   - `custom.md`
   - `exports.md`
4. Commit to `main`.
5. GitBook Git Sync imports the change and updates the space/site.

### Add a new script automatically

From the repository root:

```bash
python tools/add_script.py mk_newscript "MK New Script"
```

The tool creates the six standard pages and appends the resource to `SUMMARY.md`. Then commit and push:

```bash
git add .
git commit -m "docs: add mk_newscript"
git push
```

### Important rule

When Git Sync is active, treat GitHub as the source of truth for `README.md`, `SUMMARY.md` and `.gitbook.yaml`. Avoid simultaneously restructuring those files from both GitBook UI and GitHub, because it can create sync conflicts.

## Updating the visual design

Content updates happen in GitHub. Site-wide visual settings (logo, colors, header, footer, icon and theme) are changed in **GitBook → Site → Customization**. They are not arbitrary CSS files in this repository.
