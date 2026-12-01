# 联系方式图标

选择时可向用户展示下图，每行依次为款式、电话和邮箱。两枚图标可以成套或单独选择；纯文字和本次上传的图片也是有效选择。

![三组电话和邮箱图标](preview.png)

| 款式 | 电话 PNG | 邮箱 PNG |
|---|---|---|
| Bootstrap 线框（默认） | [电话](telephone.png) | [邮箱](envelope.png) |
| Bootstrap 实心 | [电话](telephone-fill.png) | [邮箱](envelope-fill.png) |
| Tabler 圆角线条 | [电话](tabler-phone.png) | [邮箱](tabler-mail.png) |

以本目录为基准读取图片。Word 优先嵌入表中的透明 PNG，同目录保留同名 SVG 原件。使用者可以上传或指定工作文件夹中的图标并说明对应字段，优先采用其选择；若只指定一枚，其余字段沿用所选款式或默认款。自定义图片按原比例缩放，必要时在本次工作目录转成透明 PNG。

把每枚图标作为行内图片插在对应字段前，高度约等于正文字号，图片后留少量间距，然后写可复制的“电话：完整号码”或“邮箱：完整地址”。按实际联系方式选用图标。保留正文文本与其阅读顺序。导出后检查图标清晰、基线对齐、字段可完整提取。

素材来自 Bootstrap Icons 1.13.1 和 Tabler Icons 3.31.0。随包保留原始 SVG 和许可证，PNG 由对应 SVG 生成，预览图汇集上述图标。[Bootstrap 电话](https://icons.getbootstrap.com/icons/telephone/) · [Bootstrap 邮箱](https://icons.getbootstrap.com/icons/envelope/) · [Bootstrap 许可证](LICENSE) · [Tabler Icons](https://tabler.io/icons) · [Tabler 许可证](LICENSE-tabler)
