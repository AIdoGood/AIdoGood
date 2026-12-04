# AIdoGood

AIdoGood is an open, community-run directory of AI-for-good projects in health, science and open data. Anyone can volunteer, list a project or become a mentor; see [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md).

This repo is the site itself, and improving it is one of the projects. It is a static site on GitHub Pages: **https://aidogood.github.io/AIdoGood/**

## Pages

| Page | What it shows | Data |
| --- | --- | --- |
| `index.html` | Projects table with topic and skill filters | `projects.json` |
| `project.html#<id>` | One project: details, leads, four contribution steps, "Apply to lead" | `projects.json` |
| `volunteers.html` | Volunteers ranked by GitHub commits | `volunteers.json` |
| `mentors.html` | Mentors and the projects they oversee | `mentors.json` |
| `404.html` | Page not found | — |

## Add or edit a project

Edit `projects.json`. Each project has:

- `id`, `title`, `summary`, `status` (`open` or `closed`)
- `tasks`: testing, checking and fixing first; adding new things last
- `skills` (filterable tags), `tags` (any of `aging`, `alzheimers`, `health`), `hours`, `remote`
- `links`: `label` and `url`, usually "Live site" and "GitHub"
- `site` (live URL) and `repo` (`owner/name` on GitHub), used by the contribution steps
- `issueForm` and `dataForm`: the repo's issue-form file names, when it has them
- `snapshot`: a 960×600 screenshot in `img/<id>.webp`
- `mentor` (`name`, `affiliation`, `url`) and `leads` (a list of the same; empty while the role is open)

The order in the file is the order on the site. Commit, and the site updates in about a minute.

## Volunteers and mentors

- `volunteers.json`: `name`, `affiliation`, `url`, `github` (only when GitHub confirms the username), `project`, `commits`, `first`, `last`, plus an `asOf` date. Counts come from each project's public commit history. Project leads and mentors are not listed as volunteers.
- `mentors.json`: `name`, `title`, `roles`, `expertise`, `projects` (project ids), `url`.

## Forms

- `report-issue.yml`, `suggest-data.yml` and `pull_request_template.md` (in `.github/`) are also in each Moqri-Lab project repo.
- `apply-to-lead.yml` collects project-lead applications for every project; each "Apply to lead" button fills in the project name. Applications are public issues labeled `lead application`. To use a Google Form instead, set `leadFormUrl` and `leadProjectEntry` in `config.js`.
- `propose-project.yml` and `become-mentor.yml` let anyone list a project or join as a mentor.

## Hosting

Settings → Pages → Deploy from branch → `main` / root.

## License

Code is MIT-licensed (see `LICENSE`). Each listed project keeps its own license.
