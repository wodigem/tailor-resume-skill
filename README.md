# tailor-resume · 岗位简历定制

[中文](#中文) · [English](#english)

## 中文

`$tailor-resume` 是一款 Codex 简历技能。给它一份招聘说明和你的经历材料，它会结合目标公司的业务，挑选最能说明你胜任这个岗位的经历，按你选择的语言生成**带本人头像的一页 A4 简历**。你会拿到可编辑的 Word 和可投递的 PDF，以及一段简短的选材说明。

### 安装与首次使用

1. 下载并解压仓库，将含有 `SKILL.md` 的文件夹命名为 `tailor-resume`，放入 Codex 个人技能目录。默认安装后应能在 `~/.codex/skills/tailor-resume/SKILL.md` 找到入口文件；若设置了 `CODEX_HOME`，则使用该目录下的 `skills`。
2. 在 Codex 中打开自己的求职工作文件夹，放入基础简历或经历记录、本人头像，以及可选的项目材料或作品集。目标岗位可以通过招聘链接、文本或截图提供。个人材料留在这个工作文件夹即可。
3. 在对话里输入以下请求。公司和职位替换成你的实际目标。

> 使用 $tailor-resume，根据工作文件夹中的招聘说明、简历和头像，为示例公司的数据分析师岗位制作中文简历。联系方式用线框图标。

如果还没指定语言，技能会给出对话语言、岗位可能使用的语言和自选项。选择多种语言时，可以每种语言各出一页，也可以合在一页。关键要求缺少经历佐证时，它会围绕具体缺口追问，经历访谈默认最多两轮。若招聘方要求匿名或免照，技能会先请你确认处理方式。

### 联系方式图标

下图每行依次展示款式、电话和邮箱，从上到下是 **Bootstrap 线框**（默认）、**Bootstrap 实心**、**Tabler 圆角线条**。

![三套电话与邮箱图标 / Three phone and email icon sets](assets/contact-icons/preview.png)

可以直接说“电话和邮箱都用 Tabler 圆角线条”，也可以上传自己的图片、分别指定两枚图标，或选择纯文字。图标放在可复制的电话和邮箱文字旁。内置素材包含透明 PNG、SVG 源文件和各自的许可证。[图标目录](assets/contact-icons/catalog.md) · [Bootstrap Icons 许可证](assets/contact-icons/LICENSE) · [Tabler Icons 许可证](assets/contact-icons/LICENSE-tabler)

### 输出与历史版本

成稿按公司保存，例如 `示例公司/张三-示例公司-数据分析师.docx` 和同名 PDF。技能使用规范栏目名和单栏正文，并检查导出文件的页数、A4 尺寸、头像和文本读取顺序。具体招聘网站的回填效果可在该站点的解析预览中核对。

**默认只保留同一候选人、同一公司、同一岗位的最新投递稿。** 新版 Word、PDF 和本次所需语言版本全部通过验收后，才会替换或删除确认被取代的旧成稿。想保留历史时，在请求里加一句“请保留上次投递的版本”。基础简历、头像和项目原件会保留。

## English

`$tailor-resume` is a Codex skill for tailoring a resume to a specific opening. It uses the job description, public company information, and the candidate’s own experience to produce a **one-page A4 resume with a headshot**, an editable Word file, and a matching PDF. It also explains which experience it prioritized and why.

### Install and run

1. Download and extract the repository. Name the folder containing `SKILL.md` **tailor-resume** and place it under `~/.codex/skills/`, or under `$CODEX_HOME/skills/` if configured.
2. Open your own job-search folder in Codex. Add a base resume or experience notes, a headshot, and any relevant work samples. Supply the job posting as a link, text, or screenshot.
3. Invoke the skill in a chat. For example:

> Use $tailor-resume to tailor my resume to the data analyst opening described in this folder. Write it in English, use text-only contact details, and keep my previous version.

If you leave the language open, the skill offers choices based on the conversation and the job posting. Multilingual resumes can share a page or use one page per language. If a key requirement has little supporting evidence, the skill asks up to two rounds of questions about relevant experience. It asks how to proceed if the employer requires an anonymous application or requests a resume without a photo.

### Icons and output files

The [icon preview](assets/contact-icons/preview.png) shows Bootstrap Outline (default), Bootstrap Filled, and Tabler Outline from top to bottom. Choose a pair, pick a phone and email icon separately, supply your own images, or request text only. Phone numbers and email addresses remain selectable text.

The skill saves the DOCX and PDF in a folder named after the company. It checks page size, page count, layout, and text extraction. **When you regenerate a resume for the same candidate, company, and opening, the skill replaces or removes superseded application copies after the new set passes its checks.** Ask it to keep previous versions if you want a history. Your base resume, headshot, and source materials are preserved.

### Project files

- [Skill instructions](SKILL.md) — the workflow Codex follows.
- [Writing guide](references/writing-guide.md) — section names, evidence, and examples.
- [Contact icon catalog](assets/contact-icons/catalog.md) — bundled images, sources, and licenses.
- [Section checker](scripts/check_sections.py) — checks DOCX headings and extracted PDF section titles against the intended order. Requires Python with `python-docx` and `pypdf`. The full workflow also needs DOCX-to-PDF export, PDF rendering, and fonts for the chosen language.
