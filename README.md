# 公司金融 · Corporate Finance

面向中欧国际工商学院（CEIBS）全日制英文 MBA 学习者的公开自学资料。中文讲解，英文读题，按「能解释 → 会计算 → 会质疑假设」学习。

## 直接阅读

**[第一轮 · 识别决策](round-1/README.md)**　 ·　 **[第二轮 · 独立建模](round-2/README.md)**　 ·　 **[第三轮 · 推导与迁移](round-3/README.md)**

每轮 14 章在同一页。顺读时直接往下滚动，选读时用页首快速目录。章末可返回目录、做题或跳到下一轮的同一章。

**系统学习**　[从第一章开始](round-1/README.md#m01-股东价值与三张表)　·　[14 个模块逐章对照](study/module-map.md)　·　[22 项资料与教材章节](resources/README.md)

**准备考试**　[课程范围与两晚复习安排](study/ceibs.md)　·　[英文关键词与公式](study/glossary.md)　·　[双语计算题](round-2/exercises.md)　·　[英文综合卷 A](study/transfer-exam.md)　·　[英文综合卷 B](study/mock-b.md)

> **课程依据**　[中欧全日制 MBA 课程页](https://www.ceibs.edu/mba/curriculum)明确涉及投资、融资、股东价值和金融市场。每章开头标出对应方向。优先级、知识拆分和题目均为独立编写。尚未取得本届讲义、指定教材及考试通知，不能据此推断必考题或分值。本项目非校方发布。

## 三轮怎么学

每轮 14 章，包含 12 个主干模块和 2 个拓展模块。每章两题，先独立作答，再看解析。案例金额和税率均为教学假设，真实披露另附原始来源。

|教材与入口|学完能做什么|讲义字符|认真通读|含练习与复盘|
|---|---|---:|---:|---:|
|[R1 识别决策](round-1/README.md) · [题](round-1/exercises.md) · [解](round-1/answers.md)|说清收钱的人、时间与风险，选择工具|12,601|36–53 分钟|2.1–3.6 小时|
|[R2 独立建模](round-2/README.md) · [题](round-2/exercises.md) · [解](round-2/answers.md)|从英文条件列出增量现金流，算出资本成本和估值|22,485|1.9–3.1 小时|6.2–10.4 小时|
|[R3 推导与迁移](round-3/README.md) · [题](round-3/exercises.md) · [解](round-3/answers.md)|推导结论，检验融资路径与增长假设，给出决策边界|27,626|3.3–5.8 小时|13.4–21.5 小时|

三篇讲义共 **62,712 个字符**，含英文、公式、导航与 Markdown。保留 84 道分章题、两套英文综合卷和 1 项结业任务。讲义通读约 5.8–9.8 小时，含练习和复测约 **21.8–35.5 小时**。每天一小时约 22–36 天。[逐章统计](study/time.md)

## 从想解决的问题进入

|我想弄懂|直接去看|交卷时要能回答|
|---|---|---|
|赚了钱为什么还借款|[三张表](round-2/README.md#m01-股东价值与三张表) · [现金周期](round-2/README.md#m12-营运资本管理)|哪一天需要最多借款？|
|回报率高的项目为什么会输|[时间价值](round-2/README.md#m02-时间价值与利率) · [NPV 和 IRR](round-2/README.md#m04-投资决策规则) · [增量流量](round-2/README.md#m05-增量现金流)|追加的投入究竟值不值？|
|为什么不能直接用公司利率|[证券定价](round-2/README.md#m03-债券与股票定价) · [CAPM](round-2/README.md#m06-组合风险与capm) · [项目 WACC](round-2/README.md#m07-项目资本成本与wacc)|项目风险和财务杠杆分别是多少？|
|企业价值怎么变成股价|[估值桥接](round-2/README.md#m08-企业估值与终值) · [增长和再投资](round-3/README.md#m08-企业估值与终值)|终值需要多少再投资？|
|借钱、发股和回购改变了什么|[资本结构](round-3/README.md#m09-资本结构与apv) · [融资](round-2/README.md#m10-融资与信息不对称) · [分配](round-3/README.md#m11-股利与回购)|新增价值归谁，谁在承担成本？|
|想再深入一点|[实物期权](round-3/README.md#m13-实物期权) · [并购换股](round-3/README.md#m14-并购与协同)|等待权值多少钱，换股上限在哪？|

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
python3 scripts/check_cases.py
python3 round-3/labs/finance.py
```

欢迎分享仓库链接。请把个人作业、内部文件和未授权课件保留在本地。
