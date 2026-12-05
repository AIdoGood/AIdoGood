# AIdoGood

**Website: [aidogood.github.io/AIdoGood](https://aidogood.github.io/AIdoGood/)**

AIdoGood is an open, community-run directory of AI-for-good projects in health, science and open data. Anyone can volunteer, list a project or become a mentor; see [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md).

This repo is the site itself, and improving it is one of the projects. It is a static site on GitHub Pages.

## Projects

| Project | Website | GitHub |
| --- | --- | --- |
| [Biolearn](https://aidogood.github.io/AIdoGood/project.html#biolearn) | [bio-learn.github.io](https://bio-learn.github.io/) | [bio-learn/biolearn](https://github.com/bio-learn/biolearn) |
| [Human Aging Atlas](https://aidogood.github.io/AIdoGood/project.html#human-aging-atlas) | [moqri-lab.org/Human-Aging-Atlas](https://moqri-lab.org/Human-Aging-Atlas/) | [Moqri-Lab/Human-Aging-Atlas](https://github.com/Moqri-Lab/Human-Aging-Atlas) |
| [AIdoGood volunteer–mentor platform](https://aidogood.github.io/AIdoGood/project.html#aidogood-platform) | [aidogood.github.io/AIdoGood](https://aidogood.github.io/AIdoGood/) | [AIdoGood/AIdoGood](https://github.com/AIdoGood/AIdoGood) |
| [Hospital Price Transparency Hub](https://aidogood.github.io/AIdoGood/project.html#hospital-price-transparency) | [moqri-lab.org/hospitals](https://moqri-lab.org/hospitals/) | [Moqri-Lab/hospitals](https://github.com/Moqri-Lab/hospitals) |
| [Alzheimer's Prevention (alzprevent.org)](https://aidogood.github.io/AIdoGood/project.html#alzprevent) | [alzprevent.org](https://alzprevent.org/) | [Moqri-Lab/AlzPrevention](https://github.com/Moqri-Lab/AlzPrevention) |
| [APOE4.science](https://aidogood.github.io/AIdoGood/project.html#apoe4-science) | [apoe4.science](https://apoe4.science/) | [Moqri-Lab/APOE4.science](https://github.com/Moqri-Lab/APOE4.science) |
| [Alzheimer's Disease Mechanism Map](https://aidogood.github.io/AIdoGood/project.html#alzheimers-literature) | [moqri-lab.org/KnowledgeMap/ad](https://moqri-lab.org/KnowledgeMap/ad/) | [Moqri-Lab/KnowledgeMap](https://github.com/Moqri-Lab/KnowledgeMap) |
| [Alzheimer's Disease Funding Dashboard](https://aidogood.github.io/AIdoGood/project.html#ad-funding-dashboard) | [moqri-lab.org/grants](https://moqri-lab.org/grants/) | [Moqri-Lab/grants](https://github.com/Moqri-Lab/grants) |
| [expert.wiki](https://aidogood.github.io/AIdoGood/project.html#expert-wiki) | [expert.wiki](https://expert.wiki/) | [moqri/expert-wiki](https://github.com/moqri/expert-wiki) |
| [simplelaw.wiki](https://aidogood.github.io/AIdoGood/project.html#simplelaw-wiki) | [simplelaw.wiki](https://simplelaw.wiki/) | [moqri/crimes-explained](https://github.com/moqri/crimes-explained) |
| [Undiagnosed-1: John's undiagnosed disease](https://aidogood.github.io/AIdoGood/project.html#undiagnosed-1) | [researchtothepeople.notion.site/john](https://researchtothepeople.notion.site/john) | [AIdoGood/john](https://github.com/AIdoGood/john) |

## Pages

| Page | What it shows | Data |
| --- | --- | --- |
| `index.html` | Projects table with topic and skill filters | `projects.json` |
| `project.html#<id>` | One project: details, leads, four contribution steps, "Apply to lead" | `projects.json` |
| `volunteers.html` | Volunteers and their GitHub contributions, most recent first | `volunteers.json` |
| `mentors.html` | Mentors and project leads, with the projects they oversee | `mentors.json`, `projects.json` |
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

- `volunteers.json`: `name`, `affiliation`, `url`, `github` (only when GitHub confirms the username), `project`, `commits`, `issues`, `prs`, `first`, `last`, `lastAt` (exact time of the latest activity), plus an `asOf` date. A GitHub Action (`scripts/update_volunteers.py`) refreshes them hourly from each project's public commits, issues and pull requests. Project leads and mentors are not listed as volunteers.
- `mentors.json`: `name`, `title`, `roles`, `expertise`, `projects` (project ids), `url`.

## Forms

- `report-issue.yml`, `suggest-data.yml` and `pull_request_template.md` (in `.github/`) are also in each Moqri-Lab project repo.
- `apply-to-lead.yml` collects project-lead applications for every project; each "Apply to lead" button fills in the project name. Applications are public issues labeled `lead application`. To use a Google Form instead, set `leadFormUrl` and `leadProjectEntry` in `config.js`.
- `propose-project.yml` and `become-mentor.yml` let anyone list a project or join as a mentor.

## Hosting

Settings → Pages → Deploy from branch → `main` / root.

## License

Code is MIT-licensed (see `LICENSE`). Each listed project keeps its own license.
