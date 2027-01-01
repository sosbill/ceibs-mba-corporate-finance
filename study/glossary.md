# 英文题干与公式速查

[范围说明](ceibs.md) · [逐章例题](module-map.md) · [英文 A 卷](transfer-exam.md) · [英文 B 卷](mock-b.md)

## 先看动词，再写公式

|题面出现|落笔动作|最容易漏的条件|
|---|---|---|
|estimate / compute|列式、代入、标单位，最后取舍|金额单位和股数单位同时转换|
|derive / show|从定义或逐状态现金流推出关系|给一个例子不能证明一般结论|
|justify / recommend|用一个数值支持动作，再说翻转条件|明确站在股东、债权人还是企业角度|
|all else equal / holding … constant|先写不变项，单独改变一个输入|举债后股权风险通常也变|
|forgone rent / cannibalization|放弃租金、挤占旧品贡献|用贡献毛利，不能直接扣全部销售额|
|sunk cost / allocated overhead|既付沉没成本、分摊费用|只算可随决策改变的部分|
|in advance / in arrears|期初支付 / 期末支付|第一笔究竟在 0 还是 1|
|just paid / next dividend|刚派的 D₀ / 将派的 D₁|除息估值从下一笔开始|
|net of tax / tax book value|税后数 / 税务账面价值|只对处置损益计算税，留意损失能否抵扣|
|issue at par / bullet loan|平价发行 / 本金到期一次还|本金不产生利息税盾|
|rights offering / secondary shares|配股 / 原持有人转让股份|老股出售的收入归出售人|
|equity beta / asset beta|权益 β / 资产 β|区分经营风险和融资风险|
|market risk premium / market return|市场超额收益 / 市场总收益率|若题目已给溢价，不再减无风险利率|
|target leverage / book weights|目标杠杆 / 账面权重|先辨 D/E 与 D/(D+E)|
|non-controlling interest / excess cash|非控股权益 / 多余现金|合并报表的经营现金流范围要一致|
|break even / sensitivity|令净现值等于零 / 只改指定参数|临界值必须配方向|
|days payable outstanding|应付账款周转天数|采购额口径优先，无数据再说明用成本替代|
|accretive / dilutive|每股指标增厚 / 摊薄|单看 EPS 不能下价值结论|

## 公式旁边要写条件

令 t 为期数，r 为相应期间有效折现率，T 为公司税率，g 为长期每期增长率。现金流入取正，支出取负。D 表示债务市值，E 为权益市值，股利另写 Div。以下是简化情形，特殊合同先回到现金流。

|模块与英文|核心关系|使用条件|
|---|---|---|
|M01 Operating cash flow|间接法从利润加回非现金费用，再调整经营资产负债变化等|先确认利息、税和非经营损益分类|
|M02 Present value|PV = Σ CFₜ/(1+r)ᵗ。等额年金因子 [1−(1+r)⁻ⁿ]/r|首笔 t=1，固定利率，r=0 时因子为 n|
|M02 Effective annual rate|EAR = (1+APR/m)ᵐ−1|一年 m 次等距复利。EAR 计入年内复利，real rate 另扣通胀|
|M03 Yield to maturity|债价 = 各期票息现值 + 本金现值|每期 YTM 与付息频率一致，付息日后无应计息|
|M03 Dividend discount model|P₀ = Div₁/(rE−g)|永续稳定增长且 rE>g|
|M04 Net present value|NPV = CF₀ + PV(未来流量)。IRR 令 NPV=0|多次变号可能有多根。互斥看可比基础上的增量|
|M05 Free cash flow to firm|FCFF = EBIT(1−T)+折旧摊销−资本支出−Δ经营性净营运资本|忽略其他调整，税盾可用。残值另加 S−T(S−税基)|
|M06 Capital asset pricing model|β = Cov(Rᵢ,Rₘ)/Var(Rₘ)，rE = rf+β×市场风险溢价|市场方差正，风险与币种口径匹配|
|M07 Weighted average cost of capital|WACC = [E×rE+D×rD×(1−T)]/(D+E)|目标市值结构稳定，税盾可用，无其他优先索取权|
|M07 Unlevered beta|βU = βE/[1+(1−T)D/E]|简化含税模型，债务 β 近零，详见第三轮|
|M08 Terminal value|TVₙ = FCFFₙ₊₁/(WACC−g)，再折回 n 期|稳定增长且 WACC>g，再投资已扣|
|M08 Enterprise value|股权 = 经营资产价值+非经营资产−有息债务−其余优先及外部索取权|多余现金只加一次，合并口径一致|
|M09 Adjusted present value|项目 APV = 无杠杆 NPV + 各项融资效应现值|固定金额偿债计划可逐期建税盾，避免和 WACC 重复|
|M10 Net proceeds|新股净融资 = 新发股数×发行价−由公司承担的费用|区分发行费用与折价机会成本|
|M11 Repurchase|回购后每股价值 = (原权益值−支出)/(原股数−支出/成交价)|不考虑税费、信号或经营变化，剩余股数为正|
|M12 Cash conversion cycle|CCC = 存货天数 + 应收天数 − 应付天数|平均占用，不代表高峰授信|
|M13 Call / Put|到期支付分别是 max(S−K,0)、max(K−S,0)|支付尚未扣权利金|
|M14 Acquisition premium|现金交易买方净值 = 净协同−股权溢价|已扣整合成本且无其他融资效应|

**口径检查**　名义利率配名义现金流，实际利率配实际现金流。若通胀为 π，1+名义利率 = (1+实际利率)(1+π)。同理，外币收入不能直接套本币利率。电子表格常用 `=CF0+NPV(rate,CF1:CFn)` 表示等间距年末流量，单元格请换成实际地址。若支付不等间距，先写明日期和年化规则再逐笔折算。

**利率别混用**　12% 的名义年报价按月复利，每月 1%，一年有效回报约 12.6825%。若物价一年上涨 3%，实际购买力增幅是 1.01¹²/1.03 − 1 ≈ 9.40%。[跟着月供案例区分报价、现值和融资利率](../round-2/README.md#m02-时间价值与利率)。

**英文作答骨架**　*I would … because … . My calculation assumes … . The recommendation reverses if … .* 用数值替换省略处，不能只写通用结论。
