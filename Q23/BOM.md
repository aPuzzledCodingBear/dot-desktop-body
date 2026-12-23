# Q23 采购核对 / Sourcing gates

**整机新增采购放行 0 项。No new purchases cleared.** 已有件只核铭牌和尺寸。淘宝精确选项、上海可选配送、价格与库存均未核。链接为技术依据或历史混合商品，不能直接按链接付款。 / Check labels and dimensions on hand. All prices, stock, exact Taobao options and Shanghai delivery remain unverified. Technical references and old family listings are not orders.

|数量 Qty|接口 / Interface|处理 / Decision|
|---|---|---|
|1|[FIT0803](https://www.dfrobot.com.cn/goods-3234.html) [历史商品 / family](https://item.taobao.com/item.htm?id=650635614259) 6 V 10 mm 7 mm/s 10% 3 W|128 N 工作值，堵转与反驱未知。假定孔距 64.5–74.5 对机构 66.37–71.32，端点仍会过驱。叉口 17.6、孔 Ø4.6 对 Ø4 耳、厚 6.1/7.8，双端防退销与隔套未定。 / Working load only. Unknown stall and backdrive. Assumed eye range exceeds mechanism both ends. Fork gap, bores and eye widths require captive pins and spacers at both ends.|
|1+2|[DRV8876 carrier](https://www.pololu.com/product/4037) 4.5–37 V 1.1 A continuous + 2 NC limits|驱动自动重试不能防坠。需独立断能锁存、手动复位、双向硬限位、实测限力和电源余量。 / Retry is unsafe as a stop. Require independent latched cutout, manual reset, directional limits and measured force and supply margins.|
|1+1|[17HS15-1684S-PG27](https://www.omc-stepperonline.com/download/17HS15-1684S-PG27.pdf) D8 1.68 A 3 Nm 16:48 [历史 / family](https://item.taobao.com/item.htm?id=44200471983) + [DM332T](https://files.omc-stepperonline.com/DM332T_Manual.pdf) [历史 / family](https://item.taobao.com/item.htm?id=992201925652)|底座一套，第二驱动占位闲置。核轴扁位、版本、端子、独立 24 V 和脉冲控制。 / One yaw set. Second driver dummy unused. Verify flat, revision, plug access, separate 24 V and pulse control.|
|2+1+1|[XC330-T288-T](https://emanual.robotis.com/docs/en/dxl/x/xc330-t288/) ×2 + U2D2 + PHB|TTL 分 ID，6.5–12 V 推荐 11.1，严禁接 24 V。PHB 仅配电，先查 X3P 短线。舵盘与负载未过。 / Separate IDs, 11.1 V preferred, never 24 V. Distribution only. Check supplied cables, horn and continuous torque.|
|1|[27478](https://www.waveshare.com/3.4inch-800x800-LCD.htm) [图 / drawing](https://www.waveshare.net/w/upload/d/d0/3.4inch_800x800_LCD_2D.pdf) [历史 / old](https://detail.tmall.com/item.htm?id=801150908930)|Ø115 × 17.1，背部 M4 75×75，现模型仅 7.5 深，背板差 9.6 及 HDMI、USB-C 5 V 各一条弯折未核。 / Incomplete rear depth and plug bends. No screw mounting assumed.|
|1|[14121 OV2710 A](https://www.waveshare.com/wiki/OV2710_2MP_USB_Camera_(A)) 38×38 UVC USB 145°|仅无麦版。Ø20 小窗理想半角估距 ≤3.15 mm，须查暗角与遮光。 / Mic-free only. Ideal aperture estimate, verify vignetting and blackout.|
|1 each|[USB mic](https://www.adafruit.com/product/3367) + USB extension + [speaker](https://www.adafruit.com/product/1890) + amp|抽屉物理拔麦，音箱独立。卡扣力、USB 断开、默认输入回退未验。 / Physical disconnect with separate speaker. Detent, removal and fallback unverified.|
|49|[PLA 明细 / units](parts.csv) 普通 PLA Basic|每文件一件，估算见切片。只作数字复核，不批量打印。 / One per file. Digital review only.|
|0|皮带、定制金属、螺丝、HDWZ1、外部蓝架 / Belts, custom metal, screws, brake, blue fixtures|不购。外架无固定或吸能设计。 / Excluded. No anchoring or absorbers specified.|

## 替代筛查 / Rejected substitutions

- [L8-10-210-6-P](https://www.actuonix.com/L8-P) 75 N / 35 N + [RC](https://www.actuonix.com/external-rc-control-board-.html) 或 [L12-10-210-6-P](https://www.actuonix.com/l12-10-210-6-p) 80 N / 45 N + [LAC](https://www.actuonix.com/LAC)。6 V，最大提升 / 反驱。62–72 mm 上端只余 0.68 mm，下端多走 4.37 mm。 / Max lift and backdrive are not stall limits. Upper margin and lower overrun preclude direct substitution.
- [P8-10-165-12-P](https://www.actuonix.com/p8-10-165-12-p) 12 V 110 N 45–55 mm 无重叠 / no overlap. [ComInTec DSA](https://www.industrialclutch.com/media/catalog/product/c/o/comintec_torque_limiters_10.pdf#page=63) 1 T0 25–90 N 66 mm 6×M3 整体超长且需螺丝 / too long in series and requires screws. [mayr](https://www.mayr.com/de/blog/axialer-uberlastschutz-in-innovativen-stringer-anlagen~43117) 75 N 起，无确切变体 / no verified variant. 限力脱开仍需独立接住负载 / A disengaging limiter still needs separate load retention.

