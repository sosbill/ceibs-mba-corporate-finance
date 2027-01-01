# 公司金融 · Corporate Finance

面向中欧国际工商学院（CEIBS）全日制英文 MBA 学习者的公开自学资料。中文讲解，英文读题，按「能解释 → 会计算 → 会质疑假设」学习。

**第一次来**　[从第一章开始](round-1/chapters/M01.md)　·　[14 个模块逐章对照](study/module-map.md)　·　[22 项资料与教材章节](resources/README.md)

**准备考试**　[课程范围与两晚复习安排](study/ceibs.md)　·　[英文关键词与公式](study/glossary.md)　·　[双语计算题](round-2/exercises.md)　·　[英文综合卷 A](study/transfer-exam.md)　·　[英文综合卷 B](study/mock-b.md)

> **课程依据**　[中欧全日制 MBA 课程页](https://www.ceibs.edu/mba/curriculum)明确涉及投资、融资、股东价值和金融市场。每章开头标出对应方向。优先级、知识拆分和题目均为独立编写。尚未取得本届讲义、指定教材及考试通知，不能据此推断必考题或分值。本项目非校方发布。

## 三轮怎么学

每轮 14 章，包含 12 个主干模块和 2 个拓展模块。每章两题，先独立作答，再看解析。案例金额和税率均为教学假设，真实披露另附原始来源。

|教材与入口|学完能做什么|章节字符|认真通读|含练习与复盘|
|---|---|---:|---:|---:|
|[R1 识别决策](round-1/README.md) · [题](round-1/exercises.md) · [解](round-1/answers.md)|说清收钱的人、时间与风险，选择工具|11,742|42–56 分钟|2.2–3.7 小时|
|[R2 独立建模](round-2/README.md) · [题](round-2/exercises.md) · [解](round-2/answers.md)|从英文条件列出增量现金流，算出资本成本和估值|20,954|1.9–3.0 小时|6.2–10.3 小时|
|[R3 推导与迁移](round-3/README.md) · [题](round-3/exercises.md) · [解](round-3/answers.md)|推导结论，检验融资路径与增长假设，给出决策边界|26,342|3.3–5.6 小时|13.4–21.4 小时|

42 篇章节文件合计 **59,038 个字符**，含英文、公式、导航与 Markdown。分章题 84 道，另有两卷共 8 道大题和 1 项结业任务。通读约 5.8–9.6 小时，完整学习约 **22–35 小时**，每日一小时约 22–36 天。[统计口径和逐章时长](study/time.md)

## 从想解决的问题进入

|我想弄懂|直接去看|交卷时要能回答|
|---|---|---|
|赚了钱为什么还借款|[三张表](round-2/chapters/M01.md) · [现金周期](round-2/chapters/M12.md)|哪一天需要最多借款？|
|回报率高的项目为什么会输|[时间价值](round-2/chapters/M02.md) · [NPV 和 IRR](round-2/chapters/M04.md) · [增量流量](round-2/chapters/M05.md)|追加的投入究竟值不值？|
|为什么不能直接用公司利率|[证券定价](round-2/chapters/M03.md) · [CAPM](round-2/chapters/M06.md) · [项目 WACC](round-2/chapters/M07.md)|项目风险和财务杠杆分别是多少？|
|企业价值怎么变成股价|[估值桥接](round-2/chapters/M08.md) · [增长和再投资](round-3/chapters/M08.md)|终值需要多少再投资？|
|借钱、发股和回购改变了什么|[资本结构](round-3/chapters/M09.md) · [融资](round-2/chapters/M10.md) · [分配](round-3/chapters/M11.md)|新增价值归谁，谁在承担成本？|
|想再深入一点|[实物期权](round-3/chapters/M13.md) · [并购换股](round-3/chapters/M14.md)|等待权值多少钱，换股上限在哪？|

## 如何检查自己

- [同一组真实材料连续读三遍](study/cases.md)。从中欧教授的公开研究练习判断证据，再用 Apple 年报区分回购授权与实际支付。
- [通关标准](study/mastery-rubric.md) · [个人进度与错题模板](study/progress.md)。主干每轮建议至少 96/120，各章至少 7/10，关键错误单独复测。
- [综合卷 A 解析](study/transfer-exam-answers.md) · [综合卷 B 解析](study/mock-b-answers.md) · [结业任务](round-3/capstone.md) · [Python 实验](round-3/labs/README.md)。

先修只需百分数、代数和基础三表。第三轮的边际风险推导会用一阶导数。衍生品完整定价、国际税制、租赁准则与高级并购建模超出主干范围。

## 复验与维护

[校勘记录与限制](study/review-report.md) · [模块清单](curriculum.json) · [维护约定](AGENTS.md)。在仓库根目录使用 Python 3.9+ 运行，无第三方依赖。

```bash
python3 scripts/check_curriculum.py .
python3 scripts/check_m01_04.py
python3 scripts/check_m05_08.py
python3 scripts/check_m09_12.py
python3 round-3/labs/finance.py
```

欢迎分享仓库链接。请把个人作业、内部文件和未授权课件保留在本地。
