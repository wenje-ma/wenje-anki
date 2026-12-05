# reading

读书排期的旧生成器, 已停用. 读书卡于 2026-12-05 从 Anki 库删除: 每天十一张卡要先开 Anki 才看得见, 而"今天读到第几页"本该写在书旁边, 于是排期搬进各教材 README.

排期现在的落点:

| 书 | 表在哪 |
| --- | --- |
| ed4dse | `ed4dse\README.md`(有二十八天期限, 每天 $7$ 页) |
| cpp, py, r, Berry, Eijkhout, lean, git, html, java | `wenje-codes\toturial\<门>\README.md` |
| Ching | 不排: 全书顺序读, 不分日页数 |

每张表一行一天, 列天/页/章, 从第 $1$ 天顺次往下; `-` 的章不占天, 页边留洞. 十本的天数就是旧卡的张数, 页数分配没有变.

## 文件

| 文件 | 是什么 |
| --- | --- |
| `reading.tsv` | 删卡前的最后一次快照, 2209 张卡, 只作记录 |
| `build_reading.py` | 由章页表与 `DAILY` 洗 tsv 的旧脚本, 排期表的算法出自它的 `plan()` |
| `anki_reading.py` | 按 tsv 重建 `读书::` 十一层牌组的旧脚本 |
| `dump_reading.py` | 从集合回写 tsv 的旧脚本 |

三个脚本都不要再跑: 重跑会把删掉的牌组连卡一起灌回库里. 要改排期就改 README 的表, 那里是唯一的副本.