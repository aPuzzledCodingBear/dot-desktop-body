# R3 上海单台采购单 / Single-unit BOM for Shanghai

**本轮只做断电、无载、手动试配。** 有普通 PLA、胶带、卡尺就复用。两副叉座同时装配需 Ø8×40 光销两根，分开试可共用一根。仅试齿轮时连销也不用买。暂缓项不要计入付款。

**This round covers unpowered, unloaded manual fit checks only.** Reuse standard PLA, tape and calipers. Two Ø8×40 smooth pins are needed to fit both clevises at once. One can be shared for separate tests. Gear-only tests need no pins. Exclude deferred items from checkout.

[双语 CSV / Excel-ready CSV](BOM.csv) · [断电试件 / Bench STL](bench/) · [装配与安全边界 / Assembly and safety limits](README.md) · [逐件 CAD 体积与分组 / CAD volumes and groups](routes.csv)

- **核价与库存 / Price and stock** — 淘宝链接按原中文词搜索，未核上架。此前未能打开内置淘宝浏览器，未询价。上海实付价、运费、交期及库存均未知。“不买”中的历史商品页仅供参考。<br>
  Taobao links use the original search terms. The built-in browser was unavailable during the original review. Listings were unverified and no sellers were contacted. Final prices, shipping, lead times and stock for Shanghai remain unknown. Historical listings under “Do not buy” are for reference only.
- **读表 / Reading the tables** — 尺寸用 mm，轴承和衬套按内径 × 外径 × 宽（长）。总装紧固件、胶缝、护罩接口和电源未冻结，占位数量只供核型。<br>
  Dimensions are in mm. Bearings and bushings use ID × OD × width or length. Assembly fasteners, bond lines, guard interfaces and power supply are still open. Placeholder quantities are for checking specifications only.
- **CSV** — 原九列保留中文，右侧为英文对照。两种语言共用“参考”和“淘宝搜索”链接。<br>
  English fields follow the nine original columns. Both languages share the reference (参考) and Taobao search (淘宝搜索) URLs.

## 现在可买 / Buy now if needed

| 用途 / Use | 规格与搜索 / Item and search | 单台 / Per unit | 本轮 / Buy now | 条件 / Checks |
|---|---|---|---|---|
| 打印<br>Printing | [拓竹 PLA Basic 1.75 mm 1 kg 带盘](https://s.taobao.com/search?q=%E6%8B%93%E7%AB%B9%20PLA%20Basic%201.75%20mm%201%20kg%20%E5%B8%A6%E7%9B%98)<br>Bambu Lab PLA Basic 1.75 mm, 1 kg with spool<br>[资料 / Reference](https://wiki.bambulab.com/filament-acc/abs-asa-pc/bambu_pla_basic_technical_data_sheet.pdf) | 1 卷试样<br>1 spool for samples | 余料不足再补 1 卷<br>1 more spool only if short | 优先用现有普通 PLA，单侧试件及检具净实体约 416 g，建议留 600 g 以上，不含失败重印<br>Use existing standard PLA first. The solid parts for one side and the gauges total about 416 g. Allow at least 600 g, excluding failed prints. |
| 两副台架叉座<br>Two bench clevises | [圆柱销 8×40 h7 两端倒角 光面](https://s.taobao.com/search?q=%E5%9C%86%E6%9F%B1%E9%94%80%208%C3%9740%20h7%20%E4%B8%A4%E7%AB%AF%E5%80%92%E8%A7%92%20%E5%85%89%E9%9D%A2)<br>8×40 h7 smooth dowel pin, chamfered at both ends<br>[资料 / Reference](https://m.misumi.com.cn/seojingtai/yuanzhuxiao.html) | 2 根<br>2 pins | 2 根<br>2 pins | 仅供手动试配，16与20宽叉各1，实测 Ø8，亦可用现成 Ø8 光轴短段；不代替整机锁止销<br>Manual fit only. Use one per clevis (16 and 20 wide). Measure to confirm Ø8. Short pieces of Ø8 smooth shaft also work. These cannot replace the assembly locking pins. |
| 固定半臂<br>Arm halves | [美纹纸胶带 18 mm](https://s.taobao.com/search?q=%E7%BE%8E%E7%BA%B9%E7%BA%B8%E8%83%B6%E5%B8%A6%2018%20mm)<br>18 mm masking tape | 1 卷<br>1 roll | 已有就 0<br>0 if already owned | 仅临时合拢两半，手托无载，不用胶带承力<br>Temporarily hold the halves together. Support them by hand without load. The tape must carry no load. |
| 尺寸复核<br>Dimensional checks | [数显卡尺 0–150 mm](https://s.taobao.com/search?q=%E6%95%B0%E6%98%BE%E5%8D%A1%E5%B0%BA%200%E2%80%93150%20mm)<br>0–150 mm digital caliper | 1 把<br>1 tool | 已有就 0<br>0 if already owned | 量孔、轴径和齿轮中心距，量程不够测外宽时另用钢尺<br>Measure bores, shaft diameters and gear center distance. Use a steel rule if the outside width exceeds the caliper range. |

## 暂缓，整机实测后再买 / Defer until physical checks on the assembly

| 用途 / Use | 规格与搜索 / Item and search | 单台 / Per unit | 本轮 / Buy now | 条件 / Checks |
|---|---|---|---|---|
| 总装底板<br>Assembly baseplate | [多层板 480×380×18](https://s.taobao.com/search?q=%E5%A4%9A%E5%B1%82%E6%9D%BF%20480%C3%97380%C3%9718)<br>480×380×18 plywood | 1 张<br>1 sheet | 0 | 本地裁切，中央40宽向后贯通槽，四孔 X/Y 均±64，核桌边与走线<br>Cut locally. Center a 40-wide through slot opening to the rear. Four holes at X and Y = ±64. Check desk edge and cable routing. |
| 桌夹<br>Desk clamps | [带防滑垫 F 夹 夹深≥60 mm](https://s.taobao.com/search?q=%E5%B8%A6%E9%98%B2%E6%BB%91%E5%9E%AB%20F%20%E5%A4%B9%20%E5%A4%B9%E6%B7%B1%E2%89%A560%20mm)<br>F-clamps with non-slip pads, throat ≥60 mm | 2 把<br>2 clamps | 0 | 先量桌厚与底部障碍；开口至少桌厚+18+垫片，CAD仅上压块空间<br>Measure desk thickness and underside obstructions first. Minimum opening is desk thickness + 18 + pads. CAD reserves space only for the upper pressure pad. |
| 底板连接<br>Baseplate fasteners | [内六角圆柱头螺钉 M5×25 全牙 8.8级 配 M5 螺母](https://s.taobao.com/search?q=%E5%86%85%E5%85%AD%E8%A7%92%E5%9C%86%E6%9F%B1%E5%A4%B4%E8%9E%BA%E9%92%89%20M5%C3%9725%20%E5%85%A8%E7%89%99%208.8%E7%BA%A7%20%E9%85%8D%20M5%20%E8%9E%BA%E6%AF%8D)<br>Fully threaded M5×25 class 8.8 socket head cap screws with M5 nuts | 4 套<br>4 sets | 0 | 底面 Ø10.5 深5.5，模型头和螺母为包络，需核防松、垫片及木板抗压<br>Underside recess Ø10.5, depth 5.5. Heads and nuts are clearance models. Check locking, washers and wood compression. |
| 侧挡<br>Side guards | [透明 PC 板 3×205×217](https://s.taobao.com/search?q=%E9%80%8F%E6%98%8E%20PC%20%E6%9D%BF%203%C3%97205%C3%97217)<br>Clear polycarbonate sheet 3×205×217 | 2 片<br>2 panels | 0 | 左右各1，另需固定角码和前后隔离，先核销与检修，非完整护栏<br>One per side. Mounting brackets and front and rear barriers still needed. Check pin and service access first. Guarding is incomplete. |

### 暂缓 / Defer · 轴系与传动 / Shafts and drive

| 用途 / Use | 规格与搜索 / Item and search | 单台 / Per unit | 本轮 / Buy now | 条件 / Checks |
|---|---|---|---|---|
| 主轴<br>Main shaft | [Ø12×250 h6 研磨光轴 S45C](https://s.taobao.com/search?q=%C3%9812%C3%97250%20h6%20%E7%A0%94%E7%A3%A8%E5%85%89%E8%BD%B4%20S45C)<br>Ø12×250 h6 ground S45C shaft<br>[资料 / Reference](https://www.misumi.com.cn/pdf/fa/2015/p667.pdf) | 1 根<br>1 shaft | 0 | 成品或切段倒角，跳动、夹紧面、双端锁止待核，无键<br>Use a finished shaft or cut and chamfer stock. Check runout, clamping surfaces and retention at both ends. No key. |
| 小轴<br>Small shaft | [Ø10×45 h6 研磨光轴 S45C](https://s.taobao.com/search?q=%C3%9810%C3%9745%20h6%20%E7%A0%94%E7%A3%A8%E5%85%89%E8%BD%B4%20S45C)<br>Ø10×45 h6 ground S45C shaft | 1 根<br>1 shaft | 0 | 切段倒角，末端只伸出轴承2 mm，需更改防脱后冻结长度<br>Cut and chamfer. The end projects only 2 mm beyond the bearing. Revise retention before finalizing length. |
| 主轴双支承<br>Main shaft supports | [NSK 6001CM 12×28×8](https://s.taobao.com/search?q=NSK%206001CM%2012%C3%9728%C3%978)<br>[资料 / Reference](https://www.oss.nsk.com/kr/products/bearings/ball-bearings/deep-groove-ball-bearings/single-row-deep-groove-ball-bearings/6001cm-apn.html) | 2 只<br>2 bearings | 0 | 通用尺寸备选 6001ZZ，防尘与游隙另核；打印座先试配，不照搬金属座过盈<br>6001ZZ is a dimensional alternative. Verify shielding and clearance separately. Trial-fit the printed housing before specifying interference. Metal housing fits may differ. |
| 小轴双支承<br>Small shaft supports | [NSK 6900ZZC3 10×22×6](https://s.taobao.com/search?q=NSK%206900ZZC3%2010%C3%9722%C3%976)<br>[资料 / Reference](https://www.oss.nsk.com/products/bearings/ball-bearings/deep-groove-ball-bearings/single-row-deep-groove-ball-bearings/6900zzc3-apn.html) | 2 只<br>2 bearings | 0 | 备选6900ZZ，游隙按轴和座实测；两支座中心距24<br>Alternative 6900ZZ. Determine clearance from actual shaft and housing measurements. Support centers are 24 apart. |
| 减速箱到小轴<br>Gearbox to small shaft | [NBK MJC-25-RD-8-10](https://s.taobao.com/search?q=NBK%20MJC-25-RD-8-10)<br>[资料 / Reference](https://www.nbk1560.com/en/products/coupling/couplicon/jaw_type/MJC-RD/) | 1 只<br>1 coupling | 0 | Ø25 长34，8与10孔，核D面、紧定、温升及对中<br>Ø25, length 34, bores 8 and 10. Check shaft flat, set screws, temperature rise and alignment. |
| 双臂扭矩接口<br>Torque transfer to both arms | [Ø12 夹紧式法兰轮毂](https://s.taobao.com/search?q=%C3%9812%20%E5%A4%B9%E7%B4%A7%E5%BC%8F%E6%B3%95%E5%85%B0%E8%BD%AE%E6%AF%82)<br>Ø12 clamping flange hub | 2 只<br>2 hubs | 0 | 目标外径34 长16，PCD24 四孔M4，未锁定现货，不按此孔系下单<br>Target OD 34, length 16, four M4 holes on PCD 24. No stock part confirmed. Do not order to this pattern. |
| 升降打印轮接口<br>Printed lift gear mounts | [薄型夹紧法兰 Ø10 和 Ø12](https://s.taobao.com/search?q=%E8%96%84%E5%9E%8B%E5%A4%B9%E7%B4%A7%E6%B3%95%E5%85%B0%20%C3%9810%20%E5%92%8C%20%C3%9812)<br>Low-profile clamping flanges Ø10 and Ø12 | 各 1 只<br>1 each | 0 | 外径32×4，凸台Ø20×8，PCD26 四孔 M3，未核到可装型号，需核夹缝及螺钉空间<br>OD 32 × thickness 4, boss Ø20×8, four M3 holes on PCD 26. No compatible model verified. Check clamp gap and screw clearance. |
| 轮毂紧固<br>Hub fasteners | [M4×25 与 M3×12 光杆包络](https://s.taobao.com/search?q=M4%C3%9725%20%E4%B8%8E%20M3%C3%9712%20%E5%85%89%E6%9D%86%E5%8C%85%E7%BB%9C)<br>M4×25 and M3×12 plain shank envelopes | 各 8 处<br>8 positions each | 0 | 仅占位长度，未含头、防松、螺母及垫片。先选轮毂再定实际螺栓<br>Placeholder lengths exclude heads, locking hardware, nuts and washers. Select hubs before specifying bolts. |

### 暂缓 / Defer · 销、衬套与支撑 / Pins, bushings and supports

| 用途 / Use | 规格与搜索 / Item and search | 单台 / Per unit | 本轮 / Buy now | 条件 / Checks |
|---|---|---|---|---|
| 前臂上销<br>Front arm upper pins | [Ø8×48 光销](https://s.taobao.com/search?q=%C3%988%C3%9748%20%E5%85%89%E9%94%80)<br>Ø8×48 smooth pins | 2 根<br>2 pins | 0 | 钢销切段目标；两侧双剪，端部防脱待定<br>Target cut length for steel pins. Double shear on both sides. End retention undecided. |
| 后臂上下销<br>Rear arm upper and lower pins | [Ø8×32 光销](https://s.taobao.com/search?q=%C3%988%C3%9732%20%E5%85%89%E9%94%80)<br>Ø8×32 smooth pins | 4 根<br>4 pins | 0 | 上2下2，切段或标准有头销；需复核挡圈和轴向间隙<br>Two upper and two lower. Cut stock or standard headed pins. Recheck retaining rings and axial clearance. |
| 腕叉与托架<br>Wrist clevis and bracket | [Ø8×18 定位连接](https://s.taobao.com/search?q=%C3%988%C3%9718%20%E5%AE%9A%E4%BD%8D%E8%BF%9E%E6%8E%A5)<br>Ø8×18 locating joint | 2 处<br>2 positions | 0 | 仅销位，需补抗转和紧固，不能只靠单销<br>Pin locations only. Add anti-rotation features and fasteners. A single pin is insufficient. |
| 滑动衬套<br>Plain bushings | [无油衬套 8×14×20 及 8×14×16](https://s.taobao.com/search?q=%E6%97%A0%E6%B2%B9%E8%A1%AC%E5%A5%97%208%C3%9714%C3%9720%20%E5%8F%8A%208%C3%9714%C3%9716)<br>Oil-free bushings 8×14×20 and 8×14×16 | 2 只及 4 只<br>2 and 4 bushings, respectively | 0 | 内径×外径×长，穿销配合和外圈防转待测，台架打印套不能替用<br>ID × OD × length. Test pin fit and outer sleeve resistance to rotation. Printed bench sleeves cannot substitute. |
| 肩部限位<br>Shoulder stops | [Ø6×14 固定销及 Ø6×10 随动销](https://s.taobao.com/search?q=%C3%986%C3%9714%20%E5%9B%BA%E5%AE%9A%E9%94%80%E5%8F%8A%20%C3%986%C3%9710%20%E9%9A%8F%E5%8A%A8%E9%94%80)<br>Ø6×14 fixed pins and Ø6×10 follower pin | 2 根及 1 根<br>2 fixed pins and 1 follower pin | 0 | 止挡片接口、支座承压和冲击未核<br>Stop plate interface, support bearing pressure and impact loads unverified. |
| 回转支撑<br>Base rotation support | [6816 80×100×10](https://s.taobao.com/search?q=6816%2080%C3%97100%C3%9710)<br>[资料 / Reference](https://www.misumi.com.cn/pr/vona/mech/nsk202002/) | 1 只<br>1 bearing | 0 | 单列轴承的倾覆力矩、压圈和间隙未核<br>Overturning moment capacity of the single-row bearing, retaining ring and clearance unverified. |
| 头转支撑<br>Head yaw support | [6805 25×37×7](https://s.taobao.com/search?q=6805%2025%C3%9737%C3%977) | 1 只<br>1 bearing | 0 | 竖轴 Ø25×17 与舵盘法兰均须匹配成品，未核<br>The Ø25×17 vertical shaft and servo horn flange must match available parts. Compatibility unverified. |
| 俯仰支撑<br>Pitch supports | [6804 20×32×7](https://s.taobao.com/search?q=6804%2020%C3%9732%C3%977) | 2 只<br>2 bearings | 0 | 两侧 Ø20×32 功能短轴与 Ø4×28 锁销各2，旧孔位仅作过渡，需现成适配件<br>Two Ø20×32 stub shafts and two Ø4×28 locking pins across the two sides. Legacy holes are temporary. Off-the-shelf adapters needed. |
| 机械止挡<br>Mechanical stops | [回转 Ø8×22 和 Ø8×20；头部 Ø5×12 及 Ø5×11、Ø5×14](https://s.taobao.com/search?q=%E5%9B%9E%E8%BD%AC%20%C3%988%C3%9722%20%E5%92%8C%20%C3%988%C3%9720%EF%BC%9B%E5%A4%B4%E9%83%A8%20%C3%985%C3%9712%20%E5%8F%8A%20%C3%985%C3%9711%E3%80%81%C3%985%C3%9714)<br>Base Ø8×22 and Ø8×20, head Ø5×12, Ø5×11 and Ø5×14 | 依次 1、2、3、2、1 根<br>1, 2, 3, 2 and 1 pins in order | 0 | 以总装限位销为准，头部驱动件确定后核姿态<br>Follow the assembly stop pins. Check poses once the head actuators are selected. |

### 暂缓 / Defer · 驱动与防护 / Actuation and protection

| 用途 / Use | 规格与搜索 / Item and search | 单台 / Per unit | 本轮 / Buy now | 条件 / Checks |
|---|---|---|---|---|
| 肩部及底座<br>Shoulder and base | [STEPPERONLINE 17HS15-1684S-PG27](https://s.taobao.com/search?q=STEPPERONLINE%2017HS15-1684S-PG27)<br>[资料 / Reference](https://www.omc-stepperonline.com/download/17HS15-1684S-PG27.pdf) | 2 台<br>2 motors | 0 | 另需限流驱动2；额定箱限3 N·m，未验证动态输出、回差、控制器、电源<br>Also requires two current-limiting drivers. Gearbox rated limit 3 N·m. Dynamic output, backlash, controller and power supply unverified. |
| 头转与俯仰<br>Head yaw and pitch | [ROBOTIS XC330-T288-T](https://s.taobao.com/search?q=ROBOTIS%20XC330-T288-T)<br>[资料 / Reference](https://emanual.robotis.com/docs/en/dxl/x/xc330-t288/) | 2 台<br>2 servos | 0 | 配舵盘2、TTL 总线和控制器，核孔位、连续扭矩和断电回落<br>Requires two horns, a TTL bus and a controller. Check hole pattern, continuous torque and drop on power loss. |
| 防坠和防夹<br>Fall and pinch protection | [负载侧常闭制动、独立承载捕获、全行程隔离罩](https://s.taobao.com/search?q=%E8%B4%9F%E8%BD%BD%E4%BE%A7%E5%B8%B8%E9%97%AD%E5%88%B6%E5%8A%A8%E3%80%81%E7%8B%AC%E7%AB%8B%E6%89%BF%E8%BD%BD%E6%8D%95%E8%8E%B7%E3%80%81%E5%85%A8%E8%A1%8C%E7%A8%8B%E9%9A%94%E7%A6%BB%E7%BD%A9)<br>Normally closed load-side brake, independent load catch and full-travel guard<br>[资料 / Reference](https://www.ace-ace.cn/cn/products/automation-control/profile-dampers/tubus-ta/ta.html) | 各 1 系统<br>1 system each | 0 | 桥脚M4×16两处仅空间。独立锚点与两根捕获路径须另定。低位两柱缓冲 TA12-5 仅参考<br>Two M4×16 bridge foot locations reserve space only. Independent anchors and two catch paths still need design. TA12-5 is a reference only for the two lower buffer posts. |

### 暂缓 / Defer · 屏幕、相机与音频 / Display, camera and audio

| 用途 / Use | 规格与搜索 / Item and search | 单台 / Per unit | 本轮 / Buy now | 条件 / Checks |
|---|---|---|---|---|
| 屏幕优先复用<br>Display, reuse first | [微雪 Waveshare 27478 3.4inch 800×800 LCD](https://s.taobao.com/search?q=%E5%BE%AE%E9%9B%AA%20Waveshare%2027478%203.4inch%20800%C3%97800%20LCD)<br>Waveshare 27478 3.4inch 800×800 LCD<br>[资料 / Reference](https://www.waveshare.net/w/upload/d/d0/3.4inch_800x800_LCD_2D.pdf) | 1 套<br>1 kit | 0 | 已有不重买，未持有先核 Ø115×17.1、背 M4 方距75、Mac 出图、HDMI 尾部和 USB-C 电源<br>Avoid duplicates. If absent, first check Ø115×17.1, rear M4 holes on a 75 square, Mac video output, HDMI rear clearance and USB-C power. |
| 相机优先复用<br>Camera, reuse first | [Arducam B0385 USB UVC 无麦](https://s.taobao.com/search?q=Arducam%20B0385%20USB%20UVC%20%E6%97%A0%E9%BA%A6)<br>Arducam B0385 USB UVC without microphone<br>[资料 / Reference](https://docs.arducam.com/UVC-Camera/USB2-UVC-Camera-Kit/Specs-and-Selection-Guide/) | 1 块<br>1 board | 0 | 已有无麦模块先量板、镜头、连接器。带麦版本不替换<br>Measure the existing mic-free board, lens and connector first. Do not substitute a microphone-equipped version. |
| 光学和手盖<br>Optics and manual cover | [透明或浅烟 1.5 平板、黑背膜、Ø19.6 透明窗、Ø2×43 销](https://s.taobao.com/search?q=%E9%80%8F%E6%98%8E%E6%88%96%E6%B5%85%E7%83%9F%201.5%20%E5%B9%B3%E6%9D%BF%E3%80%81%E9%BB%91%E8%83%8C%E8%86%9C%E3%80%81%C3%9819.6%20%E9%80%8F%E6%98%8E%E7%AA%97%E3%80%81%C3%982%C3%9743%20%E9%94%80)<br>Clear or lightly tinted 1.5 sheet, black backing film, Ø19.6 clear window and Ø2×43 pin | 各 1<br>1 each | 0 | 烟灰与透明先选样；相机只用透明窗，实测闭盖漏光<br>Compare tinted and clear samples first. Use only a clear camera window. Test for light leaks with the cover closed. |
| 线材优先复用<br>Cables, reuse first | [标准 HDMI 短头，USB-C 屏供电，USB2 UVC，运动控制与动力线](https://s.taobao.com/search?q=%E6%A0%87%E5%87%86%20HDMI%20%E7%9F%AD%E5%A4%B4%EF%BC%8CUSB-C%20%E5%B1%8F%E4%BE%9B%E7%94%B5%EF%BC%8CUSB2%20UVC%EF%BC%8C%E8%BF%90%E5%8A%A8%E6%8E%A7%E5%88%B6%E4%B8%8E%E5%8A%A8%E5%8A%9B%E7%BA%BF)<br>Short-plug standard HDMI, USB-C display power, USB2 UVC, motion control and power wiring | 各 1 路<br>1 run each | 0 | 已有先测。HDMI 目标外伸18，USB-C 21，束径14、弯径、余量及可抽插实测，未启用触控<br>Test existing cables first. Target projections are 18 for HDMI and 21 for USB-C. Verify Ø14 bundle, bend diameter, slack and connector access by measurement. Touch disabled. |
| 固定盘音频<br>Fixed plate audio | [独立 USB 麦、保持式断麦开关和隔离板、Ø28 扬声器和功放](https://s.taobao.com/search?q=%E7%8B%AC%E7%AB%8B%20USB%20%E9%BA%A6%E3%80%81%E4%BF%9D%E6%8C%81%E5%BC%8F%E6%96%AD%E9%BA%A6%E5%BC%80%E5%85%B3%E5%92%8C%E9%9A%94%E7%A6%BB%E6%9D%BF%E3%80%81%C3%9828%20%E6%89%AC%E5%A3%B0%E5%99%A8%E5%92%8C%E5%8A%9F%E6%94%BE)<br>Separate USB microphone, latching mic disconnect switch and isolation board, Ø28 speaker and amplifier | 各 1<br>1 each | 0 | 已有音频设备优先试用。必须切断麦供电及数据且避免反灌，独立播放；瞬时静音键不等价<br>Try existing audio equipment first. Disconnect both microphone power and data, prevent backfeeding and keep playback independent. A momentary mute button is insufficient. |

## 已移除 / Removed

| 用途 / Use | 规格与搜索 / Item and search | 单台 / Per unit | 本轮 / Buy now | 条件 / Checks |
|---|---|---|---|---|
| 旧传动<br>Legacy drive | HTD 皮带、带轮、张紧轮、键槽轴、平键、金属打印<br>HTD belt, pulleys, tensioner, keyed shaft, parallel key and metal printing | 0 | 0 | 升降与回转均采用 PLA 齿轮，本版无定制金属订单<br>Lift and base rotation both use PLA gears. No custom metal orders for this revision. |

## 不买，仅供历史参考 / Do not buy · Historical references only

| 用途 / Use | 规格与搜索 / Item and search | 单台 / Per unit | 本轮 / Buy now | 条件 / Checks |
|---|---|---|---|---|
| 未冻结制动器<br>Brake candidate | 辉达 HDWZ1-10 24V T轴Ø12<br>辉达 HDWZ1-10 24V T-shaft Ø12<br>[历史 / Archive](https://item.taobao.com/item.htm?id=742385735330&skuId=5292291883188) | 0 | 0 | 历史页面 2026-12-17 上海约13时 ¥260 显示有货；轴长、孔系、动态和热未核<br>Historical listing around 13:00 Shanghai time on 2026-12-17 showed ¥260 and in stock. Shaft length, hole pattern, dynamic and thermal performance unverified. |
| 未冻结制动器<br>Brake candidate | SDZ1-15 24V<br>[历史 / Archive](https://item.taobao.com/item.htm?id=845057074532&skuId=5791711546854) | 0 | 0 | 同次历史显示 ¥270，现货未核，外形风险<br>Same historical snapshot showed ¥270. Stock unverified. Possible clearance issues. |
| 未冻结制动器<br>Brake candidate | 拓瑞达 TEB-S130YC<br>[历史 / Archive](https://item.taobao.com/item.htm?id=1060941526050) | 0 | 0 | 同次历史显示 ¥750，装配图和现货未核<br>Same historical snapshot showed ¥750. Assembly drawing and stock unverified. |
| 旧接口及连续旋转<br>Legacy interface and continuous rotation | mayr size 4 旧四孔桥、滑环、带麦相机<br>Old mayr size 4 four-hole bridge, slip ring and camera with microphone | 0 | 0 | 保持有限角；不沿用 R1 旧桥加工图<br>Retain limited rotation. Do not reuse the R1 bridge machining drawing. |
