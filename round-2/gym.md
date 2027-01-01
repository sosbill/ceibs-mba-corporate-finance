# 第二轮 · 每月卖 600 张票，值得开工吗？

[上轮故事](../round-1/gym.md) · [第二轮目录](README.md) · [第三轮挑战](../round-3/gym.md)

先拿一张纸画四列，分别写今天、第一年末、第二年末、第三年末。每一步只填一行。英文题干按元报价。中文计算中，票价和每人次变动成本用元，其他金额用万元。按年末结算，不考虑通胀。税率、价格与客流均为教学假设。

## 1. 把英文题干翻成数字

> A climbing gym is considering a three-year expansion. The new wall costs RMB 600,000 today and is depreciated straight-line to zero for tax purposes. The gym requires an additional RMB 60,000 in operating working capital immediately, fully recoverable at closure. It expects to sell the wall for RMB 80,000 at the end of year three.
>
> Monthly attendance is forecast at 600 paid visits. Admission is RMB 120 per visit and variable cost is RMB 40. Annual incremental fixed cash costs are RMB 200,000. The gym would forgo RMB 80,000 of annual net rental income and lose RMB 20,000 in annual contribution from existing classes. A non-refundable design fee of RMB 30,000 was paid last month.
>
> Use a tax rate of 25% on operating income and disposal gains. Tax losses can be used immediately. The project WACC is 10%. Estimate the NPV and recommend a decision. Assume no binding capital constraint and no superior alternative beyond the rental option already described.

<details>
<summary>核对单位和四个容易误读的词</summary>

- *Immediately* 说明 6 万在今天就占用。*Fully recoverable* 表示第三年拿回这 6 万，不是每年拿回。
- *Straight-line to zero* 表示税务直线折旧至零，每年折旧 60/3 = 20。第三年仍可卖出 8 万，账面价值与售价可以不同。
- *Forgo* 表示放弃。每年少收 8 万租金，只扣一次。*Contribution* 表示每年少赚 2 万贡献，已扣随之节约的成本。
- *Was paid last month* 和 *non-refundable* 合看，3 万对今天的选择没有增量影响。

</details>

## 2. 先算正常年份，别急着处理最后一年

请算出第一年的三个数。每年税前经营利润是多少？缴多少税？真正能拿到多少经营现金？

<details>
<summary>逐行拆解，再用第二种方法核对</summary>

|环节|算式|万元|
|---|---|---:|
|年收入|600 × 12 × 120 ÷ 10,000|86.40|
|随客流增加的支出|600 × 12 × 40 ÷ 10,000|−28.80|
|新增固定支出、租金和旧课损失|−20 − 8 − 2|−30.00|
|折旧前经营收益 EBITDA|86.4 − 28.8 − 30|27.60|
|息税前利润 EBIT|27.6 − 20|7.60|
|经营税款|7.6 × 25%|1.90|
|税后经营利润 NOPAT|7.6 − 1.9|5.70|
|营运资本变化前的经营现金流|5.7 + 20|**25.70**|

为什么折旧减完又加？先扣折旧是因为税按利润计算。钱在买墙时已付，这一年只需从 27.60 中缴 1.90 的税。用 27.6 − 1.9 也能得到 25.70。

</details>

## 3. 补上第一天和最后一天

先写出第三年多回来的两笔钱，估计它们各自要不要缴税。

<details>
<summary>展开完整时间线</summary>

|万元|今天|第 1 年末|第 2 年末|第 3 年末|
|---|---:|---:|---:|---:|
|经营现金流|0|25.70|25.70|25.70|
|造墙支出|−60|0|0|0|
|营运资本现金流|−6|0|0|6|
|税后卖墙收入|0|0|0|6|
|项目自由现金流|**−66**|**25.70**|**25.70**|**37.70**|
|折回今天|−66|23.36|21.24|28.32|

卖价 8 万减零税基，产生 8 万处置收益，纳税 2 万，留下 6 万。营运资本收回的是原垫款，假定按账面金额回收，无额外利润。两个 6 的来历不同。

净现值 = −66 + 25.7/1.10 + 25.7/1.10² + 37.7/1.10³ ≈ **6.93 万元**。用未舍入数字求和，先加表中两位小数会差 0.01 万。三年后关闭，没有永续终值。表格软件可用 `=NPV(10%,25.7,25.7,37.7)-66`。

</details>

## 4. 现场追问，少来 50 人次会怎样？

假设未来三年每个月都只有 550 人次。每人次贡献 80 元，税率 25%。先猜一下，改完数字还能接受吗？

<details>
<summary>不重做整张表，直接算变化量</summary>

每年少 50 × 12 × 80 ÷ 10,000 = 4.8 万元税前贡献，税后少 3.6 万。三年相同现金流的折现系数之和为 2.486852。项目净现值下降约 8.95 万，变成 **−2.02 万元**。

若每月少 1 人次，三年现值约少 0.072 × 2.486852 = 0.17905 万元。能少多少人次？6.92787 ÷ 0.17905 ≈ 38.69。故月均临界点约为 561.31，假定每月人数相同且取整数，至少要 **562 人次**。

这是一条投资门槛。收支刚够发工资，是另一个门槛。

</details>

**两句英文作答**　*I would approve the expansion at 600 paid visits per month. At 550 visits per month, the estimated NPV falls to negative RMB 20,248, so I would first verify incremental demand.*

[试改参数](../study/play.md) · [第三轮复盘决策](../round-3/gym.md) · [回看 M05](chapters/M05.md) · [回看 M07](chapters/M07.md)
