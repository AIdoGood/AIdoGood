# Contributing to AIdoGood

AIdoGood is a community resource: an open directory of AI-for-good projects where anyone can contribute. Everyone is welcome to improve it.

## Roles

AIdoGood has three roles.

- **Mentors** are domain experts. They propose projects, set their scientific and strategic direction, and choose project leads from among the project's volunteers. They work closely with those leads.
- **Project leads** bring the technical expertise. They triage issues, review and merge pull requests, guide the build, and grow the project's community of volunteers. Leads are usually the most active volunteers on a project.
- **Volunteers** are the heart of AIdoGood, and anyone, anywhere in the world, is welcome. To start, [create a free GitHub account](https://github.com/signup), agree to our [principles](CODE_OF_CONDUCT.md), read these guidelines, then pick a project on the site and follow the four steps on its page.

## Ways to contribute

- **List a project.** Fill in the [Propose a project](https://github.com/AIdoGood/AIdoGood/issues/new?template=propose-project.yml) form on GitHub.
- **Become a mentor.** Fill in the [Become a mentor](https://github.com/AIdoGood/AIdoGood/issues/new?template=become-mentor.yml) form on GitHub.
- **Volunteer on a project.** Pick one [on the site](https://aidogood.github.io/AIdoGood/) and follow the four steps on its page: report an issue, vote on issues, suggest the best fix, then fix one with a pull request.
- **Lead a project.** Each project has one or more project leads who triage issues and review pull requests. Open lead roles are marked [on the site](https://aidogood.github.io/AIdoGood/); apply with the [Apply to lead](https://github.com/AIdoGood/AIdoGood/issues/new?template=apply-to-lead.yml) form, also linked from each project's page.
- **Improve the site.** [Building this platform](https://aidogood.github.io/AIdoGood/project.html#aidogood-platform) is itself a project. Look for issues labeled [`good first issue`](https://github.com/AIdoGood/AIdoGood/labels/good%20first%20issue), or [propose your own idea](https://github.com/AIdoGood/AIdoGood/issues/new?template=report-issue.yml).

## What makes a good project

- It serves the public good: health, science, education, the environment or civic life.
- Its outputs are open where possible: open-source code, open data, open-access writing.
- It has a named mentor.
- It lists concrete starter tasks, so a new volunteer can begin in their first week.

## How listings are updated

Projects and mentors are submitted through the two GitHub forms above. Each submission becomes a public issue, so the community can see it and comment. A maintainer reviews it and adds it to the site. Project-lead applications use the "Apply to lead" GitHub form on each project's page.

Please don't put email addresses, phone numbers or other personal contact details in public issues.

## Issue and pull request templates

This repo includes ready-made forms, already added to each Moqri-Lab project repo and ready to copy into new ones: `.github/ISSUE_TEMPLATE/report-issue.yml` (report a problem, including source-data problems), `.github/ISSUE_TEMPLATE/suggest-data.yml` (suggest a dataset) and `.github/pull_request_template.md` (fix an issue). Once a project's repo has them, set `issueForm` and `dataForm` for that project in `projects.json` so the site opens the right form.

## Pull requests

Keep each pull request small and focused on one issue. Say `Fixes #<issue number>`, explain what you changed and how you checked it, and attach before-and-after screenshots for anything people will see.

## Review

A maintainer reviews each issue and pull request. We check that the project fits the criteria above and that the information is accurate, then merge it. The site updates within a few minutes.

By contributing you agree to follow our [Code of Conduct](CODE_OF_CONDUCT.md).
