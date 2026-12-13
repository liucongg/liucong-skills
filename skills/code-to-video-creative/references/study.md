# 为一个具体问题找参考

先想自己卡在哪里，再选一个参照。打开项目页时留意它展示的是动画、制作拆解、插图还是教程。看不见运动时，只讨论图面。借用解决问题的方法，字体、图形、代码与音频要有自己的来源。链接供研究，不要把整张书单塞进提示词。

## 小东西缩小后怎么还像真的

- [TH3M · Monumental Stories In Miniature，客户 The Royal Mint](https://th3m.com/royal-mint) 看硬币的静帧和制作分解。斜着看外沿的齿、边缘内侧的一圈亮面，以及币面和底面的明暗差。挡住花纹试试，若只剩一个平圆，先处理厚度。
- [Crumb · Lucky Break 概念片](https://crumb.tv/work/crumb-lucky-break/) 看冲浪与硬币浪的制作对照。跟一枚正在掉下来的硬币，再看浪底已经安定的币群。想一想哪部分必须动，哪部分只要托住主体。
- [SomeOne × The Mill · Unzer](https://www.someoneinlondon.com/projects/unzer) 看红色圆片怎样靠侧面、亮边和遮挡分出前后。小图里轮廓往往比花纹有用。
- [Lee Miller · Trade Republic](https://www.a-leemiller.com/portfolio/trade-republic-motion-design) 看利率示例的设计图。遮住数字周边的标注，还能分清各家利率与对应机构吗？这是核对比较单位的办法。

## 怎样让人看见变化的原因

- [3Blue1Brown · GPT](https://www.3blue1brown.com/lessons/gpt/) 读例句和候选词的图，把抽取前的候选与抽取后的句子连起来。模型中的词元可能只是一个字的一部分，简化分块需要让读者知道是示意。
- [3Blue1Brown · Attention](https://www.3blue1brown.com/lessons/attention/) 比较 mole 在不同上下文中的含义。先有观众能感到的歧义，再需要解释上下文怎样帮忙。仅仅画出几条线很难展示后果。
- [Jorge Lega · Sand to Silicon](https://www.lega.tv/projects/sand-to-silicon) 客户 Intel，制作 PGP，美术指导和 3D 负责人 Jorge Lega，动态设计 Alain Lores、Steven Guas。观察工序图中哪一层材料一直能认出来，哪些层逐步改变。再对照 [SUMCO 工序图](https://www.sumcosi.com/english/products/process/) 核实拉晶、切片与抛光。后者是工艺资料，可用来纠正画面中的动作。
- [Neil Halloran · The Fallen of World War II](https://www.neilfilms.com/ww2/) 留意叙事和可停下来探索的数据图各自解决什么问题。碰到观众想自己算的数，可以把这一段变成可以试、可以重来的交互。

## 直接看代码做的视频

- [3Blue1Brown 的文字生成动画源码](https://github.com/3b1b/videos/blob/31f8ffe785e860477a6051fde983c02c7d165bc2/_2024/transformers/generation.py#L209-L325) 把候选词的概率对应到条形宽度，抽样时沿用同一组条形的宽度。画面最有用的地方是机会大小和最终落点用同一个参照。迁移到新题时可以改成票数、材料份数或面积，但单位别变。
- [注意力动画源码](https://github.com/3b1b/videos/blob/31f8ffe785e860477a6051fde983c02c7d165bc2/_2024/transformers/attention.py) 与 [词元和嵌入动画源码](https://github.com/3b1b/videos/blob/31f8ffe785e860477a6051fde983c02c7d165bc2/_2024/transformers/embedding.py) 把几个概念分别处理。对短片来说，先问观众是否真要学这几个概念。如果只讲续写结果有多种可能，连线、坐标和矩阵大多可以省去。

## 怎样换场还让人跟得上

- [Ordinary Folk · School of Motion Manifesto](https://www.ordinaryfolk.co/project/school-of-motion-manifesto) 看短预览与过程片段。追踪黄球、台阶和滑行人物在前后画面的运动方向。前一幅怎样为后一幅建立期待？
- [字由 · 汉字动起来更撩人！](https://www.hellofont.cn/article/229342) 安晴的姐姐整理，作品来自陈俊贤、行行珂。看汉字动态作品中部件与字义的联系。换一个字也完全说得通的表演，通常还没用到这个字最独特的地方。

最后把借鉴写成一句可以验收的体验。例如“拿走所有解释，我还能指出从硅棒上取下来的那片圆片”。不要复刻品牌画面、素材或整段镜头。
