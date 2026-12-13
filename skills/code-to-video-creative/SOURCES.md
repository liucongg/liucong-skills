# 从哪儿得到的灵感

这里是给想继续追到作者那里去的人看的。有关做法的叙述可以在原帖、设计记录或仓库中对照。开放问题和示例委托由本项目撰写，都是新的写作示例。外部作品只作阅读入口，未把它们的模板、代码、画面、字库或音轨打包进来。

## 从写法找到出处

| 本包文件 | 来历和用途 |
| --- | --- |
| [六种口气](templates/prompt.md) · [“正在输入…”](templates/directions.md) | 本项目另写的需求示例。对照花叔公开的原始委托和改片反馈。交互方向另参考 Nicky Case 的创作笔记。 |
| [17 个灵感问题](templates/inspiration.md) | 每例末尾直接链接作者、作品或馆藏。问题和文案均为本项目另写。 |
| [四种委托](examples/briefs.md) · [机械表](examples/watch-sketchbook.md) | 采样、词元和织锦根据本项目实际题材重新整理，夏天为虚构例子。机械表沿用本项目旧稿，本次核对了 Bartosz 的长文。均不作为原始输入记录。 |
| [叙事](templates/patterns.md) · [形式](references/forms.md) · [画风](references/art-direction.md) | 本项目整理的观察方法。画风一页对读花叔的跨场景笔记与 xikhar 的纸艺画廊。 |
| [作者怎么改](references/cases.md) · [作品索引](references/study.md) | 观察与新写的委托分列。文内保留作者页、源文件和对应段落。 |
| [创意骰子](scripts/dice.py) · [本地检查](scripts/check_prompt.py) | 本项目的可选工具。骰子离线读取本包的问法，检查器只读标准输入。 |

## 作者原帖、设计记录和代码

下面的源码链接尽量定位到阅读时的版本。示例中的对白和剧情由项目另写。查阅具体段落，可直接翻[作者记录](references/cases.md)。

- **花叔 / alchaincyf**　[同一场景的风格对照](https://github.com/alchaincyf/huashu-art-motion/blob/ca7faa69ef7fd4e811a097ed4363d04810767157/README.zh-CN.md#L76-L82) · [跨场景提炼](https://github.com/alchaincyf/huashu-art-motion/blob/ca7faa69ef7fd4e811a097ed4363d04810767157/references/15-%E8%B7%A8%E5%9C%BA%E6%99%AF%E9%A3%8E%E6%A0%BC%E6%8F%90%E7%82%BC.md#L5-L26) · [样片原始需求与后续修改](https://github.com/alchaincyf/huashu-motion/blob/eae3d7ff7195b03eba2c386e9c5f163696abc28e/README.zh-CN.md#L80-L150) · [第三方材料说明](https://github.com/alchaincyf/huashu-motion/blob/main/THIRD_PARTY.md)。
- **acking-you**　[atelier 仓库](https://github.com/acking-you/atelier) · [《不重逢》旧版与新版](https://github.com/acking-you/atelier/blob/9a8306f7fdbb72f6f8a83ed63af288afba8afa80/bo/DESIGN.md#L12-L20) · [相册封面](https://github.com/acking-you/atelier/blob/9a8306f7fdbb72f6f8a83ed63af288afba8afa80/bo/DESIGN.md#L191-L200) · [粉笔分镜](https://github.com/acking-you/atelier/blob/9a8306f7fdbb72f6f8a83ed63af288afba8afa80/hx/STORYBOARD.md#L9-L53)。
- **xikhar**　[Papercraft 仓库](https://github.com/xikhar/papercraft) · [作者方法](https://github.com/xikhar/papercraft/blob/main/skills/papercraft/SKILL.md) · [不同世界共用什么](https://github.com/xikhar/papercraft/blob/30e9aaff8aa244e2237f3ea8921952dcd2e8cda8/skills/papercraft/references/gallery.md#L199-L214)。
- **Nicky Case**　[Explorable Explanations](https://blog.ncase.me/explorable-explanations/) · [The Evolution of Trust](https://ncase.me/trust/) · [第一局选择与结果的代码](https://github.com/ncase/trust/blob/6ec45d73befdb922bd40654dd1c1c903a953562f/js/slides/1_Slides_OneOff.js#L37-L115)。
- **Amit Patel / Red Blob Games**　[A* 的制作笔记](https://www.redblobgames.com/pathfinding/a-star/making-of.html) · [成品教程](https://www.redblobgames.com/pathfinding/a-star/introduction.html)。
- **Bartosz Ciechanowski**　[Mechanical Watch](https://ciechanow.ski/mechanical-watch/) 的 Gears、Escapement 两节。
- **neondragony**　[短片原帖](https://www.reddit.com/r/ClaudeAI/comments/1xt3m47/fable_52_maxed_its_usage_to_make_this_video/)。作者在回复中描述了看片经过，详细复盘由作者标明是模型生成的总结。
- **chrisBhappy**　[如何把动作落在音乐上](https://www.reddit.com/r/ClaudeCode/comments/1xdnlm3/opus_55_animated_this_music_video_frame_by_frame/)。记下关键时刻和处理两点之间的动作是两项不同的工作。
- **Dependent-Dish3384**　[Hovercast Events 发布片制作复盘](https://www.reddit.com/r/ClaudeAI/comments/1wvw1il/ive_worked_in_video_for_20_years_claude_made_us_a/)。看看哪些素材一开始就有，哪些反馈要等成片出来才会有。
- **Grant Sanderson / 3Blue1Brown**　[生成课程](https://www.3blue1brown.com/lessons/gpt/) · [注意力课程](https://www.3blue1brown.com/lessons/attention/) · [生成示例源码](https://github.com/3b1b/videos/blob/31f8ffe785e860477a6051fde983c02c7d165bc2/_2024/transformers/generation.py#L209-L325)。只讨论原理和可视化选择。
- **MoMA**　[Henri Matisse: The Cut-Outs](https://www.moma.org/interactives/exhibitions/2014/matisse/the-cut-outs.html)。看剪纸的摆放怎样保留试错空间。

## 想看能运行的示例

这些链接供进一步探索。想研究代码时直接读作者示例即可，不必把实现工具写入自己的委托。

| 示例 | 可以观察什么 |
| --- | --- |
| Remotion [Code Hike](https://www.remotion.dev/templates/code-hike) · [Audiogram](https://www.remotion.dev/templates/audiogram) | 同一位置的前后变化、声音与字幕。使用前查看[项目许可说明](https://www.remotion.dev/pricing)。 |
| Matt Perry / Motion [共享布局](https://motion.dev/examples/js-shared-layout-animation) · [拖动与路径](https://motion.dev/examples/js-use-transform) | 选中标记和操作反馈如何保持连续。 |
| p5.js 社区 [Connected Particles](https://p5js.org/examples/Classes-And-Objects-Connected-Particles/) · [Flocking](https://p5js.org/examples/Classes-And-Objects-Flocking/) | 局部如何产生整体。页面分别列出 Caleb Foss、Darren Kessner 的修订贡献。示例页标有 CC BY-NC-SA 4.0，注意其中的非商业限制。 |
| heejin_park / [Manim Community](https://docs.manim.community/en/stable/examples.html) | 在页面搜索 SineCurveUnitCircle，对照两种图如何共用一个变化量。 |
| three.js [Clipping stencil](https://threejs.org/examples/webgl_clipping_stencil.html) · Liam Brummitt / [Matter.js 堆叠示例](https://github.com/liabru/matter-js/blob/master/examples/stack.js) | 一个看截面，一个看接触和支撑。 |

## 早期调研留下的原帖地址

以下四条地址保留作早期调研记录，发布前复核时未能读取原帖正文。上面的做法说明以可查阅的作者仓库和制作记录为依据。

[粉笔短片 · 什么也不懂的人](https://www.xiaohongshu.com/explore/6afc5cc20000000023013366) · [蜂鸟视角 · DanielZambrini](https://x.com/DanielZambrini/status/2124583559256313944) · [Paper Odyssey · xikhar](https://x.com/xikhar/status/2129317488941048166) · [纸团 · 人造物与日常](https://www.xiaohongshu.com/explore/6ab3dc64000000000202aea9)

## 关于复用

项目自己的文字和工具随包附有 [LICENSE](LICENSE)。文中链接指向各自作者的作品。在自己的作品里采用第三方代码、模板或素材之前，按对应文件、作者和素材的许可确认用途及署名。可以公开阅读与可以重新分发是两件事。
