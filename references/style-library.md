# 风格库 · 140 种视觉语言与选型手册（v2.9）

> 这不是一套「皮肤」，更不是每个任务都要走一遍的流程——它是一张**按需取用的菜单**。
>
> **什么时候才打开（V2 档）**：只有用户明确要「选风格 / 换风格 / 做视觉识别 / 重设计」，或现有视觉确实不够用且用户同意时，才来这里：先读 §2 的 10 行家族表 + 选型矩阵，按论文的图、方法、读者与场合**收窄到 1–3 个族**，只挑 **3 个候选**，再选 **1 个主风格 + 1 个对比风格**，写 `docs/style-brief.md`。
>
> **什么时候不要打开（V0 / V1 档）**：沿用项目既有视觉、用户已给参考图/指定画风，或只需要把论文原图原样接进来时——**跳过选型，不写 style brief**，更不要把 140 条逐条读一遍，也不要把整张清单倒给用户挑。编辑层插画 0 张也完全成立。
>
> **纸鹤工坊（C12）是 140 个条目中的一个，只是案例之一。** 需要新方向时，下一篇论文可能适合 Distill 阅览室、蓝图 CAD、榜单记分牌、系统卡、Tufte 数据页、Risograph 海报，或者完全不用插画。

---

## 0. 先立三条规矩

1. **风格从论文里长出来，不从模板里套出来（仅 V2 档需要选型）。** 先看论文自己的图（配色、几何、材质、仪器、田野照片）、研究动作（测量 / 生成 / 检索 / 交互 / 证明）与读者任务（快速判断 / 读懂方法 / 复核结果 / 试用 demo / 引用 / 招人），再选风格。V2 的选型记录写进 `docs/style-brief.md`（模板：`templates/docs/style-brief.template.md`）；V0/V1 不需要 brief。
2. **证据层与编辑层分轨。** 论文原始图、表、视频、3D 是**证据层**：只做忠实导出与排版，不改色、不重绘、不生成替代、不反转深色；自绘 SVG 是**编辑层**：只做叙事、导视、封面与氛围。完整流程见 `references/illustration-playbook.md`。
3. **1 + 1，最多 2 + 1。** 一个主风格决定结构与字体骨架，一个对比风格决定插画/强调/气氛；第三个只能承担数据语义（如 ours vs baseline 的双色）。三个以上风格同时争抢注意力，读者就不知道先看什么。
4. **不临摹具体页面。** 样本用来研究「为什么有效」，不是用来复刻某个作者的作品、配色或版式。第三方字体、图片、图标按许可使用；风格名只是工作词汇，不是版权豁免。

---

## 1. 六步选型法（仅 V2 档）

> **别从头读 §3。** 140 条是字典，不是待办清单：先用 §2 的 10 行家族表按仓库类型收窄到 1–3 个族，再只读那几个族的条目，挑 3 个候选即可。

| 步 | 问题 | 产出 |
| --- | --- | --- |
| 1 读者任务 | 读者来页面是为了「30 秒判断值不值得读」「看懂方法」「复查结果」「马上试用」「引用」还是「找我合作」？ | 排好优先级的 2–3 个任务 |
| 2 证据形态 | 主要证据是数学证明、方法图、视频、3D 渲染、榜单、田野照片、代码、交互 demo，还是纯文本论证？ | 证据清单与每条证据的不可改动项 |
| 3 场合与文化 | 会议（CVPR / ACL / CHI / SIGGRAPH / NeurIPS…）、读者地区、审稿/上线阶段、是否匿名、是否面向公众？ | 风格容忍度：保守 / 中性 / 可表达 |
| 4 短名单 | 先按仓库类型从第 2 节 10 个家族里收窄到 **1–3 个族**，只从这些族里挑 **3 个候选**（2 主 + 1 对比，或 1 主 + 2 对比）；每个写一句「为什么适合这篇论文」。不逐族翻完 140 条。 | 3 个候选（含 1–3 个族 + 一句理由） |
| 5 打分 | 按 7 项各 0–3 分：读者匹配、证据匹配、场合匹配、差异化、资产可行性、深色/无障碍、维护成本。 | 总分、淘汰理由 |
| 6 落 brief | 选定 1 主 + 1 对比；写死 token（色/字/线/圆角/间距/动效）与插画清单；先放证据层，再放编辑层。 | `docs/style-brief.md` + 资产清单 |

**快速否决项**：会让证据图变小的风格；需要改论文原图才能成立的风格；团队没有画师却选了高绘制量插画风格；与会议文化明显冲突（例如给严肃安全论文套霓虹赛博朋克、给医学临床工具套 Clay 玩具）；深色模式下只做「反色」的风格。

---

## 2. 十大风格家族（140 种）

| 家族 | 数量 | 一句话定位 | 什么时候优先看它 |
| --- | :--: | --- | --- |
| **A · 学术项目页与研究者主页** | 15 | 论文自己的视觉传统：从 Nerfies 到 Distill，再到 2025–2026 的新分流 | 新建或翻新论文仓库 / 项目主页 / 个人主页 |
| **B · 编辑、印刷与海报** | 15 | 网格、报刊、杂志、运动、唱片与限色印刷的版面语法 | 页面气质要更「像一本刊物」而不是产品页 |
| **C · 插画、绘画与图像媒介** | 17 | 线稿、拼贴、孔版、水彩、水墨、版画、图解、角色等资产做法 | 要做 README/网站里的原创 SVG、封面或过程图 |
| **D · 当代网页与数字产品** | 14 | 近十年界面语言：Bento、玻璃、粗野、深色科技、办公与空间界面 | 以网站或工具型项目页为主，或 README 想要现代产品感 |
| **E · 复古、怀旧与数字亚文化** | 14 | Y2K、Frutiger Aero、CRT、像素、HUD、模拟未来、太阳朋克 | 面向创意技术、游戏、音乐、计算机史，或想有强记忆点 |
| **F · 文化、地域与工艺** | 14 | 侘寂、宋式、昭和、北欧、剪纸、哥特、手抄本、分离派、几何镶嵌 | 论文有真实文化/历史/地域语境，且能拿到可信参考 |
| **G · 数据、科学与技术视觉** | 14 | 数据新闻、科研示意图、3D 渲染、专利图、地图、系统综述流程、数据标签 | 证据本身是图/表/模型/地图/指标，视觉首先服务准确 |
| **H · 混合、实验与动效** | 14 | 拼贴、生成艺术、故障、动态字体、滚动叙事、条漫、票据 | 要打破常规、做站点动效或艺术型项目页，且可控 |
| **I · 学术出版、机构与技术文档** | 12 | 大学出版社、双栏论文、标准手册、模型发布页、交互教材、Tufte、RFC | 论文本身是产品/规范/教材，或要机构级可信度 |
| **J · 游戏、互动与屏幕文化** | 11 | 桌游规则书、集换卡、视觉小说、街机循环、RPG 界面、触屏展陈 | 做互动 demo、评测 harness、教学体验或青年向发布页 |

---

## 3. 风格条目（140）

表格读法：**ID｜风格与配方（色 / 字 / 形 / 动）｜真实样本｜最适合｜慎用 / 边界**。所有样本链接在 2026-12-19 核对过；项目页样本来自 Look et al. 学术网页设计库及作者主页，作品与工作室仅作风格参照。

### A · 学术项目页与研究者主页（15）

> 这一族直接决定论文仓库的「第一眼可信度」。它们不是审美装饰，而是审稿人/读者已经熟悉的阅读契约。

| ID | 风格与配方 | 真实样本 | 最适合 | 慎用 / 边界 |
| --- | --- | --- | --- | --- |
| A01 | **Nerfies / Bulma Academic Classic** — 白底、居中 960–1100px 容器、Google Sans/Noto Sans 40–48px 标题、#209cee 作者蓝、#363636 炭黑胶囊按钮、#f5f5f5 与白交替带、768px 正文、BibTeX 预格式块；动效≈无 | [Nerfies](https://nerfies.github.io/) · [Academic Project Page Template](https://github.com/eliahuhorwitz/Academic-project-page-template) · [DICE-BENCH (ACL 2025)](https://hcc.snu.ac.kr/DICE-Bench/) | 第一次做项目页、零风险；CV/3D 等有强 teaser 视频的论文 | 极易撞脸；需要一张极强主视觉才被记住；不要把它当唯一「学术风」 |
| A02 | **Conference Monograph / Handout** — 单衬线或人文无衬线（Noto Serif、Linux Biolinum）、灰白全宽带、藏蓝描边或炭黑圆角按钮、两栏方法读数、图比正文栏更宽；无卡片阴影 | [SALAD (CVPR 2025)](https://seokhyeonhong.github.io/projects/salad/) · [LaMI (ACL 2026)](https://looketal.com/s/acl-2026-lami.html) · [SpatialLLM (CVPR 2025)](https://3d-spatial-reasoning.github.io/spatial-llm/) | 方法/理论为主、公式和图解多、想要「会议论文单行本」气质 | 过于安静时缺少焦点；需要靠字号层级与图注撑住节奏 |
| A03 | **Warm-Paper Journal** — 暖纸 #FBF6EC、Newsreader/Fraunces 重标题、红色 kicker、大号红色衬线数字报结果、奶油色图框、细线表格；允许一点纸感 | [FIGMA (ACL 2026)](https://nishitanand.github.io/figma-website/) · [PA3FF Terracotta Editorial (ICLR 2026)](https://pa3ff.github.io/) · [URSA Editorial (CoRL 2025)](https://looketal.com/s/corl-2025-from-tabula-rasa-to.html) | 结果数字强、面向跨领域读者、想温暖但不轻浮；数据集/人文计算 | 不适合霓虹/金属感极强的生成模型视觉；红色只做 kicker 与数字，别满页红 |
| A04 | **Distill Reading Room** — 纯白底、42rem 左右衬线窄栏 17–19px/1.7、边注浮入右栏、图可越栏到 64rem、Fig. N 图注、发丝线、无卡片阴影；图中可带滑块/步进 | [Distill](https://distill.pub/about) · [Communicating with Interactive Articles](https://distill.pub/2020/communicating-with-interactive-articles) · [SpatialLLM](https://3d-spatial-reasoning.github.io/spatial-llm/) | 解释型论文、交互式 demo、综述方法文章；需要读者真正读懂 | 制作成本高；不适合以榜单/视频墙为主的项目页；别把正文排成超长单栏 |
| A05 | **Evidence-First Lab (Transformer Circuits)** — 白底 + 发丝线、衬线窄栏、无衬线标签、单一海军蓝用于链接与强调、红—蓝发散色带只给带正负号的数据、零卡片零阴影 | [Transformer Circuits](https://transformer-circuits.pub/) · [AI Alignment Lab 拆解](https://designbycurio.com/learn/ai-alignment-lab-interface) | 可解释性、评估、理论、安全；可信度高于兴奋度 | 克制到近乎冷峻；不适合产品发布式首屏；发散色带一旦挪作装饰就失去证据含义 |
| A06 | **Swiss-Grotesk Index Card** — 左对齐约 600px、超粗小写 grotesk 字标、1px 细框问题清单、黑白颗粒肖像、蓝链变橙 hover、0 圆角、大量白 | [Lionel Wong (MIT)](https://web.mit.edu/zyzzyva/www/academic.html) · [CROSS Swiss Grid (NeurIPS 2026)](https://looketal.com/s/neurips-2026-change.html) · [SPACeR Applied Blue Swiss (ICLR 2026)](https://terra-applied.github.io/SPACeR/) | 研究者个人主页、紧凑的方法页、设计工程团队 | 冷、硬、不亲切；图片少时容易显空；对字体质量要求极高 |
| A07 | **Jon Barron Minimal Index** — ~44rem 居中、bio 顶部、密集论文列表（自名加粗、venue 斜体、[PDF] [code] 行内链）、内嵌视频、几乎零装饰 | [Jon Barron](https://jonbarron.info/) · [ZipNeRF](https://jonbarron.info/zipnerf/) | 单作者主页、论文很多、维护者不想折腾 | 几乎不做项目叙事；不适合 benchmark/dataset 发布；首屏没有「一句话是什么」 |
| A08 | **Bento Research Launch** — 混合尺寸圆角卡片（1 个 hero 格 + 2–4 个中格 + 小数字格）、gap 12–18px、最多两种表面色、真实截图/视频填格、一个核心数字 | [UniPixie (CVPR 2026)](https://unipixie.github.io/) · [PhotoAgent (ICML 2026)](https://mdyao.github.io/PhotoAgent/) · [StreamSplat (ICLR 2026)](https://streamsplat3d.github.io/) | 多模态/多贡献系统、benchmark、要「像产品发布」但仍有论文内容 | 容易变成卡片汤；不要把摘要、论文链接、BibTeX 挤到 Bento 后面；移动端顺序要先主后次 |
| A09 | **Storyboard Teaser** — 首屏 3 格故事板（输入 → 过程/干预 → 结果）、逐格编号 + 动词 caption、色带随步骤推进；下方回到常规论文栏 | [Peeking Ahead of the Field Study (CHI 2026)](https://looketal.com/s/chi-2026-peeking-ahead-of-the.html) · [Hear You in Silence (CHI 2026)](https://zhihanjiang.com/pacing/) | HCI、田野研究、数据集构建、多阶段 pipeline；需要读者 10 秒懂「你做了什么」 | 会简化真实流程，图中不能伪造数据；故事板不能替代方法节 |
| A10 | **Semantic Two-Color Code** — 全文只给两个对比条件各一色（如青=匹配、橙=失配；蓝=合并、赭=解耦），标题关键词、高亮、图框、图例、结论数字同色贯穿；其余灰阶 | [Symmetrical Visual Contrastive Optimization (ACL 2025)](https://looketal.com/s/acl-2025-symmetrical-visual-contrasti.html) · [MAD Two-Tone Nerfies (CoRL 2025)](https://aalmuzairee.github.io/mad/) | 对比型方法、消融实验、配对数据、双分支 pipeline | 两种颜色从此属于数据语义，不能再拿去装饰；第三、第四条件必须用灰阶/形状编码 |
| A11 | **Dusk Gradient + Reading Room** — 顶部 60–80vh 暮色渐变（紫→余烬橙、或蓝→青）、斜体/衬线大标题 + 一条细线；下方立刻回到纯白 Distill 阅览室；全页渐变只出现一次 | [PROGRESSLM (ACL 2026)](https://progresslm.github.io/ProgressLM/) · [OS-Genesis (ACL 2025)](https://looketal.com/s/acl-2025-os.html) · [CellFlux Midnight Peach Distill (ICML 2025)](https://looketal.com/s/icml-2025-cellflux.html) | 生成式/创意型论文：需要情绪入口，但正文仍要严谨 | 渐变超过一处就滑向模板感；首屏文字对比度必须实测；不要给纯理论论文套 |
| A12 | **Retro-Scientific Instrument Panel** — 深底 #181818 + 暖纸字 #F5EDDC、三语义色（青=学术输出、赭=个人、红=荣誉）、80px 网格、等宽标签、颗粒 + 轻扫描线、轨道弧/雷达 | [Lone-Trail (pengts.github.io)](https://github.com/pengts/pengts.github.io/blob/main/CLAUDE.md) · [Archon (CVPR 2026)](https://zju3dv.github.io/archon/) | 系统/观测/物理/机器人；技术个性强的主页或项目页 | 扫描线会伤可读性；不要全页铺；荣誉/个人语义只适用于个人主页 |
| A13 | **Gallery Wall / Museum Catalogue** — 白/浅灰画廊墙、统一画幅与留白、深色展柜或浅色 mat、编号 + 小字标签、缩略图 rail；图多于文字 | [Orchid (ICCV 2025)](https://looketal.com/s/iccv-2025-orchid.html) · [GOATex Gallery Wall (NeurIPS 2025)](https://looketal.com/s/neurips-2025-goatex.html) · [MatCLIP (SIGGRAPH 2025)](https://looketal.com/s/siggraph-2025-matclip.html) | 3D 重建、渲染、图像生成、材质/外观类：结果本身就是卖点 | 图片体积大、加载慢；必须限制首屏图数量、懒加载、统一比例；不要让画廊压过方法 |
| A14 | **Benchmark Scoreboard / Leaderboard-First** — 首屏直接给核心榜单或 3 个大数字；斑马纹表、best 加粗着色、模型链接、时间戳与版本；说明文字退到榜单之后 | [TUNA (ACL 2025)](https://friedrichor.github.io/projects/TUNA/) · [GAMA-Bench (ICLR 2025)](https://cuhk-arise.github.io/GAMABench/) · [SO-Arena](https://lichenlillc.github.io/SO-Arena/) · [WorldLeague](https://xyangzhou.github.io/WorldLeague/) | benchmark、dataset、评测、竞赛；读者第一需求就是「谁第几」 | 榜单会过期；必须写评测日期/版本；不要用插画抢榜单首屏；不要把 ours 藏在中间 |
| A15 | **Friendly Product One-Pager（友好产品式项目页）** — 白底、轻量圆润无衬线 48–60px 标题、亮蓝小标签、粉彩胶囊按钮、圆角卡片软阴影、圆形作者头像、彩色引语边框；语气友好，正文仍学术 | [LingoQ (CHI 2026)](https://naver-ai.github.io/lingo-q/) · [PhotoAgent (ICML 2026)](https://mdyao.github.io/PhotoAgent/) | HCI/教育/社会影响、面向非专家；想让工具显得好上手 | 不能把限制/数字藏进卡片；粉彩按钮别超过 2 个语义；避免「SaaS 模板味」盖过论文 |

### B · 编辑、印刷与海报（15）

> 给页面「刊物感」而不是「产品感」。这一族管的是网格、字阶、版面节奏与印刷气质；可与 A 族或 C 族叠加。

| ID | 风格与配方 | 真实样本 | 最适合 | 慎用 / 边界 |
| --- | --- | --- | --- | --- |
| B01 | **Swiss / International Typographic** — 严格 12 栏网格、无衬线左齐右不齐、非对称平衡、黑白摄影/产品图、黑白 + 一个强调色（常为红）、无装饰线；字号对比大 | [Omegance (ICCV 2025)](https://itsmag11.github.io/Omegance/) · [Swiss Style 样本](https://www.internationalposter.com/style-primers/mid-century-modern-international-typographic-style-posters) | 信息密度高、需要客观权威；系统/工具/方法页 | 只抄「Helvetica + 红色方块」而没有真网格会立刻露馅；不要居中排版 |
| B02 | **Broadsheet / Newspaper** — 双线 masthead、日期/期号小 caps、多栏正文、衬线大标题、栏线、图片说明像报纸图注；黑白或暖灰新闻纸 | [GuideDog (ACL 2026)](https://jun297.github.io/GuideDog/) · [CRAFT 的报刊式目录](https://coral-lab-asu.github.io/CRAFT/) | 数据集、综述、社会影响研究；长文与多栏阅读 | 窄栏 + 长文在手机端很累；不要把每节都做成剪报；图片分辨率要够 |
| B03 | **Magazine Editorial / Lookbook** — 超大 display 衬线/无衬线、破格与跨栏、drop cap、pull quote、边注图注、留白与整页彩图交替 | [Dress-ED (ECCV 2026)](https://aimagelab.github.io/Dress-ED/) · [FOMO-3D / Waabi Research Editorial](https://waabi.ai/research/fomo3d) · [HairPort (SIGGRAPH 2026)](https://deepmancer.github.io/HairPort/) | 时尚/设计/生成式/创意工具；需要品牌记忆点 | 容易变成「大标题 + 大图」模板；正文可读性必须优先；不要用 obnoxious 展示字体 |
| B04 | **Little Magazine / Private Press** — 单衬线、米白/奶油纸、细线、colophon 版权页、编号主题、几乎无 UI 控件；像一本私印小册子 | [GuideDog](https://jun297.github.io/GuideDog/) · [FOCA Vermilion Editorial Rail (ICML 2026)](https://looketal.com/s/icml-2026-foca.html) · [HairPort](https://deepmancer.github.io/HairPort/) | 理论/人文/综述、想要安静而有品味；长文阅读 | 不宜承载视频墙/复杂 demo；维护不当会显得旧；需要好字体与好图注 |
| B05 | **Bauhaus** — 红黄蓝 + 黑白的有限色、圆/方/三角基本形、几何无衬线、斜向构成、网格可被打破但不能乱 | [GitSkins Swiss-Bauhaus Pixel Poster](https://github.com/Furina-he/gitskins) · 包豪斯原作与展陈 | 教育工具、设计/创意技术、方法极其几何化的论文 | 容易符号化过度；不要给严肃实证论文套三原色；形状应服务解释 |
| B06 | **Constructivism** — 红/黑/米白、斜向轴、粗重报头字、照片拼贴 + 放射线/箭头、口号式动词、强对角 | [Sergey Isakov 的建构主义几何插画](https://www.itsnicethat.com/articles/sergey-isakov-illustration-discover-170725) | 宣发海报、开篇、问题陈述；有明确行动主张的页面 | 口号化会伤学术克制；不适合整页长文；不要借政治符号 |
| B07 | **De Stijl** — 黑粗网格 + 红黄蓝 + 白，纯矩形、非对称平衡、无圆角、无渐变 | Mondrian / Rietveld 原作；极简几何系统页 | 导航结构、模块化 diagram、概念框架页 | 太硬，长文与视频不友好；只适合作为局部结构语言而非全站 |
| B08 | **Art Deco** — 对称阶梯/扇形/日芒、金 + 墨绿/午夜蓝/黑、细金线、几何无衬线/高对比衬线、奢华纸质 | [TRACE Gilded Night (ICLR 2026)](https://shjo-april.github.io/TRACE/)（金叶夜色）· 1920s–30s 装饰艺术海报 | 发布活动、周年/特别版、创意生成项目；需要仪式感 | 不宜日常论文页；金色只能做点缀；避免仿古过头 |
| B09 | **Mid-Century Modern** — 有机几何、橄榄/芥末/砖红/青绿/奶油、平涂 + 轻颗粒、手写字与无衬线混搭、不对称但稳 | [Seeing the Wind Butter Bands (NeurIPS 2025)](https://chaoren2357.github.io/seeingthewind/) · 1950s–60s 书籍/海报 | 有温度的结果型论文、人类/生态/教育；跨领域传播 | 不要变成「复古滤镜」；图表颜色不能超过语义所需；避免与现代数据图冲突 |
| B10 | **WPA / FAP Poster** — 3–5 色丝网、粗壮剪影、公共信息式口号、粗无衬线/slab、轻微套印错位与纸纹 | WPA/FAP 海报档案；[Untold SOTD 2025](https://www.awwwards.com/sites/untold-1)（橙 #FF5623 + 米白 #FCFCF4 的当代版） | 公共影响、政策/气候/健康传播、workshop 招募 | 宣传感强；不适合需要中立口吻的评测页；别伪造历史档案 |
| B11 | **Risograph / Spot-ink Zine** — 2–4 专色（荧光粉/联邦蓝/黄/绿）、叠印 multiply、1–3px 错版、半调网点 + 纸纹、无涂米色纸、粗黑无衬线/等宽 | [Risograph 风格拆解 (aesthetic.fyi)](https://aesthetic.fyi/risograph) · [GitSkins Risograph Overprint Poster](https://github.com/Furina-he/gitskins) | 创意编程、生成艺术、HCI workshop、独立出版/音乐；强记忆点 | 密集文字与精确多色图不宜；可读性风险高；不要用太多「脏纹理」 |
| B12 | **Scientific Journal Cover** — 单一强主体/微距或概念隐喻、深色高对比或极简浅底、30% 留白、极少文字、一个主光/主色；不是论文 Figure，是「电影海报」 | Nature / Science / Cell 封面；[期刊封面设计原则](https://figviz.com/blog/science-journal-cover-design-complete-guide-to-getting-your-research-featured-rhiyiv1a) | 论文 teaser 与 social preview、会议报告封面、项目 hero 的概念方向 | 封面不能承载完整方法；不要堆数据；不要把封面当结果图使用 |
| B13 | **New Wave / Swiss Punk（新浪潮 / 瑞士朋克）** — 保留可见网格再故意错位：逐级缩进/阶梯排版、字距忽紧忽松、字重混用、黑条反白、旋转标题、粗网点叠印；白/黑/一层灰网 + 1 个万寿菊黄或胶片蓝 | [The Type：新浪潮设计](https://www.thetype.com/2017/09/13469/) · [Curio：瑞士朋克](https://designbycurio.com/zh/learn/swiss-punk-weingart-basel-1972) · Weingart TM 封面 / Greiman《Design Quarterly 133》 | 创意技术、设计型实验室、工作坊/活动首屏；需要「有脾气的编辑感」 | 只做展示层，不进正文/表格/表单；一屏最多一个破格动作；字母间距过大要绕开屏幕阅读器误读 |
| B14 | **Jazz LP / Blue Note Cover（爵士唱片封面）** — 一张双色调/黑白人像 + 一个高饱和专色（橙/钴蓝/芥黄）、粗重无衬线或衬线混排、极端裁切与出血、非对称文字块、窄栏曲目单；大色面、照片与字互为形状 | [Blue Note 经典封面（Reid Miles × Francis Wolff）](https://bluenote.com/blue-note-wall-art) · John Coltrane《Blue Train》/ Eric Dolphy《Out to Lunch!》 | 音乐/音频/创意工具、AI 艺术项目；封面、章节开场、社媒卡 | 人像/唱片摄影必须授权；不适合密集 benchmark 表格；不要照搬厂牌商标与名盘版式 |
| B15 | **Penguin / Pelican Book Grid（企鹅三段色带书封）** — 上下两条色带（按系列编码）+ 中间白色面板、人文无衬线（Gill Sans 气质）两行标题、小号作者/编号、底部小徽记；平涂、纸质、零渐变 | Penguin 1935 三段式封面 · Pelican 1937（Edward Young）· 企鹅现代经典系列 | 单篇论文/综述的「口袋书」式封面、系列卡、阅读清单、文档首页 | 不要照搬企鹅/鹈鹕标志或橙绿犯罪/蓝色传记的专属配色；色带总高 ≤ 25%；窄屏保持色带不挤压标题 |

### C · 插画、绘画与图像媒介（17）

> 这一族是「资产层」：决定 README/网站里原创 SVG、封面、章节图、示意图长什么样。SVG 交付时优先用**手写几何 + 文字转轮廓**，而不是把整张位图塞进 SVG。

| ID | 风格与配方 | 真实样本 | 最适合 | 慎用 / 边界 |
| --- | --- | --- | --- | --- |
| C01 | **Ligne Claire / 清晰线条** — 等粗墨线（2.5–3.5px 圆头）、无排线或极少排线、明亮平涂、角色/场景清楚、复古未来道具、轻微网纹 | [Simon Bailly 访谈与作品](https://www.creativereview.co.uk/article/simon-bailly-creates-striking-images-set-in-a-retro-future-world/46ktmjjnspftz3ax4mvj35p14v) · Hergé / Moebius | 概念叙事、过程图、README 章节图、工具/平台介绍；适合手写 SVG | 画得差会像剪贴画；细节过少时显空；不要拿它重画论文结果图 |
| C02 | **Mid-Century Editorial Illustration** — 几何化人物/物件、限色（橄榄/芥末/青绿/珊瑚）、平涂 + 印刷颗粒、放大缩小的超现实比例、一个清晰隐喻 | [Sergey Isakov 采访](https://www.itsnicethat.com/articles/sergey-isakov-illustration-discover-170725) · Push Pin Studios | 面向大众的研究叙事、blog/README hero、问题陈述；跨领域友好 | 隐喻必须准确，不能拿「好看」替代因果；别把深色技术图画成儿童插画 |
| C03 | **Risograph / Overprint Illustration** — 把图当 2–4 个印版：每色一层、透明叠印、错位 1–3px、半调点、纸纹；粗轮廓 + 大形 | [Risograph 拆解 (aesthetic.fyi)](https://aesthetic.fyi/risograph) · [Risograph 风格指南](https://aistylebook.com/image/risograph) | 强态度封面、活动/workshop 视觉、创意论文；有限色反而更有记忆点 | 严格配色受限；细节小字会糊；不适合精确色标图（如热图） |
| C04 | **Cut-Paper / Matisse Collage** — 剪纸式有机轮廓、大面积纯色块、层叠纸边（1–2px 轻阴影/错位）、少线条、节奏感强 | Matisse 剪纸；[Creative Bloq 2025 插画趋势](https://www.creativebloq.com/art/illustration/the-illustration-trends-set-to-take-shape-in-2025) | 温暖、人文、教育/HCI 章节图；抽象概念（协作、缺口、覆盖） | 形状太随意会失去解释力；剪贴元素不要伪装成实验组件；注意纸纹对比度 |
| C05 | **Gouache / Poster Paint** — 不透明哑光、可见笔触、形状概括、暖灰/土色 + 一个亮色、边缘略不齐；数字矢量可用「平涂 + 少量笔触线」近似 | 20 世纪中期书封/海报；[Toop Studio 手作插画工艺](https://www.toopstudio.com/?p=3851) | 需要手作温度与人文感的封面、章节开场；生态/教育/艺术 | SVG 里不要伪造写实笔触；若用生成图需标注来源且不替换论文图；不宜过度甜腻 |
| C06 | **Ink Wash / Sumi-e / 水墨** — 墨分五色、浓淡干湿、飞白、湿边、大片留白、线条有速度；朱红只做极小点缀（印/点） | 文人画 / 日本水墨；[GitSkins Seal Ink Monograph](https://github.com/Furina-he/gitskins) | 有真实东方语境的论文、历史/人文/艺术；克制、留白、时间感 | 不要拿「水墨」当异域装饰；没有语境时改用 A04/A05；深浅色需独立设计 |
| C07 | **Ukiyo-e / Woodblock** — 墨线定形 + 平涂色版、云/水/波纹图案、装饰性轮廓、朱印与竖排题签；色彩克制（靛、朱、藤黄、墨） | 葛饰北斋 / 歌川广重；日本木版画 | 有真实日本文化/历史对象；活动海报/封面 | 误用即文化挪用；不要给无关 AI 论文贴浮世绘；注意原作版权（公有领域也要标注） |
| C08 | **Linocut / Woodcut** — 刀刻粗线与负形、黑白强对比、2–3 个色版、边缘有刻痕、形体概括有力 | Sophy Hollington（NYT 等）；德国表现主义木刻 | 强观点封面、评论/立场型内容、年度报告；独立出版 | 粗粝线条在小尺寸会糊；不适合精密技术图；不能用作结果图 |
| C09 | **Copperplate Engraving / 铜版排线** — 平行线与交叉排线塑形、轮廓精确、单墨（黑/棕/藏蓝）、古典科学图谱/钞票/专利的秩序感 | 丢勒/古典图谱；[Inmywork 科学插画风格](https://inmywork.com/Scientific-Illustrations/) | 工程/物理/材料/历史感项目；奖章、徽记、封面；需要细节与工艺感 | 小尺寸易出现视觉噪声；数字 SVG 需控制排线密度；不要给数据图加排线 |
| C10 | **Botanical Plate / Field Guide** — 标本主体 + 编号 + 细线引注 + 淡彩/水粉 + 衬线图注；米白纸、克制留白、可含局部放大与比例尺 | Kew / 自然史博物馆图谱；[Inmywork 科学插画风格](https://inmywork.com/Scientific-Illustrations/) | 生物、生态、材料、农业、医学自然史；需要「观察记录」气质 | 绝不能编造物种名/结构；标本图与论文原图区分；别把显微镜照片重绘成插画当证据 |
| C11 | **Technical Blueprint / Cutaway** — 网格底（蓝图蓝或暖白）、白线/墨线、尺寸线与箭头、剖面线、爆炸图、等距准星、标题栏；等宽标注 | [CRAFT Blueprint Docs Console (ACL 2026)](https://coral-lab-asu.github.io/CRAFT/) · [GitSkins Architectural Blueprint CAD](https://github.com/Furina-he/gitskins) · 专利/工程制图 | 方法 pipeline、系统架构、硬件/机器人；可作为 A 族对比风格 | 信息过载；390px 下文字会消失；只画概念结构，不冒充真实 CAD 尺寸 |
| C12 | **Fashion Atelier / Editorial Mascot** — 墨线 + 平涂 + 时装道具（缝纫机、样卡、卷尺、画架）+ 一个固定角色（眼镜/贝雷帽/围巾）；暖纸、缎带式动线 | **本仓库 README（v2.8 起）的「纸鹤工坊」**（`assets/README.md`）；[Dress-ED (ECCV 2026)](https://aimagelab.github.io/Dress-ED/) 的 atelier lookbook 气质 | 单篇论文/工具站的独立品牌、README 系列插画、章节引导；让冷工具变可亲 | **只是案例之一**；不能挡数据；不要给每篇论文都套同一个角色；角色必须服务叙事（如「裁剪/缝制/发布」） |
| C13 | **Isometric System Map** — 30° 等距轴测、统一光源与比例、模块化小世界（房间/机器/管线）、路径与状态可见、柔和投影 | 等距系统插画（Stripe/IBM 传统）；[GitSkins CAD 等距准星](https://github.com/Furina-he/gitskins) | 工具链/平台/多模块系统；把抽象架构变成可探索空间 | 过密会成「找彩蛋」；移动端必糊；只保留一个主图，细节交给放大/说明 |
| C14 | **Soft 3D / Clay Render** — 哑光黏土/软胶质感、圆润厚实、柔光棚拍、浅阴影、高明度粉彩；3D 资产导出 PNG/WebP/AVIF | [GitSkins 的 Clay 变体说明](https://blog.gitlytics.dev/posts/dark-and-light-mode-github-readme-widgets) · [Gleam Studio 2026 趋势](https://www.gleamstudio.design/blog-post/design-trends-2026) | 友好工具、教育、benchmark 吉祥物、demo 图标；一个 hero 3D 物件 | 严肃/医疗/安全语境慎用；不要渲染 8 个 3D 图标拖慢页面；与论文 3D 科学渲染（G04）区分 |
| C15 | **Watercolor / Wet Media（水彩湿画）** — 2–3 个透明颜料叠出深浅，湿画法晕边、留白高光、纸纹与轻微沉淀，无硬轮廓或极淡铅笔线；透明、呼吸感 | 自然史/旅行水彩；[Fabrik 2026 趋势](https://fabrik.io/blog/illustration-rising-current-upcoming-trends-for-illustrators-2025-2026/) · [Pari Pixel 混合美学](https://paripixel.com/the-rise-of-hybrid-aesthetics) | 生态/地球/医学人文/散文型论文；hero、章节插画、封面 | SVG 只能用叠层半透明形 + 少量颗粒模拟，别伪造写实笔触；不用来描摹显微/实验图；底色对比要测 |
| C16 | **Dada Photomontage / Cut-out（达达照片剪贴）** — 黑白照片碎片 + 报纸铅字/票据 + 地图/机器零件，硬剪刀边、错位斜贴、比例错乱；黑/米白 + 一个红或蓝，排版像宣言；批判、荒诞、拼贴逻辑 | Hannah Höch《Cut with the Kitchen Knife》· John Heartfield 新闻拼贴 · Raoul Hausmann | 批判性/STS/HCI 反思、立场封面、活动海报；需要强观点 | 肖像/新闻图版权与名誉风险；不进 Results；不要轻率借用政治宣传形式；拼贴层 ≤ 4 层 |
| C17 | **Cel-shaded Anime / Manga（赛璐璐动画 / 漫画）** — 干净可变线宽 + 平涂固有色 + 两级硬边阴影、明亮轮廓光、夸张眼神与手势、速度线/网点纸、茂密绘制背景；青春、叙事驱动 | [Creative Bloq 2025：动画/漫画进入社论与书籍插画](https://www.creativebloq.com/art/illustration/the-illustration-trends-set-to-take-shape-in-2025)；当代杂志/游戏视觉 | 游戏/动画/教育工具、青年向发布页、吉祥物、剧情化教程 | 角色/IP 版权与年龄适宜性；避免性化；印刷/小尺寸下网点会糊；不用于医疗/安全等严肃页主体 |

### D · 当代网页与数字产品（14）

> 当项目以「网站 / 工具 / demo」为主，或论文要发产品式 launch 时使用。多数风格适合做**壳**，正文仍回到可读的论文结构。

| ID | 风格与配方 | 真实样本 | 最适合 | 慎用 / 边界 |
| --- | --- | --- | --- | --- |
| D01 | **Quiet Minimalism / Luxury Calm** — 暖白/米白大留白、细字重无衬线或人文衬线、低饱和、单一焦点图、极慢微动效；几乎无边框 | [LingoQ (CHI 2026)](https://naver-ai.github.io/lingo-q/)（友好版）· Minimal Gallery 收录站点 | 高端工具、个人主页、阅读优先；想让内容自己说话 | 没有强内容会变空；对比度不足是通病；不要用「极简」当借口删信息 |
| D02 | **Dark-Tech** — 近黑 #0B0F14（非纯黑）、表面逐级提亮 +3–9% 白、发丝边框、1 个低饱和强调色、背后一团大而软的径向光晕、轻颗粒 | Linear / Vercel / Raycast；[OnePose Night Launch (CoRL 2025)](https://gzwsama.github.io/OnePoseviaGen.github.io/) · [Pixal3D (SIGGRAPH 2026)](https://ldyang694.github.io/projects/pixal3d/) | 开发者工具、基础设施、AI 系统、生成模型 launch；深色为默认 | 常见「紫蓝渐变 + 毛玻璃」slop；正文对比度与长读疲劳；不能只在深色下好看 |
| D03 | **Bento Grid** — 真正 CSS Grid 跨行跨列、8–18px gap、统一圆角 16–24px、每格一个观点、最大格放核心信息、最多两种表面色、真实产品图填格 | Apple 产品页；[UniPixie (CVPR 2026)](https://unipixie.github.io/) · [PhotoAgent (ICML 2026)](https://mdyao.github.io/PhotoAgent/) | 功能总览、多模态结果、作品集；一屏讲清 6–10 个 unequal 卖点 | 等大卡片 = 普通网格；卡片套卡片 = 卡片汤；移动端 DOM 顺序必须按优先级 |
| D04 | **Glassmorphism / Liquid Glass** — 10–20% 白半透明面板、backdrop blur 12–20px、1px 30% 白亮边、背后有彩色/影像；Liquid Glass 加折射高光与流动形变 | Apple 半透明材质；[GitSkins 等双主题皮肤](https://github.com/Furina-he/gitskins) | 叠在视频/大图/渐变上的导航条、浮层、统计胶囊；demo 工具 | 纯色背景上毫无意义；长文上对比崩；性能开销；不要全页玻璃 |
| D05 | **Aurora / Mesh Gradient** — 深底多色柔光带、mesh/aurora 形变、低对比过渡、叠细颗粒、只有一处 hero 光晕 | [Style Atlas](https://weepwood.github.io/style-atlas/) · [Awwwards 趋势合集](https://www.awwwards.com/) | 生成式 AI / 创意工具 hero；需要一个情绪入口 | 2020s 最泛滥的「AI 模板味」；不能当正文背景；用一处就停 |
| D06 | **Claymorphism（界面）** — 大圆角 28–36px、粉彩同色系、内阴影高光 + 外柔阴影、puffy 体块、轻微按压缩放 | [Gleam Studio 2026 趋势](https://www.gleamstudio.design/blog-post/design-trends-2026) · [OpenDesigner 风格表](https://opendesigner.dev/docs/design-styles) | onboarding、教育、轻量消费级 demo；与 C14 3D 资产配套 | 企业/法律/医疗可信度下降；别给每行都放 3D 图标；深色需重做光照 |
| D07 | **Neumorphism / Soft UI** — 背景与控件同色，左上亮阴影 + 右下暗阴影，凸起/凹下；低对比、柔和、物理旋钮感 | [OpenDesigner 说明](https://opendesigner.dev/docs/design-styles) · [IndexStyle](https://indexstyle.org/zh/families/ui-expression) | 单旋钮/播放器/计算器式交互 demo（如一个参数滑块） | 默认识别性差、3:1 边框对比不达标；只能局部用；正文/按钮绝不要全盘 |
| D08 | **Neo-Brutalism** — 3px 黑边、0 模糊硬偏移阴影 6px 6px 0、0 圆角、饱和纯色、粗 grotesk；不渐变 | Gumroad、Panda CSS；[neubrutalism.com](https://neubrutalism.com/) | 开发者工具、独立产品、创意工作室；要「人味、反精致」 | 财务/医疗/年长受众易读成廉价；颜色对比要过 WCAG；只保留一个硬阴影规则 |
| D09 | **Web Brutalism / Anti-Design** — 系统字体、默认蓝链、暴露网格、粗黑边框、纯 HTML 感、故意不修饰；结构即装饰 | [IndexStyle: Web Brutalism](https://indexstyle.org/zh/families/ui-expression) · [Style Atlas](https://weepwood.github.io/style-atlas/) | 极客工具、独立实验、 manifesto；小圈子传播 | 可用性差；导航/表单/移动端易崩；不要拿它当「懒得设计」的借口 |
| D10 | **Material 3 Expressive** — 单种子色生成 tonal palette、表面带主色 tint、大圆角/squircle、形状变形、弹簧动效、清晰状态层 | Android / Material 3 Expressive；[OpenDesigner](https://opendesigner.dev/docs/design-styles) | 移动端优先的工具、教育/生产力 demo；需要可访问的动态色彩 | Web 上易显「安卓味」；形状动画过多会吵；品牌辨识度依赖种子色挑选 |
| D11 | **Documentation-First（Stripe-like）** — 左侧分组导航 + 正文 + 右侧 TOC/代码示例；等宽代码块 + copy；清晰层级、可信蓝/中性色、少动效 | Stripe Docs、Mintlify/Diátaxis 传统；[GitSkins Docs 类皮肤](https://github.com/Furina-he/gitskins) | 工具/skill/库的文档站、API、安装页；长内容必经之路 | 容易千篇一律；需要好信息架构；不是营销首屏 |
| D12 | **Terminal / CLI Developer Tool** — 暖白或深色底 + 等宽字体（12–14px 代码 13–15px 正文）、ANSI 语义色、命令块、状态行、少量 ASCII 框线；克制、无衬线只给长文 | 多数现代 CLI 文档；[GitSkins Retro CRT Terminal TUI](https://github.com/Furina-he/gitskins) | 命令行工具、评测 harness、研究脚本；开发者一眼熟悉 | 全页等宽会降低长文可读性；别伪造终端输出；荧光绿只作局部 |
| D13 | **Calm Workspace（静谧工作台 / Notion 式）** — 暖白 `#FAF9F6` 纸面、近黑正文、浅灰侧栏与树形页面、内联数据库视图、小号单色图标、顶部封面图、1px 浅边、少阴影；内容即界面 | Notion、Google Docs、Craft 等文档工作台；[LingoQ](https://naver-ai.github.io/lingo-q/) 的轻盈版可作近邻 | 文档型项目页、知识库、阅读清单、方法手册、工具型仓库主页 | 深层嵌套会把信息藏没：必须有索引/搜索；emoji 不能当唯一语义；不要用封面图遮首屏正文 |
| D14 | **Spatial Glass / visionOS（空间玻璃界面）** — 窗口浮在真实空间；系统玻璃材质随环境光自适应，不用固定亮/暗主题；深度只表达层级（文字不加深度）；凝视高亮 + 手势；大触控区（约 60pt）、动效克制 | [Apple HIG：Designing for visionOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-visionos) · [Spatial layout](https://developer.apple.com/design/human-interface-guidelines/spatial-layout) | XR/空间计算/3D 展示、博物馆装置、空间 demo 的 hero 与预览 | 必须给 2D 回退；不要任意漂浮按钮；玻璃上的文字对比与 Vibrancy 要实测；防止晕动 |

### E · 复古、怀旧与数字亚文化（14）

> 年代风格负责「记忆点」。用得好是文化引用，用不好是主题公园。选一个年代，选一个具体物件（键盘/窗口/票据/像素），不要把所有怀旧元素倒进同一页。

| ID | 风格与配方 | 真实样本 | 最适合 | 慎用 / 边界 |
| --- | --- | --- | --- | --- |
| E01 | **Y2K / Chrome** — 铬金属多段渐变、液态银/冰蓝/荧光粉、气泡/星芒、粗斜体、早期 3D 球体、细网格 | 1998–2003 科技/时尚视觉；[Metaheart / Acid 资料](https://designstyles.xyz/styles) | 创意工具、音乐/时尚/Gen-Z 产品、怀旧活动页 | 易廉价；长文不适合；不要用太多 chrome 文本影响对比 |
| E02 | **Frutiger Aero** — 蓝天/草地/水珠/玻璃、亮面渐变、泡泡、生态科技乐观、半透明图标 | Windows Vista/7、Wii 时代视觉；[Vibulary 风格表](https://howtovibeui.com/zh-cn/styles) | 关于计算史/界面史的项目、环保科技、怀旧专题 | 很容易变成 2007 年 PPT；不要整页玻璃+草地图；现代可读性优先 |
| E03 | **Aqua / Early Mac OS X** — 水滴/凝胶按钮、细条纹、亮蓝、发光控件、圆角窗口、图标有高光 | Mac OS X 10.0–10.6；[Vibulary](https://howtovibeui.com/zh-cn/styles) | 桌面软件、个人工具、交互史；小面积控件 | 过度拟物会显过时；正文不要用凝胶底 |
| E04 | **Windows Aero / Vista Glass** — 半透明玻璃窗框、模糊背景、柔和反光、层叠边框、Aero 蓝绿 | Windows Vista/7 窗口；[Vibulary](https://howtovibeui.com/zh-cn/styles) | 桌面/窗口类工具、复古计算专题；单屏 mockup | 性能与可读性；不要假装成可操作窗口；容易与 D04 玻璃混淆，Aero 更强调窗框与年代感 |
| E05 | **Vaporwave / Synthwave** — 粉紫/青、网格地平线、落日、大理石像、老电脑、VHS 扫描线；Synthwave 更偏 80s 霓虹驾驶 | [Vaporwave 资料](http://demodemo.com/learn/design-styles)（风格表）· 80s 霓虹海报 | 音乐/游戏/夜生活/创意活动；娱乐型 demo | 与严肃论文冲突；仅作活动/彩蛋层；别用未授权图片 |
| E06 | **Cyberpunk / HUD / FUI** — 黑底霓虹青/品红、切角框、扫描线、细等宽数据、层叠坐标、状态灯、故障感 | [IndexStyle: FUI](https://indexstyle.org/zh/families/ui-expression) · 科幻电影界面 | 系统监控、XR/机器人、游戏/创意工具；demo 仪表盘 | 假数据装饰是大忌；小字太小；深色对比度与动效预算；不要全页霓虹 |
| E07 | **Pixel Art / 8-bit** — 像素网格（整数倍缩放）、有限调色板（8–16 色）、阶梯边框、像素字、8/16-bit 图标、dither 阴影 | [OneJev Pixel Desktop](https://omnijev.github.io/OneJev/) · [GitSkins 16-bit Pixel RPG HUD](https://github.com/Furina-he/gitskins) | 游戏、模型发布、创意编程、互动教程；强个性 | 非整数缩放会糊；正文不用像素字；不要用像素风重画数据图 |
| E08 | **Classic Desktop OS** — System 7 / Win95 / NeXTSTEP 窗口、灰色浮雕边框、标题栏、菜单栏、1-bit 抖动、像素图标 | [GitSkins Classic Desktop OS](https://github.com/Furina-he/gitskins)；设计史桌面界面 | 开发者工具、复古软件、benchmark 演示；可做交互式 mockup | 窗口嵌套太多会乱；移动端重新排版；不要仿具体版权图标 |
| E09 | **CRT Terminal / Phosphor** — 黑/深棕底 + 荧光绿或琥珀、字符网格、扫描线/轻微余辉、提示符、ASCII 框、blink cursor | [GitSkins Retro CRT Terminal TUI](https://github.com/Furina-he/gitskins)；VT100 传统 | CLI、评测 harness、算法可视化；小面积 hero | 长读累眼；荧光色仅用于强调；一定要有 light/print 备选 |
| E10 | **Metalheart / Acid Graphics** — 铬面液金、哥特/古英语黑字、尖刺、金属浮雕、酸性荧光、扭曲网屏、Y2K 世纪末数码 | [IndexStyle: Metalheart](https://indexstyle.org/zh/families/ui-expression) · 90s rave 传单 | 音乐/时装/地下活动海报；创意项目 hero | 可读性极差、风格极强；只做封面/海报，不要进正文；注意晕眩与动效 |
| E11 | **Web 1.0 / Vernacular Web** — 表格布局、默认蓝链接、访客计数器、88×31 按钮、GIF、上下滚动、Times New Roman、个人主页感 | [IndexStyle](https://indexstyle.org/zh/families/ui-expression)；GeoCities 档案 | 个人项目、计算史、反讽/实验页；彩蛋 | 真实可用性差；导航/移动端会崩；作为引用或局部彩蛋，不做主界面 |
| E12 | **90s Grunge / Photocopy Zine** — 高对比复印噪点、撕纸、错位拼贴、打字机字、手写圈画、脏黑 + 荧光专色、胶带 | [Sessions 2026 设计趋势](https://www.sessions.edu/?p=66501) · 90s 独立杂志/乐队传单 | 独立出版、音乐、亚文化、行动号召；强态度 | 别把「脏」当唯一手段；字号与对比度；不适合正式评测页 |
| E13 | **Cassette Futurism（磁带未来主义）** — 泛黄米白/灰绿塑料机身、粗厚拨杆与旋钮、内嵌式琥珀/荧光绿单色 CRT、点阵与刻印式全大写短标签、热敏纸、LED 指示灯、线缆与接缝；有重量、有磨损的模拟未来 | [vocab.design：Cassette futurism](https://vocab.design/cassette-futurism) · [IndexStyle](https://indexstyle.org/zh/styles/cassette-futurism) · 《Alien》Nostromo 舰桥 / 《Severance》 | 硬件/仪器/遥测/LLM 工具控制台、音频与实验设备；需要「可被操作」的质感 | 琥珀/绿在近黑上只适合大字号；刻印低对比标签要补文字版；粗厚只是视觉，点击区仍要达标；别只贴扫描线 |
| E14 | **Solarpunk（太阳朋克）** — 深苔藓绿 + 日光金 + 骨白 + 陶土色，新艺术藤蔓曲线 + 太阳能网格 + 社区花园 + 手工陶器与开源电子；暖日光、明亮、乐观但不否认现实；手作与高科技并存 | [IndexStyle：Solarpunk](https://indexstyle.org/zh/styles/solarpunk) · [Curio：Solarpunk](https://designbycurio.com/zh/learn/solarpunk-2035) · 宫崎骏《风之谷》《天空之城》的视觉谱系 | 气候/能源/生态/社区研究、可持续项目页；讲「可能性」而不是恐吓 | 不是「绿色 + 植物贴图」；必须同时呈现资源、劳动与社区机制；避免绿洗；与 Frutiger Aero 的差别是物质/手作而非 glossy 玻璃 |

### F · 文化、地域与工艺（14）

> 文化风格只有在**论文本身有真实文化对象**或**团队能负责地使用**时才成立。原则：来源真实、符号准确、注明出处、拒绝「异域纹样沙拉」。

| ID | 风格与配方 | 真实样本 | 最适合 | 慎用 / 边界 |
| --- | --- | --- | --- | --- |
| F01 | **Wabi-Sabi / Ma（侘寂与间）** — 粗陶/素木/麻布质感、低饱和土色与灰绿、不对称、大片负空间、保留手工瑕疵、缓慢节奏 | [GitSkins Seal Ink 系列](https://github.com/Furina-he/gitskins)；日本民艺/茶室 | 长文阅读、个人主页、安静的工具；想传达「留白与克制」 | 不是「米色 + 枯枝」；不能空洞；图片少时更要靠字体与间距 |
| F02 | **Showa Retro / Japanese Editorial** — 暖纸、朱红/靛蓝/芥末黄、手绘小插图、丸文字/明朝体气质、竖排题签点缀、略旧印刷 | 昭和时代杂志/包装；[Seeing Culture (EMNLP 2025)](https://seeingculture-benchmark.github.io/) 的博物馆感可作近邻 | 有日本文化/生活/教育语境；轻松但不幼稚的科普 | 不要给无日本语境的论文套和风；竖排只做短标题；注意字体授权 |
| F03 | **Chinese Literati Ink & Seal（文人水墨与朱印）** — 宣纸暖白、墨色浓淡干湿、朱砂小印、题跋感小字、留白、线条有书写性 | 文人书画；[GitSkins Seal Ink Monograph](https://github.com/Furina-he/gitskins) | 有真实中国文史/艺术/思想语境；周年/特辑；雅致的个人主页 | 不可把印章当随意图标；不要给理工论文贴水墨当「中国风」；英文标题用衬线即可，不必书法 |
| F04 | **Song Dynasty Minimal（宋式清雅）** — 天青/月白/米色/茶褐/淡墨、器物轮廓线、克制留白、细字、低对比但可读、无多余装饰 | 宋代瓷器/绘画/版刻；博物馆图录 | 东方文化/艺术/设计研究、茶/香/器物品牌式项目页 | 色彩很淡，需加深正文墨色保对比；不是「莫兰迪色」同义词；避免泛化东方主义 |
| F05 | **Scandinavian Folk** — 编织/菱形/花卉几何、红/木色/靛蓝/奶油、对称重复带、木刻/刺绣感、平等横向布局 | 北欧民俗织物/家具；[Minimal Gallery](https://minimal.gallery/) 的北欧克制可作现代接口 | 教育、手作、社区、冬季/节日活动；温暖与秩序 | 纹样密度高会抢图；不要照搬萨米人等特定族群神圣纹样；现代页面要留白 |
| F06 | **Alpine Papercut / Scherenschnitt** — 对称剪影、层叠纸感、黑/红/白或单色、轮廓细密、负形讲故事、轻微纸影 | 瑞士/德国剪纸传统；[GitSkins 纸感方向](https://github.com/Furina-he/gitskins) | 活动海报、冬季节庆、故事型 hero；封面与章节分隔 | 复杂剪影必须矢量手绘，位图缩小会糊；不要全页高密度 |
| F07 | **Arts & Crafts / Botanical Morris** — 植物藤蔓重复纹样、木刻/织物感、暖色（砖红/鼠尾草/赭/奶油）、手工艺排版、装饰边框 | William Morris / Kelmscott Press；博物馆工艺美术 | 植物/生态/手工艺/出版项目；长文中的章节装饰带 | 纹样做边框就好，别铺满正文；字体不能太复古影响可读 |
| F08 | **Art Nouveau** — 鞭梢曲线、花卉/藤蔓、女性/自然剪影、有机边框、粉彩/金/橄榄、装饰字母 | Mucha / Guimard / Tiffany；新艺术海报 | 文化/艺术/自然主题；活动/封面；需要优雅曲线 | 曲线太多会显旧；正文用干净无衬线；不要给技术图加花边 |
| F09 | **Gothic / Medieval Modern** — 黑字/尖拱/纹章/彩窗、深色 + 金/宝石红/蓝、对称庄重、现代网格排版 | 中世纪手抄本/彩窗；[Sessions 2026 趋势](https://www.sessions.edu/?p=66501) 的中世纪复兴 | 计算史/古籍/游戏/奇幻；强仪式感封面 | 黑字正文可读性极差；别用真实宗教符号做装饰；现代页面只取结构/色彩 |
| F10 | **Local Vernacular / Heritage Pattern（地方乡土与器物纹样）** — 从论文真实研究对象/田野地提取器物形状、纹样带、色彩与材料（竹编/蓝染/陶纹/木构）；标注来源与授权 | 论文自身田野材料；博物馆/非遗档案 | 有真实地域/社区语境的 HCI、设计、人类学研究；社区共创 | **最高风险区**：不把少数族群文化当装饰素材；无授权不用；不拼接多个文化符号；优先与社区/作者确认 |
| F11 | **Museum Label / Archive Ephemera** — 米色/浅灰档案纸、编号、日期戳、借书卡、打字机标签、细线框、印章、小图与长图注 | [ProtoSnap (ICLR 2025)](https://looketal.com/s/iclr-2025-protosnap.html) · [Seeing Culture (EMNLP 2025)](https://seeingculture-benchmark.github.io/) · [WorldLeague Gold League Table](https://xyangzhou.github.io/WorldLeague/) | 数据集/档案/人文计算/科学史；让「材料」本身成为主角 | 做旧不等于有历史感；扫描纹理别压过字；编号与图注必须真实 |
| F12 | **Islamic Geometric / Girih Tessellation（几何镶嵌）** — 8/10/12 重对称星形与多边形、钴蓝/青绿/金/米白、细线勾边、重复但不机械、算法生成感 | 伊斯兰几何纹样（Girih/星形多边形）；数学/对称性研究 | 几何/对称/数学艺术/建筑史论文；可做 hero 纹样与分节带 | 先弄清纹样来源与含义，不清就只取抽象对称；不要给无关论文当异域花纹；尊重文化语境 |
| F13 | **Illuminated Manuscript / Byzantine（泥金手抄本 / 拜占庭）** — 犊皮纸暖白、青金石蓝 + 朱红 + 金箔，大写装饰首字母（drop cap）、缠绕边饰、正面对称圣像式人物、朱书标题、页边注；层叠而庄重 | 《凯尔经》· 拜占庭福音书 · 金底圣像；[GitSkins Seal Ink 的东方版本可作对照](https://github.com/Furina-he/gitskins) | 中世纪/宗教/文本校勘/数字人文；需要档案感与仪式感的封面/章节页 | 尊重宗教图像，不戏谑；金仅作点缀不做正文；纹饰只用于首屏/首字母/边框，别铺满整页 |
| F14 | **Wiener Werkstätte / Secession（维也纳工坊 / 分离派）** — 方格与棋盘格母题、黑/金/象牙白 + 珊瑚/绿/蓝宝石色，几何化花卉与人物、直线框格、平面色块 + 金属金；整体设计（建筑/家具/字体/书封同一语言） | Gustav Klimt《Stoclet Frieze》· Josef Hoffmann 斯托克莱宫 · Koloman Moser 平面与织物 | 艺术/设计/建筑/展览、周年特辑、系列化视觉；需要「整体设计」的精致 | 与 F08 新艺术的流动曲线区别在几何方格；高装饰密度只放边框/封面；金色在浅底上对比不足，需描边 |

### G · 数据、科学与技术视觉（14）

> 这一族是证据层的「呈现语言」：准确永远优先于风格。定制 SVG 只能做框架、标注、导览，**不能重画或美化论文数据图来改变其含义**。

| ID | 风格与配方 | 真实样本 | 最适合 | 慎用 / 边界 |
| --- | --- | --- | --- | --- |
| G01 | **NYT / FT Data Story** — 注释优先、直接标注折线端点、标题即结论、克制色（黑/灰 + 一个数据色）、粉/米底（FT 三文鱼粉）、细网格、小倍数图 | [The Pudding](https://pudding.cool/) · NYT Graphics / FT Visual Stories | 有社会意义的数据叙事、评测分析、综述统计；非论文读者 | 不要照搬媒体配色；学术数字必须有分母/区间；保留数据来源与下载 |
| G02 | **The Pudding Playful Data Essay** — 读者参与（画线/滑块/选择/猜词）、手绘标注 + 真实数据、分镜式滚动、幽默但不轻浮 | [The Pudding](https://pudding.cool/) · [Distill 交互文章](https://distill.pub/2020/communicating-with-interactive-articles) | 交互式评测、数据小品、benchmark 探索页；需要读者动手 | 交互增加维护成本；必须有静态回退与明确初始状态；别用互动掩盖数据缺陷 |
| G03 | **Scientific Schematic / Graphical Abstract** — Clean 2D 机制图、语义色（2–4）、从左到右的因果流程、清晰图标、适量留白、可缩到 390px 仍可读 | [Inmywork 科学插画风格](https://inmywork.com/Scientific-Illustrations/) · Cell/Nature 图形摘要 | 方法总览、pipeline、机制说明；作为编辑层 redraw 时必须标「schematic」 | 不改论文原图是默认；若重绘，逐项核对标签、箭头、因果，不新增数字/结果 |
| G04 | **3D Scientific Render / Molecular Visual** — 微距景深、真实材质与布光、透明剖面、深底高光、单一主体聚焦、少量标注 | [Inmywork 3D 科学插画](https://inmywork.com/Scientific-Illustrations/) · Blender/KeyShot 科研渲染 | 结构生物、材料、纳米、器件；封面与 hero | 算力/时间成本；不要让渲染替代真实数据图；风格化分子要专家核对 |
| G05 | **Patent Drawing / Spec Sheet** — 黑白线稿、编号引线、爆炸图、剖面、等宽/打字机标签、页边编号、无灰阶或极少灰阶 | 专利图档案；[GitSkins Architectural Blueprint CAD](https://github.com/Furina-he/gitskins) | 硬件/机器人/机械/交互装置；方法结构页 | 线稿过密会看不清；编号必须与正文一一对应；别用假专利用词 |
| G06 | **Cartographic / Map-first** — 地图为主视觉、等时圈/分层设色/流向/点密度、比例尺与图例、可缩放、底图淡出 | 地图故事（The Pudding / NYT / Bloomberg）；论文田野/地理数据 | 空间分布、城市/气候/区域研究；benchmark 地理偏差分析 | 地图投影与色带会误导；必须标来源/比例；不要拿装饰地图当数据 |
| G07 | **Isotype / Pictogram Infographic** — 重复图标计数、象形比例、限色（2–4）、网格排布、无透视、清晰数量关系 | Otto Neurath / Isotype；[NYT/FT 数据版式](https://www.nytimes.com/section/graphics) | 面向公众的数字（人数/比例/规模）、README 里的关键计数 | 图标只适合计数/比例，不适合连续变量；图标差异要可辨；不要夸大比例 |
| G08 | **Dithering / Halftone / 1-bit** — 单色网点或抖动图、有限色版、粗颗粒、叠印/错位、复古打印质感 | [GitSkins Risograph](https://github.com/Furina-he/gitskins) · [aesthetic.fyi: Risograph](https://aesthetic.fyi/risograph) | 印刷感封面、复古科技 hero、活动海报；单色图版 | 网点会破坏细线/小字；论文图不可这样处理；分辨率/摩尔纹要实测 |
| G09 | **Node-Link / Graph Canvas** — 节点-连线图、分层/力导向、边色表示关系类型、节点大小有语义、可筛选/高亮、避免毛线球 | [D3 / Distill 互动图](https://distill.pub/2020/communicating-with-interactive-articles)；学术引用/知识图谱 | 引用网络、agent 流程、分子/知识图谱；可实现为自绘 SVG 图 | 节点 >40 就会乱；必须支持 hover/筛选/静态回退；不要为了「数据感」造无意义连线 |
| G10 | **Matrix / Heatmap Evidence Board** — 矩阵/热图为第一视觉、行列标签可读、发散色带只给带符号值、单色顺序带给强度、精确 hover 读数 | [Transformer Circuits](https://transformer-circuits.pub/) · 综述 evidence matrix | 证据矩阵、消融、评测交叉表、审稿人核查 | 色彩语义唯一；色盲安全；小格不塞文字；导出静态表/CSV 兜底 |
| G11 | **Live Monitor / Telemetry Dashboard** — 实时曲线、仪表读数、等宽数字、暗色面板、状态色（绿/黄/红）、时间窗与刷新时间明显 | [Style Atlas 高密度数据](https://weepwood.github.io/style-atlas/) · 观测工具 UI | 系统/训练监控、实验日志、demo 控制台；论文的互动附录 | 暗色+荧光易乱；状态色别滥用；真实数据为空要有空态；别冒充真实系统状态 |
| G12 | **Observatory / Data Poster** — 深空/暗底 + 发光数据曲线/星野/粒子、单一核心数据叙事、超大数字或坐标、海报级留白 | [Archon (CVPR 2026)](https://zju3dv.github.io/archon/) · [TRACE Gilded Night (ICLR 2026)](https://shjo-april.github.io/TRACE/) | 天文/物理/气候/生成模型；会议海报与社交预览 | 暗底数据图在投影/打印会死；必须提供浅色/打印版；不要用星空替代真实数据 |
| G13 | **PRISMA / CONSORT Flow（系统综述 / 试验流程图）** — 纵向阶段带（识别→筛选→纳入；或入组→分配→随访→分析），主干流程框 + 右侧排除框（写原因与 n），细箭头向下、统一无衬线、灰/蓝中性色；每个数字必须对账 | [PRISMA 2020 Flow Diagram](https://www.prisma-statement.org/prisma-2020-flow-diagram) · CONSORT 2025 · [PRISMA/CONSORT 常见误用](https://casrai.org/dictionary/term/prisma-flow-diagram) | 系统综述/荟萃分析/RCT/筛选流程；项目页的「为什么纳入这些论文」 | 阶段、框名、计数单位（record/report/study）按规范，不改成图标装饰；每个框 = 上一框 − 排除项；PRISMA 模板 CC BY 4.0 需署名 |
| G14 | **Data Nutrition Label / Dataset Fact Sheet（数据营养标签）** — 像食品营养表一样的有界面板：「每份」= 数据集规模/版本，「配料」= 来源/许可/采集方式，「占比」= 缺失率/子群比例/覆盖，「警示」= 偏差、污染、已知失效；黑白字阶 + 一个警示色 | Data Nutrition Project · Datasheets for Datasets · Hugging Face Dataset Card | 数据集/benchmark 首页、README 数据摘要、审稿人速查；把「这份数据能干什么/不能干什么」放首屏 | 每个数字由数据层脚本计算、带分母与版本时间；标签只做摘要，必须链接完整 datasheet；别造「精确百分比」 |

### H · 混合、实验与动效（14）

> 这一族用于打破常规或做站点动效，但每一条都要有「可读版/静态版/降级版」。HTML 信息页先过可用性，再谈实验。

| ID | 风格与配方 | 真实样本 | 最适合 | 慎用 / 边界 |
| --- | --- | --- | --- | --- |
| H01 | **Collage Couture / Lookbook** — 时装大片式拼贴：摄影剪切 + 插画 + 大字 + 撕边/胶带/贴纸 + 层叠；控制 3–5 层 | [Collaposer (CHI 2026)](https://looketal.com/s/chi-2026-collaposer.html) · [Creative Bloq 2025](https://www.creativebloq.com/art/illustration/the-illustration-trends-set-to-take-shape-in-2025) | 创意/时尚/设计研究；活动页与封面；需要强烈编辑感 | 层多则乱；素材版权要清；不要把论文图剪成装饰；静态打印需重排 |
| H02 | **Neo-Traditional Hybrid** — 手绘墨线/水彩/铅笔扫描 + 数字清稿/上色；保留纸纹、轻微不齐、手写标注与圈画 | [Neo-Traditionalism 趋势](https://fabrik.io/blog/illustration-rising-current-upcoming-trends-for-illustrators-2025-2026/) · [Pari Pixel 混合美学](https://paripixel.com/the-rise-of-hybrid-aesthetics) | 人文/教育/生态/HCI 项目；需要「人做的」温度 | 手绘难以稳定复用；数字资产要留源文件；不要伪造扫描噪点掩盖错误 |
| H03 | **Maximalist Psychedelia** — 70s 极繁、高饱和撞色、扭曲波浪字、超现实密集场景、发光/颗粒、满版构图 | [Maximalist Psychedelia](https://fabrik.io/blog/illustration-rising-current-upcoming-trends-for-illustrators-2025-2026/) · [Rivendell 2026 趋势](https://www.rivendellgraphics.com/wp-content/uploads/2026/02/PPC-Creative-Design-Trends-2026-Rivendell.pdf) | 音乐/艺术/创意活动；视觉主导的封面 | 不可承载密集信息；晕眩/动效风险；学术页只取一小块做海报 |
| H04 | **Surrealism / Dream Logic** — 尺度错位、不可能场景、日常物异化、柔和棚光、梦境逻辑、一个怪诞焦点 | Magritte / Dalí 传统；[Rivendell 2026](https://www.rivendellgraphics.com/wp-content/uploads/2026/02/PPC-Creative-Design-Trends-2026-Rivendell.pdf) | 概念封面、观点插图、创意项目；需要「停下来看一眼」 | 隐喻晦涩会误导；不要代替方法图；保持系列一致 |
| H05 | **Generative / Flow-field / Shader** — 流场/粒子/反应扩散/着色器/种子参数、可复现、算法与论文方法同构更好；静态导出 SVG/PNG/WebP | [The Pudding](https://pudding.cool/) 的生成图形 · [Awwwards](https://www.awwwards.com/) 实验站 | 生成模型/计算设计/算法艺术；hero 动效与封面 | 性能与晕眩；必须提供静态/低配版；不能把随机噪声当研究成果 |
| H06 | **Glitch / Datamosh / Chromatic Aberration** — RGB 通道错位、扫描撕裂、压缩块、信号噪声、短暂故障帧；局部、可控 | [Style Atlas 2026](https://weepwood.github.io/style-atlas/) · 数字艺术实践 | 关于模型失效/对抗/噪声/幻觉的研究；demo 转场 | 只服务主题（误差/不确定性）；不能全站闪；a11y/reduced-motion；别冒充真实故障数据 |
| H07 | **Kinetic Typography / Scroll-driven** — 可变字体、随滚动/悬停变字重宽度、超大字占满屏、marquee、逐字入场；一秒内可读 | [Awwwards 2025 趋势](https://www.awwwards.com/) · [Netguru 2026](https://www.netguru.com/blog/top-web-design-trends) | 品牌首屏、发布页、章节数字；站点互动叙事 | 正文不可动；移动端/键盘/reduced-motion 必须可用；不要三秒后还没读出标题 |
| H08 | **Concrete Poetry / Calligram** — 文字排成图形（波形/网络/树/模型结构）、版面即诗、单色/双色、强概念、少字 | 具体诗/视觉诗；[Typewolf](https://www.typewolf.com/) 排版实验 | 观点型封面、章节题图、极简 hero；关于语言/结构的论文 | 可读性边界低；只做短标题；屏幕阅读器必须有替代文本；不要牺牲论文标题 |
| H09 | **Eco-Visualism / Biophilic Material** — 真实植物/土壤/木/纸/麻纹理、自然光、低饱和绿/土色、有机形状、少而精 | [Fabrik 2026 趋势](https://fabrik.io/blog/illustration-rising-current-upcoming-trends-for-illustrators-2025-2026/) · [Gleam Studio](https://www.gleamstudio.design/blog-post/design-trends-2026) | 气候/生态/农业/可持续论文；需要落地感 | 「绿色 = 环保」不等于设计；不要用自然图掩盖坏数据；纹理别压字 |
| H10 | **Film Contact Sheet / Documentary** — 连续帧、时间码、黑白或冷色纪实、接触印样边框、旁注、真实场景优先 | [InfiniteYou Darkroom (ICCV 2025)](https://bytedance.github.io/InfiniteYou/) · [EgoSound CCTV wall (CVPR 2026)](https://looketal.com/s/cvpr-2026-egosound.html) | 视频生成/理解、机器人、田野影像；用原始帧讲过程 | 图片量大、需懒加载；不要为了「电影感」裁掉关键区域；隐私/肖像合规 |
| H11 | **Printed Ephemera / Ticket & Pass** — 票根/登机牌/借书卡/收据：齿孔、条形码、编号、日期戳、点阵字体、裁切标记 | [GitSkins Transit & Boarding Pass](https://github.com/Furina-he/gitskins) · [CRAFT 的蓝晒手册页](https://coral-lab-asu.github.io/CRAFT/) | 活动/会议/评测榜单（「passport/score card」）、发布物 | 装饰性字太多会挤信息；条码/编号别伪造；打印版本要有出血与黑白稿 |
| H12 | **Toy-box / Pop Art / Sticker Sheet** — 粗黑描边、Ben-Day 网点、高饱和平涂、贴纸白边、斜置重复、漫画拟声词（少量） | [CustomSVG Sticker Sheet (SIGGRAPH 2025)](https://looketal.com/s/siggraph-2025-style-customization-of-text-to.html) · Andy Warhol / Roy Lichtenstein 传统 | 创意工具、游戏、面向学生的科普；贴纸/周边延伸 | 版权与商标风险（角色/风格相似）；信息页只做局部；别让网点干扰字 |

| H13 | **Scrollytelling / Step-driven Essay（滚动分步叙事）** — 粘性图形 + 滚动文本步骤，每步只改变图形的一个状态，配进度轨/章节点、短图注、终态全览；文字与图始终同屏；可静态回退 | [The Pudding](https://pudding.cool/) · [Distill 交互文章](https://distill.pub/2020/communicating-with-interactive-articles) · 典型「d3 滚动图」 | 数据故事、方法逐步拆解、benchmark 探索、数据集导览；网站为主 | 手机改为图文堆叠；reduced-motion 时直接给终态/分步静帧；关键信息不能只在动画里；滚动劫持与性能要克制 |
| H14 | **Webtoon / Vertical Scroll Comic（条漫 / 竖屏漫画）** — 约 800–1000px 宽长条、每格一个动作、格间 48–80px 留白、倾斜分镜/破格、说话人颜色编码、每屏结尾留钩子；手机优先，字 ≥16px | Naver Webtoon / Tapas 条漫 · 学术科普条漫实践 | HCI 用户研究场景、招募/科普、项目缘起、教程故事化；社媒与移动站 | 不用于方法/结果主体；图片体积大需切片懒加载；提供文字版/alt；避免刻板印象与低俗化 |

### I · 学术出版、机构与技术文档（12）

> 当论文同时是一个「产品 / 规范 / 教材 / 年度报告」时，用这一族给页面机构级可信度。它们通常比 A 族更强调版本、日期、条款与可追溯性。

| ID | 风格与配方 | 真实样本 | 最适合 | 慎用 / 边界 |
| --- | --- | --- | --- | --- |
| I01 | **University Press Monograph Page（大学出版社专著页）** — 克制衬线标题 + 无衬线信息、丛书徽记与编号、封面/内页并置、名家推荐语、作者简介、目录/样章下载、单一暗强调色；像学术出版社书目页而不像 SaaS | [MIT Press](https://mitpress.mit.edu/) · [University of Chicago Press](https://press.uchicago.edu/) 的书目页 | 专著/综述配套书页、长文型「companion」、需要机构背书的项目 | 推荐语必须真实；别堆购买组件；封面图与内页图分开，不把封面当唯一视觉 |
| I02 | **Camera-Ready Two-Column（论文排版双栏）** — Computer Modern / Libertinus 类学术衬线、双栏、编号章节、表只用 booktabs 横线、图注小一号、脚注引用、紧行距；把论文本身的排版当风格 | ACM sigconf / IEEE / NeurIPS 风格；arXiv 源码直接渲染的页面 | 方法/理论型论文的「原味」网页、可复现附录、审稿人熟悉的阅读节奏 | 双栏在手机不可读：窄屏切单栏；不要假装是 PDF；正文仍须真实 HTML 可检索、可选中 |
| I03 | **Technical Report / Standards Manual（技术报告 / 标准手册）** — 编号条款（1 / 1.1 / 1.1.1）、图/表编号、蓝/黑双色墨、等宽标识符、修订历史、规范性用词（MUST/SHOULD）、零装饰网格；权威来自秩序 | [NASA Graphics Standards Manual (1976)](https://www.nasa.gov/wp-content/uploads/2015/01/nasa_graphics_manual_nhb_1430-2_jan_1976.pdf) · [NASA Brand Guidelines](https://www.nasa.gov/nasa-brand-center/brand-guidelines/) · IBM Design Language / RFC | 评测协议、复现规范、系统规格、数据集许可、Skill 手册 | 不适合做营销首屏；条款要有锚点可引用；别把规范性用词拿掉 |
| I04 | **Foundation Model Release / System Card（基础模型发布页 / 系统卡）** — 暖白/羊皮纸底 + 近黑全宽色带交替；左大无衬线标题 + 右衬线短文；发布卡（标题/日期/类别）、能力格、基准表、版本芯片、安全与限制、引用块；衬线负责「声音」、无衬线负责「界面」 | Anthropic / Claude 模型页与 system card · OpenAI 发布页 · [Anthropic 版式拆解](https://kage.design/designs/anthropic-landing-page) · [DeepMind 模型页拆解](https://withfudge.com/share/deepmind.google-design) · [OpenAI 设计系统](https://www.shadcn.io/design/openai) | 模型/数据集/工具发布、评测报告、Demo 日；需要既像产品又像研究机构 | 不能照抄品牌名与配色；日期/快照/评测条件必须写清；别用营销词替代数字；表比插画重要 |
| I05 | **Explorable Explanation / Interactive Textbook（可探索解释 / 交互教材）** — 一次只教一个概念；可拖/可点/可预测再揭示；逐步展开、随时重置；每章有「先想一想」和静态总结；交互即讲解，不是装饰 | [Distill: Communicating with Interactive Articles](https://distill.pub/2020/communicating-with-interactive-articles) · Explorable Explanations（Bret Victor / Nicky Case 传统） | 方法直觉、课程/教程、综述的交互式入门；学生/跨领域读者 | 制作成本高；每个交互必须有静态回退与文字结论；移动端触摸目标；别把关键结论只放在 hover 里 |
| I06 | **Reactive Notebook（响应式笔记本）** — 文字单元与代码单元交替、实时输出、滑块/选择器等输入驱动重算、数据流图、可 fork/编辑；像一份能运行的论文附录 | [Observable](https://observablehq.com/) · [Quarto OJS](https://quarto.org/docs/interactive/ojs/) · Jupyter Book | 计算型论文、数据探索、可复现教程、benchmark 交互分析 | 首次加载与安全沙箱；隐藏代码时保留「查看源码」；给静态图/表兜底；别让读者必须会 JS 才能读到结论 |
| I07 | **Tufte Data-Ink / Analytical Design（Tufte 数据墨水）** — 最大化数据墨水比、直接标注代替图例、擦掉图表垃圾（重网格/3D/渐变/边框）、小倍数同尺度并置、行内 sparkline、宽页边衬线图注；谎言因子≈1 | [Edward Tufte: Sparkline theory and practice](https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte) ·《The Visual Display of Quantitative Information》《Beautiful Evidence》 | 证据密集的评测页、附录、结果表、综述账本；读者要「核对」而非「被惊艳」 | 容易显得冷硬；小字/细线要过对比与触控；sparkline 必须附近有数值；不要把 Tufte 误读成「无样式」 |
| I08 | **Museum / Biennale Exhibition Identity（美术馆 / 双年展视觉识别）** — 一个强概念贯穿海报、导视、图录与网页：超大主题字 + 日期/展厅编号、可分配给单元/艺术家的可变色系统、网格化海报系列、定制插画/摄影；主展与分展同构不同色 | 库珀·休伊特设计博物馆、MoMA、威尼斯双年展 / 卡塞尔文献展的展览视觉；[Cooper Hewitt](https://www.cooperhewitt.org/) | 会议/工作坊/艺术与科技展、年度主题、实验室开放日；需要统一而又可扩展的形象 | 不照搬机构标志；系列多时规则先行（网格/字体/色槽固定）；网页正文仍用可读字体而非全海报字 |
| I09 | **Model Card / Dataset Card（模型卡 / 数据集卡）** — 顶部 YAML 元数据（任务、许可、语言、标签）→ 模型/数据简介 → 用法代码 → 训练/采集 → 评测表 → 偏差、限制、伦理 → 引用；像 Hugging Face 卡片一样可扫读可复制 | Hugging Face Model Cards / Dataset Cards · Mitchell et al.《Model Cards for Model Reporting》· Gebru et al.《Datasheets for Datasets》 | 开源模型/数据集/工具仓库首页；论文 + 权重发布 | 元数据必须与真实文件同步；限制与失败案例不能省；评测数字带设置；不要把「模型卡」做成宣传单 |
| I10 | **Lab Annual Report / Research Review（实验室年报 / 研究综述特刊）** — 年度回顾长文 + 关键数字 + 图表 + 人物/致谢 + 时间线；章节扉页、主题色随篇章变化；编辑口径而非论文口径 | 实验室/研究所年报、Mozilla Internet Health Report、研究机构年度回顾 | 年度总结、中心/团队主页、综述型 landing、结题报告 | 不是论文项目页；每个数字标年份/口径；别把年报写成自夸清单，要写局限与下一步 |
| I11 | **Archival Finding Aid / Index（档案检索工具 / 索引）** — 层级描述（全宗→系列→盒/文件夹）、编号与日期范围、访问限制、打字机/索引卡气质、可检索筛选；信息架构优先于装饰 | 图书馆/档案馆 EAD finding aids（如美国国会图书馆、大学特藏）；[DLLM Survey 的目录式 README](https://github.com/LiQiiiii/DLLM-Survey) | 大型综述目录、数据集档案、可复现附录、资源索引；条目多且需要长期维护 | 不暴露个人/受限材料；层级过深要搜索/筛选；首屏别只放装饰插画；编号必须与仓库一致 |
| I12 | **Specification Microsite / RFC（规范微型站 / RFC）** — 72ch 左右单栏、左侧固定目录、章节锚点、条款编号、定义表、ASCII/线框图、变更记录与讨论链接；排版像 RFC 一样可引用、可打印 | [RFC Editor](https://www.rfc-editor.org/) · W3C / IETF 规范 · JSON Schema / OpenAPI 文档 | 协议/格式/API/Skill 规范、评测标准、数据字典；开发者是主读者 | 与 I03 的区别：I03 是手册/报告，I12 是可引用规范页；需要稳定锚点；避免花哨 hero 抢首屏 |

### J · 游戏、互动与屏幕文化（11）

> 这一族把「玩」的界面语法借来做互动 demo、评测 harness、教学与发布页。**只借交互与信息的组织方式，不借受版权保护的角色/卡面/商标；动效必须可暂停、可降级。**

| ID | 风格与配方 | 真实样本 | 最适合 | 慎用 / 边界 |
| --- | --- | --- | --- | --- |
| J01 | **Board Game Rulebook（桌游规则书）** — 先讲怎么赢 → 带图组件清单 → 桌面布局图 → 编号回合阶段 → 一回合完整示例 → 背封速查卡；图标+短标签，步骤编号，颜色/形状同义编码 | 现代桌游规则书（如《Wingspan》《Ark Nova》）；[规则书设计指南](https://printninja.com/design-an-instruction-manual) | 多步协议、实验流程、交互教程、工作坊手册；让复杂规则可自学 | 规则清晰优先于主题；正文≥9–11pt；图标必须配文字；先赢法后机制；不要把关键步骤藏进图里 |
| J02 | **Trading Card / Collectible Card（集换卡）** — 固定信息区：名称/费用/主图窗/类别/规则文本/数值；稀有度用边框+符号（不只靠颜色）；整套统一编号、同模板同位置；最多两种字体；允许主图破框 | 集换式卡牌游戏（Magic: The Gathering、Pokémon TCG）；[卡牌设计要点](https://wallzy.art/guides/card-design-tips/) · [卡面布局指南](https://www.uvbira.com/trading-card-layout) | 模型/数据「卡片」、benchmark 条目浏览器、人物/工具速查卡；社媒传播 | 角色/卡面/商标版权；规则文字在小尺寸下必须可读；别把插画卡冒充真实结果证据；颜色不单独承载语义 |
| J03 | **Visual Novel / ADV Dialogue UI（视觉小说对话框）** — 底部 85% 深色半透明对话框 + 角色名牌、半身立绘/头像、分支选项（玻璃胶囊）、L 形角饰、存档/回想；叙事正文用衬线、UI 用无衬线、行高 1.8 | ADV 视觉小说（如《逆转裁判》《命运石之门》）；[StyleKit：视觉小说风](https://www.stylekit.top/styles/visual-novel) | Agent 对话评测、用户研究情境、互动叙事 demo；需要读长对话 | 不作为论文正文；打字机效果可跳过/关闭；对比与屏幕阅读器；避免媚俗立绘与版权角色 |
| J04 | **Arcade Attract Mode（街机吸引模式）** — 无人操作后进入自播放：标题卡 → 高分榜 → 脚本化演示，幽灵光标/按键条说明是演示；空闲阈值后才开始、首次输入立刻干净让出、离开视口/页面即暂停；reduced-motion 下只留静帧 | 街机机台、博物馆 kiosk、[vocab.design：Attract mode](https://vocab.design/demo-loop) | 互动 demo、benchmark arena、展台/摊位页；演示如何玩 | 绝不打断正在阅读的人；首击不能只用来唤醒；不留他人状态；未请求的循环必须尊重 reduced-motion；标明 Demo |
| J05 | **RPG Inventory / Quest Log（RPG 物品栏 / 任务日志）** — 物品槽/装备态/稀有度边框、HP/MP/XP 数值条、任务清单（进行中/完成/隐藏）、图标+数字；像素或现代无衬线皆可，状态用形状+颜色双编码 | 游戏 HUD / 任务日志；[GitSkins 16-bit Pixel RPG HUD](https://github.com/Furina-he/gitskins) · [OneJev Pixel Desktop](https://omnijev.github.io/OneJev/) | Agent 工具盘点、实验进度、课程任务、模型能力面板；青年向发布 | 别把严肃指标游戏化到失真；颜色+图标双编码；数值条必须标真实刻度；不要用 XP 暗示不存在的进度 |
| J06 | **Point-and-Click Adventure Map（点击冒险场景地图）** — 一张可探索的主场景 + 热点 hover 标签 + 底部物品栏 + 返回/重来；光标形态提示可点；线性目标但允许自由探索；未探索区域保持可见轮廓 | LucasArts / Sierra 点击冒险（《Monkey Island》等）· 博物馆互动地图 | 交互式系统导览、实验室/装置参观、Agent 环境演示、论文方法「走一遍」 | 热点必须键盘可达并有列表替代；移动端点击区≥44px；关键信息不能只藏在 hover；提供「直接看文字」出口 |
| J07 | **Museum Touch Kiosk / Interactive Table（博物馆触屏 / 互动桌）** — 大触控目标、每屏一个任务、极少 chrome；展签式标题 + 说明 + 藏品/数据图；地图/列表双视图；静置超时回首页并清空状态；明确「触摸开始」 | 博物馆触屏 kiosk、科学馆互动桌、展厅投影 | 线下演示、lab open day、可触摸大屏、展会；需要多人轮换使用 | 不能用小字/小按钮；重置状态；无触控时的键盘替代；注意清洁/防误触与亮度；离线可用 |
| J08 | **Creative Coding Playground（Scratch / p5.js 创客工作台）** — 画布 + 代码/控件并排，运行/重置/分享按钮，分类色块，示例画廊与 remix/fork；即改即见，允许「玩坏再撤回」；初值与随机种子可见 | [Scratch](https://scratch.mit.edu/) · [p5.js](https://p5js.org/) · Shadertoy / Turtletoy | 生成模型/算法艺术 demo、互动教学、参数探索；让读者动手试 | 沙箱与性能预算；必须有不写代码也能理解的静态示例；移动端改为控件优先；别强制登录 |
| J09 | **Hex / Grid Strategy Map（六角格 / 网格策略地图）** — 六角或方格地形、资源/可达性色块 + 图标、单位标记与路径箭头、边界/补给线/迷雾；图例与坐标齐全；像兵棋/策略游戏地图 | 兵棋六角格地图、策略游戏、《Catan》式网格；空间推理/规划 benchmark 的可视化 | 空间/规划/机器人/多智能体 benchmark；地图型数据与 agent 轨迹 | 色盲安全（地形用纹理+符号）；简化必须说明；坐标/比例/图例不可缺；不能拿游戏地图像真实地理数据 |
| J10 | **Handheld LCD / PICO-8（掌机低清 / 极小调色板）** — 128×128 或 160×144 逻辑画布、4 阶单色或 16 色限定调色板、整数倍放大、少量 chunky sprite、单屏一局；像素抖动代替渐变；UI 只有几枚键 | Game Boy / Game Boy Color、Playdate、[PICO-8](https://www.lexaloffle.com/pico-8.php) | 极小互动 demo、模型发布彩蛋、复古计算/游戏研究；社媒卡片 | 必须整数倍缩放避免糊；不能承载长文本；对比要测；像素风是限制不是万能滤镜；别一次性堆满屏 |
| J11 | **Interactive Fiction / Text Adventure Transcript（互动小说 / 文字冒险记录）** — `>` 提示符 + 房间/状态描述 + 简短动词输入与系统回应；等宽或打字机字、清晰命令/叙述分层；可附手绘地图/物品表；保留完整 transcript 便于复现 | Zork / Inform 7 文本冒险 · LLM agent/游戏 benchmark 的交互轨迹 | LLM/agent 对话与决策评估、可复现实验记录、复古游戏研究；需要展示「过程」 | 大段等宽长文伤眼：限制行宽、提供结构化摘要；不要混淆虚构文本与真实控制台输出；保留原始日志可下载 |


---

## 4. 14 个组合示例（证明「风格不固定」）

| 论文 / 项目类型 | 主风格（结构） | 对比风格（编辑/强调） | 首屏策略 | 论文原图如何处理 |
| --- | --- | --- | --- | --- |
| CVPR/ICCV 3D 重建、NeRF 类 | A02 会议专著 或 A01 Nerfies | C11 蓝图/Cutaway 只用于 pipeline | teaser 视频居中，标题克制，图注完整；不抢视频 | 原始 render/视频原样导出；蓝图画在独立 editorial 目录并标 schematic |
| 生成式 3D / 视频生成模型 | D02 Dark-Tech | A13 画廊墙 + G04 3D 科学渲染（仅做封面氛围） | 近黑底 + 一个全幅 hero 循环；大数字/实时 demo 入口 | 结果帧保留原色与裁切；深色下用浅色 figure 卡或原图，不反转 |
| ACL/EMNLP benchmark | A14 榜单优先 | B02 报纸或 D03 Bento | 首屏直给 Top-5 表 + 版本时间戳；标题一句话说清测什么 | 榜单原表直接生成 HTML（数据层）；不重画结果图 |
| NeurIPS/ICLR 可解释性、理论 | A05 证据优先 或 A04 Distill 阅览室 | H07 动态字体只用于章节号 | 白底衬线窄栏；首屏一张核心图/交互图；零装饰插画 | 原图越栏放大；diverging 色带只表达符号；不重绘热图 |
| CHI HCI / 田野研究 | A09 故事板首屏 | C04 剪纸拼贴或 C02 世纪中叶社论插画 | 三格故事板讲「我们改了什么」；下方常规会议结构 | 参与者照片/系统截图打码后原样使用；插画只在章节过渡 |
| SIGGRAPH / 创意技术 | H05 生成艺术 或 D02 Dark-Tech | C14 角色插画（例如「纸鹤裁缝」式 mascot） | 一个动态 hero + 一句话 + live demo；角色作导览员 | render/视频为主角；手绘只做工具/方法叙事；不替代任何结果帧 |
| ACL 长文/综述（文字型） | B04 私印小册或 A04 Distill | F11 博物馆标签（表格/脚注） | 一句 TL;DR + 目录/读数；首屏少图、重字 | 直接复用论文中的原型/示意图并加链接；编辑层只做导航与导读 |
| 数据集 / 评测平台发布 | A08 Bento 或 D03 Bento | B11 Risograph 只用于社媒/封面 | 首屏 3 个事实数字 + 真实样例 grid + 下载/榜单入口 | 样例图统一比例但保留原貌；不调色；不做生成式「美化」 |
| 单篇论文，图少但故事强 | A03 暖纸期刊 | C12 时装工坊/角色 或 C05 水粉 | 一个手绘 hero 讲隐喻 + 论文链接；原创插画不冒充结果 | 论文仅有的 1–3 张图以最大宽度展示；插画明确为 editorial |
| 机器人 / 硬件 / 系统 | A02 会议专著 | G05 专利图 + D08 新粗野按钮 | 真实硬件/实验视频首屏；规格表与安全边界紧随 | CAD/爆炸图若来自论文则原样；重绘必须标 derived，尺寸不得擅改 |
| 医学 / 临床 / 安全敏感 | A05 证据优先 + D01 静谧极简 | F11 博物馆档案（表/注记） | 白底、清晰的一张大图 + 结论句 + 限制说明 | 图像匿名化/合规；保持原色与标注；不换风格、不加装饰框 |
| 面向公众的科普 / 课程项目 | B10 WPA 海报 或 C02 世纪中叶 | E07 像素 / H12 贴纸（社媒延伸） | 大字 + 强剪影 hero；正文回到可读模板 | 教学示意图可用原图；插画负责引入，不进入结果与结论 |
| 模型 / 工具 / 系统卡发布 | I04 基础模型发布页 | D02 Dark-Tech 或 A14 榜单（仅评测带） | 暖白/近黑交替编辑带；左侧标题 + 右侧短文；能力格与评测表先于插画 | 评测表/图由数据层生成；系统卡原文链接保留；hero 插画只做氛围，不暗示能力 |
| 交互式论文 / 数据集导览 | I05 可探索解释 或 I06 响应式笔记本 | H13 滚动分步叙事（站点） | 一屏一个概念：左粘性图、右分步文字；提供重置与静态总结 | 原图/数据作为只读证据嵌入；交互只控制视图参数，不改原始数值与配色语义 |

---

## 5. 风格从论文里长出来：提取配方

1. **从图取色**：把论文 teaser 拆成 3–5 个主色，只取「语义稳定」的色（ours 色、baseline 灰、数据色），再补 1 个纸底色与 1 个墨色。不要凭空给论文换一套和它的图打架的配色。
2. **从领域取形**：3D 重建 → 相机视锥/点云/网格；NLP → 序列/注意力/树；HCI → 手/便签/对话；生物 → 标本/切片/分支；系统 → 节点/管线/剖面。把一个领域母题做成 2–3 个可复用 SVG 图形，而不是堆通用灯泡/火箭。
3. **从论文动作取动线**：如果方法是「查询→检索→重排→生成」，就让插画动线按这个顺序走；不要用随机星星和丝带。
4. **从场合取尺度**：CVPR/SIGGRAPH 可以容忍更强的首屏视觉；ACL/EMNLP 文字重、读者期待更克制；CHI 接受故事板与插画；医学/安全语境先可信后可亲。拿不准就回到 A05/A02。
5. **从资产取风格上限**：只有 1 天且没人会画 → A01/A03/A05 + 系统色块和发丝线；有设计工程 → C11/C13/C14 或自建角色；只有代码没有图 → 先做数据层（G09/G10/G11）与一个生成式 hero（H05），别硬画角色。
6. **把「可辨识资产」控制在一个**：一个角色、一个母题纹理、或一个标志性动效，三选一。其他都退到排版与留白。

**已落地的案例（C12，案例之一）**：`survey-repo-builder` v2.8 README 面对的问题是「skill 仓库没有论文图、需要把方法流程讲得可亲」，所以选了**纸鹤裁缝 + 工坊**：纸=论文，缝纫=流水线，挂签=铁律，平铺=工具箱，纸飞机=上线。它之所以成立，是因为角色和每个道具都对应一个真实工作阶段；换成 Distill 阅览室或蓝图 CAD 照样成立。制作过程与可复用代码见 `references/illustration-playbook.md`。

---

## 6. 风格 × 双主题 × 动效的接口

- **双主题不是反色**：每种风格在 light/dark 下各有独立色板；纸/证据图在深色下放浅色「纸卡」，自绘透明 SVG 用 `<picture>` + `prefers-color-scheme` 换图（或站点内联 SVG 用 CSS 变量）。细则见 `illustration-playbook.md` §6–7。
- **动效层级**：A/B/F 族通常 0–1 级（hover/淡入）；D/H 族可到 2 级（滚动叙事/生成动效），但正文与证据不动、`prefers-reduced-motion` 必须生效；README 外链 SVG 优先静态，站点内联 SVG 才做动效。
- **风格与证据的优先级**：任何时候「风格让证据图变小、变糊、变错」都判失败，不管它多好看。

---

## 7. 来源、方法与许可边界

**怎么做的（2026-12-19，两轮检索）**：第一轮检索学术网页设计库、顶会项目页模板、编辑部/画廊/插画趋势、样式词典与双主题 README 系统；第二轮补查机构出版/系统卡/交互教材/规范文档（NASA、Anthropic/OpenAI/DeepMind、Tufte、Quarto/Observable、PRISMA）与游戏/交互文化（桌游规则书、集换卡、视觉小说、街机吸引模式、掌机 LCD、互动小说）以及 New Wave、Blue Note、企鹅书封、水彩/达达拼贴、Solarpunk/Cassette Futurism、visionOS 等，只保留有明显谱系、可复用、可落地的条目；最终归并为 10 族 140 条。条目里的「配方」是我们自己的归纳，不是原文照抄。

**核心来源（可继续深挖）**：

- **学术网页设计库**：Look et al. — 186 个论文项目页 + 50 个研究者主页 + 45 个代码 README（2025–2026；CVPR/ICCV/ECCV/NeurIPS/ICML/ICLR/ACL/EMNLP/CHI/SIGGRAPH/CoRL 等），每页有从渲染结果测得的 DESIGN.md（CC BY-NC 4.0，仅作研究参考）。[主页](https://looketal.com/) · [方法](https://looketal.com/about.html) · [GitHub](https://github.com/dengzhe-hou/Looketal) · [Zenodo DOI](https://doi.org/10.5281/zenodo.23718470)
- **项目页模板与代表页**：[Nerfies](https://github.com/nerfies/nerfies.github.io) · [Academic Project Page Template](https://github.com/eliahuhorwitz/Academic-project-page-template) · [Astro 模板](https://github.com/RomanHauksson/academic-project-astro-template)（[demo](https://research-template.roman.technology/)）· [NeRF](https://www.matthewtancik.com/nerf) · [3DGS](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/) · [Distill](https://distill.pub/about) · [Transformer Circuits](https://transformer-circuits.pub/) · [Jon Barron](https://jonbarron.info/) · [SpeeDe3DGS 工程说明](https://github.com/speede3dgs/speede3dgs.github.io/blob/main/README.md)
- **学术页样本（已实测可开）**：[CRAFT](https://coral-lab-asu.github.io/CRAFT/) · [FIGMA](https://nishitanand.github.io/figma-website/) · [GuideDog](https://jun297.github.io/GuideDog/) · [PROGRESSLM](https://progresslm.github.io/ProgressLM/) · [SALAD](https://seokhyeonhong.github.io/projects/salad/) · [SpatialLLM](https://3d-spatial-reasoning.github.io/spatial-llm/) · [Omegance](https://itsmag11.github.io/Omegance/) · [Archon](https://zju3dv.github.io/archon/) · [Hear You in Silence](https://zhihanjiang.com/pacing/) · [LingoQ](https://naver-ai.github.io/lingo-q/) · [DICE-BENCH](https://hcc.snu.ac.kr/DICE-Bench/) · [TUNA](https://friedrichor.github.io/projects/TUNA/) · [OneJev](https://omnijev.github.io/OneJev/) · [SO-Arena](https://lichenlillc.github.io/SO-Arena/) · [WorldLeague](https://xyangzhou.github.io/WorldLeague/)
- **画廊与灵感索引**：[Awwwards](https://www.awwwards.com/) · [SiteInspire](https://www.siteinspire.com/) · [Land-book](https://land-book.com/) · [Lapa Ninja](https://www.lapa.ninja/) · [Minimal Gallery](https://minimal.gallery/) · [Godly / Recent](https://godly.website/) · [One Page Love](https://onepagelove.com/) · [Savee](https://savee.it/) · [Are.na](https://www.are.na/) · [Httpster](https://httpster.net/) · [Fonts In Use](https://fontsinuse.com/) · [Typewolf](https://www.typewolf.com/)
- **风格词典与趋势**：[Style Atlas（30 种 UI 风格）](https://weepwood.github.io/style-atlas/) · [OpenDesigner 设计风格](https://opendesigner.dev/docs/design-styles) · [IndexStyle 界面风格](https://indexstyle.org/zh/families/ui-expression) · [Vibulary](https://howtovibeui.com/zh-cn/styles) · [Gleam Studio 2026 趋势](https://www.gleamstudio.design/blog-post/design-trends-2026) · [Netguru 2026 趋势](https://www.netguru.com/blog/top-web-design-trends) · [Creative Bloq 2025 插画趋势](https://www.creativebloq.com/art/illustration/the-illustration-trends-set-to-take-shape-in-2025) · [Fabrik 插画趋势](https://fabrik.io/blog/illustration-rising-current-upcoming-trends-for-illustrators-2025-2026/) · [Sessions 2026 趋势](https://www.sessions.edu/?p=66501)
- **专项风格资料**：[Risograph（aesthetic.fyi）](https://aesthetic.fyi/risograph) · [Risograph（AI Stylebook）](https://aistylebook.com/image/risograph) · [Swiss Style 海报史](https://www.internationalposter.com/style-primers/mid-century-modern-international-typographic-style-posters) · [瑞士国家图书馆：国际主义风格](https://www.nb.admin.ch/en/the-international-style-1950-1970) · [GitSkins 双主题皮肤（11 套）](https://github.com/Furina-he/gitskins) · [科学插画风格](https://inmywork.com/Scientific-Illustrations/) · [期刊封面设计原则](https://figviz.com/blog/science-journal-cover-design-complete-guide-to-getting-your-research-featured-rhiyiv1a) · [The Pudding](https://pudding.cool/) · [NYT Graphics](https://www.nytimes.com/section/graphics) · [AI Alignment Lab 拆解](https://designbycurio.com/learn/ai-alignment-lab-interface) · [Simon Bailly / ligne claire](https://www.creativereview.co.uk/article/simon-bailly-creates-striking-images-set-in-a-retro-future-world/46ktmjjnspftz3ax4mvj35p14v) · [Sergey Isakov 建构主义插画](https://www.itsnicethat.com/articles/sergey-isakov-illustration-discover-170725)
- **GitHub 双主题官方做法**：[GitHub Blog: adaptive images for light/dark mode](https://github.blog/developer-skills/github/how-to-make-your-images-in-markdown-on-github-adjust-for-dark-mode-and-light-mode/) · [GitHub Docs: basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)

- **第二轮新增来源（机构 / 规范 / 交互 / 游戏）**：[NASA Graphics Standards Manual (1976)](https://www.nasa.gov/wp-content/uploads/2015/01/nasa_graphics_manual_nhb_1430-2_jan_1976.pdf) · [NASA Brand Guidelines](https://www.nasa.gov/nasa-brand-center/brand-guidelines/) · [Anthropic 版式拆解](https://kage.design/designs/anthropic-landing-page) · [DeepMind 模型页拆解](https://withfudge.com/share/deepmind.google-design) · [OpenAI 设计系统拆解](https://www.shadcn.io/design/openai) · [Tufte: Sparkline theory and practice](https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte) · [PRISMA 2020 Flow Diagram](https://www.prisma-statement.org/prisma-2020-flow-diagram) · [Quarto OJS](https://quarto.org/docs/interactive/ojs/) · [Observable](https://observablehq.com/) · [Apple HIG: Designing for visionOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-visionos) · [Spatial layout](https://developer.apple.com/design/human-interface-guidelines/spatial-layout) · [vocab.design: Cassette Futurism](https://vocab.design/cassette-futurism) · [IndexStyle: Cassette Futurism](https://indexstyle.org/zh/styles/cassette-futurism) · [IndexStyle: Solarpunk](https://indexstyle.org/zh/styles/solarpunk) · [Curio: Solarpunk](https://designbycurio.com/zh/learn/solarpunk-2035) · [Blue Note 经典封面](https://bluenote.com/blue-note-wall-art) · [New Wave / 瑞士朋克（The Type）](https://www.thetype.com/2017/09/13469/) · [Curio: 瑞士朋克](https://designbycurio.com/zh/learn/swiss-punk-weingart-basel-1972) · [vocab.design: Attract mode](https://vocab.design/demo-loop) · [StyleKit: Visual Novel](https://www.stylekit.top/styles/visual-novel) · [桌游规则书设计指南](https://printninja.com/design-an-instruction-manual) · [集换卡设计要点](https://wallzy.art/guides/card-design-tips/) · [RFC Editor](https://www.rfc-editor.org/)

**使用边界**：以上来源只用于研究与风格归纳；不复制其截图、文案、DESIGN.md 正文或专有版式。Look et al. 数据为 CC BY-NC 4.0；第三方画廊/作者作品版权归原作者。风格条目中的色值/字号是方向性配方，落地时按论文自己的图与可访问性实测调整。

---

## 8. 配套文件

- `references/illustration-playbook.md` — 从选风格（仅 V2）到产出双主题 SVG、保护论文原图、做 README 与站点编辑系统、动效与验收的完整流程。
- `templates/docs/style-brief.template.md` — 风格 brief 填空模板。
- `templates/docs/figure-integrity.template.md` — 证据图完整性登记表。
- `templates/editorial/` — tokens、`<picture>` 片段、静态/动态 SVG 脚手架与站点样式。
- `references/visual-design.md` — 品牌 token、teaser、Logo/像标、排版铁律；与本书配合使用。
