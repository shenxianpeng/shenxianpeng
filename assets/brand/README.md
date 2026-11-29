# Personal Brand Assets · 个人品牌素材

## 定位文案

所有平台用同一句话开头，改的时候一起改（博客首页、About 页、GitHub 主页 README、X、LinkedIn、Bluesky、YouTube、公众号）。
以 GitHub 主页为准：先改这里，再贴到其他平台。头像各平台都用 GitHub 头像同一张。

| 用途 | English | 中文 |
| --- | --- | --- |
| 定位句 | DevOps and release engineer. I build open-source tools that keep software shipping, even after upstream moves on. | DevOps 与发布工程师。我做开源工具，帮团队把软件稳稳发出去，上游不管了也一样。 |
| 短标题（GitHub README 标题、横幅） | Keep software shipping. | 把软件稳稳发出去。 |
| 资历 | On the build, test and release side of software since 2009. | 2009 年入行，一直在做构建、测试和发布。 |

头衔写 DevOps and release engineer（简介里空间紧就写 DevOps & release engineer），和日常职位一致。
不要只写 Release engineer：定位句讲的是发布这一段，头衔不因此改窄。

为什么是发布这一段（About 页第二段，写文章、做分享时的开场也用它）：

> AI has made writing code cheap. What comes after the code is as expensive as ever: knowing who, or which agent, made a change, building it on the hosts you actually have, showing where a release came from, and patching it for years. From December 2027 the EU Cyber Resilience Act turns part of that into a legal duty: a manufacturer selling software in the EU has to declare a support period and ship security updates until it ends.

> AI 让写代码变便宜了，代码写完之后的事一样没便宜：这次改动是谁、或者哪个 agent 提交的，在你手上那些机器上还能不能构建，发出去的版本说不说得清来历，往后几年出了漏洞谁来补。从 2027 年 12 月起，欧盟《网络弹性法案》把其中一部分写成了法律义务：在欧盟卖软件的厂商要声明支持期，并在支持期内持续提供安全更新。

各平台简介，可以直接粘贴：

| 平台 | 文案 |
| --- | --- |
| GitHub bio（160 字符以内，151） | DevOps & release engineer. Open-source tools that keep software shipping, even after upstream moves on. @cpp-linter @commit-check @jenkinsci @keelinfra |
| X / YouTube bio（160 字符以内，154） | DevOps & release engineer. Open-source tools that keep software shipping, even after upstream moves on. cpp-linter · commit-check · MkDocs NG · @jenkinsci |
| Bluesky bio（256 字符以内，185） | DevOps & release engineer. Open-source tools that keep software shipping, even after upstream moves on.（空行）cpp-linter · commit-check · MkDocs NG · Jenkins plugins（空行）github.com/shenxianpeng |
| LinkedIn headline（220 字符以内，204） | Senior DevOps & Release Engineer · Open-source tools that keep software shipping, even after upstream moves on · Creator of cpp-linter (1,000+ dependent repos) and commit-check · Jenkins plugin maintainer |
| 公众号简介 | 2009 年入行，一直在做构建、测试和发布。写怎么把软件稳稳发出去，上游不管了又该怎么办。 |

GitHub 主页和各平台简介里，项目一个一个讲：做什么，给链接。不按 commit、review、build、release
把它们串成一条线：每个阶段只有一两个自己的项目，串起来像是在说这一段都归我管，其实没有。
博客 About 页篇幅够，可以按阶段大致分个类。

keelinfra 和 keelapps 面向同一群人（在公司里维护研发工具的团队），放在一起讲。Keelhaven 是业余项目，单独提一句。

## 横幅

"Keep software shipping." 横幅：一句标题，下面一条线。线的左段是灰色虚线，停在一个空心点上（上游不管了），
右段是绿色实线，一直走到实心点（版本照样发出去）。图上不放阶段名和项目名：X、LinkedIn 在桌面上把图缩到原宽的一半左右，
手机上缩到四分之一，小字缩完都看不清。项目写在各平台简介和 LinkedIn About 里。GitHub 主页 README 不用图，
标题直接用文字，下面是定位句和项目列表。

2026-11 以前用的是 "From commit to release." 加四个点（commit → review → build → release）。
换掉的原因：它说的是“提交到发布这一整段都归我”，而主页上的项目讲的是上游不管之后接着维护
（MkDocs NG、Jenkins 2.541.3 安全修复、Agent8、clang-tools 静态包）。

| 平台 | 原图宽 | 桌面显示宽 | 手机显示宽 | 标题在桌面 / 手机上的大小 |
| --- | --- | --- | --- | --- |
| X / Bluesky | 1500 | 约 600 | 约 390 | 45 / 29 px |
| LinkedIn | 1584 | 约 804 | 约 390 | 51 / 25 px |

配色和字体与博客 shenxianpeng.dev 的 Evergreen 设计系统一致
（`shenxianpeng/blog` 的 `assets/css/schemes/evergreen.css` 与 `DESIGN.md`）：
深色 `#111914` / 浅色 `#F2F3EF` 底，强调色 `#4FB88A` / `#1D6A4B`，Geist。

| File | Size | Intended use |
| --- | --- | --- |
| `x-1500x500.png` | 1500×500 | X 和 Bluesky 头图，深色，右对齐。左下角（x < 375、y > 333）留给头像 |
| `linkedin-1584x396.png` | 1584×396 | LinkedIn 背景图，深色，右对齐。左侧（x < 347）留给头像 |
| `youtube-2560x1440.png` | 2560×1440 | YouTube channel art，标题在所有设备都显示的中间 1546×423 里 |
| `generic-1920x480.png` / `generic-light-1920x480.png` | 1920×480 | 通用横幅（博客、Slides 等），居中 |

以上几张由 `gen_banners.py` 生成，改文案后重跑即可：

```bash
pip install playwright
python3 assets/brand/gen_banners.py
```

`wechat-card-900.png`（微信公众号“关于我”名片）还是旧版 "ENGINEER. BUILDER. MAINTAINER." 设计，没有放进脚本。
