# AIdoGood

AIdoGood connects volunteers with mentors on open AI-for-good projects. This repo is the site itself, and building it is one of the projects ("Build the AIdoGood volunteer–mentor platform"). It is a static site (GitHub Pages) listing mentored AI-for-good volunteer projects, with a direct sign-up form.

## Add or edit a project
Edit `projects.json`. Each project has: `id`, `title`, `mentor` (`name`, `affiliation`, `url`), `summary`, `tasks`, `skills`, `hours`, `remote`, `links`, `benefits`, `status` (`open` or `closed`). Commit, and the site updates in about a minute.

## Mentors
Edit `mentors.json` (`name`, `title`, `roles`, `expertise`, `projects` as project ids, `url`). The Mentors page lists them.

## Sign-up form
Sign-ups go to a Google Form, so responses stay private in the owner's Google account. Set it in `config.js`:
- `formUrl`: the form's `viewform` link.
- `projectEntry`: the entry ID of the form's "Project" question (found via the form's *Get pre-filled link*), so the chosen project fills in automatically.

Until `formUrl` is set, the site says sign-ups open soon. `contactUrl` is where people ask questions (GitHub issues by default); no email address is published.

## Hosting
Live at https://aidogood.github.io/AIdoGood/ (Settings → Pages → Deploy from branch → `main` / root).
