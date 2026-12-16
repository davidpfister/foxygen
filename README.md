# Documentation template

A [cookiecutter](https://github.com/cookiecutter/cookiecutter) template of the
documentation site of metafor.f: Doxygen with the doxygen-awesome theme, a
custom header and footer, light and dark modes, and a workflow that publishes
the site on GitHub Pages.

It writes into a repository:

```
.dox/                       Doxygen configuration, theme, articles, logo
.github/workflows/docs.yml  builds the site; publishes it from the default branch
tools/Fix-Doxygen.ps1       post-processing of the generated pages
```

## Use

Install cookiecutter (`pip install cookiecutter`), then, from the folder that
**contains** the repository:

```sh
cookiecutter path/to/metafor.f/template --overwrite-if-exists
```

and give the repository's folder name as `repo_name`. The files are written in
`<repo_name>/`, next to the ones already there (`--overwrite-if-exists` lets
cookiecutter write into an existing folder; the files above are replaced).
Use `-o <folder>` to write somewhere else, and `--no-input key=value ...` to
give the values on the command line:

```sh
cookiecutter path/to/metafor.f/template --no-input --overwrite-if-exists \
    project_name="my.f" project_brief="What it does" github_owner=me
```

## Values

| Key               | Used for                                          | Default                                  |
|-------------------|---------------------------------------------------|------------------------------------------|
| `project_name`    | site title, main tab, theme comment               | `My Project`                             |
| `project_brief`   | line under the name, `<meta name="description">`  | `A one-line description of the project`  |
| `github_owner`    | the repository URL                                | `your-github-name`                       |
| `repo_name`       | output folder, repository URL, fpm dependency     | `project_name`, lower case, `-` for spaces |
| `repo_url`        | GitHub button in the header                       | `https://github.com/<owner>/<repo_name>` |
| `author`          | copyright in the footer                           | `github_owner`                           |
| `year`            | copyright in the footer                           | the current year                         |
| `project_version` | version next to the name                          | `1`                                      |
| `default_branch`  | branch whose pushes publish the site              | `master`                                 |
| `source_dir`      | folder Doxygen documents                          | `src`                                    |
| `logo`            | PNG copied to `.dox/images/logo.png`              | empty: a placeholder disc                |

A relative `logo` path is read from the generated folder, i.e. the repository
root.

## After generating

- The main page is the repository's `README.md`; the articles are in
  `.dox/articles/` (`introduction.md` and `usage.md` are stubs, listed in
  `articles.md`).
- In the repository settings, Pages must use **GitHub Actions** as its source
  (Settings > Pages > Build and deployment).
- To build locally: `cd .dox && doxygen Doxyfile.in`; the site is written to
  `docs/`. The VS Code task *Doxygen Watch* rebuilds it on changes (needs
  `watchexec`).

## Editing the template

The files are Jinja templates. Doxygen's `{#label}` page anchors are kept as
they are: the template's Jinja comments are `{## ... ##}` (set in
`cookiecutter.json`). The GitHub expressions `${{ ... }}` of `docs.yml` sit in
a `{% raw %}` block. The doxygen-awesome files and the images are copied
without rendering.
