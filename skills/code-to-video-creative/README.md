# code-to-video-creative

把想法写成编程模型拿到就能做的动画提示词。也可以只聊一个创意、看看画风，或改一句让人没看懂的字幕。

[按问题找灵感](references/study.md)　·　[17 个常见方向](templates/inspiration.md)　·　[16 个小众做法](references/atlas.md)　·　[作品与出处](SOURCES.md)　·　[直接读提示词](examples/briefs.md)

## “给一家要搬走的书店拍条片子。”

从折纸工作室的试折记录里，能想到一个玩笑。

> 书店要搬家。想把店里那几排书架做成一张可以折起来的纸。卷尺一收，整家店刚好折成一本书，能塞进老板外套的大口袋。

再看一个做手工拼贴的人。他拍每一张纸的时候，也留下了窗外太阳走过的痕迹。书店又有了另一种拍法。

> 早上，橱窗在书脊上投下一块方方的亮光。太阳慢慢移过去，照到了书后面的墙。想让人看着这块光走完一天，才意识到最后一车书也搬走了。

两个故事都是本项目新写的。第一条从[美术指导 Papersmith 的折纸实验](https://papersmith.co/special-k)得到灵感，第二条来自[Ignacio Osorio 的拼贴制作记录](https://ignacioosorio.work/geometrip/)。看[完整对读](references/cases.md)，还可以把同一个问题带去看钟表、机械乐器和交互作品。

## 可以直接这样问

| 手里有什么 | 试着说一句 | 翻哪一页 |
| --- | --- | --- |
| 一个词 | “想拍‘正在输入…’，帮我想几种完全不同的讲法。” | [情书、喜剧、互动和三个点](templates/directions.md) |
| 一件产品 | “这个相册会找出连拍，留哪张我自己挑。帮我想条好玩的功能演示，只给提示词。” | [六种写法](templates/prompt.md) |
| 一张图 | “我喜欢这张海报的纸感。只看用光，字和版式已经定了。” | [只谈画风](references/art-direction.md) |
| 一支片子 | “转盘只转了一次，为什么整句回答都出来了？只改这两句字幕。” | [讲清那一步](references/understanding.md) |
| 一个原理 | “机械表上紧发条，指针怎么没一下跑到头？” | [机械表长例](examples/watch-sketchbook.md) |

## 换条路逛逛

| 从哪里开始 | 去看什么 |
| --- | --- |
| 一句话读出不同的语气 | [听声音怎样改变字距](references/atlas.md#19-同样两个字能听出谁在犹豫吗) · [让字里的空白掉下来](references/atlas.md#21-挪走实心的部分还剩什么) |
| 同样是深浅变化 | [缂丝接色](references/atlas.md#22-明明没有落笔为什么像一幅画) · [针幕投影](references/atlas.md#23-黑白之间能藏下多深的空间) · [减版刻印](references/atlas.md#25-同一刀能让人出现也能让人消失吗) |
| 怎样让人感觉到时间 | [狭缝扫描](templates/inspiration.md#17-怎么把刚才那一刻留在现在) · [刺绣走马盘](references/atlas.md#30-停下来为什么反倒看见了全部动作) · [机械复调](references/atlas.md#31-几种节奏什么时候碰巧一起停) |
| 动起来才讲得清的事 | [调色板循环](templates/inspiration.md#08-不挪动轮廓也能看出水在流吗) · [生成雕塑](references/atlas.md#28-一点很小的差别能长出什么) · [把选择交给观众](references/atlas.md#29-选了一次怎么有两种结果) |

每一例都有能直接查阅的一手出处。想知道是谁做的、在哪一段、哪些是我们的联想，打开[作品目录](SOURCES.md)。整理给制作方时，只留下这次委托需要的内容。

## 安装和使用

将整个 `code-to-video-creative` 文件夹复制或链接到所用 Agent 的 Skills 目录，保留示例、参考和脚本的相对路径。可以直接对 Agent 说上面的任意一句，或在支持的工具里用 `$code-to-video-creative` 指定。这个 Skill 负责创意和提示词，制作与发布由你另行安排。

不安装也能按上面的链接阅读。两个可选脚本在本目录内运行，使用 Python 3.7 或更新版本，无需安装第三方库，不联网。

```sh
python3 scripts/dice.py list
python3 scripts/dice.py find 针幕 --full
python3 scripts/dice.py roll --collection atlas --full
python3 scripts/check_prompt.py < brief.txt
```

`list` 和 `roll` 默认读原有的 17 个方向。加 `--collection atlas` 只翻 16 个小众例子，`--collection all` 看全部。按编号、作者、技法或关键词 `find` 默认查两本目录。加 `--full` 看试写、原作笔记和直链。

默认不记历史。需要时将环境变量 `CTV_HISTORY` 指向允许写入的本地记录文件，执行 `python3 scripts/dice.py log --id 23`。下次随机抽取时优先展示最近十二条记录以外的例子。

v3 重写了 `01` 至 `17` 号条目。沿用旧历史文件时，抽取脚本会按新版编号跳过条目。想从头记录时，可以给 `CTV_HISTORY` 指定一个新文件。

`check_prompt.py` 只读标准输入。它提示路径、链接和等待确认的语句。时长与工具默认只提醒，可加 `--allow-specs` 略过，或用 `--strict-specs` 将这类提醒列为待处理项。

[写作入口](SKILL.md) · [配乐](references/music.md) · [音效](references/sfx.md) · [人声](references/voiceover.md) · [实现](references/frameworks.md) · [本项目 MIT 许可](LICENSE)

第三方作品和素材的权利归原权利人。包内提供出处和原创写作示例。
