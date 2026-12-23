# Q24 · 先验证手盖，再决定承力模块 / Optical mock-up and lift decision

**唯一允许评估的打印范围是下方三个平放、无电、无负载样件。不要把 Q23 整机与本版混装，不装电子件，不悬挂，不通电。** [原始验收边界](https://github.com/aPuzzledCodingBear/dot-desktop-body/blob/docs/desktop-dot-first-principles-v1/docs/first-principles-v1.md) 仍有效。整机未通过采购和安全门。/ Only three flat, unpowered mock-up parts are in scope. No electronics, suspension, power or mixing with Q23. Product gates remain open.

![手盖和接盘示意 / Flap and landing space](section.svg)

## 取件与试合 / Desktop fit check

[3MF](review_3mf) · [STL](stl) · [光学 STEP](optical.step) · [切片清单](slicing.csv)。各取一件。P1S 0.4 mm，普通 PLA，0.20 mm，六壁，35%，自动支撑。三件独立回读切片退出 0，报告警告 0，净 123.665 g、合计 124.169 g。板 Ø232，比旧版大，专用于容纳相机、开盖视锥及模拟圆屏。/ One each. Three projects resliced, no reported warnings. Oversize face for geometry tests only. No hardware test or G-code.

1. 在桌上平放 round_mask，耳朝上，检查翘曲和支撑残留。camera_flap 从上方放下，长端朝屏，loose_pin 从左向右轻推。销 Ø3.4，孔 Ø4.2，径向 0.4，侧隙各 1，盖底间隙 0.5 mm。若卡住、变白、裂纹或松脱，停止。销无防退，保持平放，远离儿童，试后收回。/ Plate flat, ears up. Lower flap toward screen, insert loose pin from left. Stop on binding, whitening, cracking or escape. No pin retention. Keep away from children and remove after checking.
2. 用纸圆 Ø87.6 和 Ø115、方纸 38×38 模拟显示区、整屏和相机。屏体厚 17.1，摄像板中心 Y79，投影边隙 2.5 mm。只试开闭，不靠它固定真实部件。/ Use paper gauges only. Board thickness and location in the clearance test are illustrative. No hardware mounts.
3. [转动](optical.json) 0–180° 每 2° 检查，盖距有效区至少 17.07 mm。盖、销各 41 个插入位置。旧方案相机板与屏深度区冲突，短轴距还挡光。新方案 [视锥](rays.json) 取全角 145°、瞳心 Z=3/3.5/4/4.2。120° 仍挡，165/175/180° 样本净隙 ≥0.241 mm，轴高误差 +0.253 mm 即可耗尽。闭合时最坏直射半径 1.5 tan72.5° ≈4.76 mm，小于遮片半宽 16.5。未核散射、真实镜头突出量和漏光。/ Two-degree sweep and insertion samples. Open fully by hand. Modelled rays only. No blackout guarantee.

## 架构取舍 / Architecture decision

- 旧推杆及开口耳淘汰。128 N 工作值不能界定堵转，单耳名义 20.5–28.5 MPa，还会翻脱。[Q23](../Q23/README.md) 保留原始证据。直接改成刚性偏心驱动也不合格，0.1 N·m 在距死点 5° 可产生 382 N。/ Reject the old ram and rigid eccentric. Neither supplies a verified force ceiling.
- 优先评估单根独立支承偏心轴、同轴双滚轮只向上托、串联让位、78 mm 平行短臂导向及独立环形接盘。半径 3，行程 6 mm，仅微调。底座回转换位偏心暂取 3 mm，±12° 两端位移仅 1.25 mm，不能视为原有换位能力已满足。保留独立头转与俯仰目标。/ Preferred study uses a supported camshaft and compliant push-only rollers. Small travel and base offset remain trade-offs, not accepted substitutions for full positioning.
- [候选 #1596](https://www.pololu.com/product/1596/specs) 或 [#5125](https://www.pololu.com/product/5125) 只择一，6 V，986.41:1。[尺寸](https://www.pololu.com/file/0J949/micro-metal-gearmotors-dimensions.pdf) 取主体 ≥29.5 或 36 mm 加线尾，D3 轴另留 10。2.2 kg 静矩 0.06475 N·m，最高效率点 0.118 约 1.82 倍，不是额定余量。理论堵转 0.539 超齿箱建议瞬时 0.245，须独立支撑、过载脱开、故障锁存及人工复位。/ Efficiency point only. No direct radial load on the motor shaft, no verified jam protection. [其他候选](../Q23/BOM.md)仅作历史参考。淘宝、天猫没有核到具体变体、库存及上海配送，价格未知。No approved order lines.
- [接盘空间 STEP](retention-space.step) 8 个实体只定义占用空间，绝不能打印当安全件。固定环先落座，升降盘从上放入，闭合上唇后再装独立头座。盘半径 94、壁内径 202、上开口 Ø146、颈 Ø120，无旧倒扣。按 2 mm 横差和 0.5 mm 轴差，[361 相位](rotation.csv) 最小壁隙 1.94、上下 2.5、上唇搭接 15.94 mm，圆环包络对回转角不敏感。约 1.52° 倾斜即可吃完轴隙。未画上唇锁紧、锚固或轴承，不得视作已闭合。/ Reservation only. Drop-in flange then keeper avoids the old undercut. Axisymmetric clearance does not bound tilt or validate retention.
- [承力](analysis.json) 单侧 2.2 kg、9.5 mm、0.15 m/s，4 mm 假想线性吸能得 158 N，环厚 20、有效宽 25、悬长 39、K2 得 7.40 MPa。缩到 2 mm 得 12.77 MPa，超过暂定 12。宽度、材料、缓冲均无实测。环直接落到桌面支承空间，绕开驱动和连杆，但盘本体断裂、俯仰轴脱落仍会绕过接盘。必须独立兜住整个头部并防反跳。/ Conditional single-edge bending only. Loss of the flange or pitch bearing still defeats the tray. Require an independent whole-head restraint and anti-ejection proof.
- 设 50 N 仅作机构筛线，绝非人体安全夹力。极限附加压程 13.5 mm 要求总刚度 ≤2.105 N/mm，载荷 1.8–2.2 kg 等高误差 ≤1 mm 却需 ≥3.924。固定预紧无交集。按实重调预紧取 1.9，需 24.86 mm 总让位，峰值 47.23 N。失一侧下沉 11.36 mm。[卡滞释放](fault.json) 净增能 0.173 J 全计入复撞，4 mm 时升至 244.62 N、11.45 MPa。尚无防硬触底或回弹证据。/ Fixed preload cannot meet both illustrative bounds. Adjustable preload needs substantial stroke, damping and independent containment.
- 旧舵盘和 J05 倒扣不再沿用，拟选自带支承的整套两轴模块，待真实法兰、线束、摆幅与限矩后再建模。删除抽屉方案，改固定底座外侧可直接拔除的独立 USB 麦线，扬声器独立。若必须保留拨杆，需实证断开全部采集通路的开关模块。两项均未定型。/ Retire the interfering servo assembly and drawer. A supported two-axis module and accessible physical microphone unplug are proposals only, not verified replacements.

## 最小决策与实物门 / Decision and acceptance

建议只放宽一处，允许采购**内部含金属紧固及独立防脱的成套承力运动模块**，外部继续 PLA 免螺丝。若无法核实额定负载、卡滞力、失电保持及独立捕获，仍不可采用。现有证据只否决已算方案，不能推导所有 PLA 方案都不可行。/ Seek approval for a rated captive motion cartridge with internal hardware. No change made to the material rule. The calculations reject tested configurations only.

1. 核淘宝确切 SKU、可选状态、配送及原厂图；到货断电量接口、重量、重心、全行程线弯及壳体间隙。不符合即停。/ Match actual parts, routing and mass before assembly.
2. 由具备条件人员在独立防护、第二承托下，用假载逐级测力、测位移，逐项模拟单点丧失。不得徒手挡、自由试跌或直接以真屏试。任何碰擦、解锁、弹出、不可复位变形、超程或吸能不足立即停。实测前不得以 12 MPa 代替层间、疲劳和蠕变证据。/ Guarded dummy-load proof only after design freeze. Stop on contact, release, permanent set or insufficient energy absorption.
3. 单独授权之后才可分步供电，核双向限位、堵转、断电、热、重启不自起、真实同一 Dot 通话。闭盖无有效画面，断麦后扬声器继续且重插重启均无其他输入回退。/ Separate authorization required for any powered test. Validate privacy in an actual call, including fallback.

两路独立评审核过死点、冲击及旧遮片截光；修订后脚本重跑。无实物验收。/ Independent reviews flagged dead centre, impact and occlusion. No physical acceptance.

复跑 / Replay in a copy (Python 3.12, CadQuery 2.8, trimesh 5.2). 先校验，重建会覆盖文件 / Verify before regenerating.

    python verify.py
    python architecture.py
    python fault.py
    python optical.py
    python rays.py
    python offline.py TEMP

