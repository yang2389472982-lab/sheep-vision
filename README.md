# 羊了个羊 · 全局牌面透视

一个纯静态网页工具：将用户主动选择的羊了个羊地图 JSON 在浏览器本地解析，按层级展示牌面，并在模板与随机种子匹配时恢复 `type=0` 的隐藏牌。

## 在线使用

发布到 GitHub Pages 后，访问：

`https://yang2389472982-lab.github.io/sheep-vision/`

## 功能

- 导入完整的 `online_data.json`，或 `levelData + blockTypeData + map_seed` 地图模板。
- 根据 SheepSolver 1.1.0 的随机种子洗牌逻辑恢复隐藏牌型。
- 全部层级分开展示，避免上层牌遮住底层。
- 显示总牌数、层级数、牌型统计和单牌坐标。
- 导出还原后的 JSON 或 CSV。
- 适配电脑与手机浏览器。

## 使用方法

1. 打开网页。
2. 选择 JSON 文件。
3. 如果模板中的牌面是 `type=0`，确认 `map_seed` 是与该模板匹配的四个整数；若 JSON 自带 `map_seed`，页面会自动读取。
4. 点击“解析并显示全部层级”。
5. 需要时导出 JSON 或 CSV。

页面提供“载入示例”按钮，可在没有真实地图文件时测试界面。

## 数据格式与算法说明

当地图中存在未知牌（`type=0`）时，文件还必须包含：

- `levelData`：分层牌位和坐标。
- `blockTypeData`：各类牌的数量。
- `map_seed`：四个 32 位无符号整数。

网页按 `blockTypeData` 数值顺序展开牌型（每类数量乘以 3），使用 `map_seed` 初始化随机数并预热一次，执行 Fisher–Yates 洗牌，逆序后填入按层级顺序遍历的 `type=0` 牌位。该算法参考 [NB-Dragon/SheepSolver](https://github.com/NB-Dragon/SheepSolver) 1.1.0 中的 `ShuffleHelper.py` 与 `StaticDataGenerator.py`。在该段洗牌逻辑中，`map_seed_2` 不参与运算。

**必须使用与当前地图对应的模板和种子。** 只有 `map_md5` 或 `map_seed` 的游戏启动响应，而没有地图结构文件，无法单独还原牌面。不可仅凭相同的 `levelKey` 就判断地图模板匹配。旧版静态地图文件未必适用于当前游戏。

## 隐私与限制

- 页面没有后端，不会上传导入文件，也不会收集 Token、Cookie 或请求头。
- 页面不会直接读取微信客户端内存、微信网络流量或游戏服务器数据。
- 页面没有自动点击、自动通关或成绩提交功能。
- 地图还原是否准确，取决于地图模板、随机种子和游戏版本是否匹配。
- 微信内置浏览器的文件选择功能可能受设备和版本限制；如不能选文件，可先在系统浏览器测试。

请勿将个人的 `online_data.json`、Token、Cookie、完整请求头或抓包日志提交到公开仓库。

## 本地运行

直接用现代浏览器打开根目录的 `index.html` 即可，无需 Node.js、npm、后端或数据库。

## GitHub Pages 部署

本仓库使用 GitHub Pages 的分支发布方式，不依赖 GitHub Actions 工作流。

1. 打开仓库 **Settings → Pages**。
2. 在 **Build and deployment → Source** 选择 **Deploy from a branch**。
3. Branch 选择 `main`，目录选择 `/(root)`。
4. 如果页面显示 “Your GitHub Pages site is currently being built from the main branch.”，说明发布源已经保存；当 Branch 与 Folder 没有待更改内容时，**Save 按钮变灰是正常现象**，不需要再次点击。
5. 等 GitHub Pages 完成构建后，访问：

`https://yang2389472982-lab.github.io/sheep-vision/`

首次构建或后续更新可能需要一点时间。可在仓库首页的 **Deployments** 或 Pages 设置页查看发布状态。


## 许可证与来源

本项目的牌面随机数和地图填充逻辑参考 [NB-Dragon/SheepSolver](https://github.com/NB-Dragon/SheepSolver) 的 AGPL-3.0 许可代码。完整许可证见仓库根目录 `LICENSE`。本仓库公开提供网页源代码。
