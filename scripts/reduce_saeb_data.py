import argparse
from pathlib import Path

import pandas as pd


def load_table(path):
    if path.suffix == ".parquet":
        return pd.read_parquet(path)
    return pd.read_csv(path, sep=";", encoding="latin-1")


def reduce_table(input_path, output_path, uf_code):
    dataframe = load_table(input_path)
    extract = dataframe[dataframe["ID_UF"] == uf_code].copy()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    extract.to_parquet(output_path, engine="pyarrow", compression="zstd", index=False)
    print(input_path.name, dataframe.shape, "->", extract.shape, output_path)


def main():
    parser = argparse.ArgumentParser(description="Build the Ceara extract of the SAEB 2021 tables.")
    parser.add_argument("--input-dir", required=True, help="Folder with the national TS_ESCOLA and TS_PROFESSOR tables, csv or parquet.")
    parser.add_argument("--output-dir", default="data/2021", help="Folder that receives the reduced parquet files.")
    parser.add_argument("--uf", type=int, default=23, help="IBGE state code. Default 23, Ceara.")
    arguments = parser.parse_args()

    input_dir = Path(arguments.input_dir)
    output_dir = Path(arguments.output_dir)
    for table_name in ["TS_ESCOLA", "TS_PROFESSOR"]:
        candidates = [input_dir / f"{table_name}.parquet", input_dir / f"{table_name}.csv"]
        input_path = next((candidate for candidate in candidates if candidate.exists()), None)
        if input_path is None:
            raise FileNotFoundError(f"{table_name} not found in {input_dir}")
        reduce_table(input_path, output_dir / f"{table_name}.parquet", arguments.uf)


if __name__ == "__main__":
    main()
