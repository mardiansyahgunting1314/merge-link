# merge-link

A command-line Python tool that reads a CSV of forestry plots and adds a TREEO Cloud link for each plot ID. Program messages are in Indonesian.

## Features

- Adds a `Generated URL` column and writes a new CSV
- Configurable ID column
- Keeps values as text, so leading zeros are preserved
- Gives a clear error if the column is missing
- Refuses to overwrite the input file

## Requirements

- Python 3.9 or later
- `pandas`

## Installation

```bash
git clone https://github.com/mardiansyahgunting1314/merge-link.git
cd merge-link
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

Try it with the included sample file:

```bash
python main.py sample_plots.csv plot_urls.csv
python main.py plots.csv plot_urls.csv --column "ID"
```

| Argument | Description | Default |
| --- | --- | --- |
| `input` | CSV file to read | required |
| `output` | CSV file to write; overwritten if it exists | required |
| `--column` | Column holding the plot ID | `Plot ID` |

The URL pattern is the `BASE_URL` constant in `main.py`. The first five result rows are printed as a preview.

## Tests

```bash
python -m unittest discover -s tests
```

## Project structure

```text
main.py            # PlotUrlGenerator and the CLI
sample_plots.csv   # example input with placeholder IDs
tests/             # unit tests
requirements.txt
```

## Limitations

- One file per run.
- A row with a blank ID gets a blank URL.
- IDs are inserted into the URL as they are, without URL encoding.
