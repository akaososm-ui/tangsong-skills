# 飞书操作与核验

优先使用环境中的 lark-doc、lark-drive 技能或等效已连接工具。CLI操作显式 `--as user`，token来源身份不同则沿用来源身份。先读对应格式/更新/权限参考，文档内容写入采用文件或stdin，避免shell展开。

## 发现、模板与位置

```bash
lark-cli drive files list --as user --folder-token FOLDER_TOKEN --page-size 200 --page-all
lark-cli docs +fetch --as user --doc HEADER_DOC_TOKEN --detail full
```

从fetch结果中提取 document.content，仅移除title和每个元素的id属性。保留grid、column、img src、样式与链接。`img src`支持复制原图；失败时使用文档素材下载再由本地图片上传，不省略图片。

同一件事情只创建一篇主文档，教程、提示词和技能附件集中放入；默认给小白看，以实操步骤为主，不展开技术原理。新文档直接 `docs +create --parent-token FOLDER_TOKEN`。已有文档更新原token；已有文档需要入目录时用 `drive +move`，不以复制替代移动。目录中其他历史文档不是本次修改目标，不批量覆盖。

已有文档先full读取并确认尚无模板；需要时用 `docs +update --command block_insert_after --block-id 0 --doc-format xml --content @./header.xml` 插入。更新模板时只替换原开头对应块，不重复叠加。修改后fetch验证布局、图片与原正文/附件均在。

## 互联网只读

写前保存当前权限快照、确认有manage_public，再按实时schema只更新所需字段。唐宋已明确授权用于对外分享的产物设为互联网链接可读；不能将此约定应用于私有资料。工具若强制要求额外人工审批则按其机制处理，并明确阻碍。

```bash
lark-cli drive +permission-get-setting --as user --token DOC_TOKEN --type docx
lark-cli drive permission.members auth --as user --token DOC_TOKEN --type docx --action manage_public
lark-cli schema drive.permission.public.patch --format json
lark-cli drive permission.public patch --as user --token DOC_TOKEN --type docx --data '{"external_access":true,"link_share_entity":"anyone_readable"}' --yes
lark-cli drive +permission-get-setting --as user --token DOC_TOKEN --type docx
```

`--yes`只用于当前及持续约定已经授权的准确产物/档位；不把它作为其他高风险命令的默认参数。auth_result=false、scope缺失或组织禁止开放时停在权限步骤，保留已建文档，不能反复patch绕过。返回格式可能用 external_access_entity=open 表示允许外部访问；同时必须确认 link_share_entity=anyone_readable。tenant_readable不合格。

最终记录fresh read的真实结果。不修改文件夹本身的公开权限来代替逐篇文档设置；不改变owner、协作者或其他复制评论配置。

## 索引

索引同样使用完整开头并设互联网只读；更新原索引的对应章节或表格，不overwrite全篇。保留手工新增条目。为每件事登记一个真实飞书主入口（包含教程与提示词）、GitHub入口和完成状态；文档、GitHub和npx验证都完成后再写“已发布”。纯GitHub历史技能可以只登记GitHub目录，不编造飞书教程。

## 身份和授权故障

认证失效时读取 lark-shared 的split-flow规则，生成本次请求最小范围的授权链接与二维码。需要用户授权时先完成可独立进行的本地准备和草稿；授权完成后续做失败步骤，不能因为认证问题创建多份索引或丢失成功记录。
