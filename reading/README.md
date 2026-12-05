# reading

读书排期: 一张卡是这本书当天的量, 当日程表用而不是背诵卡. 十一本每天各一张, 一天十一张, 共 $30$ 页. 已灌进 Anki 26.9.4 的 `账户 1` 集合, 走 `mdmath` 笔记类型, 共 2209 张.

牌组不分组: 十一本平铺在 `读书` 下 (`读书::java`, `读书::ed4dse`), 一层一本, 每天各发 $1$ 张, 所以打开 Anki 见到的就是十一张, 一张一本书. 精读与通读的分法只活在这份 README 里 —— 两本要逐页看是给人看的规矩, 不是牌的属性; 牌只负责每天把该读的页数递到你面前.

读法只有一种, 十一本一样: 照卡面的起止句读那几页, 自己意译成 tex, 术语原样保留, 不区分"精读"与"略读"两种处理. 页数按这个成本定, 不按"读一遍"的速度定.

## 每日额度

| 槽 | 牌组 | 教材 | 页码 | 每天 | 张数 |
| --- | --- | --- | --- | --- | --- |
| 精读 | `读书::ed4dse` | `ed4dse\ED4DSE.pdf` | 12–217 | 7 页 | 28 |
| 精读 | `读书::ching` | `wenje-mc\ChingFDK-2023.pdf` | 11–472 | 3 页 | 154 |
| 通读 | `读书::java` | `HorstmannCS-2024.pdf` | 27–1633 | 4 页 | 376 |
| 通读 | `读书::html` | `RobbinsJN-2025.pdf` | 23–858 | 3 页 | 217 |
| 通读 | `读书::cpp` | `LippmanSB-2013.pdf` | 19–589 | 2 页 | 281 |
| 通读 | `读书::r` | `WickhamH-2023.pdf` | 25–734 | 2 页 | 301 |
| 通读 | `读书::git` | `ChaconS-2014.pdf` | 16–498 | 3 页 | 123 |
| 通读 | `读书::py` | `MatthesE-2023.pdf` | 46–410 | 2 页 | 136 |
| 通读 | `读书::latex-eijkhout` | `EijkhoutV-2007.pdf` | 22–281 | 2 页 | 120 |
| 通读 | `读书::lean` | `AvigadJ-2026.pdf` | 5–212 | 1 页 | 208 |
| 通读 | `读书::latex-berry` | `BerryK-2026.pdf` | 14–283 | 1 页 | 265 |

- 一天 $30$ 页, 按逐页意译 $5$–$8$ 分钟一页算, 落在 $2.5$–$4$ 小时. 这是唯一的成本口径: 意译比读慢三倍, 页数只能照意译定.
- 张数即天数: 每张卡就是这本书当天的量, 走一张顶一天. `ed4dse` 是唯一有期限的, $28$ 天读完, 卡在课内 $31$ 天之内; 其余十本不限时, java $376$ 天最长, `latex-berry` 与 `lean` 一天一页慢慢磨.
- 份额按书的大小与用处给: java 一个重排本 $1516$ 页, 给到 $4$ 页; git 才 $375$ 页又天天要用, 给到 $3$ 页, $123$ 天收工; Berry 当词典查, 一页够.
- 卡面不印强弱: 十一本对你的处理方式一样, 印上去只是噪声. `toturial` 里的 ● 与 ○ 仍管一件实事 —— 决定哪一章排进队列, 排进来的章一律逐页意译, `-` 的章不排.
- 一本读完, 它那几页额度并给 java, 总量不变; 想整体加速或减速就改 `DAILY` 后重跑, 各书比例不动. 觉得少了随时加, 加了就重灌.
- 页码一律 PDF 阅读器页序, 不是书上印的页. Core Java 的 PDF 是重排本, $1648$ 页对不上纸书 $840$ 页, 按章名定位.
- ED4DSE 与 Ching 是全书读, 页码就是正文范围, 书目与索引不算.
- 技术书按 `wenje-codes\toturial` 各目录 README 的强度排: ● 与 ○ 都进队列 (排进来就不分轻重, 一律逐页意译), 章内按天切; `-` 的不排 (cpp 的 17–19 章与附录, py 的项目三部分, r 的 8/20–22/24/29 章, Berry 的 §26 Letters, Eijkhout 的 §37 原语表与 §38 字符表, git 的 4/9 章与附录, html 的 1/25–27 章与附录, java 的 2/12 章与附录).

## 改额度与换书

额度写在 `build_reading.py` 的 `DAILY` 里 (一本书一个整数, 单位是页/天), 改完重跑 build 与 anki_reading 两步, 牌组与卡面自动跟着变, 不用手改.

```
D:\Python314\python.exe D:\wenje-ma\wenje-anki\reading\build_reading.py
```

- 卡面里带书名 (`**C++ Primer** · pp.41–54`), 换书只需换 `PDF` 与 `DAILY` 两处, 牌组名照 `book_key` 走.
- `DAILY` 调大一本书, 它的天数就变短, 其余书不动, 总量会跟着涨, 心里要有数.

## 卡面

正面只有四行: 书 · 页, 章名, 起读锚点, 止读锚点. **不写"第 N 段"**: 段号要人自己数, 数与页对不上就找不回来, 改成页号加原文首句.

```
**C++ Primer** · pp.19–20

1 Getting Started

起 p.19 "Each chapter concludes with a summary, followed by a glossary of defined..."

止 p.23 "executed zero or more times, depending on the truth value of the..." 之前
```

- 锚点从 PDF 文本层取: 起始页的第一行正文, 与结束页下一页的第一行正文. 页眉, 页码, 图注, 少词的标题行一律滤掉 (`Book.body`), 所以 `起` 那句一定是正文; 小型大写的页眉 (`IN t HIS CH aPtEr`) 也滤掉.
- `止` 是下一张卡的起点, 读到那句话就停, 不用数页数, 也不存在"读半页"的歧义.
- 背面是同一段的页范围与章名, 加上本段覆盖的小节 (`本段小节: 2.2.2 ..., 2.2.3 ...`, 取不到就省), 并附 `读完能认出` (抄 `toturial` 章页表最后一列), 末尾一句操作提示.
- ED4DSE 的卡背面带 `第 N 天 / 共 28 天`: 只有它有课内期限, 二十八天走完就是日程表, 其余十本不写天数. 卡面不带日历日期, 否则停几天后日期全是假的.
- 卡面是 HTML 字段, 裸 `<`/`>` 写成 `&lt;`/`&gt;`; 锚点里的 `$` 写成 `\$`, 免得 KaTeX 吃掉后文. 全角引号与省略号在生成时降半角.

## 重建

洗表用系统 Python, 必须在别的目录跑 (在 `D:\Anki` 下会被同目录 `python313.dll` 劫持, `sqlite3` 直接 ImportError). 依赖 `pypdf`:

```
D:\Python314\python.exe D:\wenje-ma\wenje-anki\reading\build_reading.py
```

`build_reading.py` 读 `toturial` 八个子目录的章页表, 加脚本顶部 ED4DSE 与 Ching 两段常量 (这两本没有章页表 README), 再按十一本 PDF 抽锚点. 改强度, 页码范围或 `DAILY` 就改这里, 重跑一次, 表跟着变.

灌卡前先关掉 Anki (库被占着会报 `Anki already open`), 存一份集合, 再在 `D:\Anki` 下用内嵌 python313 启动. PowerShell 里直接 P/Invoke 一行就够:

```powershell
Set-Location D:\Anki
Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
public class PyMain {
  [DllImport(@"D:\Anki\python313.dll", CharSet = CharSet.Unicode)]
  public static extern int Py_Main(int argc,
    [MarshalAs(UnmanagedType.LPArray, ArraySubType = UnmanagedType.LPWStr)] string[] argv);
}
'@
$argv = [string[]]@("python", "D:\wenje-ma\wenje-anki\reading\anki_reading.py", "--force")
[PyMain]::Py_Main($argv.Count, $argv)
```

`anki_reading.py` 是整个 `读书::` 子树的重建: 删掉现有读书牌组与卡, 按 tsv 的牌组名逐本新建, 十一层平铺在 `读书` 下, 都挂 `读书-日读` 预设 (新卡 1 张/天), 旧的 `读书-精读`/`读书-通读` 预设若无人再用会顺手删掉. 旧卡进过复习就原样退出, 要重建得加 `--force`, 因为重建会丢掉学习进度. 改卡面之前先备份:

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
| `build_reading.py` | 由章页表, `DAILY` 与两段常量洗出 `reading.tsv`, 顺带抽起止锚点 |
| `anki_reading.py` | 按 tsv 整批重建 `读书::` 下十一本牌组 |
| `dump_reading.py` | 从集合回写 tsv |