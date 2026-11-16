# Training site templates

The templates in this directory generate the repository overview and public
Jekyll site from a repository-level `training.toml` file:

* `repository-readme.md.jinja` generates the repository-level `README.md`;
* `training-page.md.jinja` generates `docs/README.md`;
* `jekyll-config.yml.jinja` generates `docs/_config.yml`.

The structured course facts belong in `training.toml`. Presentation choices
such as the Jekyll theme belong in the templates. Long, course-specific prose
should remain in Markdown and should not be forced into TOML merely to fit the
standard page.

The canonical metadata contract belongs to the training catalogue, not to this
rendering repository.  Version 2 documents are described by
[`training.schema.json`](https://github.com/gjbex/Training-sessions/blob/master/schemas/training.schema.json)
in the Training-sessions repository.  This renderer consumes that contract and
adds rendering-specific consistency checks; it is not the authoritative schema.

Generate all three files with:

```bash
python scripts/render_training_site.py training.toml
```

Use `--check` in CI to verify that the committed outputs are current without
modifying them:

```bash
python scripts/render_training_site.py training.toml --check --strict
```

`--strict` treats schedule inconsistencies as errors. Without it, the renderer
reports them as warnings so that legacy course descriptions can still be
previewed while their source data is being corrected.

The current metadata format is `schema_version = 2`. Learning outcomes are
tables so that each human-readable statement can declare the competencies it
provides:

```toml
[[learning_outcomes]]
statement = "Write small, idiomatic C++ programs."
competencies = ["cpp.read-and-write-idiomatic-programs"]
```

An empty `competencies` array is allowed when an outcome is deliberately too
broad to map to the registry. Materials are also tables, which lets individual
courses use kinds beyond the standard slide, source-code, exercise, and
environment categories:

```toml
[[materials]]
kind = "notebooks"
path = "notebooks"
```

Set `delivery.target_session_duration_minutes` when every session should have
the same duration. The renderer compares each declared session duration with
that target. Omit the field for courses whose sessions intentionally have
different durations; their individual `sessions[].duration_minutes` values
remain validated against the sum of their scheduled items.

Use `delivery.duration_kind = "minimum"` when the declared duration is a lower
bound rather than a fixed timetable. Set `delivery.schedule_complete = false`
when the published material has no itemized schedule or exposes only part of
it. In that case, missing sessions and duration discrepancies are warnings;
they are still errors under `--strict`. This preserves source discrepancies
instead of silently inventing timings. Schema version 1 remains supported so
existing repositories can migrate independently.

For an exceptional course, create a local Jinja template that extends a base
template and override only the necessary block. Pass it with
`--repository-template`, `--page-template`, or `--config-template`; copying
and editing an entire standard template should be a last resort.

The renderer requires Python 3.11 or newer and Jinja2. Python 3.10 is supported
when `tomli` is installed. The dependencies for maintaining generated site
files are listed in `maintenance-requirements.txt`.
