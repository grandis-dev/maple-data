# maple-data

MapleStory (GMS) icons as plain PNG files, one per id, for scripts that fetch them at run time (Ymir's Violet scripts).
Client: **GMS v273.1**. Tag = client version (`v273.1`).

```
data/job/<race>/<job>/<skill id>.png     data/job/explorer/112/1121008.png
data/item/<category>/<item id>.png       data/item/0202/2022179.png
```

- `job` = skill id // 10000 (ids 80000000-89999999: id // 100)
- `category` = item id // 10000, 4 digits: the client's `.img` (`0202` = `Item/Consume/0202.img`)
- races (by job // 1000): explorer, cygnus, hero, resistance, sengoku, nova, anima, flora, jianghu, shine, lethe,
  transcendent (Zero), friendsstory (Beast Tamer), friendsworld (Kinesis), collab, shared (V / HEXA), special (GM, other)
- item = Item.wz (Consume, Etc, Install, Cash, Pet): no equips. 1x1 placeholder icons are left out.

URL:

```
https://cdn.jsdelivr.net/gh/grandis-dev/maple-data@v273.1/data/job/explorer/112/1121008.png
https://raw.githubusercontent.com/grandis-dev/maple-data/v273.1/data/item/0202/2022179.png
```

Rebuild: `python tools/export_png.py` (reads `../ymir_scripts/ymir_data/raw/*.jsonl`, made by ymir_data's DataExport).

The images are © Nexon (MapleStory), shared for players' own scripts. Not affiliated with Nexon.
