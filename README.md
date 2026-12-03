# AI4good Volunteer Projects

A static site (GitHub Pages) listing volunteer projects in open data and AI for aging and Alzheimer's research, with a direct sign-up form.

## Add or edit a project
Edit `projects.json`. Each project has: `id`, `title`, `lead`, `summary`, `tasks`, `skills`, `hours`, `remote`, `benefits`, `status` (`open` or `closed`). Commit, and the site updates in about a minute.

## Sign-up form
Sign-ups go to a Google Form, so responses stay private in the owner's Google account. Set it in `config.js`:
- `formUrl`: the form's `viewform` link.
- `projectEntry`: the entry ID of the form's "Project" question (found via the form's *Get pre-filled link*), so the chosen project fills in automatically.

Until `formUrl` is set, the site shows an email fallback.

## Hosting
Settings → Pages → Deploy from branch → `main` / root.
