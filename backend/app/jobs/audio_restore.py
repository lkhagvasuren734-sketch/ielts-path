"""Check backup zips from the admin audio page and put back recordings that are missing from the database.

    python -m app.jobs.audio_restore FILE.zip [FILE.zip ...]           # check the files and show what would happen
    python -m app.jobs.audio_restore FILE.zip [FILE.zip ...] --apply   # write the missing recordings

DATABASE_URL chooses the database. In a new database run the migrations and the seed first. Existing recordings are never replaced."""
import argparse

from app.db.session import SessionLocal
from app.services import audio_vault


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("files", nargs="+")
    p.add_argument("--apply", action="store_true", help="write the missing recordings (without it nothing changes)")
    a = p.parse_args()
    for path in a.files:
        with SessionLocal() as db:
            r = audio_vault.restore(db, path, a.apply)
        print(f"{path}: file is complete. {'Restored' if a.apply else 'Would restore'} {r['restored']}, already there {r['same']}, "
              f"different recording kept {r['different']}, no matching lesson {len(r['no_place'])}")
        for name in r["no_place"]:
            print("  no matching lesson:", name)
        if r["provider"] != r["provider_now"]:
            print(f"  Note: the voices setting was {r['provider']} at backup time and is {r['provider_now']} here. Use the same TTS settings, "
                  "or the site may list restored lesson recordings as out of date.")


if __name__ == "__main__":
    main()
