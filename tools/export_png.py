"""Write the icons of ../ymir_scripts/ymir_data/raw/{skills,items,equips}.jsonl (made by ymir_data's tools/DataExport from
the client's Data folder) as plain PNG files, the game's own bytes:
  data/job/<race>/<job>/<skill id>.png      race and job as ymir_data (tools/build.py: RACE_BLOCK, job_of), lower case
  data/item/<category>/<item id>.png        category = item id // 10000, 4 digits (0202 = Item/Consume/0202.img);
                                            equipment too (Character.wz: 0100 = Cap, 0104 = Coat, ...)
  data/ui/jewel/<name>.png                   the jewel sockets drawn on an item icon (UI/UISeasonalWorldEquip.img/JewelIcon:
                                            icon_<colour>_0 frame, icon_<colour>_1 gem, socket_0/1, slotback, tooltipback),
                                            from raw/ui/JewelIcon_*.png (DataExport ... raw/ui find UI jewelicon UISeasonalWorldEquip)
1x1 placeholder icons are skipped. python tools/export_png.py"""
import base64, glob, json, os, shutil, struct, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YD = os.path.join(os.path.dirname(ROOT), "ymir_scripts", "ymir_data")
sys.path.insert(0, os.path.join(YD, "tools"))
from build import race_of, job_of  # noqa: E402

OUT = os.path.join(ROOT, "data")


def png_size(b):
    return struct.unpack(">II", b[16:24])


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    n = {"skill": 0, "item": 0, "equip": 0, "skipped": 0}
    size = 0
    for kind, fn in (("skill", "skills.jsonl"), ("item", "items.jsonl"), ("equip", "equips.jsonl")):
        for line in open(os.path.join(YD, "raw", fn), encoding="utf-8"):
            d = json.loads(line)
            if not d.get("icon"):
                continue
            b = base64.b64decode(d["icon"])
            if b[:8] != b"\x89PNG\r\n\x1a\n" or png_size(b) == (1, 1):
                n["skipped"] += 1
                continue
            i = d["id"]
            if kind == "skill":
                j = job_of(i)
                p = os.path.join(OUT, "job", race_of(j).lower(), str(j), "%d.png" % i)
            else:
                p = os.path.join(OUT, "item", "%04d" % (i // 10000), "%d.png" % i)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "wb") as f:
                f.write(b)
            n[kind] += 1
            size += len(b)
    ui = 0
    for f in sorted(glob.glob(os.path.join(YD, "raw", "ui", "JewelIcon_*.png"))):
        name = os.path.basename(f)[len("JewelIcon_"):].lower()
        p = os.path.join(OUT, "ui", "jewel", name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        shutil.copyfile(f, p)
        ui += 1
    print("ui %d" % ui)
    print("skills %d, items %d, equips %d, skipped %d; %.1f MB" % (n["skill"], n["item"], n["equip"], n["skipped"],
                                                                   size / 1048576))


if __name__ == "__main__":
    main()
