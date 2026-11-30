# vocabulary

出国留学用的核心词牌组, 数据来自 NGSL 1.2 (2,809 词) + NAWL 1.2 (957 词) + NGSL 补充 52 词, 释义取 ECDICT. 共 3,816 词, 已导入 Anki 26.9.4 的 `账户 1` 集合, 牌组名 `NGSL+NAWL`.

## 词表出处

| 文件 | 内容 |
| --- | --- |
| `data/NGSL_12_stats.csv` | NGSL 1.2, 2,809 词, 带 SFI 频次排名 |
| `data/NAWL_12_stats.csv` | NAWL 1.2, 957 词, 带 Rank 与 Band |
| `data/SUP_lemmatized.csv` | NGSL 补充 52 词 (星期, 月份, 数词) |
| `data/ecdict.sqlite` | ECDICT 1.0.28, 77 万词条, 中文释义与音标 |
| `data/NGSL_12_def_en.tsv` | NGSL 学习者释义, 由官网 xlsx 转出 |
| `data/NAWL_12_def_en.csv` | NAWL 学习者释义, 带词性 |
| `ngsl_nawl.tsv` | 成品四列 (正面, 背面, 中文提示, 标签), 可重导入 |

Browne, C., Culligan, B. & Phillips, J. (2013). The New General Service List / New Academic Word List. CC BY-SA 4.0.

## 卡面

正面只有单词. 背面三块: 音标, 英文释义, 词性与频次段. 中文在第 5 个字段 `Chinese`, 模板里写成 `{{hint:Chinese}}`, 渲染成"显示提示"链接, 点一下才出来.

英文释义取 NGSL 与 NAWL 官网的学习者释义 (easy English, 用受控词汇写), 不用 ECDICT 的 WordNet 释义: 后者不控词汇难度, 还会出现 `the` 释作 "See Thee" 这类错条. 52 个补充词没有官方释义, 用 ECDICT 兜底.

标签 `NGSL` `ngsl-1k` `ngsl-2k` `ngsl-3k` `NAWL` `nawl-b1` 至 `nawl-b16` `NGSL-SUP`, 按频段筛选用 `tag:ngsl-2k`.

## 重建

```
D:\Python314\python.exe build_tsv.py
```

`build_tsv.py` 只依赖系统 Python, 读 csv 与 sqlite 出 tsv. 写入 Anki 走 `anki_deck.py`, 必须在 Anki 目录下用内嵌 Python 313.dll 启动, 因为 `anki` 的 rust 扩展只认 3.13 ABI:

```
Set-Location D:\Anki
# Add-Type 声明 python313.dll 的 Py_Main, 见 STYLE.md §5
Py_Main(2, @('python', 'D:\wenje-ma\wenje-anki\vocabulary\anki_deck.py'))
```

在 `D:\Anki` 目录下跑系统 Python 3.14 会被同目录 `python313.dll` 劫持, `sqlite3` 直接 ImportError. 跑 `build_tsv.py` 前先 cd 到本目录.

## 每日上限

牌组配置 `new.perDay` 30, `rev.perDay` 200. 改上限: Anki 里点牌组右侧齿轮, 或改 `anki_deck.py` 的 `set_limits`.

## 文件

| 文件 | 用途 |
| --- | --- |
| `build_tsv.py` | 词表加词典出 tsv |
| `anki_deck.py` | 建 note type 与牌组, 导入卡片 |
| `apply_c.py` | 换成英英释义加中文 hint 的卡面, 加 Chinese 字段 |
| `export_defs.py` | 官网 xlsx 转 tsv (内嵌 Python 无 openpyxl, 故先转) |
| `patch_c.py` | 修音标里的西里尔 ә 与残留释义 |
| `verify_c.py` | 验收: 字段, 模板, 抽样卡面 |
| `unsuspend_all.py` | 取消全部暂停 |
| `verify.py` | 旧版验收脚本 |
| `inspect_db.py` | 查 sqlite 结构 |
| `backup/` | 写库前的集合备份 |
