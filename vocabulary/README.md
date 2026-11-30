# vocabulary

出国留学用的核心词牌组, 数据来自 NGSL 1.2 (2,809 词) + NAWL 1.2 (957 词) + NGSL 补充 52 词, 释义取 ECDICT. 共 3,816 词, 已导入 Anki 26.9.4 的 `账户 1` 集合, 牌组名 `NGSL+NAWL`.

## 词表出处

| 文件 | 内容 |
| --- | --- |
| `data/NGSL_12_stats.csv` | NGSL 1.2, 2,809 词, 带 SFI 频次排名 |
| `data/NAWL_12_stats.csv` | NAWL 1.2, 957 词, 带 Rank 与 Band |
| `data/SUP_lemmatized.csv` | NGSL 补充 52 词 (星期, 月份, 数词) |
| `data/NGSL_12_def_en.tsv` | NGSL 学习者释义, 由官网 xlsx 转出 |
| `data/NAWL_12_def_en.csv` | NAWL 学习者释义, 带词性 |
| `ngsl_nawl.tsv` | 成品四列 (正面, 背面, 中文提示, 标签), 可重导入 |
| `wordlist.txt` | 通读清单, 序号 单词 音标 中文, 按频次从高到低 |

Browne, C., Culligan, B. & Phillips, J. (2013). The New General Service List / New Academic Word List. CC BY-SA 4.0.

下载源: NGSL 与 NAWL 的 stats CSV 与学习者释义 xlsx 取自官网 http://www.newgeneralservicelist.org/ ; ECDICT 取自 https://github.com/skywind3000/ECDICT , `ecdict.sqlite` 走 hf-mirror 镜像下载, GitHub release 与 codeload 直连会被重置. `ecdict.sqlite` 只用于当初造 `ngsl_nawl.tsv`, 118MB, 不入库.

## 卡面

正面只有单词. 背面三块: 音标, 英文释义, 词性与频次段. 中文在第三个字段 `Chinese`, 模板里写成 `{{hint:Chinese}}`, 渲染成"显示提示"链接, 点一下才出来.

英文释义取 NGSL 与 NAWL 官网的学习者释义 (easy English, 用受控词汇写), 不用 ECDICT 的 WordNet 释义: 后者不控词汇难度, 还会出现 `the` 释作 "See Thee" 这类错条. 52 个补充词没有官方释义, 用 ECDICT 兜底.

标签 `NGSL` `ngsl-1k` `ngsl-2k` `ngsl-3k` `NAWL` `nawl-b1` 至 `nawl-b16` `NGSL-SUP`, 按频段筛选用 `tag:ngsl-2k`.

## 重建

写入 Anki 走 `anki_deck.py`, 必须在 Anki 目录下用内嵌 Python 313.dll 启动, 因为 `anki` 的 rust 扩展只认 3.13 ABI:

```
Set-Location D:\Anki
# Add-Type 声明 python313.dll 的 Py_Main, 见 STYLE.md §5
Py_Main(2, @('python', 'D:\wenje-ma\wenje-anki\vocabulary\anki_deck.py'))
```

在 `D:\Anki` 目录下跑系统 Python 3.14 会被同目录 `python313.dll` 劫持, `sqlite3` 直接 ImportError, 跑普通脚本前先 cd 到本目录.

`anki_deck.py` 一并做三件事: 建 note type (Word, Answer, Chinese) 与牌组, 按 `ngsl_nawl.tsv` 补卡 (已存在的跳过), 暂停 NGSL 频次前 150 的功能词. 每日上限脚本不碰, 归 Anki 选项面板管.

通读清单由 tsv 重出:

```
D:\Python314\python.exe export_wordlist.py
```

## 每日上限

每日新卡与复习上限归 Anki 牌组选项面板, 改成多少就是多少, 脚本不读不写. 早先 `set_limits` 每次重跑都改写新卡数, 已删除; 重跑 `anki_deck.py` 只补卡和暂停前 150 词, 不碰上限.

## 文件

| 文件 | 用途 |
| --- | --- |
| `wordlist.txt` | 通读与筛词清单 |
| `ngsl_nawl.tsv` | 全部卡片数据, 牌组的唯一来源 |
| `anki_deck.py` | 建牌组, 灌卡, 暂停前 150 词 |
| `export_wordlist.py` | tsv 导出通读清单 |
| `data/` | 官网原始词表与学习者释义 |

一次性脚本 (build_tsv, apply_c, patch_c, export_defs, verify, inspect_db, probe 等) 已删, 需要时从提交 `8e3720a` 取回.
