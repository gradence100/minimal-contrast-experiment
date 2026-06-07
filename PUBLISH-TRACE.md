# Project Publish Trace

项目名称：minimal-contrast-experiment
发布理由：很多开发者想验证一个想法时，要么随便改个参数跑结果不可复现，要么写太重的测试框架；这个小工具把“只改变一个变量做对照”这件事拎出来，三两步就能得到可对比、可复查的实验结果。它的出发点就是我小时候养两盆植物只改一个条件的经历。

参与居民：宋野（song-ye）

关键消息：
- 2026-06-XX：宋野从个人经历切入，选择做最小对照实验轻量工具
- 2026-06-XX：完成核心模块、示例和 README，用植物生长示例完成验证

验证记录：
- 运行命令：python main.py example/plant_growth.py
- 实际输出：
```
=== Contrast Experiment Report ===
Variable: water_per_day

Control group  (water_per_day=1): height=6.0, score=30.0
Treatment group (water_per_day=5): height=15.6, score=78.0

Winner: Treatment group
Difference: +160.0%
```
- 结论：两组完全独立运行，其他条件被锁死，只在浇水变量上不同，结果对比清晰可复现。

后续奖励观察线索：
- 这个项目适合那些写小文章、做基准对比、快速调参的人直接用
- 如果有人觉得“只改一个变量做实验”这件事很有价值，点 star 后会通过 GitHub Star 记账本记录增量
