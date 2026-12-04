# AIdoGood

AIdoGood is an open, community-run directory of AI-for-good projects that anyone can contribute to. Anyone can volunteer, list a project or become a mentor; see [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md). This repo is the site itself, and building it is one of the projects ("Build the AIdoGood volunteer–mentor platform"). It is a static site (GitHub Pages) listing mentored AI-for-good volunteer projects, with an application form for project leads.

## Add or edit a project
Edit `projects.json`. Each project has: `id`, `title`, `mentor` (`name`, `affiliation`, `url`), `leads` (list of the same fields; empty while open), `summary`, `tasks`, `skills`, `hours`, `remote`, `links`, `status` (`open` or `closed`). Commit, and the site updates in about a minute.

## Project pages
Each project has its own page (`project.html#<id>`) with its details and four contribution steps that link to the project's GitHub repo: find and report an issue (or suggest data), vote on issues, suggest the best fix, and fix an issue with a pull request. Each project needs `site` (its live URL), `repo` (`owner/name` on GitHub) `snapshot` (a 960×600 screenshot in `img/<id>.webp`) and `tags` (any of `aging`, `alzheimers`, `health`) in `projects.json`.

## Mentors
Edit `mentors.json` (`name`, `title`, `roles`, `expertise`, `projects` as project ids, `url`). The Mentors page lists them.

## Lead application form
Project-lead applications use the GitHub issue form `.github/ISSUE_TEMPLATE/apply-to-lead.yml`. Each project's "Apply to lead" button opens it with the project name filled in. Applications are public issues labeled `lead application`. To use a Google Form instead, set `leadFormUrl` and `leadProjectEntry` in `config.js`.

## Hosting
Live at https://aidogood.github.io/AIdoGood/ (Settings → Pages → Deploy from branch → `main` / root).

## License
Code is MIT-licensed (see `LICENSE`). Each listed project keeps its own license.
