# 桌面实体点仔｜第一性原理检查单 v1.2

**当前交付目标为完整数字工程、可打印文件和可执行的装配资料。** 实物测量、购买、打印、装配、通电和真实通话均不作为交付文件的先决条件。实物验证由使用者另行执行。本次调整只划分阶段责任，不表示某一版已通过。参见 [v1.1 历史快照](https://github.com/aPuzzledCodingBear/dot-desktop-body/blob/3846ce80a9089d017befa55b84db647e86ed43bb/docs/first-principles-v1.md) 与 [v1.0 历史快照](https://github.com/aPuzzledCodingBear/dot-desktop-body/blob/706c5702e573a51648a7cba656d6b3d6dd0096fa/docs/first-principles-v1.md)。

## 功能与不可变约束

- 保留原自动四轴。底座回转带动整条臂，电动旋转轴配摇臂自动升降，无导轨。头部可独立左右转向与俯仰。保留原实际活动范围，有效升降约 35 mm、前后弧约 56 mm，底座和头部各 ±30°，俯仰 ±17°。逐项报告行程、坐标系和差异，不能以静态结构或整个平台微动替代。
- 全部结构件使用普通 PLA，免螺丝。仅允许既定不属结构件的成品动力与功能模块，不擅自扩大例外范围。改变这些约束必须获得用户明确授权。
- 保留平面圆形黑脸、圆屏和无麦摄像头。手动短遮罩只盖镜头，不挡表情屏。固定底座独立物理断麦，扬声器仍可播放。优先接现有 Mac，使用同一个点仔。区分显示信号、设备供电、视频、音频和运动控制。

- 不可打印的成品按选定的确切型号和变体锁定真实尺寸。记录厂图版本、安装基准、接口位置、公差、插头与装拆空间。不得缩放成品模型来消除干涉。资料不全时标出缺项与保守包络，不能据占位模型判定装配通过。换型须重新核实采购和受影响接口、运动与安全。

## 可自主优化的设计变量

可调整外形细节、底座长宽与支撑形状、固定和随动质量分配、零件布局、传力几何、运动速度及机构方案。旧版 118 mm 支撑半径、4.5 kg 整机质量情景和旧零件布局仅供比较。按真实桌面用途报告整机宽深高、支撑多边形、全程扫掠和实际可用空间。不得通过扩大底座或增加配重掩盖危险。每次调整后按新质量、惯量、速度、成品接口和可信故障重新核算，不削减活动范围、自由度、隐私功能或安全要求。

## 本阶段完成条件

下列各项须针对同一设计版本给出可复核证据。每项标明已验证的范围、失败反例、未覆盖项和后续实测边界。

1. **可采购性和接口。** 每个核心件及必要配套列准确厂商型号、可选变体、数量、商品直链、核查日期、价格、库存及目标地区配送证据，优先核淘宝或天猫。区分厂图、销售页、搜索摘要和已核实的实际可购状态。记录外形、接口、公差、插拔空间、供电、控制、允许负载和断电行为。已持有件标为复用。替代必须复核受影响的链路。购买和对外联系均需用户另行明确许可。
2. **完整数字机构。** 提交可编辑参数、装配 STEP 与分件清单。逐轴证明从动力到负载的传扭、支撑和防脱路径。检查装入、拆卸、维护、壳体、线束、限位、工作域、组合姿态、相机遮罩与圆屏可见性。给出最小间隙和具体干涉位置，区分包络、真实接触、离散采样和连续界限。
3. **数字力学和故障。** 明确随动质量与重心、惯量、速度、驱动上界、打印方向与层间差异、尺寸误差、温升、蠕变和磨损的来源或保守区间。核算静力、运动、失电顺载过冲、单侧失能或卡死、错位、退出、共因失效、回弹、倾覆、夹伤及过流。给出能量与反力校核、模型适用范围和可重跑输入输出。允许经证实无害的有界位移，不能依赖未经证明的电机保持力或共同失效件。内部筛线需说明适用性。
4. **打印与装配。** 提交完整分件 STL、按颜色和实际数量排版的 P1S 3MF、实际离线切片记录与用量、关键尺寸和方向、支撑去除及配合说明。回读 STEP、网格、3MF 和切片结果，逐件对应 BOM。提供总装、分解、运动图，按真实装入次序给出无电试装步骤、所需工具、每步检查及返工路径。局部件或样片不得代替整机包。
5. **试验移交和复核。** 交付分阶段试验计划、逐项合格线与停止条件、可复制的数据记录模板。独立核对原目标及实际工程证据，标记版本、文件校验值和复跑入口。公开工程资料与私人文件分开。不得将旧版样机、局部仿真或仅能切片的模型升级为当前完整交付。

实物未知项先用有来源的范围和敏感性分析推进。若数字结论依赖某个实测窗口，写明适用上下限、超界后果和调整办法。未测本身不阻止出文件。已发现的危险反例必须保留、修正并回归，或以证据证明不可达。不能删去失败工况、将未知默认成有利值，或把尚未闭合的关键路径标成完成。

## 由使用者执行的实物阶段

以下是各版本测试计划须细化的最低内容。数字包交付不自动授权采购、整机打印、通电或常规使用。

|阶段|核对与记录|停止条件|
|---|---|---|
|收货与打印态|核对实物变体、尺寸、孔深、线缆、质量与重心。用同批材料和同方向试件测配合、加载卸载、保持变形和热态偏差|料号不符、材料开裂、配合或实测值超出数字包范围|
|断电试装|外部支撑负载并隔离运动区，逐步检查锁固、防脱、限位、护罩、线束、镜头遮挡及屏幕露出|需要强压装入、松脱、刮碰、夹线、遮屏或可触夹点|
|受控台架|只有前置条件达到且有合格操作者、独立支撑、隔离、防护和明确能量上限时，才按该版本计划从低能量验证限位、停机、失电、单故障保护、过流与温升|超过版本限定的力、位移、速度、温升或响应时间，保护失效、异响或意外运动。立即按既定安全流程停机，禁止无支撑跌落|
|功能与隐私|真实同一实例通话，核验关盖阻光、物理断麦后无输入且扬声器可用，重启、重插、系统输入切换后重复|镜头泄露有效画面、断麦仍拾音、回退到其他麦克风或使用了替代实例|

记录模板，每个工况一行。缺少安全上限或合适防护时，不执行相应带能量测试。

|版本/零件批次|试验编号与姿态|材料/打印方向/环境|仪器与精度|预期范围及依据|实测和单位|最大值与停止原因|合格/失败/未测|证据与复测记录|
|---|---|---|---|---|---|---|---|---|
|待填|待填|待填|待填|待填|待填|待填|未测|待填|

## 历史资料

[旧静态样机](../README.md)、[旧 BOM](../BOM.md)、[R3 双语清单](https://github.com/aPuzzledCodingBear/dot-desktop-body/tree/docs/r3-bilingual-bom)、[Q39](q39-engineering-review.md)、[Q40](q40-lock-screen.md) 和 [Q41B](q41b-fault-review.md) 供追溯。旧材料、紧固方式和动力配置不构成现版授权。

**English scope.** Digital acceptance requires a complete, reproducible four-axis design, verified sourcing and interfaces, bounded fault analysis, complete P1S slicing and assembly files, and a test plan with stop criteria and a recording template. All printed structures use ordinary PLA without screws. The owner performs physical validation separately. Unmeasured quantities require explicit bounds. Known hazardous counterexamples remain open until resolved. Digital delivery alone does not authorize purchasing or powered operation.

**Design constraints.** Preserve the full four-axis travel and use the true dimensions of each selected commercial component. Never scale a purchased part to fit. Footprint, mass distribution, geometry, mechanism and motion speed may be optimized subject to desktop use, privacy and safety. The former 118 mm support radius and 4.5 kg case are comparison inputs only.
