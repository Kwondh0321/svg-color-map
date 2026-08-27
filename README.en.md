# svg-color-map

[한국어](README.md)

List or replace literal colors in SVG files.

A small, dependency-free Python command-line tool that does one job well:
**map SVG colors**.

## Highlights

- Focused CLI with predictable text output
- Python standard library only at runtime
- Importable core functions for reuse in scripts
- Unit tests and GitHub Actions CI

## Requirements

Python 3.11 or newer.

## Install

~~~bash
git clone https://github.com/Kwondh0321/svg-color-map.git
cd svg-color-map
python -m pip install .
~~~

For an isolated command-line installation, pipx install . also works.

## Quick start

~~~bash
svg-color-map icon.svg --replace '#ff0000=#00aa00'
~~~

Run svg-color-map --help for every option.

## Development

~~~bash
python -m unittest discover -s tests -v
python svg_color_map.py --help
~~~

## Scope

This repository intentionally stays small. It favors transparent behavior,
standard formats, and composability with shell pipelines over a large
dependency tree or an interactive interface.

## License

MIT
