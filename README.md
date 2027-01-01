# Penna 插件市场

[Penna 羽毛笔](https://github.com/storyAura/Penna)的插件目录。Penna 的「设置 → 插件 → 插件市场」读取本仓库的 `index.json`,列出插件的介绍和原仓库链接,点「安装」即从原仓库下载最新的 Release 装好。

[English](README.en.md)

## 插件

| 插件 | 作者 | 介绍 | 带程序 |
|---|---|---|---|
| [NovelAI 出图](https://github.com/storyAura/Penna-NovelAI) | storyAura | 用 NovelAI 出图,带 Anlas 预估、角色提示词和精准参考 | 是 |
| [Nibbles 出图](https://github.com/storyAura/Penna-Nibbles) | storyAura | 用 Nibbles 的模型出图:文生图、图像编辑、画风参考,浏览 Nibbles 画廊 | 是 |
| [Tag 补全](https://github.com/storyAura/Penna-TagComplete) | storyAura | 在成稿里补全 Danbooru 通用标签、角色和画师,中文、英文、别名都能唤出 | 是 |
| [SnapRef 角色参考](https://github.com/storyAura/Penna-SnapRef) | storyAura | 照参考图画角色:带 SnapRef Moss 工作流,侧栏放参考图、调参考强度和保真度 | 否 |
| [连接电脑 ComfyUI](https://github.com/storyAura/Penna-ComfyLink) | storyAura | 手机用同一网络里电脑上的 ComfyUI 出图,电脑和手机都要安装,用配对码连接 | 是 |

「带程序」的插件会在本机运行它自带的程序,安装前 Penna 会列出它请求的权限。

## 登记自己的插件

插件放在作者自己的 GitHub 仓库里,本仓库只记录它的地址和介绍。

1. 照 [插件规范](https://github.com/storyAura/Penna/blob/main/docs/plugin-spec.md) 写好插件,放进一个公开的 GitHub 仓库。
2. 在仓库的 Release 里附上插件的 `.zip`(最外层是 `plugin.json`)。没有 Release 时,Penna 下载默认分支。插件在仓库的子文件夹里时,`repo` 写成 `https://github.com/作者/仓库/tree/分支/路径`。
3. Fork 本仓库,在 `index.json` 的 `plugins` 末尾加一项,并在 `README.md`、`README.en.md` 的插件表里各加一行:

   ```json
   {
     "id": "my-plugin",
     "name": { "zh": "中文名", "en": "English name" },
     "author": "你的 GitHub 用户名",
     "repo": "https://github.com/你/仓库",
     "description": {
       "zh": "一句话介绍",
       "en": "One-line description"
     },
     "program": false
   }
   ```

   - `id` 和插件 `plugin.json` 里的 `id` 相同:小写字母、数字和 `-`。
   - `program`:插件带程序(`plugin.json` 里有 `server`)时写 `true`。
4. 运行 `python tools/check_index.py` 检查格式,再提交 Pull Request。说明里写清插件做什么;带程序的插件写明程序做什么、连接哪些网络服务。

插件更新只需在原仓库发新的 Release,不用改本仓库。

## 许可

本仓库 MIT。各插件的许可见各自的仓库。
