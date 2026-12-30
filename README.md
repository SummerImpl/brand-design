# MAXTECH 数字产品品牌设计 V1.0

[14 页品牌设计手册](MAXTECH-Design-V1.0.pdf) · [版本范围与规范索引](MAXTECH-Design-V1.0.md)

本版统一采用「01 并肩」。业务操作和数据分析共用同一套品牌、导航、字体、密度与反馈规则。产品设计从总手册开始，开发按下方专题查参数。

双击 [index.html](index.html) 打开离线导航。整目录可以复制，保留子目录和文件名即可。示例数据仅供界面评审。

## 设计与评审入口

[数据分析页品牌设计规范 V1.0](MAXTECH-System/standards/analytics-design.md) · [六页版式与验收示例 PDF](MAXTECH-System/standards/MAXTECH-Analytics.pdf)

经营看板和异常明细以 V1.0 为设计基线，沿用 CIP 品牌、共享控件和界面密度。先明确使用者和核心判断，再安排异常、比较依据与明细入口。具体页面的角色、布局和交互在实施前确认。

[弹窗、抽屉与页面交互规范](MAXTECH-System/standards/interaction-patterns.md) · [五页速查 PDF](MAXTECH-System/standards/MAXTECH-Interaction.pdf)

先判断任务是否复杂、是否需要同时操作原页面，再选择页内操作、居中弹窗、右侧抽屉或独立页面。同一任务沿用同一种打开和返回方式。

[品牌应用规则](MAXTECH-System/standards/brand-spec.md) · [语义颜色与密度参数](MAXTECH-System/standards/MAXTECH-design-tokens.json) · [异常与恢复演示](MAXTECH-States/MAXTECH-States.html#demo/failed)

先确定主要角色和一个核心任务，再决定从哪里开始、怎样识别例外、如何恢复或确认结果。截图只用来说明设计选择。真实菜单、权限、业务字段、阈值和处理结果由产品与业务规则确定。

## 跨设备预览

[打开电脑、平板和手机预览](MAXTECH-System/MAXTECH-Devices.html) · [手机表单与看板](MAXTECH-System/MAXTECH-Review.html#p18)

选择「自动」可按窗口宽度切换布局。也可指定设备，再切换密度，对比同一组示例运单。查询、翻页、详情和重置仅操作本地示例。

| 可用宽度 | 布局 | 紧凑 | 标准 | 宽松 |
| --- | --- | ---: | ---: | ---: |
| ≥ 1280 px | 电脑完整表格 | 28 | 32 | 40 |
| 768–1279 px | 平板关键列 | 32 | 36 | 44 |
| < 768 px | 手机单列卡片 | 36 | 40 | 48 |

表内数字为输入框与按钮可见高度（px）。平板和手机的标签、按钮字号依次为 14、15、16 px，行高依次为 20、22、24 px。手机输入与选择文字固定 16 px。两端独立触控区至少 48 × 48 px。JSON 中电脑、平板和手机依次读取 `density.presets`、`density.tablet`、`density.phone`。

## 界面密度

[在运单列表对比三档](MAXTECH-System/MAXTECH-Review.html#p5) · [导航尺寸](MAXTECH-System/MAXTECH-Review.html#p15) · [完整尺寸表](MAXTECH-System/standards/界面密度.md)

在评审工具栏或桌面画板右上角的「主题设置」切换紧凑、标准、宽松。首次打开默认标准，浏览器允许时保存偏好。以下桌面尺寸、静态画板和逐页说明以标准档为准。

## 开发时先看这里

| 任务 | 首选文件 | 使用说明 |
| --- | --- | --- |
| 还原产品页面 | [20 页评审手册](MAXTECH-System/MAXTECH-Review.html) · [设计稿 PDF](MAXTECH-System/MAXTECH-Console-Design.pdf) | 点击「显示链接」看可跳转的画板。「原尺寸」为 1600 × 1000。 |
| 查组件参数 | [设计参数 JSON](MAXTECH-System/standards/MAXTECH-design-tokens.json) · [逐页规范](MAXTECH-System/standards/逐页规范.md) | 颜色、字号、间距、尺寸、深色模式、反馈和边界状态。 |
| 用品牌标志 | [浅底字标](MAXTECH-Brand-03/logos/01-tandem-color.svg) · [深底字标](MAXTECH-Brand-03/logos/01-tandem-inverse.svg) · [独立图形](MAXTECH-Brand-03/logos/01-tandem-color-symbol.svg) | 当前设计按 01 并肩（tandem）出稿。保留原始比例。 |
| 做登录页 | [登录页](MAXTECH-Brand-03/png/01-tandem-login.png) · [矢量画板](MAXTECH-Brand-03/svg/01-tandem-login.svg) · [原图](MAXTECH-Brand-03/art/01-tandem.png) | 文字和表单独立排版，缩小时优先保留登录操作。 |
| 用字体 | [DM Sans](MAXTECH-Brand-03/spec/fonts/) · [许可](MAXTECH-Brand-03/spec/fonts/OFL.txt) | 西文 400–800，中文沿用苹方、微软雅黑、系统回退。 |
| 菜单与操作图标 | [图标库](MAXTECH-Icons/MAXTECH-Icons.html) · [路径映射 CSV](MAXTECH-Icons/mapping.csv) · [索引 JSON](MAXTECH-Icons/manifest.json) | outline 为单色，duotone 为双色。菜单默认 18 px，表格内 16 px。 |
| 浏览器标签与桌面图标 | [推荐 favicon](MAXTECH-Icons/app/azure.ico) · [应用图标](MAXTECH-Icons/app/) | 航线蓝 azure 是本轮推荐款，另附深海蓝 midnight 和瓷白 porcelain。 |
| 加载、空状态和异常 | [动效预览](MAXTECH-States/MAXTECH-States.html) · [动效 SVG](MAXTECH-States/motion/) · [静态 SVG](MAXTECH-States/svg/) | 加载与提交分开。已有数据刷新用 progress，减少动态效果时用静态文件。 |

## 页面导航

[导航示例](MAXTECH-System/MAXTECH-Review.html#p15) · [物流运单](MAXTECH-System/MAXTECH-Review.html#p5)　面包屑或当前标签已经标明位置时，正文不再单列菜单标题。操作并入对应区域，总数放在分页区。保留详情对象名称、弹窗标题和窄屏唯一的定位信息。

## 业务页底部与间距

登录后的业务页不显示 MAXTECH 品牌页脚，也不为它预留高度。保留顶部品牌标识、表格分页、业务合计与必要操作。登录、注册页的版权和备案信息独立处理。

| 工作区间距（px） | 紧凑 | 标准 | 宽松 |
| --- | ---: | ---: | ---: |
| 页面顶部和底部 | 8 | 12 | 16 |
| 页面左侧和右侧 | 12 | 16 | 24 |
| 内容区块之间 | 12 | 16 | 20 |

三端共用这组页面间距。主列表由表体填满剩余空间，分页保持在表体下方靠右。手机底部在对应档位留白之外再加一次系统安全区。

## 列表分页

[桌面列表](MAXTECH-System/MAXTECH-Review.html#p5) · [窄屏列表](MAXTECH-System/MAXTECH-Review.html#p18)

- 分页栏固定在表格底部，高 56 px。表体独立滚动，分页不随宽表横移或覆盖最后一行。左侧仅按需显示已选数或业务合计。
- 桌面从左到右依次为总条数、上一页、页码、下一页、每页条数，整组靠右。各组间距 16 px，页码间距 4 px。总数用 14 px 次级文字。普通页码无底色和边框，当前页使用 #EBF0FF 浅蓝底与 #2049DF 品牌蓝字。按钮 32 × 32 px，每页条数选择器高 32 px。
- 每页默认 20 条，可选 20、50、100 条。查询回到第一页，刷新保留页码、筛选与排序。首末页禁用对应箭头。桌面不额外列出总页数，默认不显示跳页框，确需大量跨页定位时再提供。
- 窄屏仅保留总条数、上一页、当前页 / 总页数、下一页，整组靠右。触控区 48 × 48 px，间距 8 px。长总数优先换行，不压缩翻页按钮。示例共 128 条，每页 20 条，共 7 页。
- 实际接入时，翻页和每页条数选择须支持键盘与可见焦点，标明当前页和按钮名称。加载时避免重复请求，失败保留原页和重试入口，空列表不显示无效页码。手册画板展示静态分页，跨设备预览可以翻页。

## 业务控件尺寸

[按钮与选择控件](MAXTECH-System/MAXTECH-Review.html#p3) · [输入与校验](MAXTECH-System/MAXTECH-Review.html#p4)

- 桌面单行输入框、数字框、下拉框、日期选择器、分段选择、主次按钮、图标按钮与分页控件统一高 32 px。图标按钮宽高相等。主次操作通过填充和边框区分，加载和禁用时保持尺寸。
- 桌面标签、单行输入、选项和按钮使用 14 px 字号、20 px 行高并垂直居中。标签和按钮字重 500，输入与选项字重 400。圆角 6 px，水平内边距 12 px。按钮图标 16 px，图文间距 6 px，相邻按钮间距 8 px。
- 开关本体高 20 px，所在行高 32 px。多行文本按内容增高。触控区至少 48 × 48 px，登录页控件高 52 px。设计手册封面和翻页工具栏不属于业务控件。
- 桌面档位统一控制高度和文字。紧凑、标准、宽松分别为 28、32、40 px，标签与控件对应字号和行高为 13/18、14/20、15/22 px。桌面参数见 JSON 的 `density.presets`。

## 表单布局

查看 [第 4 页表单与校验](MAXTECH-System/MAXTECH-Review.html#p4)、[高级筛选](MAXTECH-System/MAXTECH-Review.html#p7) 和 [新建运单](MAXTECH-System/MAXTECH-Review.html#p8)。桌面标签左置、右对齐，不加冒号。筛选按内容定宽，编辑区同列等宽。标签 14/20 px、字重 500，距控件 8 px，字段间距 16 px，行距 16 px。单行控件高 32 px，错误和说明与输入框左边缘对齐。登录、注册、长文本与窄屏保留上标签。

## 样稿索引

- 01–04　品牌、按钮、选择器、输入与校验
- 05–07　物流运单、宽表状态、筛选和批量范围
- 08–10　新建、详情抽屉、批量确认
- 11–13　月度与季度预算、图表口径，附 [示例数据](MAXTECH-System/standards/预算看板示例数据.csv)
- 14–17　工作台、导航、消息中心、个人账号
- 18–20　窄屏、深色模式与验收建议

## 版本取舍

- 界面尺寸与状态优先参考 MAXTECH-System。品牌标志、登录主视觉和字体取 MAXTECH-Brand-03 中的 01-tandem。该目录内的 02 同舟和 03 初阳是备选方向。
- 航线蓝只强调主操作。导航、链接、数据和业务状态各有语义颜色。物流运单的在途节点用橙色，已送达用绿色。旧稿与历史截图不作为当前实现依据。
- 工作台、个人收件箱、详情抽屉、深色及小屏排布是设计提案。实际权限、数据口径、字段校验和写入行为以系统为准。设计文档不会连接业务系统。
- 历史方案目录保留早期对比稿和展开素材。日常开发直接使用仓库中的展开文件。与展开内容重复的 ZIP 在仓库外备份，无需解压即可离线浏览。
- 本目录是独立设计交付。文件清单.sha256 记录交付时各文件的摘要，后续主动修改后摘要会变化。

