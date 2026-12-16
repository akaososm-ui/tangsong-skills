# GitHub发布分支

本文件保留原 GitHub 发布技能的校验、完整复制、README/VERSION、推送和 npx 发现验证能力。保持现有技能名称与安装命令兼容。

先读取仓库和本地副本的差异，保留双方新增内容，不能单向覆盖。唐宋默认仓库为 `akaososm-ui/tangsong-skills`，须确认远端和当前授权；其他用户须提供自己的仓库。



### 1. Resolve Source And Target

1. Locate the source skill folder. If the user gives a `SKILL.md` path, publish its parent folder.
2. Confirm it contains `SKILL.md`.
3. List all files up to a useful depth with `rg --files`.
4. Identify referenced resources from `SKILL.md`, especially `references/`, `scripts/`, `assets/`, and `agents/openai.yaml`.
5. Resolve the publication repository:
   - prefer an existing local git checkout if the user is already using one;
   - otherwise clone or create a local working copy for the target `owner/repo`;
   - do not create a new GitHub repository unless the user explicitly wants a new repo and GitHub auth has creation permission.

### 2. Validate The Local Skill First

Run:

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" <skill_dir>
```

If that path does not exist, find the local `quick_validate.py` under the user's skill-creator installation, or fall back to checking:

- YAML frontmatter parses;
- frontmatter contains only `name` and `description`;
- folder name matches `name`;
- `description` is quoted when it contains colon-like punctuation;
- `agents/openai.yaml`, if present, quotes strings and has a default prompt that mentions `$skill-name`.

Fix validation failures in the source only when they are actual skill correctness issues. For public-only wording, change the publication copy instead.

### 3. Copy To A Publication Copy

Copy the full skill folder into:

```text
<repo>/skills/<skill-name>/
```

Do not copy `.git`, caches, generated outputs, temporary files, local logs, or unrelated project material.

If the repo already contains the same skill:

- diff source versus repo copy;
- update only the intended files;
- do not delete user additions unless they are stale generated files and the user asked for cleanup.

### 4. Public-Safety Scan

Before committing, scan the publication copy and repo-level docs for sensitive material:

```bash
rg -n "ghu_|ghp_|secret|password|app_secret|client_secret|Bearer|/Users/|Mobile Documents|手机号|微信号|邮箱|tenant_access_token|api[_-]?key|token" <repo>
```

Classify matches:

- real secrets, private paths, client names, or non-public links: remove before publishing; contact information and links explicitly designated for public sharing are allowed;
- placeholders such as `<token>` or `/your/path`: acceptable, but mention them in the check result;
- public URLs intentionally included by the user: acceptable if they are not private share links.

Never publish API keys, OAuth tokens, private customer records, unpublished transcripts, or personal vault paths.

### 5. Update Repository Docs

Update the repository README only at the repo level, not inside the skill folder unless that repository already uses per-skill README files.

Include:

- skill name;
- concise use case;
- main outputs;
- install command:

```bash
npx -y skills add owner/repo --skill skill-name -g
```

- all-skills command:

```bash
npx -y skills add owner/repo -g --all
```

- important dependencies, such as GitHub CLI, MCP connectors, Feishu, GetNote, or local tools;
- privacy or license notes when relevant.

If the repository has `VERSION`, bump a patch version for wording-only updates, minor version for a new skill, and major version only for breaking layout or install changes.

### 6. Commit And Push

Before committing:

```bash
git status --short
git diff --stat
```

Then commit with a direct message, for example:

```bash
git add README.md VERSION skills/skill-name
git commit -m "Add skill-name skill"
git push
```

If GitHub auth fails:

- run `gh auth status`;
- if repository creation fails, refresh `repo` scope or ask the user to create an empty repo;
- if push fails, report the exact remote and branch.

### 7. Verify The Published Skill

After pushing, verify both GitHub and install discovery:

```bash
gh repo view owner/repo --json url,visibility,defaultBranchRef,pushedAt
gh api repos/owner/repo/contents/skills/skill-name/SKILL.md --jq '.path + " " + .sha'
npx -y skills add owner/repo --list
```

If possible, verify the specific skill can be listed or installed:

```bash
npx -y skills add owner/repo --skill skill-name --list
```

For release archives, export from the committed state:

```bash
git archive --format=zip --output=<outputs>/repo-version.zip HEAD
```


## 差异与验证

只提交本次分享涉及的路径。README必须链接线上总索引。更新已发布技能保留名称和目录；不得把全部历史技能重写成新的流程。新版完整复制到仓库 skills/<name>/ 后，应验证本地源与发布副本一致；有必要的平台适配则逐项记录。

GitHub插件可用于读写仓库；本地有可靠git认证时，批量文本变更可用git一次提交。不要把临时凭证放入命令参数或文件。

GitHub成功而飞书失败时保留成功记录，下次只补失败项，不重复创建文档或提交。以完整commit SHA和文件路径核对线上结果，不仅检查页面HTTP状态。
