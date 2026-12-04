# Contributing to AIdoGood

AIdoGood is a community resource: an open directory of AI-for-good projects where volunteers work alongside mentors. Everyone is welcome to improve it.

## Ways to contribute

- **List a project.** Fill in the [Propose a project](https://github.com/AIdoGood/AIdoGood/issues/new?template=propose-project.yml) form on GitHub.
- **Become a mentor.** Fill in the [Become a mentor](https://github.com/AIdoGood/AIdoGood/issues/new?template=become-mentor.yml) form on GitHub.
- **Volunteer on a project.** Pick one on the site and follow the five steps on its page: report an issue, vote on issues, suggest the best fix, fix one with a pull request, then propose an improvement.
- **Lead a project.** Each project has a project lead who coordinates volunteers day to day with the mentor. Open lead roles are marked on the site; apply with the "Apply to lead" form on each project's page.
- **Improve the site.** Building this platform is itself a project. Look for issues labeled `good first issue`, or propose your own idea.

## What makes a good project

- It serves the public good: health, science, education, the environment or civic life.
- Its outputs are open where possible: open-source code, open data, open-access writing.
- It has a named mentor who can guide volunteers a few hours a month.
- It lists concrete starter tasks, so a new volunteer can begin in their first week.

## How listings are updated

Projects and mentors are submitted through the two GitHub forms above. Each submission becomes a public issue, so the community can see it and comment. A maintainer reviews it and adds it to the site. Project-lead applications are different: they go through a private Google Form, because they include personal details.

Please don't put email addresses, phone numbers or other personal contact details in public issues.

## Issue and pull request templates

This repo includes ready-made forms you can copy into any AIdoGood project's repo: `.github/ISSUE_TEMPLATE/report-issue.yml` (report a problem, including source-data problems), `.github/ISSUE_TEMPLATE/suggest-data.yml` (suggest a dataset) and `.github/pull_request_template.md` (fix an issue). Once a project's repo has them, set `issueForm` and `dataForm` for that project in `projects.json` so the site opens the right form.

## Pull requests

Keep each pull request small and focused on one issue. Say `Fixes #<issue number>`, explain what you changed and how you checked it, and attach before-and-after screenshots for anything people will see.

## Review

A maintainer reviews each issue and pull request. We check that the project fits the criteria above and that the information is accurate, then merge it. The site updates within a few minutes.

By contributing you agree to follow our [Code of Conduct](CODE_OF_CONDUCT.md).
