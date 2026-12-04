# Contributing to AIdoGood

AIdoGood is a community resource: an open directory of AI-for-good projects where volunteers work alongside mentors. Everyone is welcome to improve it.

## Ways to contribute

- **List a project.** Open a [Propose a project](https://github.com/AIdoGood/AIdoGood/issues/new?template=propose-project.yml) issue, or open a pull request that adds an entry to `projects.json`.
- **Become a mentor.** Open a [Become a mentor](https://github.com/AIdoGood/AIdoGood/issues/new?template=become-mentor.yml) issue, or add yourself to `mentors.json` in a pull request.
- **Volunteer on a project.** Pick one on the site and use the volunteer form.
- **Lead a project.** Each project has a project lead who coordinates volunteers day to day with the mentor. Open lead roles are marked on the site; apply through the volunteer form.
- **Improve the site.** Building this platform is itself a project. Look for issues labeled `good first issue`, or propose your own idea.

## What makes a good project

- It serves the public good: health, science, education, the environment or civic life.
- Its outputs are open where possible: open-source code, open data, open-access writing.
- It has a named mentor who can guide volunteers a few hours a month.
- It lists concrete starter tasks, so a new volunteer can begin in their first week.

## Data files

- `projects.json`: `id`, `title`, `summary`, `tasks`, `skills`, `hours`, `remote`, `links` (`label`, `url`), `benefits`, `mentor` (`name`, `affiliation`, `url`), `lead` (`name`, `affiliation`, `url`, or `null` while the role is open), `status` (`open` or `closed`).
- `mentors.json`: `id`, `name`, `title`, `roles`, `expertise`, `projects` (project ids), `url`.

Links must start with `https://`. Please don't put email addresses, phone numbers or other personal contact details in these files.

## Review

A maintainer reviews each pull request and issue. We check that the project fits the criteria above and that the information is accurate, then merge it. The site updates within a few minutes.

By contributing you agree to follow our [Code of Conduct](CODE_OF_CONDUCT.md).
