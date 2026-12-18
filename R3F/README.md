# 点仔 R3F · 圆脸原型 / Round prototype

[双语采购单 / BOM](BOM.md) · [CSV](BOM.csv) · [总装 / Assembly STEP](B5-R3F.step) · [24 个试装 STL / Fit samples](bench/) · [验证结果 / Results](results/)

**整机仅限断电试装。** 开放式机构存在夹伤、坠落与倾覆风险。单元样件只供与整机分离、受约束和隔离的低能量验证。无实物打印、采购或通电。仅本目录对应 R3F，其他目录为历史版本。<br>
**Keep the assembly unpowered during fit checks.** Exposed joints can pinch, drop a load or tip the unit. Restrict component tests to isolated, restrained, low-energy fixtures. No parts were purchased, printed, powered or physically accepted. This directory covers R3F only.

正视 / Front | 三分之四 / Three-quarter
---|---
![正视 / Front](images/R3F-front.png) | ![三分之四 / Three-quarter](images/R3F-quarter.png)

两图从同一组 STEP 源实体导出的网格渲染，臂角 58°，其余轴零位，短盖关闭。省略外部夹桌板和夹具占位。表情及烟黑反射为视觉示意。未建产品侧板或外箱。暖白打印外壳前缘 Ø184，烟黑平板 Ø183×1.5，真圆周由 [STEP 曲线回读](results/delivery.txt) 确认。后段在两侧轴承处收窄给俯仰叉让位。外圆中心在圆屏中心上方 18 mm，容纳相机。光学片单独裁切，摄像头用独立无烟色透明窗。<br>
Both views use meshes from the same CAD solids with lift at 58°, other axes at zero and the shutter closed. The external board and clamp placeholders are omitted. Expression and reflections are illustrative. The design has no side panels or outer box. STEP readback confirms a circular Ø184 warm-white rim and a flat Ø183×1.5 smoked disc. The rear narrows for the pitch fork. The centre of the outer circle sits 18 mm above the display centre to accommodate the camera. Cut the optical sheet separately and use a clear camera window.

## 先验证能独立使用的核心件 / Core component checks

1. 已有 Mac mini、屏、无麦相机和线材先复用。缺件优先 [A 组](BOM.md)。按 [27478 外形图](https://www.waveshare.net/w/upload/d/d0/3.4inch_800x800_LCD_2D.pdf) 保留 Ø115×17.1、显示区 Ø87.6、背部 M4 方距 75。HDMI 送图，独立 5 V USB-C 供电。先在壳外核实 800×800、同时 UVC 取流和重连。固定底座保留硬断麦开关与独立扬声器，尚无验证电路。关麦后实际通话应零输入，重启重插不回退，扬声器继续。镜头盖只盖无麦相机。 Mac 静态 HDMI 表情显示可单独验证。官方说明明确描述手机 App 通话，Mac 在同一房间与同一 Dot 通话、摄像头接入和实时表情同步均未验证，不影响断电试装。<br>
   Reuse the Mac mini, screen, mic-free camera and cables. Start with group A for missing items. The 27478 envelope is Ø115×17.1 with Ø87.6 active area and a 75 mm square M4 pattern. HDMI carries video. USB-C supplies 5 V separately. Future external checks include 800×800 output, simultaneous UVC streaming and reconnects. The fixed base reserves a hard mic cut and independent speaker. Circuit validation is pending. Calls must receive zero audio while muted, with no fallback after reboot or reconnection and continued playback. The lid covers only the mic-free camera. Static Mac HDMI expressions can be checked separately. Official guidance describes calls in the mobile app. Mac calls in the same room with the same Dot, camera integration and live expression sync remain unverified. Dry fitting can proceed independently.
2. 动力可分开买样。B 组各一台 PG27 和 XC330 足以核轴、孔、舵盘与驱动，不需先买两套。两台 XC330 各有 ID，共用 TTL 总线，分管头转与俯仰。U2D2 需独立供电配套。PG27 供底转及肩轴，每台独立脉冲驱动。[原厂图](https://www.omc-stepperonline.com/download/17HS15-1684S-PG27.pdf) 与当前销售页应核版本，以实物确认 Ø28 孔圆四 M3、轴伸和机身总长。DM332T 兼容性只按手册电流与电压初筛，驱动电平、散热及供电未实测。 PHB 是配电板，不提供独立电源。XC330-T288-T 输入 6.5–12.0 V，原厂推荐 11.1 V，禁止将步进驱动的 24 V 电源直接接入舵机。原厂盒装清单列有 X3P 线和 PHB 短连线，到货后核对。<br>
   One PG27 and one XC330 suffice for group B interface trials. The two head servos use distinct IDs on one TTL bus for pan and tilt. U2D2 requires external servo power. Each base and shoulder PG27 needs its own pulse driver. Compare drawing and sales revisions and check the four M3 holes on a Ø28 circle, shaft projection and body length. DM332T screening covers manual voltage and current only. Verify logic levels, cooling and power. The PHB distributes external power. The XC330-T288-T accepts 6.5–12.0 V with 11.1 V recommended. Never connect the 24 V stepper rail directly. Check the X3P cable and short PHB lead against the factory packing lists on receipt.
3. 暂不按整机配齐。光轴止退、轮毂抗滑、舵盘、腕叉锁固、轴承座和安全件属于 C 组。BOM 按单机或台架列主要接口，未冻结紧固件、线束、电源及安全系统不作全量生产清单。价格、上海到货及库存未核。<br>
   Hold group C pending shaft retention, hub slip, horn fit, wrist fasteners, bearing seats and safety hardware. Quantities cover key interfaces per assembly or fixture. The production fastener, wiring, power and safety lists remain open. Prices, availability and shipping to Shanghai are unverified.

## 断电试装顺序 / Unpowered fit sequence

- 普通 PLA，P1S。先打 04_DisplayCradle、LCDstrap±1、06_CameraCup 各一。后打 01_Cowl、01_Back、10_Shutter 各一、08_Ear1 两个。该头壳试件组合实心约 317 g，实际按切片和支撑另计。检查 2.5 底孔、3.4/4.5 通孔及悬垂，按需支撑。打印件有装配公差和材料收缩，先小件。面板、镜窗、金属销和轴承不打印。<br>
  Use standard PLA on a P1S. Start with one 04_DisplayCradle, one each of LCDstrap1 and LCDstrap-1 and one 06_CameraCup. Follow with one each of 01_Cowl, 01_Back and 10_Shutter plus two 08_Ear1. The solid-volume estimate is about 317 g for these samples. Slice to include supports. Check 2.5 pilot holes, 3.4/4.5 clearances, overhangs and shrinkage on small parts first. Source the face, window, metal pins and bearings separately.
- 先在壳外用两条压条试合屏背，4 颗 M4 穿过 4 mm 厚压条，须先量孔深再定长度。原厂 M2.5 是另一组孔。M3×12 和 M3×16 仅紧固摇臂，不能替代压条螺钉。两侧 M3×18 候选穿过 13.6 mm 后进入托耳约 4.4 mm。先装压条再装俯仰轴承座和舵机鞍，最后装后盖。工具量规显示反序会挡住两侧 M3。拆装路径、胶接定位、接插件实高及托耳抗拔待验。托架与壳、相机和手盖耳的最终固定尚未冻结，试合须手托。<br>
  Fit both straps outside the shell. Measure usable thread depth before choosing the four M4 screws through 4 mm straps. The M2.5 holes on the drawing are separate. Two proposed M3×18 screws pass through 13.6 mm and engage about 4.4 mm in the tabs. Reserve M3×12 and M3×16 for the links. Fit straps before pitch seats and servo saddle, then close the back. Reversing this order blocks M3 tool access. Check removal paths, adhesive location, connector height and pullout. Support by hand until the cradle, camera and hinge ears have secure fixings.
- [插拔检查](results/screen.txt) 发现上方 Type-C 插头和左压条相交。当前布局只给下方独立供电口留空间，须先核实板上 PWR 标识及未插线插座高度。如实际必须走上口，先重画左压条。下方退让槽可通过 21 长量规及 10 拔出量。HDMI 长 34 会撞相机，长 18 量规通过。均不含尾套弯曲。实物之前不定制线。<br>
  The upper Type-C plug intersects the left strap. Check the lower PWR marking and socket height first. Redesign the left strap if the upper port is required. The lower relief clears a 21 mm gauge and 10 mm withdrawal. A 34 mm HDMI plug hits the camera assembly. The 18 mm gauge clears. Bending at the strain relief is excluded. Defer custom cables until measured.
- 其余 STL 为断电机械试件。FrontInner 为右内，FrontLeftInner 为左内，FrontOuter 两份；RearInner、RearOuter 各两份，装左侧需按实际左右镜像。P_seat1、Spreader1 各两份，Fork±1 各一。Gear23、Gear46、HandJig 各一只手拨；Clevis 和 Sleeve 的 16、20 各一组。本版只导出列入 [print.csv](bench/print.csv) 的试件，完整装配几何见 STEP。[routes.csv](routes.csv) 是模型实体索引，BUY 表示外购占位，不等于准买。<br>
  For unpowered checks use FrontInner on the right and FrontLeftInner on the left. Use two each of FrontOuter, RearInner and RearOuter, mirroring for the left as needed. Use two each of P_seat1 and Spreader1 and one each of Fork1 and Fork-1. Use one Gear23, Gear46 and HandJig for hand rotation only, plus one Clevis and Sleeve pair per size (16 and 20). Only samples in print.csv are exported. See STEP for the assembly. BUY in routes.csv denotes a sourcing placeholder without approval.

## 运动及安全边界 / Motion and safety limits

底座 ±30° 带臂转，肩平行臂 43–73°，升高 35.7 mm、向后移动 57.1 mm。随动托架上头转 ±30°、俯仰 ±17°，轴线沿用 R3E。54 组关节、2 组底转、12 组混合及接挡补查共 4,459 次布尔运算，未检出超过 0.01 mm³ 的非预期穿透。两组齿轮另扫齿相，名义最小间隔 0.150 / 0.122 mm。637 组线束采样最小余隙 4.0 mm。手盖 0–165° 每度检查，距显示区最小 23.59 mm，闭合遮光轴投影，漏光未测。离散采样不保证连续无碰或可装配。<br>
The base turns the arms ±30°. The parallel links sweep 43–73°, rising 35.7 mm and moving back 57.1 mm. Independent head pan ±30° and pitch ±17° retain the R3E axes. Across 54 articulated, 2 base and 12 mixed poses plus stop checks, 4,459 Boolean operations found no unintended overlap above 0.01 mm³. Separate tooth phase scans gave 0.150 / 0.122 mm minimum nominal gaps. The 637 harness samples gave 4.0 mm minimum clearance. Shutter checks at 1° steps from 0–165° gave 23.59 mm minimum display margin and covered the optical axis when closed. Light leakage, continuous clearance and assembly remain unverified.

估重上部含余量 1.818 kg，最大静肩矩约 1.91 N·m，头部重力矩上界约 0.147 N·m。按上部 2.52 kg 急停假设，减速箱端需求 1.57 N·m，水平双静载肩矩 7.01 N·m。箱限与堵转力矩都不能代替连续动态能力。详见 [质量](results/mass.txt) 和 [接口筛查](results/load.txt)。<br>
Estimated upper mass including allowance is 1.818 kg. Maximum static shoulder torque is about 1.91 N·m and head gravity torque is bounded by about 0.147 N·m. The 2.52 kg stop scenario requires 1.57 N·m at the gearbox. Twice horizontal static shoulder torque is 7.01 N·m. Neither gearbox limits nor stall ratings establish continuous performance. See mass and interface calculations above.

臂间 6 mm 及开放铰点有夹伤风险。齿轮局部罩不能防止从其他方向触及。不得以打印吊眼、低位挡柱或电机保持替代承载侧制动和独立防坠。外部试验台需独立额定锚点、承载兜架、全程隔离及失效验证。须完成桌夹稳定、断电假载捕获、单路失效、探入防夹、急停与防重启测试，再考虑带载评审。<br>
The 6 mm link gap and exposed pivots can pinch. Access remains possible around the gear cover. Printed eyes, low stops and motor holding torque cannot provide load-side braking and independent fall arrest. An external rig requires rated independent anchors, a retaining cradle, full-travel isolation and failure tests. Check clamp stability, power-loss dummy-load capture, single faults, probe access, emergency stop and restart inhibition before load review.

## 复跑 / Reproduction

Python 3.12，见 [基础依赖](../stress/requirements.txt)，另装 Shapely 2.2。在本目录执行。可选轮毂复核方式见 [前版资料](../R3E/README.md)，未分发原厂模型。 请在副本中复跑，原脚本会重新生成英文结果并覆盖双语报告。<br>
Use Python 3.12 with the linked dependencies and Shapely 2.2. Run here. See the earlier revision for optional hub checks. Vendor CAD is excluded. Run in a disposable copy to preserve the bilingual reports. The original scripts generate English results.

~~~sh
python geometry.py
python service.py
python mesh.py
python mass.py
python loads.py
python verify.py
blender -b --factory-startup --python-exit-code 1 -P render.py
~~~

## 数据表字段 / Data fields

机器字段保持原名，单位为 mm，角度为度。 / Machine keys are unchanged. Lengths use mm and angles use degrees.

- `routes.csv`、`bench/print.csv` · part 零件 / part ID，route 来源 / sourcing，group 运动组 / motion group，cc、solid_cc 实体体积 / volume (cm³)，X/Y/Z 三向包络 / bounding dimensions。
- PLA 打印件 / printed part，BUY 外购占位 / sourcing placeholder，TBD 待定 / unresolved，VISUAL 示意 / illustration。
- fixed 固定盘 / fixed base，deck 转盘 / turntable，arm24、arm68 前后臂 / front and rear links，basePinion 底转小轮 / base pinion，pinion 肩轴小轮 / lift pinion，wrist 随动托架 / carrier，fork 俯仰叉 / pitch fork，head 头 / head，lid 手盖 / shutter。
- `results/mesh.csv`、`results/yaw.csv` · C 中心距 / centre distance，pinion_deg 小轮角 / pinion angle，wheel_deg 大轮角 / wheel angle，yaw_deg 底转角 / base yaw，gap_mm 最小间隙 / minimum gap，intersect_mm2 相交面积 / intersection area (mm²)。
