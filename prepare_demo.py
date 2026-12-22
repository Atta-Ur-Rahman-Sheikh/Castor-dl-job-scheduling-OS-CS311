"""Bundle the measured GPU profile and full-run CSVs for the Kaggle demo."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


def main():
    results = Path(__file__).resolve().parent / "results"
    profile = results / "castor_profile_cache.json"
    tables = sorted((results / "tables").glob("*.csv"))
    if not profile.is_file() or not tables:
        raise FileNotFoundError("Expected the profile cache and CSVs under results/")
    with ZipFile("castor-demo-data.zip", "w", compression=ZIP_DEFLATED) as bundle:
        bundle.write(profile, profile.name)
        for table in tables:
            bundle.write(table, "full_run/tables/" + table.name)
    print(f"Packaged the GPU profile and {len(tables)} tables in castor-demo-data.zip")


if __name__ == "__main__":
    main()
