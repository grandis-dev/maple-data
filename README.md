# maple-data

MapleStory (GMS) icons as plain PNG files, one per id, for scripts that fetch them at run time (Ymir's Violet scripts).
Client: **GMS v273.1**. Tag = client version (`v273.1`).

```
data/job/<race>/<job>/<skill id>.png     data/job/explorer/112/1121008.png
data/item/<category>/<item id>.png       data/item/0202/2022179.png    data/item/0100/1007353.png (a Cap)
data/ui/jewel/<name>.png                 data/ui/jewel/icon_red_1.png  (UI/UISeasonalWorldEquip.img/JewelIcon)
```

- `job` = skill id // 10000 (ids 80000000-89999999: id // 100)
- `category` = item id // 10000, 4 digits: the client's `.img` (`0202` = `Item/Consume/0202.img`)
- races (by job // 1000): explorer, cygnus, hero, resistance, sengoku, nova, anima, flora, jianghu, shine, lethe,
  transcendent (Zero), friendsstory (Beast Tamer), friendsworld (Kinesis), collab, shared (V / HEXA), special (GM, other)
- item = Item.wz (Consume, Etc, Install, Cash, Pet) and the equipment of Character.wz (`0100` Cap,
  `0104` Coat, `0130`-`0170` weapons ...). 1x1 placeholder icons are left out.
- ui/jewel = the jewel sockets on an item icon: `icon_<red|green|blue|purple|gray|rainbow>_<0 frame|1 gem>`,
  `socket_0` / `socket_1`, `slotback`, `tooltipback`.

URL:

```
https://raw.githubusercontent.com/grandis-dev/maple-data/v273.1/data/item/0202/2022179.png
https://cdn.jsdelivr.net/gh/grandis-dev/maple-data@v273.1/data/job/explorer/112/1121008.png   (may refuse: 50 MB repo limit)
```

Rebuild: `python tools/export_png.py` (reads `../ymir_scripts/ymir_data/raw/*.jsonl`, made by ymir_data's DataExport).

The images are © Nexon (MapleStory), shared for players' own scripts. Not affiliated with Nexon.
