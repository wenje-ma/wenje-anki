# reading

读书排期: 一张卡是当天要读的一段, 当日程表用而不是背诵卡. 牌组只有两个, 就是两个队列: `读书::精读` 与 `读书::通读`, 卡在牌组里的顺序就是读书顺序, 一本读完的尾巴直接接下一本的开头. 已灌进 Anki 26.9.4 的 `账户 1` 集合, 走 `mdmath` 笔记类型, 共 374 张.

精读只给两本: `ed4dse` 是数学, `Ching` 是建筑, 这两本要逐页看. 其余九本全是技术书, 归宿都是看懂别人写的代码, 一律按通读走, 二十页一张, 不切细.

## 排期口径

| 槽 | 队列顺序 | 教材 | 页码 | 张数 |
| --- | --- | --- | --- | --- |
| 精读 | 1 | `ed4dse\ED4DSE.pdf` | 12–217 | 31 |
| 精读 | 2 | `wenje-mc\ChingFDK-2023.pdf` | 11–472 | 41 |
| 通读 | 1 | `MatthesE-2023.pdf` | 46–410 | 18 |
| 通读 | 2 | `WickhamH-2023.pdf` | 25–734 | 37 |
| 通读 | 3 | `LippmanSB-2013.pdf` | 19–589 | 30 |
| 通读 | 4 | `HorstmannCS-2024.pdf` | 27–1633 | 78 |
| 通读 | 5 | `RobbinsJN-2025.pdf` | 23–858 | 39 |
| 通读 | 6 | `ChaconS-2014.pdf` | 16–498 | 20 |
| 通读 | 7 | `EijkhoutV-2007.pdf` | 22–281 | 36 |
| 通读 | 8 | `BerryK-2026.pdf` | 14–283 | 30 |
| 通读 | 9 | `AvigadJ-2026.pdf` | 5–212 | 14 |

- 页码一律 PDF 阅读器页序, 不是书上印的页. Core Java 的 PDF 是重排本, $1648$ 页对不上纸书 $840$ 页, 按章名定位.
- ED4DSE 与 Ching 是全书读, 页码就是正文范围, 书目与索引不算.
- 技术书按 `wenje-codes\toturial` 各目录 README 的强度排: ● 与 ○ 都进通读队列, 二十页一张, 章内切分; `-` 的不排 (cpp 的 17–19 章与附录, py 的项目三部分, r 的 8/20–22/24/29 章, Berry 的 §26 Letters, Eijkhout 的 §37 原语表与 §38 字符表, git 的 4/9 章与附录, html 的 1/25–27 章与附录, java 的 2/12 章与附录).
- 段长由槽定: 精读 12–15 页一张 (ED4DSE 按四段等比切), 通读 20 页一张; 两个槽各发 1 张/天, 每天约 32 页. 精读的书一本一本走, 通读的书与精读并走, 这条并发的上限就是两个牌组.
- 队列顺序: 精读 ED4DSE (唯一在课且有 31 天期限的一本) → Ching; 通读 py → r → cpp → java → html → git → LaTeX → lean, 先读当下要用的, 数学用途最窄的 lean 垫底.

## 换书与改队列

顺序写在 `build_reading.py` 的 `queue` 字典里, 是卡在牌组里的排列顺序; 改完重跑 build 与 anki_reading 两步即可, 牌组不用新建, 卡面不用改.

```
D:\Python314\python.exe D:\wenje-ma\wenje-anki\reading\build_reading.py
```

- 卡面里带书名 (`**C++ Primer** · pp.41–54`), 所以同一牌组里换书不用换牌组名, 翻到卡就知道在读哪本.

## 卡面

正面只有四行: 书 · 页 · 强度, 章名, 起读锚点, 止读锚点. **不写"第 N 段"**: 段号要人自己数, 数与页对不上就找不回来, 改成页号加原文首句.

```
**C++ Primer** · pp.19–39 · ●

1 Getting Started

起 p.19 "Each chapter concludes with a summary, followed by a glossary of defined..."

止 p.40 "executed zero or more times, depending on the truth value of the..." 之前
```

- 锚点从 PDF 文本层取: 起始页的第一行正文, 与结束页下一页的第一行正文. 页眉, 页码, 图注, 少词的标题行一律滤掉 (`Book.body`), 所以 `起` 那句一定是正文; 小型大写的页眉 (`IN t HIS CH aPtEr`) 也滤掉.
- `止` 是下一张卡的起点, 读到那句话就停, 不用数页数, 也不存在"读半页"的歧义.
- 背面是同一段的页范围与章名, 加上本段覆盖的小节 (`本段小节: 2.2.2 ..., 2.2.3 ...`, 取不到就省), 并附 `读完能认出` (抄 `toturial` 章页表最后一列), 末尾一句操作提示.
- ED4DSE 的卡背面带 `第 N 天 / 共 31 天`: 只有它有完成期限, 三十一天走完就是日程表, 其余十本不写天数. 卡面不带日历日期, 否则改队列或停几天后日期全是假的.
- 卡面是 HTML 字段, 裸 `<`/`>` 写成 `&lt;`/`&gt;`; 锚点里的 `$` 写成 `\$`, 免得 KaTeX 吃掉后文. 全角引号与省略号在生成时降半角.

## 重建

洗表用系统 Python, 必须在别的目录跑 (在 `D:\Anki` 下会被同目录 `python313.dll` 劫持, `sqlite3` 直接 ImportError). 依赖 `pypdf`:

```
D:\Python314\python.exe D:\wenje-ma\wenje-anki\reading\build_reading.py
```

`build_reading.py` 读 `toturial` 八个子目录的章页表, 加脚本顶部 ED4DSE 与 Ching 两段常量 (这两本没有章页表 README), 再按十一本 PDF 抽锚点. 改强度, 页码范围或队列顺序就改这里, 重跑一次, 表跟着变.

灌卡要在 `D:\Anki` 下用内嵌 python313 启动, 同一段 `Add-Type` 声明见 STYLE.md §5:

```
Set-Location D:\Anki
Py_Main(2, @('python', 'D:\wenje-ma\wenje-anki\reading\anki_reading.py'))
```

`anki_reading.py` 是整个 `读书::` 子树的重建: 删掉现有读书牌组与卡, 按 tsv 的顺序新建两个牌组灌进去, 牌组挂 `读书` 预设 (新卡 1 张/天). 旧卡进过复习就原样退出, 要重建得加 `--force`, 因为重建会丢掉学习进度. 改卡面之前先备份集合:

```
Copy-Item "$env:APPDATA\Anki2\账户 1\collection.anki2" "$env:APPDATA\Anki2\账户 1\backups\collection-before-rebuild.anki2"
```

反向那条路: 在 Anki 里改过卡面, 或要批量删改之前, 先把库回写进文件, 再在回写后的文件上动手, 不要拿旧文件去覆盖库.

```
Set-Location D:\Anki
Py_Main(2, @('python', 'D:\wenje-ma\wenje-anki\reading\dump_reading.py'))
```

`dump_reading.py` 只读集合, 按牌组名与 note id 排序重写 `reading.tsv`. tsv 是快照, 不是镜像: 两个方向都得跑脚本, Anki 与文件之间没有实时同步, 也没有 watcher. 字段里的换行写成 `\n`, 反斜杠写成 `\\`, 导入导出两头都按这个口径转义.

## 文件

| 文件 | 用途 |
| --- | --- |
| `reading.tsv` | 全部卡: 正面, 背面, 标签, 牌组名 |
| `build_reading.py` | 由章页表与两段常量洗出 `reading.tsv`, 顺带抽起止锚点 |
| `anki_reading.py` | 按 tsv 整批重建 `读书::精读` 与 `读书::通读` 两个牌组 |
| `dump_reading.py` | 从集合回写 tsv |