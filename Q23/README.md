# Q23 · 整机断电复核 / Unpowered assembly review

**未通过。禁整机打印、带载、通电、采购或从高处试跌。** 先查 [采购筛选](BOM.md)、[零件表](parts.csv)、[切片记录](slicing.csv)、[总装 STEP](Q23-review.step)。[检查依据](https://github.com/aPuzzledCodingBear/dot-desktop-body/blob/docs/desktop-dot-first-principles-v1/docs/first-principles-v1.md)。未取得可核实的淘宝规格及到货证据。只沿用已有包络进行否决分析，未冻结新器件。

**Failed review. No production prints, suspended loads, power, orders or drop trials.** See the links above for sourcing, parts, slicing, assembly and review criteria. Selected Taobao variants and availability could not be confirmed. Existing envelopes support rejection tests only.

|整机 / Assembly|中置传动 / Centre drive|
|---|---|
|![CAD assembly](assembly.png)|![CAD linkage](linkage.png)|

橙色为加强前臂，青色为随头座转的 J10，蓝色为桌外独立支承空间假设，红色为推杆占位、手盖及断麦抽屉。图中未含桌面锚固、防夹罩或吸能器。右图省略头部和底座。/ Orange reinforced front linkage, teal rotating J10, blue external bench boundaries, red actuator dummy and privacy controls. No bench anchors, pinch guards or absorbers. Right view isolates the lift.

## 断电装配顺序与停止点 / Dry sequence and stops

1. 在软件中以 J01 上平面与回转中心为基准，Z 向上，正面 −Y。先验底部 K02 卡口（+19° 送入，回转 −19° 待验）、K15 抽屉、扬声器与底座电机，再配 J02/J03 转盘。K15 直拔 0–18 mm 有 17 个采样相交，四种横移亦失败，可能为球扣弹性，禁止硬推。/ In CAD use the base axis, Z up and front −Y. Check floor bayonet, drawer, speaker and motor before turntable. The bayonet sequence is provisional. Rigid drawer interference persists despite four offsets. Detent compliance is unknown.
2. 推杆与销先移开。前臂相对 DECK 从 +80 mm 每 2 mm 下落，无采样实体穿透。再对后臂 J06、上桥 J05、J07/J08 与 K05–07。下叉上下耳均缺可靠防退、孔配合和侧隙证据，先停。/ Remove actuator and pins digitally. Front linkage clears deck alone at 41 sampled heights. Align rear links, wrist and retainers next. Stop before installing the actuator. Both joints lack verified retention and lateral fit.
3. J10 对 J05 直落在 +6/+4/+2 mm 相交，预转 ±12、±25、±45、90° 及 Y 偏移 ±2 到 ±10 mm 均未解决。不得削掉止退舌强装。须重新设计可侧装锁片并核舵盘实测齿形、固定和抗拔。/ Neck insertion fails at three heights. Seven rotations and ten offsets failed. Do not cut the retaining tab. A side-loading keeper and verified servo interfaces are required.
4. Ø184 圆脸、屏键、无麦相机、手盖先虚拟对位。手盖每 5° 从 0 到 165°，与罩、门、销和相机简模无穿透，最低边高于显示区顶部 ≥23.58 mm。光路、背板与插头仍待验。/ Align round face, display keys, mic-free camera and lid digitally. Sampled lid sweep clears four neighbours and active screen. Optical closure, full display depth and plugs are open.
5. HDMI 传画面，USB-C 供屏，USB UVC 传视频，TTL 分控两个舵机。有限转角留松弛，未模拟软线、夹点和弯曲半径。硬拔麦后须保持扬声器、摄像头工作且同一通话无任一音源，重启重插不回退。Mac 静态画面不证明同房通话或同步。/ Separate HDMI, display power, UVC and TTL. Cable loops and pinch protection unverified. Test silent calls after disconnect, reboot and replug with speaker and camera active. Mac call integration unproven.

## 几何复核 / Geometry

- 继承件底座无效面已重建，三处外切半径 105 → 104.85 mm。67 个有效实体含 49 件 PLA、16 个示意件和 2 个外架。修正 K06 随臂和 K12 随俯仰。 / Rebuilt invalid base with three radius changes. 67 valid solids include 49 PLA bodies, 16 references and two external boundaries. Corrected sleeve motion groups.
- [scan](scan.json) 升降 51/55/59° × 底座 −12/0/12° × 头转 −6/0/6° × 俯仰 −4/0/4° × 盖 0/60°，另查 65 个升降位的重点配对。包围盒筛选、相同相对姿态去重后 1787 次布尔，14 次 >0.015 mm³，六组均涉及舵盘与机壳、托架或适配件。外架与新梁未见采样穿透。/ 162 poses plus 65 targeted lift samples. 14 positives across six horn pairs after 1,787 filtered booleans. No sampled shelf or beam penetration. Neither a continuous sweep nor proof of positive clearance.
- [fit](fit.json) 两外架分别横移 120 mm、步长 5 mm 至位未相交。旧固定方案 6/18 碰撞不能沿用。新开口架去掉会撞舵机的顶盖，失去防翻约束。/ Both external insertion paths clear in 5 mm samples. The old frame failed 6/18. Removing the interfering top also removes retention.

## 双路复核与否决 / Independent reviews and rejection

机构复算与采购审计分别复查力臂、单侧失效及厂商额定含义，另从最终 STEP 重跑。以下为手算、刚体几何和单自由度数值积分，无有限元、实测或安全认证。 / Separate mechanical and sourcing reviews checked leverage, unilateral failure and rating definitions. Replay used the delivered STEP. Analytical screening, rigid geometry and one-degree integration only. No FEA, physical tests or certification.

- [mechanics](mechanics.json) 321 点，最小力臂 34.30 mm。按 78 mm、51°、惯量 0.00833 kg·m²、100°/s²，上部等效 1.313/1.8/2.2 kg 对应 2 倍需求 37.72/51.39/62.62 N，未计摩擦。52–58° 仅升 4.68 mm。3/4 kg 假想自由底座，支点 90、偏心 40、高 470 mm，仅 3.13/4.17 N 横推倾覆，禁自由站立。/ Minimum lever 34.30 mm. Doubled force excludes friction. Fine lift only. Hypothetical free base tips under small lateral pushes. Require independent anchoring.
- 实心外段 146×15×16、中央 102×20×20 mm。128 N 时旧弯曲 33.39 → 4.29 MPa，单侧全扭等效 6.64 MPa，K=1.5/2 得 9.96/13.28 MPa。12 MPa 暂筛线对应 154/116 N。独立偏距 23.52 mm 情景 K1.5 约 11.64 MPa。128 N 走完 4.95 mm 还可输入约 0.63 J。/ Solid-section bending improved, but torsion and concentration can exceed the provisional threshold. Working load is not stall. No allowance for infill, layer weakness, creep, fatigue or thermal drift.
- [witness](witness.csv) 逐侧假定 J10 完整，底面点 X=±133，架面 Z=195，叠加 X/Y ±3 mm、两向倾斜 ±3°。864 组固定姿态竖降，点投影余量 ≥1.82、底角间隙 ≥1.97、立柱 ≥5.08 mm，最远 26.895 mm。未计碰后滚动。单耳 1.8 kg 静翻矩 2.35 Nm，重心在支承外。两耳仍共用 J10，托架破裂、头脱离均无捕获。/ 864 one-sided vertical witness checks with fixed attitude. Positive margins only locate first possible contact. Shared yoke fracture, ejection and roll remain uncontained.
- [shock](shock.csv) 取代初算的 46 mm 耳力臂，按最外端 54 mm、29×20 mm、27 mm 落差、0.15 m/s 入射初速。E=1.4/2.75 GPa 时 1.8 kg 得 734/1021 N、20.50/28.52 MPa。假想 4 mm 线性缓冲在 K1.5 下 1.8/2.2 kg 得 11.89/14.53 MPa，实物无该缓冲。/ Worst tip lever supersedes the preliminary table. E=0 rows impose hypothetical stroke. Velocity Verlet at 20 and 10 µs agrees with energy peaks to 0.1%. No actual buffer. Require captive head support independent of J10 and drive, verified stroke, isolated proof loads, guard and failure tests before reconsideration.

## 复跑 / Replay

Python 3.12 · CadQuery 2.8.0 · NumPy 2.5.5 · trimesh 5.2.5. 在副本执行 / Run in a copy.

    python verify.py
    python design.py Q23-review.step
    python fit.py Q23-review.step
    python entry.py Q23-review.step
    python offset.py Q23-review.step
    python mechanics.py
    python shock.py
    python prepare.py mesh
    blender -b -P draw.py -- mesh

STEP 为可编辑回读基准。design.py 双输入模式记录旧装配和相机替换过程，旧输入不随包。export.py 会覆盖模型，仅在副本用。/ STEP is the replay baseline. Two-input mode documents the prior conversion and needs archival inputs. Export overwrites files.

P1S 0.4 mm，PLA Basic，0.20 mm，6 壁，35%，自动支撑无裙边扩边。49 个 3MF 分别重开切片，命令退出 0，无报告警告。主体约 2304 g，含支撑等约 3093 g。/ 49 separate projects reopened and sliced offline, no reported CLI warnings. Estimates only. No G-code included. For offline regeneration on macOS use python offline.py TEMP in a copy. Slicing cannot establish strength or assembly feasibility.
