# PvZ Golden Spatula (植物大战僵尸金铲铲版 v1.3.7) Shared Localization Glossary

## Mandatory Formatting & Safety Rules
1. Output MUST be a valid JSON array with the EXACT same `id` and `zh` for every item in the input chunk, plus `"en"` and `"vi"` string fields (both non-empty).
2. Preserve ALL placeholders (`{0}`, `{1}`, `{0:F1}`, `%s`, etc.) and rich-text tags (`<color=red>...</color>`, `<size=25>...</size>`, etc.) with identical tag names and counts.
3. Preserve leading/trailing newlines (`\n`) when the source has them, EXCEPT do not add unnecessary extra line breaks.
4. NEVER use non-ASCII minus sign `U+2212` (`−`); always use ASCII `-`.
5. Keep UI button labels, synergy/bond names, plant names, item names, and tab labels CONCISE so they fit mobile UI boxes without overflowing.
6. Leave `古见xzz`, `对不起贱笑了`, `是怪哉吖`, `QQ群`, `B站` creator credits recognizable and respectful.
7. If a string is clearly an internal Unity debug/developer log not shown to players (e.g. contains `Prefab`, `Collider2D`, `null`, `Inspector`), you may still provide a clean EN/VI translation (never leave empty, never break placeholders).

## Synergy / Bond Names (MUST match identically everywhere!)
- 绿叶 -> EN: `Leaf` | VI: `Lá Xanh`
- 射手 -> EN: `Marksman` | VI: `Xạ Thủ`
- 菌王 -> EN: `Shroom` | VI: `Vua Nấm`
- 投手 -> EN: `Lobber` | VI: `Pháo Thủ`
- 尖刺 -> EN: `Spike` | VI: `Gai Nhọn`
- 追踪 -> EN: `Homing` | VI: `Truy Đuổi`
- 吞噬 -> EN: `Devour` | VI: `Nuốt Chửng`
- 金钱 -> EN: `Gold` | VI: `Tiền Tài`
- 金光 -> EN: `Golden` | VI: `Ánh Kim`
- 共生 -> EN: `Symbiosis` | VI: `Cộng Sinh`
- 冰霜 -> EN: `Frost` | VI: `Băng Giá`
- 肉盾 -> EN: `Tank` | VI: `Đỡ Đòn`
- 韧皮 -> EN: `Bark` | VI: `Vỏ Cứng`
- 群攻 -> EN: `AoE` | VI: `Diện Rộng`
- 格斗 -> EN: `Brawler` | VI: `Đấu Sĩ`
- 格斗者 -> EN: `Brawler` | VI: `Đấu Sĩ`
- 玉米 -> EN: `Corn` | VI: `Ngô`
- 护卫 -> EN: `Guard` | VI: `Hộ Vệ`
- 辅助 -> EN: `Support` | VI: `Hỗ Trợ`

## Plant Names (MUST match identically everywhere!)
- 豌豆射手 -> EN: `Peashooter` | VI: `Đậu Bắn Tỉa`
- 双发射手 -> EN: `Repeater` | VI: `Đậu Bắn Đôi`
- 机枪射手 -> EN: `Gatling Pea` | VI: `Đậu Liên Thanh`
- 寒冰射手 -> EN: `Snow Pea` | VI: `Đậu Băng`
- 散射寒冰 -> EN: `Frost Scatter` | VI: `Đậu Băng Tán Xạ`
- 霰弹寒冰 -> EN: `Frost Shotgun` | VI: `Đậu Băng Chùm`
- 卷心菜投手 -> EN: `Cabbage-pult` | VI: `Bắp Cải Phóng`
- 玉米投手 -> EN: `Kernel-pult` | VI: `Ngô Phóng`
- 玉米加农炮 -> EN: `Cob Cannon` | VI: `Đại Bác Ngô`
- 西瓜投手 -> EN: `Melon-pult` | VI: `Dưa Hấu Phóng`
- 冰瓜 -> EN: `Winter Melon` | VI: `Dưa Hấu Băng`
- 寒冰西瓜投手 -> EN: `Winter Melon` | VI: `Dưa Hấu Băng`
- 仙人掌 -> EN: `Cactus` | VI: `Xương Rồng`
- 三叶草 -> EN: `Blover` | VI: `Cỏ Ba Lá`
- 萝卜伞 / 莴苣伞 / 叶子保护伞 -> EN: `Umbrella Leaf` | VI: `Lá Dù`
- 坚果 / 坚果墙 -> EN: `Wall-nut` | VI: `Óc Chó`
- 高坚果 -> EN: `Tall-nut` | VI: `Óc Chó Cao`
- 地刺 -> EN: `Spikeweed` | VI: `Cỏ Gai`
- 刚地刺 / 钢地刺 -> EN: `Spikerock` | VI: `Gai Thép`
- 大蒜 -> EN: `Garlic` | VI: `Tỏi`
- 火炬树桩 -> EN: `Torchwood` | VI: `Gốc Cây Lửa`
- 路灯花 -> EN: `Plantern` | VI: `Hoa Đèn Lồng`
- 磁力菇 -> EN: `Magnet-shroom` | VI: `Nấm Nam Châm`
- 金盏花 -> EN: `Marigold` | VI: `Hoa Cúc Vàng`
- 小喷菇 -> EN: `Puff-shroom` | VI: `Nấm Phun Nhỏ`
- 阳光菇 -> EN: `Sun-shroom` | VI: `Nấm Mặt Trời`
- 胆小菇 -> EN: `Scaredy-shroom` | VI: `Nấm Nhát Gan`
- 大喷菇 -> EN: `Fume-shroom` | VI: `Nấm Phun Khói`
- 忧郁菇 / 忧郁蘑菇 -> EN: `Gloom-shroom` | VI: `Nấm U Sầu`
- 大嘴花 -> EN: `Chomper` | VI: `Hoa Ăn Thịt`
- 杨桃 -> EN: `Starfruit` | VI: `Khế Sao`
- 猫尾草 / 香蒲 -> EN: `Cattail` | VI: `Cỏ Đuôi Mèo`
- 向日葵 -> EN: `Sunflower` | VI: `Hoa Hướng Dương`
- 樱桃炸弹 -> EN: `Cherry Bomb` | VI: `Bom Anh Đào`
- 火爆辣椒 -> EN: `Jalapeno` | VI: `Ớt Cay`

## Core Game Terms
- 植物大战僵尸金铲铲版 / 花园战棋 -> EN: `PvZ: Golden Spatula` / `Garden Tactics` | VI: `PvZ: Xẻng Vàng` / `Cờ Vườn Chiến Thuật`
- 1费..5费 -> EN: `1-Cost`..`5-Cost` | VI: `Giá 1`..`Giá 5`
- 羁绊 -> EN: `Synergy` | VI: `Tộc Hệ`
- 纹章 -> EN: `Emblem` | VI: `Ấn` (e.g. `射手纹章` -> `Marksman Emblem` / `Ấn Xạ Thủ`)
- 海克斯 / 强化 -> EN: `Augment` | VI: `Lõi Công Nghệ`
- 戴夫神器 -> EN: `Dave's Artifact` | VI: `Tạo Tác Của Dave`
- 光明... (item prefix) -> EN: `Radiant ...` | VI: `... Ánh Sáng`
- 阳光 -> EN: `Sun` | VI: `Mặt Trời`
- 利息 -> EN: `Interest` | VI: `Lợi Tức`
- D牌 -> EN: `Reroll` | VI: `Đổi Cửa Hàng`
- 吸血 -> EN: `Lifesteal` | VI: `Hút Máu`
- 攻速 / 攻击速度 -> EN: `Attack Speed` | VI: `Tốc Độ Đánh`
- 攻击力 -> EN: `Attack` (or `AD`) | VI: `Sát Thương`
- 暴击率 -> EN: `Crit Chance` | VI: `Tỉ Lệ Chí Mạng`
- 暴击效果 -> EN: `Crit Damage` | VI: `Sát Thương Chí Mạng`
- 回蓝 -> EN: `Mana Regen` | VI: `Hồi Năng Lượng`
- 蓝量 -> EN: `Mana` | VI: `Năng Lượng`
