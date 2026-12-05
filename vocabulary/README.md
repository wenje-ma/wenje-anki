# vocabulary

英语词汇的长期牌组, 一个牌组 `en` 装 9,396 词, 已导入 Anki 26.9.4 的 `账户 1` 集合. 前 3,816 词是 NGSL 1.2 (2,809) + NAWL 1.2 (957) + 补充 52, 后 5,580 词按频次往上铺, 释义取 ECDICT.

## 结构

| 段 | 词数 | 来源 | 标签 |
| --- | --- | --- | --- |
| 前 3,816 | 3,816 | NGSL 1.2 + NAWL 1.2 + 补充 52 | `NGSL`, `ngsl-1k` 到 `ngsl-3k`, `NAWL`, `nawl-b*`, `NGSL-SUP` |
| 3,816–5,319 | 1,503 | NGSL-GR 1.0 里前一段没有的 | `band-5000` |
| 5,319–6,608 | 1,289 | ECDICT COCA 频次 5,000–8,000 | `band-8000` |
| 6,608–9,396 | 2,788 | ECDICT COCA 频次 8,000–12,000 | `band-12000` |

一个牌组而不是四个: 四段本来就共用一份预设, 分层只能换来"每段各发 15 张/天", 合成一个后 15 张/天就是全池 15 张, 队首到队尾按频次从高到低一路排下来. 频段信息留在标签里, 想只背某一段 (`tag:band-8000`) 或用自定义学习筛一段都还能用. 全库不暂停任何词, 12,000 以上不再加 (那一带的表全是专业僻词, 收益递减).



## 词表出处

| 文件 | 内容 |
| --- | --- |
| `data/NGSL_12_stats.csv` | NGSL 1.2, 2,809 词, 带 SFI 频次排名 |
| `data/NAWL_12_stats.csv` | NAWL 1.2, 957 词, 带 Rank 与 Band |
| `data/SUP_lemmatized.csv` | NGSL 补充 52 词 (星期, 月份, 数词) |
| `data/NGSL_12_def_en.tsv` | NGSL 学习者释义, 由官网 xlsx 转出 |
| `data/NAWL_12_def_en.csv` | NAWL 学习者释义, 带词性 |
| `data/NGSL_GR_10_rank.csv` | NGSL-GR 1.0, 5,050 词, 按频次排序只有 `WordID`, `Word` 两列, 无释义 |
| `data/ecdict-repo/stardict.db` | ECDICT 1.0.28, 音标, 英文释义, 中文释义, COCA 与 BNC 频次, 变形表, 851 MB 不入库 |
| `ngsl_nawl.tsv` | 第一层成品四列 (正面, 音标, 中文释义, 标签), 可重导入 |
| `extension.tsv` | 扩展层五列 (正面, 音标, 中文释义, 标签, 牌组名), 可重导入 |
| `wordlist.txt` | 第一层通读清单, 序号 单词 音标 中文, 按频次从高到低 |
| `wordlist_ext.txt` | 扩展层通读清单, 同上格式
 |

Browne, C., Culligan, B. & Phillips, J. (2013). The New General Service List / New Academic Word List. CC BY-SA 4.0.

下载源: NGSL 与 NAWL 的 stats CSV 与学习者释义 xlsx 取自官网 http://www.newgeneralservicelist.org/ ; NGSL-GR 1.0 取自 https://www.newgeneralservicelist.com/s/NGSL-GR_rank.csv ; ECDICT 取 `https://github.com/skywind3000/ECDICT/releases/download/1.0.28/ecdict-sqlite-28.zip` (216 MB 压缩包, 解出 `stardict.db` 851 MB, 放 `data/ecdict-repo/`), 全程挂 Clash `http://127.0.0.1:7897` 下载. `stardict.db` 只用于造 `ngsl_nawl.tsv` 与 `extension.tsv`, 不入库.

## 洗词规则

`build_extension.py` 把原始词表洗成 `extension.tsv`, 四条硬规则: 只留三字母以上的纯小写单词; 剥掉变形 (词尾 `s`/`es`/`ies`/`ed`/`ing` 能还原成 ECDICT 里带频次的词根就删, `-ly` 副词与 `-ness`/`-tion` 派生词保留); 只收中文释义里至少有一行非领域行 (`[医]` `[计]` 这类方括号行丢掉) 的词; 脏词与性词汇用英文黑名单加中文关键词双向筛掉.


## 卡面

正面只有单词. 背面两块: 音标, 中文释义. 英文释义不上卡面, 频次段只留在标签里 (`tag:band-8000` 一类), 卡面上不再出现 `NGSL 1.2 #1` 这类来源行. 三个字段沿用旧名: `Word`, `Answer` (只存音标), `Chinese`.

中文释义取 ECDICT, 直接显示在背面, 不再藏成提示. 释义先丢掉 `[计]` `[医]` 一类领域行, 只留普通义项; 整条都是领域行的词 (online, semi, multi) 则去掉方括号标签留正文. 全角标点按 STYLE.md §3 降半角.

NGSL 与 NAWL 的学习者英文释义仍留在 `data/` 下, 只是不进卡面.

标签 `NGSL` `ngsl-1k` `ngsl-2k` `ngsl-3k` `NAWL` `nawl-b1` 至 `nawl-b16` `NGSL-SUP`, 按频段筛选用 `tag:ngsl-2k`.

## 重建

写入 Anki 走 `anki_deck.py`, 必须在 Anki 目录下用内嵌 Python 313.dll 启动, 因为 `anki` 的 rust 扩展只认 3.13 ABI:

```
Set-Location D:\Anki
# Add-Type 声明 python313.dll 的 Py_Main, 见 STYLE.md §5
Py_Main(2, @('python', 'D:\Documents\wenje-anki\vocabulary\anki_deck.py'))
```

在 `D:\Anki` 目录下跑系统 Python 3.14 会被同目录 `python313.dll` 劫持, `sqlite3` 直接 ImportError, 跑普通脚本前先 cd 到本目录.

`anki_deck.py` 一并做两件事: 建 note type (Word, Answer, Chinese) 与牌组, 按 `ngsl_nawl.tsv` 补卡 (已存在的跳过). 全库不暂停任何词, 功能词一并排在队首, 每日上限脚本不碰, 归 Anki 选项面板管.

扩展层同一条路: 先洗词再灌卡, 两步可以分开跑 (洗词只读 `stardict.db`, 用系统 Python 3.14 就行):

```
D:\Python314\python.exe build_extension.py
Set-Location D:\Anki
# 同一段 Add-Type 声明, 入口换成 anki_extension.py
```

`anki_extension.py` 往同一个牌组 `en` 补扩展卡, 复用第一层的 note type, 已存在的单词跳过, 可重复跑.

通读清单由 tsv 重出, 两个清单一起:

```
D:\Python314\python.exe export_wordlist.py
```


## 每日上限

每日新卡与复习上限归 Anki 牌组选项面板, 改成多少就是多少, 脚本不读不写. 早先 `set_limits` 每次重跑都改写新卡数, 已删除; 重跑 `anki_deck.py` 只补卡, 不碰上限也不暂停词. 牌组走 API 建时会自动挂到现有预设 (本库是 `应知应会`), 上限跟预设走, 不用再手动补设; 全库只有一个 `en`, 15 张/天就是全池 15 张.

## 文件

| 文件 | 用途 |
| --- | --- |
| `wordlist.txt` | 第一层通读与筛词清单 |
| `wordlist_ext.txt` | 扩展层通读清单 |
| `ngsl_nawl.tsv` | 第一层全部卡片数据 |
| `extension.tsv` | 扩展层全部卡片数据, 第五列给牌组名 |
| `anki_deck.py` | 建第一层牌组, 灌卡 (不暂停任何词) |
| `anki_extension.py` | 往 `en` 灌扩展卡 |
| `build_extension.py` | NGSL-GR 与 ECDICT 洗成 `extension.tsv` |
| `export_wordlist.py` | 两个 tsv 导出通读清单 |
| `data/` | 官网原始词表, 学习者释义, ECDICT 库 |

一次性脚本 (build_tsv, apply_c, patch_c, export_defs, verify, inspect_db, probe 等) 已删, 需要时从提交 `8e3720a` 取回.
