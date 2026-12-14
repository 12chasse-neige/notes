# Chasse_neige 学术手稿风 PPT 模版（日间 & 夜间双版本）

与个人笔记本站点同源设计的 **16:9 宽屏（13.33" × 7.5"）** 学术手稿风 PowerPoint 模版，完整延续网站的 **羊皮纸质感 + 17 世纪牛津铅字（IM FELL） + 霞鹜文楷（LXGW WenKai GB Screen） + 朱砂/普鲁士蓝/橄榄绿三卷轴配色**，专为物理/数学公式推导、学术组会、论文汇报与讲义展示打造。

---

## 一、快速上手（先装字体，效果最完整）

打开模版前，请先安装配套字体包 `fonts/` 中的 **6 个字体文件**（均为 SIL OFL 1.1 免费开源授权）：

- **macOS**：打开 [fonts/](file:///Users/wutong/Projects/notes/templates/chasse-neige-ppt/fonts/) 文件夹，全选所有 `.ttf` 文件 → 双击 → 点击 **「安装字体」** 即可。
- **Windows**：全选 `fonts/*.ttf` → 右键 → **「为所有用户安装」**。

| 字体文件 | 字体族名（PowerPoint 字体栏名称） | 用途 |
|---|---|---|
| `IM-FELL-English-Roman.ttf` / `Italic.ttf` | `IM FELL English` | 英文大标题、章节标题、页脚斜体题记 |
| `IM-FELL-English-SC.ttf` | `IM FELL English SC` | 小型大写字母副标（Kicker / Section 标签） |
| `IM-FELL-DW-Pica-Roman.ttf` / `Italic.ttf` | `IM FELL DW Pica` | 英文正文、拉丁数学字母、引文 |
| `LXGWWenKaiGBScreen.ttf` | `LXGW WenKai GB Screen` | 中文标题与正文、希腊/数学/音乐符号 |

> [!TIP]
> 本模版在 `.pptx` 的主题字体与每段文本的 `<a:rPr>` 中均显式绑定了英文字体与东亚字体（`<a:ea typeface="LXGW WenKai GB Screen"/>`），装好字体后中英文混排会自动匹配，无需逐页手动调字体。

---

## 二、模版文件清单

- **[Chasse-neige-Manuscript-Day.pptx](file:///Users/wutong/Projects/notes/templates/chasse-neige-ppt/Chasse-neige-Manuscript-Day.pptx)**：**日间羊皮纸版**（浅羊皮纸 `#E6D5B6` + 铁胆墨 `#21160E`，适合常规教室投影、白昼汇报与打印）
- **[Chasse-neige-Manuscript-Dark.pptx](file:///Users/wutong/Projects/notes/templates/chasse-neige-ppt/Chasse-neige-Manuscript-Dark.pptx)**：**夜间深羊皮纸版**（暖黑羊皮纸 `#1A140E` + 羊皮纸米字 `#E8D9BE`，适合暗光报告厅或深夜屏幕演示）
- **[build_templates.py](file:///Users/wutong/Projects/notes/templates/chasse-neige-ppt/build_templates.py)**：一键复现/定制生成脚本（基于 `python-pptx`、`Pillow`、`Matplotlib` 与 `lxml`）

---

## 三、母版与 11 套版式速查

在 PowerPoint 中点击 **「新建幻灯片 → 版式」**（或在 Keynote 中切换母版版式），即可选用以下 11 套完整版式；内容页会自动继承底部页眉线、`Chasse_neige` 题记与动态页码（封面、章节过渡页与封底自动隐藏页脚）：

| 编号 | 版式名称 | 适用场景 | 核心视觉元素 |
|---|---|---|---|
| `01` | `01_Cover_Frontispiece` | 报告封面 | 扉页副标、大标题、李斯特《雪花》音阶铭文、镶框透明乐谱图版、双底线栏 |
| `02` | `02_Agenda_Ledger` | 目录与汇报提纲 | 仿主页 Three Volumes 三栏账簿表格、`Vol. I/II/III` 三卷配色与细线分隔 |
| `03` | `03_Section_Divider` | 章节过渡页 | 深晕影封面羊皮纸、居中饰线 `❖`、大号中英双语章节题名 |
| `04` | `04_Content_Reading` | 正文 + 右侧书签笺 | 左侧菱形 `◆` 要点正文 + 右侧复刻网站「书签预览笺（Reading Slip）」卡片 |
| `05` | `05_Derivation_Equations` | 公式推导页 | 编号步骤 + 居中朱砂竖线衬底公式条 + 右侧普鲁士蓝「符号与近似条件」边栏 |
| `06` | `06_Figure_Plate` | 科学图版与分析 | 左侧双线镶框（3pt 外线+内细线）透明科研图版与斜体图注 + 右侧定量结论 |
| `07` | `07_Two_Column_Compare` | 双栏对比页 | 左朱砂红 / 右普鲁士蓝对称双卡对照 + 底部橄榄绿综合结论条 |
| `08` | `08_Booktabs_Table` | 学术三线表页 | 严格 LaTeX Booktabs 风格（无竖线、顶底粗线、表头细线、行间虚线、透明底色） |
| `09` | `09_Theorem_Quote` | 定理 / 引文强调页 | 柔朱砂淡洗底色、3pt 左侧重点竖线、76pt 衬线引号、文献出处栏 |
| `10` | `10_Closing_Colophon` | Q&A 致谢封底 | `Thank You · Questions & Discussion`、笔记归档链接与右框谱例收尾 |
| `11` | `11_Blank_Parchment` | 空白羊皮纸画布 | 仅保留羊皮纸纹理、页缘晕影与运行页脚，适合自由绘制 Feynman 图/流程图 |

---

## 四、配色规范（与网站 CSS Tokens 一致）

| 语义角色 | 日间模式（Day） | 夜间模式（Dark） | 说明 |
|---|---|---|---|
| **Paper Base（纸基）** | `#E6D5B6` | `#1A140E` | 背景主色与纹理底色 |
| **Paper Surface / Slip（卡片笺）** | `#F4E9D3` / `#EFE2C8` | `#241C14` / `#292017` | 半透纸笺、公式条、图版衬底 |
| **Ink / Ink-2 / Ink-3（墨色层级）** | `#21160E` / `#463322` / `#654B35` | `#E8D9BE` / `#BCA889` / `#AA9475` | 标题/正文/注脚文字 |
| **Rubric（朱砂红 · Physics）** | `#862218` | `#E2826D` | 主强调色、Kicker、列表菱形标记 |
| **Prussian（普鲁士蓝 · Maths）** | `#1F414B` | `#82B0BA` | 边栏批注、对照栏、超链接强调 |
| **Olive（橄榄绿 · Coding）** | `#485128` | `#A6B278` | 第三组别、综合结论条、科研曲线第三组 |

---

## 五、科研作图与公式排版建议

1. **在 PowerPoint 中插入原生公式**：在 `05_Derivation_Equations` 公式条内按 **`Ctrl + =`**（macOS）或 **`Alt + =`**（Windows）即可打开原生公式编辑器，支持直接输入 LaTeX 语法（如 `\frac`、`\partial`、`\Lambda`）。
2. **Matplotlib / Python 科研出图**：建议导出 PNG 时设置 `transparent=True, dpi=300`，坐标轴与曲线配色可直接复用上表十六进制色值（也可参考 [build_templates.py](file:///Users/wutong/Projects/notes/templates/chasse-neige-ppt/build_templates.py) 中的 `build_science_figure` 函数），放进 `06_Figure_Plate` 图框即可与羊皮纸背景自然融为一体。
