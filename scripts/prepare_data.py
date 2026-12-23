import argparse,zipfile,io
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument("archive");a=p.parse_args()
with zipfile.ZipFile(a.archive) as outer:
    with zipfile.ZipFile(io.BytesIO(outer.read("Fall Semester 2025/CIS-260BI Final Assignment.zip"))) as z:
        path=Path("private");path.mkdir(exist_ok=True)
        for name in z.namelist():
            if name.endswith(".pbix"):
                (path/Path(name).name).write_bytes(z.read(name))
        for name in z.namelist():
            if name.endswith(".csv"):
                (path/"data").mkdir(exist_ok=True)
                with z.open(name) as f, (path/"data"/Path(name).name).open("wb") as out:
                    import shutil;shutil.copyfileobj(f,out)
print("Original report and five exports recovered privately.")
