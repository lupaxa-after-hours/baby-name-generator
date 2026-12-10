<p align="center">
  <a href="https://github.com/lupaxa-after-hours">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/organisations/after-hours/readme-logo.png" alt="After Hours" />
  </a>
</p>

<h1 align="center">Baby Name Generator</h1>

Suggest baby names from a small built-in catalogue. Pick a gender, and
optionally a style and a starting letter. The same package is a Python
library and a command.

The import path is `lupaxa.baby_name_generator`. The console scripts are
`baby-name-generator` and `lupaxa-baby-name-generator`.

## Install

```bash
pip install lupaxa-baby-name-generator
```

Requires Python 3.11 or newer. The standard library is enough.

From a checkout of this repository:

```bash
pip install -e ".[dev]"
```

## Command Line

The command prints one name per line. The default is 10 names.

```bash
baby-name-generator --gender female
baby-name-generator --gender male --style biblical --starts-with j --count 5
baby-name-generator --gender female --style nature --exclude-starts-with s
baby-name-generator --styles
python -m lupaxa.baby_name_generator --gender male --seed 7
```

`lupaxa-baby-name-generator` is the same command.

| Flag                   | Meaning                                                |
| ---------------------- | ------------------------------------------------------ |
| `--gender`             | `female` or `male`. Required when generating names.    |
| `--style`              | `biblical`, `modern`, `nature`, or `traditional`       |
| `--starts-with`        | Keep names that start with this letter                 |
| `--exclude-starts-with`| Drop names that start with this letter                 |
| `--count`              | How many names to print. The default is 10.            |
| `--styles`             | List the styles and exit                               |
| `--seed`               | Repeat a result                                        |
| `--version`            | Print the version and exit                             |

A letter matches either case. `--starts-with j` returns names such as James
and Joanna. If the filters leave fewer names than `--count`, the command
exits with an error instead of repeating names.

## Library

```python
from lupaxa.baby_name_generator import generate_names

names = generate_names(gender="female", style="modern", starts_with="a", count=5)
```

`generate_names` returns a tuple of unique names. `count` defaults to 10.
`list_styles()` returns the style names. Pass `rng=random.Random(seed)` for
a repeatable draw.

<a href="https://github.com/the-lupaxa-project">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/components/footer-for-child-orgs.svg" alt="The Lupaxa Project Footer" width="100%" />
</a>
