# 点仔 B3 ｜ 首件采购单

先用纸样、现有线材和屏幕验证黑脸。数量为一台样机用量，列出的均为选型建议。未下单、未联系卖家。除明确标价外价格与库存全部未知，搜索入口只给出规格。币种 USD，运费、税和国内售价另计。

|阶段|品名与规格|数量|供应商或检索入口|价格 / 库存与前置条件|
|---|---|---|---|---|
|先验证|微雪 3.4inch 800x800 LCD，SKU 27478，HDMI|1|[微雪](https://www.waveshare.com/3.4inch-800x800-lcd.htm) · [历史天猫](https://detail.tmall.com/item.htm?id=801150908930)|官网单件页面 $83.99，库存未知，天猫型号与价格未核|
|先验证|光学透明及浅烟灰 PMMA 1.5 mm，≥160×185 mm|各1片|[淘宝](https://s.taobao.com/search?q=透明+浅灰+亚克力板+1.5mm)|先要小样，镜头窗另用透明余料 Ø19.6|
|先验证|哑黑背胶遮光膜、黑色闭孔泡棉 1.5 mm|各1张|[淘宝](https://s.taobao.com/search?q=黑色遮光膜+闭孔泡棉)|测透光及残胶，镜头盖下试压合|
|先验证|暖白、深灰 PETG 1.75 mm|1 kg + 250 g|[淘宝](https://s.taobao.com/search?q=PETG+1.75+暖白+深灰)|按已有耗材抵扣，打孔距及铰链试片|
|先验证|304 圆棒 Ø2×43 mm，配轴帽、摩擦垫|1套|[淘宝](https://s.taobao.com/search?q=304+2mm+销轴+轴帽)|验证开合保持力，防脱件另配|
|核接口|柔性标准 HDMI、USB-C 5 V 供电/触控线、相机 USB 线|各1|[淘宝](https://s.taobao.com/search?q=超软+HDMI+短弯头+USB+C)|先查随屏线材、供电及弯头方向，勿重复买|
|核接口|Arducam B0385 OV9782 UVC，1MP M12，38 方板候选|1|[原厂表](https://docs.arducam.com/UVC-Camera/USB2-UVC-Camera-Kit/Specs-and-Selection-Guide/) · [淘宝](https://s.taobao.com/search?q=Arducam+B0385)|原厂麦克风栏 No，核对料号、镜头长度、视场与 Mac 枚举后买|
|已有|reSpeaker XVF3800 USB Mic Array|1|[Seeed](https://wiki.seeedstudio.com/respeaker_xvf3800_introduction/)|只用作桌上试验；按键为临时静音，重启会解除|
|核电气|保持式双刀拨杆 + 带反灌保护和 USB 数据隔离的断接板|各1|[淘宝](https://s.taobao.com/search?q=双刀双掷+保持+拨动开关)|型号未定，拨杆仅控使能，电流、数据速率和失电状态须核实|
|核电气|无麦独立有源音箱，Mac 耳机口或独立 USB 输出|1|[淘宝](https://s.taobao.com/search?q=3.5mm+有源音箱+无麦克风)|优先复用外置，前格栅仅预留，内置单元未选|
|静态试装|Ø8 光轴 188 mm×1、28 mm×2、25 mm×4|1组|[淘宝](https://s.taobao.com/search?q=8mm+光轴+定长)|先用打印假轴，轴肩、挡圈、轮毂、衬套确定后重算长度|
|静态试装|M3×10 螺钉与 M3 热熔铜螺母|各8+2备|[淘宝](https://s.taobao.com/search?q=M3+热熔螺母+M3x10)|按铜螺母外径改底孔，检验柱厚和螺纹深度后买|
|暂缓|24 V 带编码器减速电机、常闭制动器、同步带传动、驱动器、电源|各1套|[淘宝](https://s.taobao.com/search?q=24V+减速电机+断电刹车+编码器)|按 README 实测重算，禁止以堵转扭矩选型|
|暂缓|常闭行程开关、机械止挡、固定护罩、急停|2、2、1套、1|[淘宝](https://s.taobao.com/search?q=常闭+微动行程开关+急停)|须先完成失电防坠与防夹设计，通电前装齐|

**排除项**　微雪 IMX335 USB Camera (C) 31824 含麦；OV2735 (A) 33122 无麦状态未核，两者均不代替 B0385。SCS0009 6 V 仅可另评偏航，本版不装。DAS 薄屏约 99 × 96.6 × 3.98 mm 仅为面板参考，驱动板未知、需询价，不做兼容承诺。
