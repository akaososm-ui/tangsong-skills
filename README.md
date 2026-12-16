# tangsong-skills

**你好👋 我是唐宋，很高兴认识你。**

为了保证你能及时获得最新版本，建议添加**【唐宋微信tangsong0099】**，备注**【AI】**，我会给你发放 **AI 学习大礼包**最新版本

![联系图片](assets/tangsong-contact.jpg)

---

我从2025年1月开始自由职业，全网2万+粉丝，技术小白自学AI，Vibe Coding上线个人网站，转型 AI赛道。所以我非常理解AI小白的学习痛苦和难题，希望我的分享可以帮助到你

我提供AI 账号代充、AI 算力、IP 打造商业变现陪跑，等AI+商业相关的服务，更多介绍：

**个人网站：** https://www.tangsongai.cn/

**业务介绍：** https://mp.weixin.qq.com/s/y04y673sttCwwCkdNTGNcQ

**个人故事：** https://mp.weixin.qq.com/s/GHv-f6ry7OoIWN3fhDEXrw

## 线上资源入口

- [飞书工具、技能与提示词总索引](https://lu1lprkvmb.feishu.cn/docx/LmfYdYKE5ocYGLx9kbRclTBdnDb)
- [对外分享文件夹](https://lu1lprkvmb.feishu.cn/drive/folder/Ha34f4cNQl4t7Sds7JzcHWrOnvh)
- [圣诞树小白实操教程＋提示词（同一篇）](https://lu1lprkvmb.feishu.cn/docx/TlYGdPANcoAn0qxe70vcrzxunHf)
- [AI学习焚决小白实操教程＋提示词（同一篇）](https://lu1lprkvmb.feishu.cn/docx/Lb7udvlRioFScoxZFrtc9FSfnle)

对外分享统一流程已合并到原 `tangsong-skill-github-publisher`，保留原名称和安装命令。固定开头的唯一真源在飞书，发布时读取最新版本。每件事情只用一篇文档，教程、提示词和技能附件合在一起；默认给小白看，以实操为主。

This repository currently publishes Tang Song workflow skills:

| Skill | Use case | Main outputs |
| --- | --- | --- |
| `student-consultation-content-workflow` | Process a student consultation Feishu minutes link or transcript end to end. | Consultation report archive, material package, Moments draft, WeChat article draft, and short-video scripts. |
| `tangsong-humanize-writing` | Reduce AI traces in drafts and revise them into a more natural Tang Song style. | Short diagnosis, V2 rewrite, targeted replacement snippets, or edited document status. |
| `tangsong-getnote-benchmark-video-transcriber` | Incrementally organize videos from a GetNote benchmark blogger knowledge base. | One Markdown file per video, original transcript, review markers, summary, and source metadata. |
| `tangsong-skill-github-publisher` | 统一发布对外分享工具、提示词与技能，兼容原GitHub发布流程。 | 本地完整技能、飞书固定开头与互联网只读、唯一总索引、GitHub同步和npx验证。 |
| `tangsong-knowledge-closet-builder` | Build a minimal AI-callable personal knowledge base around real business outputs. | Material inventory, staged classification, minimal folder framework, reusable assets, and a 7-day action plan. |
| `tangsong-ai-collaborative-reading` | Read important books with AI section by section from WeRead, paper books, PDFs, EPUBs, web materials, scans, photos, or voice notes. | Reading task sheet, collaboration records, understanding cards, and whole-book synthesis. |
| `tangsong-viral-content-deconstructor` | Deconstruct benchmark content from Douyin, Xiaohongshu, WeChat, GetNote, Feishu, local files, images, video, audio, or pasted text. | Evidence-grounded teardown card saved to a local content teardown library, with source limits and migration hypotheses. |
| `tangsong-product-pain-solution` | Help creators and entrepreneurs turn a product idea, customer problem, capability, or underperforming offer into one focused product definition. | Core pain, priority customer, product/solution structure, delivery boundary, pain-to-sell-point map, and price reference. |
| `tangsong-personal-ai-manual` | Turn a person's real identity, work, goals, preferences, boundaries, and source locations into a reusable AI collaboration manual. | Practical personal AI manual, copy-ready instruction block, community worksheet, and missing-information checklist. |
| `tangsong-business-content-engine` | Turn one real content mother into a business-driven weekly package for WeChat Moments, WeChat Official Account, and short-video scripts. | Content mother card, 27-unit weekly matrix, three platform drafts, generation rule card, and reviewed weekly package. |
| `ai-course-builder` | Turn real teaching experience, learner problems, and course materials into a reviewable class or curriculum. | Course brief, experience map, outline, teaching package, learner exercises, review gates, and retrospective assets. |
| `tangsong-opc-offline-event-planner` | Design and execute a first or repeat OPC offline event that creates an onsite result and supports a clear backend next step. | Complete event strategy, recruitment and poster copy, registration questions, project schedule, role and material checklists, onsite agenda, follow-up, recap, and public case card. |
| `tangsong-community-operations-agent` | Design and operate a private-domain community or group chat from zero to one, or fix an existing one. | Positioning card, the four core assets (group name, announcement, rules, poster copy), operations plan with layering and effort allocation, and a separate boundary and compliance check. |
| `tangsong-gesture-christmas-tree` | 使用个人照片制作开源3D手势圣诞树。 | 照片替换脚本、部署说明、分层手势验证及分享发布衔接。 |
| `tangsong-ai-skill-coach` | 把 AI 变成先考后教、陪练模拟、记错题的私人学习教练（AI学习焚决）。 | 学习目标与档案初始化脚本、7步陪练工作流、母提示词与场景陪练库。 |

## Install

Install all skills in this repository:

```bash
npx -y skills add akaososm-ui/tangsong-skills -g --all
```

List available skills:

```bash
npx -y skills add akaososm-ui/tangsong-skills --list
```

Install one skill:

```bash
npx -y skills add akaososm-ui/tangsong-skills --skill student-consultation-content-workflow -g
npx -y skills add akaososm-ui/tangsong-skills --skill tangsong-humanize-writing -g
npx -y skills add akaososm-ui/tangsong-skills --skill tangsong-getnote-benchmark-video-transcriber -g
npx -y skills add akaososm-ui/tangsong-skills --skill tangsong-skill-github-publisher -g
npx -y skills add akaososm-ui/tangsong-skills --skill tangsong-gesture-christmas-tree -g
npx -y skills add akaososm-ui/tangsong-skills --skill tangsong-knowledge-closet-builder -g
npx -y skills add akaososm-ui/tangsong-skills --skill tangsong-ai-collaborative-reading -g
npx -y skills add akaososm-ui/tangsong-skills --skill tangsong-viral-content-deconstructor -g
npx -y skills add akaososm-ui/tangsong-skills --skill tangsong-product-pain-solution -g
npx -y skills add akaososm-ui/tangsong-skills --skill tangsong-personal-ai-manual -g
npx -y skills add akaososm-ui/tangsong-skills --skill tangsong-business-content-engine -g
npx -y skills add akaososm-ui/tangsong-skills --skill ai-course-builder -g
npx -y skills add akaososm-ui/tangsong-skills --skill tangsong-opc-offline-event-planner -g
npx -y skills add akaososm-ui/tangsong-skills --skill tangsong-community-operations-agent -g
npx -y skills add akaososm-ui/tangsong-skills --skill tangsong-ai-skill-coach -g
```

## Requirements

`student-consultation-content-workflow` is an orchestration workflow. It works best in an environment that has:

- Feishu minutes access when using a Feishu minutes link.
- `lark-cli` configured for the current user when pulling Feishu transcripts.
- Companion skills for the underlying branches:
  - `student-consultation-delivery`
  - `content-material-distiller`
  - `short-video-script-writer`

If those companion skills are not installed, the agent can still follow the written workflow, but results may be less consistent.

`tangsong-humanize-writing` can be used on pasted drafts directly. It works best when the user provides the original draft, target channel, and whether they want a full V2 or only targeted edits.

`tangsong-getnote-benchmark-video-transcriber` works best in an environment that has GetNote MCP tools connected and authorized. It does not create GetNote accounts, knowledge bases, or blogger subscriptions; those should be prepared in GetNote first.

`tangsong-ai-collaborative-reading` accepts user-provided reading material from multiple sources. It does not require WeRead. For paper books, use photos, scans, page references, or voice notes. For electronic books and web materials, provide the relevant legal excerpts or source links. It preserves source boundaries and does not download or reproduce complete copyrighted books.

`tangsong-viral-content-deconstructor` requires three inputs before a formal teardown: complete, reviewable raw content; the user's business context; and the intended content direction. If built-in Browser/Chrome, GetNote, Feishu, or local acquisition cannot obtain the raw material, it stops and asks the user for the original text, file, transcript, screenshots, or media instead of inferring from a title or summary. It preserves the distinction between evidence, observation, inference, and unverified assumptions; it does not generate imitation copy by default. Its default local output is the current Obsidian Vault's `02-处理/爆款内容拆解库/`.

`tangsong-personal-ai-manual` works best when the person provides current, stated information about their identity, work or business, goals, AI experience, channels, workflows, preferences, and boundaries. Missing facts are marked as `待补` rather than invented. It does not require a specific external connector; users can provide answers, notes, profiles, or source paths directly.

`ai-course-builder` works from the instructor's real experience, learner problems, evidence, and authorized course materials. It does not require Obsidian, Feishu, or a specific presentation tool. When essential inputs are missing, it returns an intake brief instead of inventing a finished course. It keeps human review gates before visual production or publishing and includes privacy, copyright, and provenance checks.

`tangsong-skill-github-publisher` 保留原有 GitHub 发布能力，并整合本地、飞书、总索引与GitHub发布。飞书分支需要 lark-cli 或等效连接及用户授权；GitHub需要可用插件或git认证。明确用于对外分享的文档使用最新固定开头，放入指定文件夹，逐篇验证互联网链接只读权限。明确要求仅GitHub或仅本地时保留该范围。

`tangsong-gesture-christmas-tree` 需要原项目源码、本人授权照片与本地HTTP/HTTPS运行环境；模型初始化、模拟关键点测试和真人摄像头测试分别报告。原项目为MIT许可，保留原作者版权；技能不附任何样品人像或模型二进制。

`tangsong-ai-skill-coach` 无需特定外部连接器，支持本地文件工作区或纯对话分节输出；内置 `scripts/init_learning_space.py` 依赖 Python 3 标准库即可运行。方法灵感来自 Greg Isenberg（gregisenberg.com），保留原指南作者版权与来源说明。

`tangsong-knowledge-closet-builder` works best when the user can provide a real business or project context, a consistent content or delivery goal, and an initial set of existing materials. It starts with a minimal staged framework and does not invent business facts or build a complex taxonomy before understanding the user's workflow.

`tangsong-business-content-engine` does not require Feishu, Obsidian, a specific model, or an external connector. It works from pasted text or user-provided files. The default workflow is staged: it produces a content mother, matrix, and three platform drafts first, then waits for user edits and confirmation before generating the full weekly package. It does not publish automatically and does not treat reach metrics as proof of sales.

`tangsong-opc-offline-event-planner` is designed for a complete, executable event pack rather than light/standard/advanced variants. It works from the organizer's real business, audience, event constraints, and public or authorized case material. It does not require Obsidian, Feishu, a local folder, or a private writing-style Skill. Missing information is labeled for confirmation; participant privacy, contact details, consent, and unverified results must not be published.

`tangsong-community-operations-agent` works from the operator's real business problem, audience, monetization model, and sustainability. It delivers one complete pack instead of light/standard/advanced variants, and it will not write a group name, announcement, rules, or poster copy before the positioning is clear. It refuses to design planted-member or fake-user tactics, and it will not invent member counts, revenue, testimonials, or conversion results. It runs a separate boundary and compliance pass covering fake demand, fabricated results, undeliverable promises, unattributed third-party material, privacy exposure, and platform risk. It does not require Feishu, Obsidian, or a specific connector.

## Usage

After installation, ask your agent with a consultation source:

```text
Use $student-consultation-content-workflow to process this consultation minutes link end to end.
```

You can also paste a transcript instead of a Feishu minutes link.

For AI-trace reduction:

```text
Use $tangsong-humanize-writing to diagnose and revise this draft into a more natural Tang Song style.
```

For GetNote benchmark video organization:

```text
Use $tangsong-getnote-benchmark-video-transcriber to check my GetNote connection, find the benchmark blogger knowledge base, and test one video transcript into local Markdown.
```

For publishing a local skill:

```text
Use $tangsong-skill-github-publisher to publish this local skill folder to my GitHub skills repository and verify npx discovery.
```

For a complete OPC offline event pack:

```text
Use $tangsong-opc-offline-event-planner to design and execute a complete offline event that can support my backend offer. I have not run an event before, so include owners, deadlines, acceptance checks, materials, onsite flow, follow-up, and public-case/privacy checks.
```

For building a personal knowledge base:

```text
Use $tangsong-knowledge-closet-builder to help me build a minimal AI-callable knowledge base framework from my existing materials.
```

For product pain and solution definition:

```text
Use $tangsong-product-pain-solution to help me define one product's core pain, priority customer, solution, delivery structure, and price range.
```

For a personal AI collaboration manual:

```text
Use $tangsong-personal-ai-manual to help me draft a practical personal AI collaboration manual from my real background and workflows.
```

For a business-driven weekly content package:

```text
Use $tangsong-business-content-engine to turn my real content mother into a weekly private-domain sales content package. Start with input diagnosis and a 7-day matrix; do not batch-generate until I confirm the three platform drafts and the generation rules.
```

For course design:

```text
Use $ai-course-builder to turn my teaching materials into a reviewable, deliverable course plan.
```

For building or fixing a community:

```text
Use $tangsong-community-operations-agent to position my community from zero. Ask me the seven positioning questions first, then produce the group name, announcement, rules, and poster copy, then run the boundary check. Do not write any copy before the positioning is clear.
```

For practicing any skill with the AI learning coach:

```text
Use $tangsong-ai-skill-coach to help me build a practice system for a real skill I want to master. Ask me one question at a time and wait for my answer before continuing.
```

## Privacy

These workflows may process consultation material, private drafts, benchmark research notes, and community member data. Before publishing outputs externally, review all drafts for client privacy, personal details, sensitive business information, transcript accuracy, and claims that require proof.

## License

MIT License. See [LICENSE](LICENSE).
