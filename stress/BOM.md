# B5-R1 采购复核 · 单台增改清单

> [!CAUTION]
> **禁加工、禁下单、禁通电。现有 R1 制动桥不能直装 mayr size 4。不得按本目录 STEP/STL 为该制动器钻孔或加工。**
>
> R1 是 52 mm 方形四孔、45 mm 轴向占位。[mayr 图册第4页](https://www.mayr.com/produkte/dokumentationen/bremsen/roba-stop-m/k_891_v18_en_14_04_2021.pdf#page=4)及[手册表2](https://www.mayr.com/produkte/dokumentationen/bremsen/roba-stop-m/b.8.1.en.pdf#page=9)的直装接口为 Ø72 节圆、3×120°、3×M4。图册一种法兰变体 L4=47.5 mm，不能将其与直装孔系拼用。取得完整订货码对应图纸后，须重画桥板并复核摩擦面、轮毂、出线、轴向堆叠、螺纹及干涉。
>
> [手册表7](https://www.mayr.com/produkte/dokumentationen/bremsen/roba-stop-m/b.8.1.en.pdf#page=11)磨合后标称8 N·m，−20% 至 +40% 即6.4–11.2 N·m。按水平两倍静载与0.20 kg 等效臂重，下限对应上部约2.31 kg。2.52 kg 需6.94 N·m，低公差边不满足。承力侧至少筛查11.2 N·m。原四孔8 N·m 计算只作历史对照。动态冲击、响应和摩擦功须独立验证，仍缺独立防坠与防夹。
>
> [查看三孔接口、11.2 N·m 有限元复算和下一版验收条件](BRAKE.md)。

[返回分析](README.md) · [原四轴清单](../B5/BOM.md)。下表覆盖升降与装屏改动，冲突项按此页暂停。除末尾淘宝快照明确列出的项目外，价格、库存、交期及大陆渠道具体可发货尾码均未核。厂商数据用于筛选，未询价、未下单。[米思米中国 NSK 入口](https://www.misumi.com.cn/pr/vona/mech/nsk202002/)供核对大陆渠道。尺寸 mm，扭矩 N·m。

|项目与数量|厂商资料与接口|处理决定|
|---|---|---|
|升降减速电机 ×1|[StepperOnline 17HS15-1684S-PG27 图纸](https://www.omc-stepperonline.com/download/17HS15-1684S-PG27.pdf)，42.3 方、机身长40，箱 Ø36×35，D8 外伸20，1.68 A，减速箱允许3、瞬时5，径向100 N、轴向50 N|保留作台架候选。0.39 是裸机保持扭矩。须取实际转速曲线和温升，核低速共振、箱体允许弯矩，禁止直接挂高预紧带。|
|联轴器 ×1|[NBK MJC-25-RD-8-10](https://www.nbk1560.com/en/products/coupling/couplicon/jaw_type/MJC-RD/)，Ø25×34、每侧轮毂长12、紧定螺钉，额定7.2、最大14.4，零背隙范围仅0.4|两端插入12，负载可能有回差。核 D 面、紧定防滑及 30°C 以上降额，取实际锁紧扭矩与偏差反力。|
|独立小轴支承 ×2|[NSK 6900ZZC3](https://www.oss.nsk.com/products/bearings/ball-bearings/deep-groove-ball-bearings/single-row-deep-groove-ball-bearings/6900zzc3-apn.html)，10×22×6，C/C₀ 2970/1270 N|最重139.36 N，静比9.11。7厚座，两座同镗，校游隙与轴向定位。|
|主轴承 ×2|[NSK 6001CM](https://www.oss.nsk.com/kr/products/bearings/ball-bearings/deep-groove-ball-bearings/single-row-deep-groove-ball-bearings/6001cm-apn.html)，12×28×8，5600/2370 N|CM 游隙与配合待核。静比不能代替小角摆动磨损寿命。|
|定制钢轴各1、键共5、制动轮毂1|[米思米中国 SFHKR 轴材参考](https://www.misumi.com.cn/pdf/fa/2015/p667.pdf#page=1)，S45C h7 系列。主轴 Ø12×226，4×4 键四处。小轴 Ø10×45，3×3×14 键。轮毂孔12、长10、外径23.8 为试排|目录轴不能直接替代分度键槽轴。按材证、磨削及热处理后尺寸验收。轴承段另定公差，定制圆角、挡肩、隔套及锁止。制动原厂转子未定前禁加工。|
|同步带1、轮各1|HTD 288-3M-9，96齿，30T/60T，孔10/12，节径28.65/57.30，中心距75.1304|Gates 工业目录第77页列 288-3M-09 / 9293-2226，许用拉力及大陆库存未核。必须复核小轮包角、啮合齿数、齿剪、调张行程和侧挡；CAD 光轮不含齿形。|
|常闭保持制动 ×1，直装已排除|[mayr 中国 ROBA-stop M](https://www.mayr.com/zh/products/an-quan-zhi-dong-qi/gong-ye-zhi-dong-qi/roba-stop-m~55)，保持型 size 4，8，Ø92，孔10–15|取孔12配置。45轴向、52方孔距、轮毂与电压均未获配置图确认。须核动态扭矩、响应、单次及累计摩擦功。未满足前禁买。|
|备选制动，数量0|[三木 BXR-08-10-012](https://www.mikipulley.co.jp/cn/electromagnetic-clutches-brakes/offbrakes/holding/bxr)，12，24 V，1.2 kg，A93.5、K27、d20、键6、最大孔25|超 Ø92 且孔不符。需另改承力结构与质量预算，排除直接替换。|
|被动接挡柱2、缓冲件2|[ACE 中国 TA](https://www.ace-ace.cn/cn/products/automation-control/profile-dampers/tubus-ta/ta.html) · [安装表](https://www.ace-ace.com/media/msimages/pdf/ACE_TUBUS_TA_Operating-Mounting_EN_21_22_0019.pdf#page=3) TA12-5，Ø12×11、M3、压后 Ø15、行程5，2 J，紧急3 J|限位环内径16，仅用4.8行程。额定能量不能直接套用，须查力程曲线、斜触、反弹、循环和螺钉净空。无自锁。|
|独立防坠器，对照数量0|[SITEMA KRP 25 / KR 025 31](https://www.sitema.de/wp-content/uploads/datenblaetter/en/absturzsicherungen/SITEMA-TI-A12-EN.pdf)，杆25，10 kN|工业直线气动方案与无导轨布局不兼容。未找到已验证能装入本机构的独立旋转锁止器，仍属缺项。|
|机加工件一套|6061-T6 四臂、双主座、双小轴座、制动桥、两接挡柱、叉架、回转板及垫块。[改件](parts/)|先核孔边距和实体质量。M4 8.8 底脚每件两枚、制动脸四枚为设计假设。盲孔须改底孔攻丝或贯穿锁母，长度和扭矩待定。|
|显示器1、视频与供电各1|[微雪 27478 原厂图](https://www.waveshare.net/w/upload/d/d0/3.4inch_800x800_LCD_2D.pdf)，背面四 M4，标准 HDMI、独立 USB-C|优先比对外伸≤18的短 HDMI 或转角头、≤21的 USB-C 样件。以实际插头和出线量规复验，勿直接囤线。触控未计。|

先取厂图与样件尺寸并称重，再冻结轴系。优先核制动器和独立锁止路径，然后核带与减速箱。暂缓成套加工和带电测试。

## 淘宝制动器核验记录

2026-12-17 上海时间约 13:00 的内置浏览器页面快照记录。每台三选一，当前放行数量均为 0。价格为当时对应选项的页面显示，未核运费、交期、实库存与最终成交价。未联系商家或下单。

|型号与商品入口|当时页面|与 R1 的关系|
|---|---|---|
|[辉达 HDWZ1-10](https://item.taobao.com/item.htm?id=742385735330&skuId=5292291883188) Ø90、T轴 Ø12、24 V|¥260，显示有货|优先核图。相对 Ø92 占位单边仅余1 mm。T 面定义、有效轴长、孔系、总厚与原 Ø12 键轴兼容性均未知。|
|[SDZ1-15](https://item.taobao.com/item.htm?id=845057074532&skuId=5791711546854) 24 V|¥270，库存未核|参考标准尺寸超现有空间，暂排除直装。[同系列厂商参考](https://www.tqbrake.com/product/44-cn.html)无法证明此 SKU 的外形。|
|[拓瑞达 TEB-S130YC](https://item.taobao.com/item.htm?id=1060941526050)|¥750，库存未核|未核到对应装配图，无法确定安装空间、孔轴接口或额定工况。|

未找到能将这三个具体商品与完整公开厂图一一对应的证据。型号尾数不能代替保证扭矩。须核失电动作、磨合前后保持下限、动态扭矩与延迟、摩擦功、持续通电功耗、温升、出线及拆装。不得套用 mayr 的公差或 R1 孔系。见 [PI、铝与成本复核](PI.md)。
