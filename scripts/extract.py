from pathlib import Path
import pandas as pd


RAW_DATA_PATH = Path("data/raw")


def load_csv_files() -> dict[str, pd.DataFrame]:
    dataframes = {}

    for file_path in RAW_DATA_PATH.glob("*.csv"):
        try:
            df = pd.read_csv(file_path)
            dataframes[file_path.stem] = df
            print(f"Loaded {file_path.name}: {df.shape[0]} rows, {df.shape[1]} columns")
        except Exception as e:
            print(f"Failed to load {file_path.name}: {e}")

    return dataframes


if __name__ == "__main__":
    dfs = load_csv_files()
    print("\nLoaded tables:")
    for name in dfs:
        print(f"- {name}")