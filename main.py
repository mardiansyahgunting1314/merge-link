"""Tambahkan kolom URL plot ke file CSV."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import Optional, Sequence

BASE_URL = "https://cloud.treeo.one/forestry/plot/{}?tab=activities&page=1"


class PlotUrlGenerator:
    """Buat kolom 'Generated URL' dari kolom ID plot."""

    def __init__(self, column: str = "Plot ID", base_url: str = BASE_URL) -> None:
        self.column = column
        self.base_url = base_url

    def url_for(self, plot_id: str) -> str:
        plot_id = plot_id.strip()
        return self.base_url.format(plot_id) if plot_id else ""

    def generate(self, input_path: Path, output_path: Path):
        """Tulis CSV hasil dan kembalikan DataFrame-nya."""
        import pandas as pd

        if not input_path.is_file():
            raise FileNotFoundError(f"File '{input_path}' tidak ditemukan.")
        if output_path.exists() and os.path.samefile(input_path, output_path):
            raise ValueError("File output harus berbeda dari file input.")

        # semua nilai dibaca sebagai teks agar angka nol di depan tidak hilang
        frame = pd.read_csv(input_path, dtype=str, keep_default_na=False,
                            encoding="utf-8-sig")
        if self.column not in frame.columns:
            raise ValueError(
                f"Kolom '{self.column}' tidak ada di '{input_path}'. "
                f"Kolom yang tersedia: {', '.join(frame.columns)}")

        frame["Generated URL"] = frame[self.column].map(self.url_for)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        frame.to_csv(output_path, index=False)
        return frame


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Tambahkan URL plot ke file CSV.")
    parser.add_argument("input", type=Path, help="file CSV input")
    parser.add_argument("output", type=Path, help="file CSV hasil")
    parser.add_argument("--column", default="Plot ID",
                        help="nama kolom ID plot (default: 'Plot ID')")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        frame = PlotUrlGenerator(args.column).generate(args.input, args.output)
    except (OSError, ValueError, ImportError) as exc:
        raise SystemExit(f"Error: {exc}")
    print(f"Berhasil! File '{args.output}' telah dibuat.")
    print(frame.head())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
