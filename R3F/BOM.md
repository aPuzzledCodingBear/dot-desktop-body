# R3F · 圆脸原型采购 / Round prototype sourcing

[CSV 含淘宝搜索及原厂资料 / CSV with Taobao searches and references](BOM.csv)

数量均按缺件计，已有不重买。国内价格库存未核，搜索链接不代表在售。规格以 mm 为单位。  
Reuse existing parts. Stock and price unknown. Search links do not confirm availability. Dimensions in mm.

## A · 先做声画及干装 / Media and dry fit

用途 / Use | 型号 / Model | 单机或台架 / Qty | 先买 / First | 条件 / Checks
---|---|---|---|---
圆屏 / LCD | [Waveshare 27478 HDMI 3.4inch 800×800](https://www.waveshare.com/wiki/3.4inch_800x800_LCD) | 1 | 1 | 已有复用。Ø115×17.1、M4 75×75。先验 Mac 出图，不买 DSI 或 USB 水冷屏。<br>Ø115×17.1, 75×75 M4 pattern. Reuse first. Check Mac video before fitting. No DSI or USB monitor.
无麦摄像头 / Mic-free camera | [Arducam B0385 OV9782 USB UVC](https://docs.arducam.com/UVC-Camera/USB2-UVC-Camera-Kit/Specs-and-Selection-Guide/) | 1 | 1 | 确认准确 SKU 无麦，38×38 板，M12 镜头伸出和插座待量，托杯可重打。<br>38×38 board and M12 lens. Exact mic-free SKU only. Measure lens and connector before reprinting cup.
外接测试 / External test | [标准 HDMI + USB-C 5V 1A + USB2 UVC 数据线 / standard HDMI, USB-C supply and UVC data cable](https://www.waveshare.com/wiki/3.4inch_800x800_LCD) | 1+1+1 | 0–1 each | 先用随件和现有线。HDMI 仅传图，屏独立供电，UVC 用数据口。Mac 静态 HDMI 表情可独立验证。官方描述手机 App 通话，在 Mac 上与同一房间的同一 Dot 通话、摄像头接入与实时表情同步未验，不影响断电试装。<br>Static HDMI expressions are independent of Dot integration. Official guidance describes mobile app calls. Same-room Mac calls with the same Dot, camera integration and live expression sync are unverified and do not block dry fitting. Reuse HDMI, separate 5V supply and USB data lead. No touch required.
打印 / Filament | [Bambu PLA Basic 1.75 mm 1 kg](https://wiki.bambulab.com/filament-acc/abs-asa-pc/bambu_pla_basic_technical_data_sheet.pdf) | 按切片 / slice | 0–1 | 仅补缺料，先打屏托和压条。<br>Use remaining PLA first for cradle and straps.
半臂 / Link ties | M3×16 + M3×12 内六角圆柱头 + M3 六角螺母 / socket head cap screws and hex nuts | 6+8+14 | 6+8+14 | 按头 Ø5.5×3、螺母对边 5.5 厚 2.4，干装试件。M3×12、M3×16 用于摇臂，不能替代两颗候选压条螺钉 M3×18。<br>Head Ø5.5×3 and 5.5 across flats × 2.4 nut. Use M3×12 and M3×16 on links only. They cannot replace the two proposed M3×18 strap screws. Socket caps and hex nuts for dry fit only. Verify recesses.
检具 / Jig pins | [Ø8×40 h7 光销 / plain pins](https://m.misumi.com.cn/seojingtai/yuanzhuxiao.html) | 2 | 0–2 | 仅两套手动叉规，已有光轴短段可复用。<br>Reuse Ø8 stock if available. Two loose bench gauges only, not retained pivots.

## B · 可选独立单元样件 / Optional isolated bench units only

用途 / Use | 型号 / Model | 单机或台架 / Qty | 先买 / First | 条件 / Checks
---|---|---|---|---
头转和俯仰 / Pan and tilt | [ROBOTIS XC330-T288-T](https://emanual.robotis.com/docs/en/dxl/x/xc330-t288/) | 2 | 1 | 先一台验舵盘及座。20×34×26，11.1 V 堵转 0.92 N·m，0.80 A。不能据此推连续保持。第二台待热态保持验证。<br>20×34×26. At 11.1 V, stall is 0.92 N·m at 0.80 A. One sample for horn fit. Stall rating only. Verify thermal hold before second unit.
舵机适配器 / Servo interface | [ROBOTIS U2D2 USB TTL](https://emanual.robotis.com/docs/en/parts/interface/u2d2/) | 1 | 0–1 | 已有兼容接口复用。两台 TTL 共总线不同 ID，U2D2 不供电。<br>Reuse compatible interface. Separate IDs on one TTL bus. External power required.
舵机供电 / Servo supply | [U2D2 Power Hub Board + 3P TTL + 11.1 V 稳压限流电源 / regulated current-limited supply](https://emanual.robotis.com/docs/en/parts/interface/u2d2/) | 1 set | 0–1 set | 核插头、极性、线包，建议单台台架电源容量≥1 A，禁止接 24 V 或满充 12.6 V。PHB 仅配电，需另接电源。XC330-T288-T 允许 6.5–12.0 V，推荐 11.1 V。原厂盒装列有 X3P 线和 PHB 短连线，到货核对。<br>The PHB distributes external power. XC330-T288-T input is 6.5–12.0 V, recommended 11.1 V. Factory packing lists include X3P and short PHB leads. Confirm contents on receipt. Check connectors and polarity. Single-unit regulated supply ≥1 A capacity. Never connect the servo directly to the 24 V stepper supply or a fully charged 12.6 V pack.
肩与底转 / Shoulder and base | [STEPPERONLINE 17HS15-1684S-PG27](https://www.omc-stepperonline.com/nema-17-stepper-motor-bipolar-l-40mm-w-gear-ratio-27-1-planetary-gearbox-17hs15-1684s-pg27) | 2 | 1 | 先共用样机测轴、回差和噪声。26.85:1、1.68 A/相、Ø8×20 D段15，箱限3 N·m。核机身与减速箱 40+35，箱限不保证动态输出。<br>26.85:1, 1.68 A per phase, Ø8×20 with 15 flat, 3 N·m limit. Check noise. One shared sample. Verify 40+35 body, shaft and play. Gearbox limit does not guarantee dynamic torque.
步进驱动 / Stepper drive | [STEPPERONLINE DM332T](https://files.omc-stepperonline.com/DM332T_Manual.pdf) | 2 | 1 | 每轴独立。24 V 台架，手册 2.24 A 峰值档为 1.60 A RMS。限流空载验证，核版本。<br>24 V bench. The manual lists 2.24 A peak as 1.60 A RMS. One driver per axis. Check hardware revision, peak vs RMS and control levels. Isolated unloaded test only.
步进配套 / Stepper bench | 24 V DC 限流电源 + PUL/DIR 脉冲发生器 / current-limited supply and pulse generator | 1 set | 0–1 set | 先用已有台架，核驱动器光耦电流和脉冲电平。整机电源容量另定。脉冲信号须由独立控制器提供。<br>Size the final supply separately. Reuse bench supply and pulse source. Verify optocoupler and timing. Use a separate pulse controller.

## C · 等实测再买 / Hold for measurements

用途 / Use | 型号 / Model | 单机或台架 / Qty | 先买 / First | 条件 / Checks
---|---|---|---|---
内走线 / Internal leads | 短头 HDMI 18×22×12 + USB-C 21×13×12 mm / short-body plugs | 1+1 | 0 | 量规顺序长宽厚。34 长 HDMI 碰相机，上 USB-C 碰压条。核下口 PWR 与线尾。<br>A 34 mm HDMI body hits the camera. The upper USB-C plug hits the strap. Length × width × depth gauges. Confirm lower PWR label and strain relief before ordering.
圆脸 / Face | 浅烟 PMMA Ø183×1.5 + 透明 Ø19.6×1.5 + 黑遮光膜 / smoked PMMA, clear window and opaque mask | 1+1+1 | 0 | 相机开孔 Ø20，中心比面板中心高63。先测试透光、黑底及反射。<br>Ø20 aperture. Camera window clear at +63. Check reflections, brightness and black level before cutting.
屏固定 / LCD retention | [M4×待量 / TBD + M3×18 + M3×10](https://www.waveshare.net/w/upload/d/d0/3.4inch_800x800_LCD_2D.pdf) | 4+2+4 | 0 | 4 颗 M4 穿过 4 mm 厚压条，量孔深再选长度。厂图 M2.5 另属一组。压条候选 2 颗 M3×18，后盖 4 颗 M3×10，先试 Ø2.5 底孔。<br>Measure thread depth before choosing the length of the four M4 screws for the 4 mm straps. The M2.5 pattern is separate. Trial two M3×18 for straps and four M3×10 for the back with Ø2.5 pilot holes.
镜头盖 / Shutter | Ø2×43 光销 / plain pin | 1 | 0 | 先量 Ø2.3 孔和止退空间。核转动阻力与漏光。<br>Measure Ø2.3 holes. Check hinge friction, end retention and light leakage.
音频 / Audio | 独立 USB 麦 + 保持式硬断开关与隔离板 + Ø28 扬声器及功放 / separate USB mic, latching cut switch, isolation board, speaker and amplifier | 1 each | 0 | 固定盘占位。断麦时扬声器仍播放，重启重插无输入回退。<br>Fixed-base placeholder. Independent mic cut, speaker stays live. Verify no fallback after reconnect and reboot.
主轴 / Main shaft | S45C Ø12×250 h6 | 1 | 0 | 研磨光轴成品或切段。双端止退未定。<br>Ground stock or cut length. Retention unresolved.
小轴 / Jackshaft | S45C Ø10×54 h6 | 1 | 0 | 切段，外伸仅0.5，先定止推方案。<br>Cut stock. Only 0.5 projection. Resolve axial restraint first.
主轴承 / Main bearings | NSK 6001CM 12×28×8 | 2 | 0 | 中心 ±84，实测轴和打印座配合。<br>Verify fits at ±84 before ordering pairs.
小轴承 / Jack bearings | NSK 6900ZZC3 10×22×6 | 2 | 0 | 中心46及80，跨距34，先核游隙。<br>Centres 46 and 80. Verify clearance and seat spacing 34.
底转 / Base bearing | 6816 80×100×10 | 1 | 0 | 待核轴向与倾覆载荷。<br>Check thrust and overturning loads.
头转 / Pan bearing | 6805 25×37×7 | 1 | 0 | 先定舵盘、主销与止推。<br>Confirm horn and spindle retention.
俯仰 / Pitch bearings | 6804 20×32×7 | 2 | 0 | 需实测试座和轴肩。<br>Check trial seats and shaft shoulders.
联轴器 / Coupler | NBK MJC-25-RD-8-10 | 1 | 0 | Ø25×34 占位，小轴插入12.5。核夹持扭矩与工具通道。<br>Ø25×34 envelope, 12.5 insertion. Check grip depth, torque and tool access.
小轮 / Pinion hub | [goBILDA 1301-0016-0010](https://www.gobilda.com/1301-series-clamping-hub-10mm-bore/) | 1 | 0 | Ø10，方距16，需抗滑数据。<br>Ø10 bore. 16 square pattern. Slip torque unverified.
大轮和双臂 / Wheel and arms | [goBILDA 1301-0016-0012](https://www.gobilda.com/1301-series-clamping-hub-12mm-bore/) | 3 | 0 | Ø12，止口14，夹紧和螺纹待验。<br>Ø12 bore, Ø14 pilot. Check clamp capacity, thread and access.
法兰 / Flange screws | M4×20 + M4×30 低头 + Ø9×1 垫圈 / low heads and washers | 8+8+8 | 0 | 头 Ø7.6×2.2，旋入7，候选包络。<br>Ø7.6×2.2 heads. Low heads, nominal engagement 7. Verify seating.
铰接 / Pivots | Ø8×48 + Ø8×32 + Ø8×18 | 2+4+2 | 0 | 光销或切段，最后一项为腕叉定位，防脱未定。<br>Pins or cut rod. Wrist location last. Verify retention.
衬套 / Bushings | 8×14×20 + 8×14×16 | 2+4 | 0 | 压配后核间隙。<br>Verify running clearance after insertion.
机械挡销 / Stop pins | Ø6×14 + Ø8×22 + Ø8×20 + Ø5×12 + Ø5×11 + Ø5×14 + Ø4×28 | 3+1+2+3+2+1+2 | 0 | 按模型顺序，末项为俯仰横锁销，未核材料和锁止。<br>Model sizes only. Last pair are pitch cross pins. Material and restraint TBD.
固定 / Bench fixing | 480×380×18 多层板 + F夹 + M5×25 螺栓螺母 / plywood, F-clamps, bolts and nuts | 1+2+4 | 0 | 先核桌厚、走线槽和夹深，夹具不属于产品。<br>Measure desk, routing and clamp throat. Separate fixture.
制动与隔离 / Safety | 常闭制动 + 独立承载捕获 + 防夹隔离 / normally closed brake, independent arrest and pinch protection | 1 each | 0 | 未冻结，吊眼、缓冲和齿轮均不能单独防坠。<br>Gears alone cannot arrest a fall. No rated restraint or verified guarding. Eyelets and stops are insufficient.

## D · 不买 / Exclude

用途 / Use | 型号 / Model | 单机或台架 / Qty | 先买 / First | 条件 / Checks
---|---|---|---|---
排除 / Exclude | HDWZ1-10 / SDZ1-15 / TEB-S130YC / mayr 旧桥 / 滑环 / 带麦相机 / 皮带 / 定制金属打印 / legacy brake bridge, slip ring, mic-equipped camera, belt and custom metal printing | 0 | 0 | 接口未定或已取消。<br>Unverified or removed. No order.
