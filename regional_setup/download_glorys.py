import copernicusmarine
import os
import sys

month_map = {
    "04": ("04-01", "04-30"), "05": ("05-01", "05-31"), "06": ("06-01", "06-30"),
    "07": ("07-01", "07-31"), "08": ("08-01", "08-31"), "09": ("09-01", "09-30"),
    "10": ("10-01", "10-31"), "11": ("11-01", "11-30"), "12": ("12-01", "12-31"),
}

month_num = sys.argv[1]
start, end = month_map[month_num]
filename = f"glorys_eac_1993_{month_num}.nc"
filepath = f"/home/dal130844/work/MOM6/regional_setup/{filename}"

if os.path.exists(filepath):
    print(f"{month_num} already exists, skipping.")
else:
    print(f"Downloading {start} to {end}...")
    copernicusmarine.subset(
        dataset_id="cmems_mod_glo_phy_my_0.083deg_P1D-m",
        variables=["uo", "vo", "zos", "thetao", "so"],
        minimum_longitude=138,
        maximum_longitude=168,
        minimum_latitude=-50,
        maximum_latitude=-10,
        start_datetime=f"1993-{start}T00:00:00",
        end_datetime=f"1993-{end}T23:59:59",
        minimum_depth=0.49,
        maximum_depth=5727.92,
        output_filename=filename,
        output_directory="/home/dal130844/work/MOM6/regional_setup/",
    )
