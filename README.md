<div align="center">
  <img src="docs/assets/app_icon.png" width="112" height="112" alt="白色星之梦 应用图标" />
  <h1>星辰恋曲的白色永恒 FHD Finale -白色星之梦- · Android 移植版</h1>
  <p>White Eternity Finale · Powered by rfvp (Rust)</p>
  <p>
    <img src="docs/assets/badge_release.svg" alt="Release v1.0.2" />&nbsp;
    <img src="docs/assets/badge_platform.svg" alt="Android 9.0+ arm64-v8a" />&nbsp;
    <img src="docs/assets/badge_engine.svg" alt="Rust rfvp" />
  </p>
  <p>
    <a href="#视觉预览">视觉预览</a> ·
    <a href="#功能亮点">功能亮点</a> ·
    <a href="#操作速查">操作速查</a> ·
    <a href="#安装与使用">安装与使用</a> ·
    <a href="#更新记录">更新记录</a> ·
    <a href="#交流与反馈">交流与反馈</a>
  </p>
</div>

<br />

> [!IMPORTANT]
> 本项目由个人开发者落落基于 rfvp 引擎移植适配，仅供学习交流，**禁止用于任何商业用途**。
>
> 本仓库与 Release 仅提供**不含游戏本体资源**的轻量运行包 APK（约 22.8 MB），请自备正版游戏数据后使用。

<br />

## 视觉预览

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/assets/splash_notice.png" alt="白色星之梦 安卓版启动页声明与提示" /><br />
      <sub>启动页 · 免费声明与官方渠道提示</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/assets/bg_launcher_hero.jpg" alt="白色星之梦 启动器主视觉背景" /><br />
      <sub>启动器主视觉 · 独立适配图标与满屏背景</sub>
    </td>
  </tr>
</table>

<br />

## 功能亮点

- **与本篇完全共存**：采用独立包名 `com.luoluo.whiteeternity.fd`，桌面图标、游戏数据与存档目录均和本篇《白色永恒》彻底隔离，互不覆盖。
- **悬浮球快捷菜单 & 实时排版调节**：剧情中点击侧边悬浮球（支持自由拖动、闲置 2.5 秒自动半透明淡化与贴边收纳）即可打开快捷菜单，实时调整台词字号（80%–125%）与台词字间距（-6～+8）；引擎启动页同步提供实时预览框。
- **画面与交互修复**：修复立绘差分通道异常导致的蓝脸问题，修复普通对话场景双指捏合误退出隐藏界面的问题。
- **存档管理与日志导出**：内置独立大存档管理与一键导出崩溃日志，方便排查问题与备份进度。
- **独立热更新与致谢同步**：更新源独立指向本仓库（国内优先走 Gitee 镜像、GitHub 兜底），支持 `SHA-256` 校验与正式签名完整性校验。

<br />

## 操作速查

| 场景 | 操作 | 说明 |
| :--- | :--- | :--- |
| 正常对话 | 单指轻点 | 推进剧情 / 跳过当前打字 |
| 快捷菜单 | 点击悬浮球 | 支持自由拖动 / 贴边收纳；点开实时调节台词字号、字间距、进入存档管理或返回系统页 |
| 系统菜单 | 右下角系统栏 | 原版 SAVE / LOAD / LOG / HIDE 等功能 |
| 隐藏鉴赏 | 双指捏合 / 单指拖动 | CG 场景缩放与平移，左上角 `← 返回` 退出 |
| 通用返回 | 系统返回键 / 侧滑 | 等效右键与 `Esc` |

<br />

## 安装与使用

1. 前往 [GitHub Releases v1.0.2](https://github.com/luoluo1413/White-Eternity-Finale-Apk/releases/tag/v1.0.2)（国内也可前往同名 Gitee 镜像仓 `luoluo1413/White-Eternity-Finale-Apk`）下载 `White-Eternity-Finale-v1.0.2-updater-no-data.apk`。
2. 首次安装后，将游戏数据包放到以下任一目录即可自动识别：
   - `/sdcard/Download/WhiteFD_RFVP`
   - `/sdcard/WhiteFD`
   - `/sdcard/Games/WhiteFD_RFVP`
3. 后续版本直接覆盖安装即可，**请勿先卸载**，以免丢失本地存档。

<br />

## 更新记录

### [v1.0.2](https://github.com/luoluo1413/White-Eternity-Finale-Apk/releases/tag/v1.0.2)（vc12 · Latest）

- **彻底修复旧版 `v1.0.0` 玩家小包热更后左下角小立绘仍发蓝的问题**：将旧版 `graph.bin`（`98,326,844 B`）WMP2 红蓝通道修正移至实际贴图加载路径 `Vfs::read_file`，已装 `v1.0.0 / v1.0.1` 的玩家直接覆盖安装本 `22.86 MB` 小包即立刻恢复正常。

### [v1.0.1](https://github.com/luoluo1413/White-Eternity-Finale-Apk/releases/tag/v1.0.1)（vc11）

- **小包直修左下角小立绘蓝脸**：引擎自动识别并修正旧版 `v1.0.0` `graph.bin` 内 160 组 WMP2 表情差分通道，老玩家仅需应用内更新 `22.86 MB` 轻量包即可直接修复，无需重新下载完整包。
- **零解压 1× 存储 + 无缝小包覆盖更新**：完整包装完仅占约 `2.46 GB`（告别 `4.88 GB` 双倍占用），首次启动秒进，收到轻量热更新时自动安全迁出资源再覆盖安装并保留全部存档。

### [v1.0.0](https://github.com/luoluo1413/White-Eternity-Finale-Apk/releases/tag/v1.0.0)（vc10）

- 首发正式版上线，独立包名 `com.luoluo.whiteeternity.fd`，与本篇共存。
- 新增可拖动贴边悬浮球快捷菜单（实时调节台词字号与字间距）及启动页实时预览框。
- 修复立绘差分 WMP2 通道蓝脸问题与普通场景双指捏合误退出隐藏界面问题。
- 独立绑定 `White-Eternity-Finale-Apk` 热更新与致谢仓库，启用正式签名完整性校验。

<br />

## 交流与反馈

- 交流与 Bug 反馈 QQ 群：`1138719723`
- B站主页：[space.bilibili.com/384818477](https://space.bilibili.com/384818477)
- GitHub 主页：[github.com/luoluo1413](https://github.com/luoluo1413)
