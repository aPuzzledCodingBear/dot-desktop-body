# R3 ｜上海单台采购单

**本轮只做桌面断电样件。** 有普通 PLA、胶带、卡尺就复用。两副叉座同时装配需 Ø8×40 光销两根，分开试可共用一根。仅试齿轮时连销也不用买。其余点击链接先看规格，暂缓项不要加总付款。

[下载 Excel 可读 CSV](BOM.csv) · [断电 STL](bench/) · [装配与安全边界](README.md) · [逐件 CAD 体积与分组](routes.csv)

淘宝列为按规格预填的搜索入口，不代表已核上架；参考列是厂商资料或明确标注的历史商品页。当前环境未能打开内置淘宝浏览器。除“不买”列保留的历史快照外，上海实付价、运费、交期及库存均未知。没有向店家询价。尺寸 mm，轴承/套按内径×外径×宽。总装紧固件、胶缝、护罩接口和电源未冻结，表中占位数量只供核型。


## 现在可以买的物料

|用途|规格与搜索|单台|本轮|条件|资料|
|---|---|---|---|---|---|
|打印|[拓竹 PLA Basic 1.75 mm 1 kg 带盘](https://s.taobao.com/search?q=%E6%8B%93%E7%AB%B9%20PLA%20Basic%201.75%20mm%201%20kg%20%E5%B8%A6%E7%9B%98)|1 卷试样|余料不足再补 1 卷|优先用现有普通 PLA，单侧试件及检具净实体约 416 g，建议留 600 g 以上，不含失败重印|[参考](https://wiki.bambulab.com/filament-acc/abs-asa-pc/bambu_pla_basic_technical_data_sheet.pdf)|
|两副台架叉座|[圆柱销 8×40 h7 两端倒角 光面](https://s.taobao.com/search?q=%E5%9C%86%E6%9F%B1%E9%94%80%208%C3%9740%20h7%20%E4%B8%A4%E7%AB%AF%E5%80%92%E8%A7%92%20%E5%85%89%E9%9D%A2)|2 根|2 根|仅供手动试配，16与20宽叉各1，实测 Ø8，亦可用现成 Ø8 光轴短段；不代替整机锁止销|[参考](https://m.misumi.com.cn/seojingtai/yuanzhuxiao.html)|
|固定半臂|[美纹纸胶带 18 mm](https://s.taobao.com/search?q=%E7%BE%8E%E7%BA%B9%E7%BA%B8%E8%83%B6%E5%B8%A6%2018%20mm)|1 卷|已有就 0|仅临时合拢两半，手托无载，不用胶带承力|—|
|尺寸复核|[数显卡尺 0–150 mm](https://s.taobao.com/search?q=%E6%95%B0%E6%98%BE%E5%8D%A1%E5%B0%BA%200%E2%80%93150%20mm)|1 把|已有就 0|量孔、轴径和齿轮中心距，量程不够测外宽时另用钢尺|—|

## 整机实测后再买

|用途|规格与搜索|单台|本轮|条件|资料|
|---|---|---|---|---|---|
|总装底板|[多层板 480×380×18](https://s.taobao.com/search?q=%E5%A4%9A%E5%B1%82%E6%9D%BF%20480%C3%97380%C3%9718)|1 张|0|本地裁切，中央40宽向后贯通槽，四孔 X/Y 均±64，核桌边与走线|—|
|桌夹|[带防滑垫 F 夹 夹深≥60 mm](https://s.taobao.com/search?q=%E5%B8%A6%E9%98%B2%E6%BB%91%E5%9E%AB%20F%20%E5%A4%B9%20%E5%A4%B9%E6%B7%B1%E2%89%A560%20mm)|2 把|0|先量桌厚与底部障碍；开口至少桌厚+18+垫片，CAD仅上压块空间|—|
|底板连接|[内六角圆柱头螺钉 M5×25 全牙 8.8级 配 M5 螺母](https://s.taobao.com/search?q=%E5%86%85%E5%85%AD%E8%A7%92%E5%9C%86%E6%9F%B1%E5%A4%B4%E8%9E%BA%E9%92%89%20M5%C3%9725%20%E5%85%A8%E7%89%99%208.8%E7%BA%A7%20%E9%85%8D%20M5%20%E8%9E%BA%E6%AF%8D)|4 套|0|底面 Ø10.5 深5.5，模型头和螺母为包络，需核防松、垫片及木板抗压|—|
|侧挡|[透明 PC 板 3×205×217](https://s.taobao.com/search?q=%E9%80%8F%E6%98%8E%20PC%20%E6%9D%BF%203%C3%97205%C3%97217)|2 片|0|左右各1，另需固定角码和前后隔离，先核销与检修，非完整护栏|—|
|主轴|[Ø12×250 h6 研磨光轴 S45C](https://s.taobao.com/search?q=%C3%9812%C3%97250%20h6%20%E7%A0%94%E7%A3%A8%E5%85%89%E8%BD%B4%20S45C)|1 根|0|成品或切段倒角，跳动、夹紧面、双端锁止待核，无键|[参考](https://www.misumi.com.cn/pdf/fa/2015/p667.pdf)|
|小轴|[Ø10×45 h6 研磨光轴 S45C](https://s.taobao.com/search?q=%C3%9810%C3%9745%20h6%20%E7%A0%94%E7%A3%A8%E5%85%89%E8%BD%B4%20S45C)|1 根|0|切段倒角，末端只伸出轴承2 mm，需更改防脱后冻结长度|—|
|主轴双支承|[NSK 6001CM 12×28×8](https://s.taobao.com/search?q=NSK%206001CM%2012%C3%9728%C3%978)|2 只|0|通用尺寸备选 6001ZZ，防尘与游隙另核；打印座先试配，不照搬金属座过盈|[参考](https://www.oss.nsk.com/kr/products/bearings/ball-bearings/deep-groove-ball-bearings/single-row-deep-groove-ball-bearings/6001cm-apn.html)|
|小轴双支承|[NSK 6900ZZC3 10×22×6](https://s.taobao.com/search?q=NSK%206900ZZC3%2010%C3%9722%C3%976)|2 只|0|备选6900ZZ，游隙按轴和座实测；两支座中心距24|[参考](https://www.oss.nsk.com/products/bearings/ball-bearings/deep-groove-ball-bearings/single-row-deep-groove-ball-bearings/6900zzc3-apn.html)|
|减速箱到小轴|[NBK MJC-25-RD-8-10](https://s.taobao.com/search?q=NBK%20MJC-25-RD-8-10)|1 只|0|Ø25 长34，8与10孔，核D面、紧定、温升及对中|[参考](https://www.nbk1560.com/en/products/coupling/couplicon/jaw_type/MJC-RD/)|
|双臂扭矩接口|[Ø12 夹紧式法兰轮毂](https://s.taobao.com/search?q=%C3%9812%20%E5%A4%B9%E7%B4%A7%E5%BC%8F%E6%B3%95%E5%85%B0%E8%BD%AE%E6%AF%82)|2 只|0|目标外径34 长16，PCD24 四孔M4，未锁定现货，不按此孔系下单|—|
|升降打印轮接口|[薄型夹紧法兰 Ø10 和 Ø12](https://s.taobao.com/search?q=%E8%96%84%E5%9E%8B%E5%A4%B9%E7%B4%A7%E6%B3%95%E5%85%B0%20%C3%9810%20%E5%92%8C%20%C3%9812)|各 1 只|0|外径32×4，凸台Ø20×8，PCD26 四孔 M3，未核到可装型号，需核夹缝及螺钉空间|—|
|轮毂紧固|[M4×25 与 M3×12 光杆包络](https://s.taobao.com/search?q=M4%C3%9725%20%E4%B8%8E%20M3%C3%9712%20%E5%85%89%E6%9D%86%E5%8C%85%E7%BB%9C)|各 8 处|0|仅占位长度，未含头、防松、螺母及垫片。先选轮毂再定实际螺栓|—|
|前臂上销|[Ø8×48 光销](https://s.taobao.com/search?q=%C3%988%C3%9748%20%E5%85%89%E9%94%80)|2 根|0|钢销切段目标；两侧双剪，端部防脱待定|—|
|后臂上下销|[Ø8×32 光销](https://s.taobao.com/search?q=%C3%988%C3%9732%20%E5%85%89%E9%94%80)|4 根|0|上2下2，切段或标准有头销；需复核挡圈和轴向间隙|—|
|腕叉与托架|[Ø8×18 定位连接](https://s.taobao.com/search?q=%C3%988%C3%9718%20%E5%AE%9A%E4%BD%8D%E8%BF%9E%E6%8E%A5)|2 处|0|仅销位，需补抗转和紧固，不能只靠单销|—|
|滑动衬套|[无油衬套 8×14×20 及 8×14×16](https://s.taobao.com/search?q=%E6%97%A0%E6%B2%B9%E8%A1%AC%E5%A5%97%208%C3%9714%C3%9720%20%E5%8F%8A%208%C3%9714%C3%9716)|2 只及 4 只|0|内径×外径×长，穿销配合和外圈防转待测，台架打印套不能替用|—|
|肩部限位|[Ø6×14 固定销及 Ø6×10 随动销](https://s.taobao.com/search?q=%C3%986%C3%9714%20%E5%9B%BA%E5%AE%9A%E9%94%80%E5%8F%8A%20%C3%986%C3%9710%20%E9%9A%8F%E5%8A%A8%E9%94%80)|2 根及 1 根|0|止挡片接口、支座承压和冲击未核|—|
|回转支撑|[6816 80×100×10](https://s.taobao.com/search?q=6816%2080%C3%97100%C3%9710)|1 只|0|单列轴承的倾覆力矩、压圈和间隙未核|[参考](https://www.misumi.com.cn/pr/vona/mech/nsk202002/)|
|头转支撑|[6805 25×37×7](https://s.taobao.com/search?q=6805%2025%C3%9737%C3%977)|1 只|0|竖轴 Ø25×17 与舵盘法兰均须匹配成品，未核|—|
|俯仰支撑|[6804 20×32×7](https://s.taobao.com/search?q=6804%2020%C3%9732%C3%977)|2 只|0|两侧 Ø20×32 功能短轴与 Ø4×28 锁销各2，旧孔位仅作过渡，需现成适配件|—|
|机械止挡|[回转 Ø8×22 和 Ø8×20；头部 Ø5×12 及 Ø5×11、Ø5×14](https://s.taobao.com/search?q=%E5%9B%9E%E8%BD%AC%20%C3%988%C3%9722%20%E5%92%8C%20%C3%988%C3%9720%EF%BC%9B%E5%A4%B4%E9%83%A8%20%C3%985%C3%9712%20%E5%8F%8A%20%C3%985%C3%9711%E3%80%81%C3%985%C3%9714)|依次 1、2、3、2、1 根|0|以总装限位销为准，头部驱动件确定后核姿态|—|
|肩部及底座|[STEPPERONLINE 17HS15-1684S-PG27](https://s.taobao.com/search?q=STEPPERONLINE%2017HS15-1684S-PG27)|2 台|0|另需限流驱动2；额定箱限3 N·m，未验证动态输出、回差、控制器、电源|[参考](https://www.omc-stepperonline.com/download/17HS15-1684S-PG27.pdf)|
|头转与俯仰|[ROBOTIS XC330-T288-T](https://s.taobao.com/search?q=ROBOTIS%20XC330-T288-T)|2 台|0|配舵盘2、TTL 总线和控制器，核孔位、连续扭矩和断电回落|[参考](https://emanual.robotis.com/docs/en/dxl/x/xc330-t288/)|
|防坠和防夹|[负载侧常闭制动、独立承载捕获、全行程隔离罩](https://s.taobao.com/search?q=%E8%B4%9F%E8%BD%BD%E4%BE%A7%E5%B8%B8%E9%97%AD%E5%88%B6%E5%8A%A8%E3%80%81%E7%8B%AC%E7%AB%8B%E6%89%BF%E8%BD%BD%E6%8D%95%E8%8E%B7%E3%80%81%E5%85%A8%E8%A1%8C%E7%A8%8B%E9%9A%94%E7%A6%BB%E7%BD%A9)|各 1 系统|0|桥脚M4×16两处仅空间。独立锚点与两根捕获路径须另定。低位两柱缓冲 TA12-5 仅参考|[参考](https://www.ace-ace.cn/cn/products/automation-control/profile-dampers/tubus-ta/ta.html)|
|屏幕优先复用|[微雪 Waveshare 27478 3.4inch 800×800 LCD](https://s.taobao.com/search?q=%E5%BE%AE%E9%9B%AA%20Waveshare%2027478%203.4inch%20800%C3%97800%20LCD)|1 套|0|已有不重买，未持有先核 Ø115×17.1、背 M4 方距75、Mac 出图、HDMI 尾部和 USB-C 电源|[参考](https://www.waveshare.net/w/upload/d/d0/3.4inch_800x800_LCD_2D.pdf)|
|相机优先复用|[Arducam B0385 USB UVC 无麦](https://s.taobao.com/search?q=Arducam%20B0385%20USB%20UVC%20%E6%97%A0%E9%BA%A6)|1 块|0|已有无麦模块先量板、镜头、连接器。带麦版本不替换|[参考](https://docs.arducam.com/UVC-Camera/USB2-UVC-Camera-Kit/Specs-and-Selection-Guide/)|
|光学和手盖|[透明或浅烟 1.5 平板、黑背膜、Ø19.6 透明窗、Ø2×43 销](https://s.taobao.com/search?q=%E9%80%8F%E6%98%8E%E6%88%96%E6%B5%85%E7%83%9F%201.5%20%E5%B9%B3%E6%9D%BF%E3%80%81%E9%BB%91%E8%83%8C%E8%86%9C%E3%80%81%C3%9819.6%20%E9%80%8F%E6%98%8E%E7%AA%97%E3%80%81%C3%982%C3%9743%20%E9%94%80)|各 1|0|烟灰与透明先选样；相机只用透明窗，实测闭盖漏光|—|
|线材优先复用|[标准 HDMI 短头，USB-C 屏供电，USB2 UVC，运动控制与动力线](https://s.taobao.com/search?q=%E6%A0%87%E5%87%86%20HDMI%20%E7%9F%AD%E5%A4%B4%EF%BC%8CUSB-C%20%E5%B1%8F%E4%BE%9B%E7%94%B5%EF%BC%8CUSB2%20UVC%EF%BC%8C%E8%BF%90%E5%8A%A8%E6%8E%A7%E5%88%B6%E4%B8%8E%E5%8A%A8%E5%8A%9B%E7%BA%BF)|各 1 路|0|已有先测。HDMI 目标外伸18，USB-C 21，束径14、弯径、余量及可抽插实测，未启用触控|—|
|固定盘音频|[独立 USB 麦、保持式断麦开关和隔离板、Ø28 扬声器和功放](https://s.taobao.com/search?q=%E7%8B%AC%E7%AB%8B%20USB%20%E9%BA%A6%E3%80%81%E4%BF%9D%E6%8C%81%E5%BC%8F%E6%96%AD%E9%BA%A6%E5%BC%80%E5%85%B3%E5%92%8C%E9%9A%94%E7%A6%BB%E6%9D%BF%E3%80%81%C3%9828%20%E6%89%AC%E5%A3%B0%E5%99%A8%E5%92%8C%E5%8A%9F%E6%94%BE)|各 1|0|已有音频设备优先试用。必须切断麦供电及数据且避免反灌，独立播放；瞬时静音键不等价|—|

## 已移除

|用途|规格与搜索|单台|本轮|条件|资料|
|---|---|---|---|---|---|
|旧传动|HTD 皮带、带轮、张紧轮、键槽轴、平键、金属打印|0|0|升降与回转均采用 PLA 齿轮，本版无定制金属订单|—|

## 不买，保留历史参考

|用途|规格与搜索|单台|本轮|条件|资料|
|---|---|---|---|---|---|
|未冻结制动器|辉达 HDWZ1-10 24V T轴Ø12|0|0|历史页面 2026-12-17 上海约13时 ¥260 显示有货；轴长、孔系、动态和热未核|[参考](https://item.taobao.com/item.htm?id=742385735330&skuId=5292291883188)|
|未冻结制动器|SDZ1-15 24V|0|0|同次历史显示 ¥270，现货未核，外形风险|[参考](https://item.taobao.com/item.htm?id=845057074532&skuId=5791711546854)|
|未冻结制动器|拓瑞达 TEB-S130YC|0|0|同次历史显示 ¥750，装配图和现货未核|[参考](https://item.taobao.com/item.htm?id=1060941526050)|
|旧接口及连续旋转|mayr size 4 旧四孔桥、滑环、带麦相机|0|0|保持有限角；不沿用 R1 旧桥加工图|—|
