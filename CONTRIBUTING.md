# Contributing

Thanks for helping keep this list useful. Issues and pull requests are welcome.

## What belongs here

- Tools, websites, and resources that help with CTF challenges or CTF training, in any section of the README.
- Free to use: open-source projects, or free websites and services. A commercial tool can be listed when a free edition exists, and the entry should say which part is paid.
- Maintained, or clearly marked as historical. Archived projects are not added as tools.
- For learning, CTF play, and authorized testing. No malware samples.
- Not production security infrastructure (password managers, identity providers, certificate authorities, secrets managers). Those are outside what this list is for.

## Entry format

- GitHub project: `- [<owner>/<repo>](https://github.com/<owner>/<repo>): **short description**`
- Website: `- [<Name>](<URL>): **short description**`

Describe what the project does, in one line. Only claim features you have checked in its README or site. Put each entry in the section where people would look first, and list a project once.

## Before you open a pull request

The check uses the GitHub CLI (`gh`), so log in first with `gh auth login`. Then run:

```sh
python3 tools/check_links.py
```

The script checks that every GitHub repository exists and is not archived, that every website responds, and that in-page anchors resolve. Fix every `FAIL` line. `WARN` lines are sites that block automated checks, so check those by hand.
