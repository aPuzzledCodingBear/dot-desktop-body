# Q40 输出端机械保持筛查 / Output lock feasibility

**未放行。** [Q39](q39-engineering-review.md) 的离线成果及全部反例保留。两路评审均要求保留四轴和原升降弧线，电机保持力归零，机械保持不能依赖同一失效件。此轮验证能否在原下铰附近布置独立分度挡，未生成虚构可装配模型。

## 来源和质量 / Component evidence

|对象|公开证据|结论|
|---|---|---|
|[Waveshare 27478](https://www.waveshare.com/3.4inch-800x800-lcd.htm)|网页列 381 g，套装含笔和线|不确定裸屏净重|
|[Arducam B0385](https://www.welectron.com/Arducam-B0385-120fps-Global-Shutter-Color-USB-Camera-Board_1)|经销商标运输重 50 g|不得当裸板实测|
|[XC330-T288-T](https://robotis.us/products/dynamixel-xc330-t288-t)|规格表 23 g/只，连续扭矩 0.184 N·m 是厂家估算|两只计 46 g。未证可用库存和侧向承载|
|[FIT0185](https://www.dfrobot.com/product-633.html)|83 rpm，205 g，Ø6 D 轴长约 15.5 mm，45 kgf·cm 为堵转|比旧假设 18 mm 短约 14%，没有独立制动证据|
|[23HS22-2804S](https://www.stepperonline.com/nema-23-cnc-stepper-motor-28a-126nm1785ozin-23hs222804s-p-108.html)|网页快照中国仓 32、13.37 美元，57×57×56 mm，700 g，D6.35×21，2.8 A/相|旧叉内距 54 mm，宽超 3 mm，旧电机套内径 38 mm。1.24 N·m 是通电保持，不能代替失电保持|

没有核到上述整套的淘宝精确变体、配套与可送达证据。FIT0277 原厂版本矛盾仍在，未取得可保证的反驱曲线。用网页重量、两舵机、220 g 附件和 618 g 打印件拼出的 1.315 kg 仅用于压力测试，对应总轴力约 16.55 N。Q39 重心只覆盖旧质量情景，真实质心待定。

依据原势能导数，极限位置 Fmax≈5.032+8.752M，M 为腕端 kg。μ=.35 时用原 D 面筛线 0.1685 N·m，单路允许约 0.83 kg。改用孔侧接触情景 0.1214 N·m，仅约 0.438 kg，低于原腕端打印件本身。即使移走全部 220 g 附件也无法覆盖。18 mm 接触长度、Kt=2、4.5 MPa 情景下，满足 0.267 N·m 要求轴半径平方减去孔扁位偏距平方至少 6.59 mm²，原值约 3.00 mm²。短轴不能自然解决接口问题。

## 机械保持筛查 / Independent indexing

原螺杆法兰半径 24 mm，槽位占用中段，保留防脱挡后在端段假设可用齿宽 6 mm、根半径 20、接触半径 22、力臂 2、有效搭接 2.5 mm。假设每一路始终有下一挡可承接，不计入锁延迟。该假设偏有利。未证明执行机构可满足全相位机械互锁。

- 候选 12/18/24/36 齿，初速 0/60/158 rpm，惯量倍率 1/5 两档，轴向间隙 0/1.205/1.4 mm，切向误差 e=0/0.7/1.4 mm，轮缘刚度 50/250/1500 N/mm。1.205 来自半径 16 处两侧牙型差 2×[(2.5−1.25/3.58)−(2.1−1.4×1.3/3.3)]。仅在反向或失载再接触时作为潜在全牙隙，正常同侧贴合按零算。D 轴输入换边未再重复计入。
- 行程 d=6/N+6e/(2π×22)+轴向间隙，能量 E=19.473d+500(j×3.058×10⁻⁵+3×(0.006/2π)²)ω²，单位 N·mm，ω 为 rad/s。轮缘力 P=19.473×6/(2π×22)，冲击峰值 H=P+√(P²+2kE)。等效根宽 b=20sin(π/N)−e，Kt=2 下弯曲应力 24H/(6b²)，面压 2H/[6(2.5−e)]。这是集中弹性碰撞筛查，刚度与间隙无实测分布，未把极端组合当作发生概率。
- **648 组中没有同时低于两项 4.5 MPa 内部筛线的工况。** 36 齿 10° 理想重力功 3.25 mJ。60 rpm、惯量 5 倍、无误差无牙隙、k=250 时，齿根约 75.1 MPa、面压约 7.61 MPa。切向偏差 0.7 mm 时总能量约 6.91 mJ、峰力 59.6 N；叠加全牙隙后约 30.37 mJ、124.1 N。12 齿同转速同惯量、无误差无牙隙、k=250 时仍约 12.1/10.8 MPa。上述超线不构成真实断裂概率。
- 第二种传力路径取消悬臂齿根，改按整面直接受压逆算。36 齿、158 rpm、5 倍惯量、两种误差各 1.4 mm，三个刚度档所需有效面分别约 33、73、178 mm²，对应变形约 1.47、0.65、0.27 mm。原 6×2.5 仅 15 mm²，误差后更小。仅满足面积也不能证明先接后脱或锚固独立。
- 若单侧正锁而另侧继续驱动，原 D 面替代模型按 k=250 N/mm 约 3.38 ms 即触线。两路机械互锁必须在释放前证实下一承托受力，并限制故障下继续输入的能量。当前未具备这个条件。

**判定**：否决原法兰内这两种受力布局及直接套换上述电机。未把局部失败推广到所有 PLA 方案。下一设计须同时给出独立正向承力面积、真实间隙与转动惯量上界、限力与传扭窗口、无共同退出路径。单项改进不能形成整机放行。

**Decision:** neither the cantilever teeth nor direct pressure faces fit the tested envelope across the uncertainty range. Published component weights include shipping or kit figures. A supply listing does not establish delivered fit, safe backdrive or failure independence. No new CAD or hardware approval follows from these calculations.
