"""Download the ULB credit-card fraud dataset into data/raw/."""
from pathlib import Path
import sys
import urllib.error
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_FILE = PROJECT_ROOT / "data" / "raw" / "creditcard.csv"
DOWNLOAD_URL = "https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv"


def download_file(url, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary_file = destination.with_suffix(destination.suffix + ".part")
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (CreditCardFraudDetection-StudentProject)"},
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response, temporary_file.open("wb") as output:
            total_size = response.headers.get("Content-Length")
            total_size = int(total_size) if total_size else None
            downloaded = 0
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                output.write(chunk)
                downloaded += len(chunk)
                if total_size:
                    percent = downloaded * 100 / total_size
                    print(f"\rDownloaded {downloaded / (1024 * 1024):.1f} MB ({percent:.1f}%)", end="")
                else:
                    print(f"\rDownloaded {downloaded / (1024 * 1024):.1f} MB", end="")
        print()
        if not temporary_file.exists() or temporary_file.stat().st_size < 1_000_000:
            raise RuntimeError("The downloaded file is unexpectedly small.")
        with temporary_file.open("r", encoding="utf-8-sig", errors="replace") as downloaded_file:
            header = downloaded_file.readline().strip()
        if "Class" not in header or "Amount" not in header:
            raise RuntimeError("The downloaded file does not have the expected dataset columns.")
        temporary_file.replace(destination)
    except Exception:
        temporary_file.unlink(missing_ok=True)
        raise


def main():
    if OUTPUT_FILE.exists() and OUTPUT_FILE.stat().st_size > 1_000_000:
        print(f"Dataset already exists: {OUTPUT_FILE}")
        print("Delete that file first only if you want to download it again.")
        return

    print("Downloading the ULB / Worldline Credit Card Fraud Detection dataset...")
    print("The CSV is approximately 150 MB, so the download may take a little time.")
    try:
        download_file(DOWNLOAD_URL, OUTPUT_FILE)
    except (urllib.error.URLError, TimeoutError, RuntimeError, OSError) as error:
        print(f"Automatic download failed: {error}")
        print("\nManual alternative:")
        print("1. Open https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud")
        print("2. Download and extract creditcard.csv")
        print(f"3. Copy it to: {OUTPUT_FILE}")
        sys.exit(1)

    print(f"\nDataset downloaded successfully: {OUTPUT_FILE}")
    print("Next step: python -m src.eda")


if __name__ == "__main__":
    main()
