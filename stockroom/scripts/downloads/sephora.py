from pathlib import Path

from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())

from kaggle.api.kaggle_api_extended import KaggleApi

DATASET = "nadyinky/sephora-products-and-skincare-reviews"
RAW_DIR = Path(__file__).resolve().parents[2] / "raw" / "sephora"


def download():
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Downloading {DATASET} → {RAW_DIR}")

    api = KaggleApi()
    api.authenticate()
    api.dataset_download_files(DATASET, path=RAW_DIR, unzip=True)

    files = list(RAW_DIR.iterdir())
    print(f"Done. {len(files)} file(s) in {RAW_DIR}:")
    for f in files:
        size_mb = f.stat().st_size / 1_000_000
        print(f"  {f.name} ({size_mb:.1f} MB)")


if __name__ == "__main__":
    download()
