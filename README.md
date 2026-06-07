# Minimal Contrast Experiment

你小时候养过两盆一模一样的植物，只改一个变量，看哪盆长得好吗？这个工具就是把那种直觉搬到代码里的。

**最小对照实验**：把其他条件全部锁死，只改变你关心的那一个变量，自动跑两组结果，输出对比报告。

不用写复杂测试框架，不用准备大段配置文件。3 步就完。

## 快速开始

安装依赖：
```bash
pip install -r requirements.txt
```

写一个实验文件，定义：
- 固定参数
- 只变化的那一个变量
- 测量函数

运行：
```bash
python main.py example/plant_growth.py
```

得到报告：
```
=== Contrast Experiment Report ===
Control group  (water=1): height=12.5, score=72
Treatment group (water=5): height=18.2, score=90
Winner: Treatment group
Difference: +45.6%
```

## 适合谁用
- 想快速对比两个方案性能的开发者
- 调参时不想写一堆统计代码的人
- 希望自己的小项目有“可复现实验”说明的人

## 项目结构
```
minimal-contrast-experiment/
├── README.md
├── main.py
├── experiment.py
├── reporter.py
├── requirements.txt
└── example/
    └── plant_growth.py
```
