"""Build a cloud-init NoCloud seed ISO (seed.iso) using pure-Python pycdlib."""

from pathlib import Path
import pycdlib


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    cloud_init_dir = base_dir / "cloud-init"
    user_data = cloud_init_dir / "user-data"
    meta_data = cloud_init_dir / "meta-data"
    out_iso = base_dir / "seed.iso"

    if not user_data.exists() or not meta_data.exists():
        raise FileNotFoundError(
            f"Expected {user_data} and {meta_data} to exist."
        )

    iso = pycdlib.PyCdlib()
    # Cloud-init NoCloud requires volume label CIDATA (or cidata)
    # and lowercase filenames user-data / meta-data (via Rock Ridge / Joliet).
    iso.new(interchange_level=3, vol_ident="CIDATA", joliet=3, rock_ridge="1.09")

    iso.add_file(
        str(user_data),
        iso_path="/USER_DATA.;1",
        rr_name="user-data",
        joliet_path="/user-data",
    )
    iso.add_file(
        str(meta_data),
        iso_path="/META_DATA.;1",
        rr_name="meta-data",
        joliet_path="/meta-data",
    )

    iso.write(str(out_iso))
    iso.close()
    print(f"Created {out_iso} ({out_iso.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
