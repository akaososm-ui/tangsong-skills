# 实施说明

## 制作本地样品

在终端克隆原项目。不要覆盖已有目录：

```bash
git clone https://github.com/Timo8848/gesture-Christmas_tree-3d_with_photo.git christmas-tree-source
```

运行技能自带的脚本，路径换成实际路径：

```bash
python3 /path/to/tangsong-gesture-christmas-tree/scripts/prepare_sample.py --source /path/to/christmas-tree-source --photo /path/to/photo.jpg --repeat 9 --output /path/to/christmas-tree-site
python3 -m http.server 8000 --directory /path/to/christmas-tree-site
```

打开 http://localhost:8000 。重复数量只是单张样品的选择，不是所有作品必须有9张。多张照片可重复传入 `--photo`，默认每张挂载一次；先保证照片格式能被浏览器解码。脚本接受 JPEG、PNG、WebP；HEIC 先转副本。压缩大照片可使用系统图像工具，注意去除不必要的 EXIF 信息，原图保持不变。

脚本复制 index.html、css/、js/、assets/（如有）和 LICENSE；只带入明确指定的照片，不复制源码目录中的历史私照。manifest.json 由脚本新建。运行目录不含仓库凭证或 Git 元数据。

## 模型同站托管

原项目手势逻辑依赖 MediaPipe Tasks Vision。模型服务连接失败时，可从原项目引用的官方地址或经核对的官方模型镜像下载到可信本地文件，然后传入 `--model /path/to/hand_landmarker.task`；脚本会放到 `models/` 并改写模型路径。先核对许可、文件完整性和格式，不能把错误页当模型。

2026-12-15 本次样品使用的模型来源：
https://huggingface.co/litert-community/MediaPipe-HandLandmarker-Full/blob/main/hand_landmarker.task

本次下载的 SHA-256：`fbc2a30080c3c557093b5ddfc334698132eb341044ccee322ccf8bcf3607cde1`。这是历史校验值，不是未来新版必须满足的值；更新模型时重新核对可信来源。

模型改成同站托管后，WASM 和 JS 仍可能从 CDN 加载，不应承诺全离线。必要时再按当前依赖版本把这些资源同站托管，验证路径和内容类型。

## 照片漂移修正

本次实现中聚焦照片向固定世界坐标插值，而树继续自转，会出现短时位置漂移。脚本识别旧版 `updateRotation(dt)` 时，加入 `STATE.mode === 'FOCUS'` 的提前返回，观看照片时暂停自转。若新版结构变化，人工核对后再修改，不盲目文本替换。

## 部署选型

本机演示可用 localhost，但远程访问摄像头需要 HTTPS 安全上下文。普通 HTTP 的局域网链接可能没有摄像头权限。

- Sites：使用当前环境的 Sites 技能；它会说明静态输出目录、身份清单、源码同步和打包格式。私人站需要所有者账号登录。
- 已有静态托管：按对应平台的官方流程上传站点内容，保留相对路径和 MIME 类型。公开部署前确认用户要求公开，且照片允许公开。
- 工具不可用：保存完整本地站点并说明托管阻碍；不得编造部署链接。

无论平台如何，模拟测试页面应在发布前从站点输出目录移除。模型和图片要一起打包，`images/` 在原仓库被忽略，不能仅凭 Git push 成功就断言照片已发布。
