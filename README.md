<div align="center">

<img src="docs/brand/capi.png" width="92" alt="iCap 的吉祥物 Capi" />

# iCap

**一按中键，直达意图。**

免费开源的原生 macOS 效率工具。长按鼠标中键，滑向想用的功能，松手执行。<br/>
截图、识别图片里的文字、原位翻译、复制色值，都从光标所在的位置开始。

[**下载 macOS 安装包**](https://github.com/yzsyz11/iCap/releases/latest)　·　[观看演示](docs/demos/icap.mp4)　·　[快速上手](#快速上手)　·　[更新日志](CHANGELOG.md)

<sub>Native Mac utility for screenshots, OCR, translation, color picking and clipboard history.</sub><br/>
<sub>Apple Silicon · macOS 13 及以上 · MIT License</sub><br/>
<sub>Apple 原生翻译需要 macOS 15 或更高版本及相应语言包。DeepSeek 需要自备 API Key 并联网，可能产生费用。</sub>

<a href="docs/demos/icap.mp4"><img src="docs/brand/social.png" width="100%" alt="观看 iCap 宣传片，一按中键，直达意图" /></a>

[▶ 观看 61 秒演示](docs/demos/icap.mp4) · [下载静音 MP4](https://github.com/yzsyz11/iCap/raw/refs/heads/main/docs/demos/icap.mp4)

<sub>Capi 是 iCap 的宣传角色。下方动图使用 iCap 原生组件和示例内容分步演示。</sub>

</div>

## 从截图到再次粘贴

<table>
<tr>
<td width="50%" valign="top">
<strong>长按中键，滑动选择</strong>
<p>短按执行默认动作。长按打开轮盘，指向一个扇区，松手进入对应操作。</p>
<img src="docs/demos/wheel.gif" width="100%" alt="中键长按进度环与六个扇区的选择状态" />
</td>
<td width="50%" valign="top">
<strong>框选截图，直接粘贴</strong>
<p>选择「截图复制」，拖出选区。回到聊天或文档，按 <code>⌘V</code> 粘贴图片。</p>
<img src="docs/demos/paste.gif" width="100%" alt="框选笔记本图片并粘贴到文本编辑区" />
</td>
</tr>
<tr>
<td valign="top">
<strong>在原处读译文</strong>
<p>框选外文，点「对照原文」查看英文，点「返回译文」切回中文，再复制译文。</p>
<img src="docs/demos/translate.gif" width="100%" alt="逐行显示中文、对照英文和复制译文" />
</td>
<td valign="top">
<strong>找回刚才复制的内容</strong>
<p>默认按 <code>⌘D</code> 打开剪贴板拓展坞。预览历史截图，再选中它回填到支持粘贴的输入框。</p>
<img src="docs/demos/history.gif" width="100%" alt="从剪贴板预览并复用之前的截图" />
</td>
</tr>
</table>

## 轮盘上的六个动作

| Capi | 动作 | 使用结果 |
| :---: | :--- | :--- |
| <img src="docs/brand/1B.png" width="46" alt="" /> | **截图复制** | 框选后把图片放进剪贴板，不额外保存文件。 |
| <img src="docs/brand/2A.png" width="46" alt="" /> | **截图保存** | 把选区保存为 PNG，保存目录可自定义。 |
| <img src="docs/brand/3B.png" width="46" alt="" /> | **保存并复制** | 保存 PNG，同时把图片放进剪贴板。 |
| <img src="docs/brand/4A.png" width="46" alt="" /> | **OCR 复制** | 用 Apple Vision 识别图片里的文字，复制为可编辑文本。 |
| <img src="docs/brand/5A.png" width="46" alt="" /> | **区域翻译** | 原位显示译文，可对照原文或复制结果。 |
| <img src="docs/brand/6B.png" width="46" alt="" /> | **取色复制** | 点击屏幕上的像素，复制 HEX 或 RGB 色值。 |

## 界面预览

[轮盘](docs/screenshots/radial.png) · [翻译浮层](docs/screenshots/translate.png) · [剪贴板](docs/screenshots/clipboard.png) · [外观设置](docs/screenshots/appearance.png)

<details>
<summary>展开查看完整界面</summary>

![iCap 界面全景](docs/screenshots/hero-showcase.png)

</details>

## 快速上手

> **系统要求**：Apple Silicon Mac · macOS 13 或更高版本（macOS 26+ 自动解锁原生 Liquid Glass 材质）。

1. 前往 [**最新 Release**](https://github.com/yzsyz11/iCap/releases/latest) 下载 **`iCap-mac-arm64.dmg`**（注意：GitHub 自动生成的 Source code 压缩包是源码，不是安装包），将 **`iCap.app`** 拖入「应用程序」。
2. 首次打开若触发 Gatekeeper 拦截，请查看下方「首次打开与安装来源」。
3. 打开后按应用内提示开启 **辅助功能** 与 **屏幕录制** 两项权限。
4. **长按中键**呼出轮盘，滑到目标动作后松手。短按执行默认动作。剪贴板拓展坞的默认快捷键是 `⌘D`，可在设置中更改。

<br/>

<details>
<summary><strong>首次打开与安装来源</strong></summary>

v0.2.1 安装包采用 ad-hoc 签名，尚未经过 Apple 公证，Gatekeeper 默认可能阻止打开。请先确认安装包来自本项目的 [Releases](https://github.com/yzsyz11/iCap/releases)。如系统提示无法验证开发者，请核对来源后再按系统提示操作。若提示文件损坏或存在恶意软件，请停止安装并反馈具体提示。

</details>

<details>
<summary><strong>🔐 权限用途、隐私与钥匙串安全说明</strong></summary>

<br/>

| 权限 | 用途 | 系统设置位置 |
| :--- | :--- | :--- |
| **辅助功能** | 全局监听鼠标中键手势与剪贴板输入框回填 | 系统设置 → 隐私与安全性 → 辅助功能 |
| **屏幕录制** | 区域截图、屏幕取色、OCR 识别与区域翻译 | 系统设置 → 隐私与安全性 → 屏幕录制 |

- iCap 使用钥匙串中的 `local.intentcapture.mac` 条目保存 DeepSeek API Key。升级后如有访问提示，请核对应用和条目名称。
- **翻译与本地数据**：
  - DeepSeek 引擎需自行配置 API Key 并联网，仅将框选识别出的文本发送至 DeepSeek 接口。
  - Apple 原生翻译需 macOS 15+，首次使用按系统提示下载语言包后即可离线翻译。
  - 剪贴板历史保存于本机应用支持目录，未加密，建议避免长期保留敏感密码内容。
  - 调试日志默认关闭，且已剔除原文、译文与 API Key 等敏感信息。

</details>

<details>
<summary><strong>⬆️ 从旧版 Intent Capture 平滑升级</strong></summary>

<br/>

iCap 从 v0.2.0 起由 Intent Capture 更名而来。更多变化见 [更新日志](CHANGELOG.md)。

1. 从菜单栏退出正在运行的旧版 Intent Capture。
2. 下载新版 `iCap-mac-arm64.dmg`，将 `iCap.app` 拖入「应用程序」并打开。
3. 由于底层 Bundle ID 保持 `local.intentcapture.mac` 不变，原有的 DeepSeek API Key、偏好设置与剪贴板历史均会自动继承。
4. 若中键或截图未立即生效，在菜单栏打开「权限设置向导」按提示重新勾选辅助功能与屏幕录制，并重启一次 App 即可。

</details>

<details>
<summary><strong>🛠 从源码构建与稳定签名（开发者）</strong></summary>

<br/>

```bash
xcode-select --install            # 一次性安装命令行工具
bash scripts/verify-macos.sh      # 单元测试、回归检查与 Swift 类型检查
bash scripts/package-macos.sh     # 编译构建 iCap.app 与 release/iCap-mac-arm64.dmg
bash scripts/check-package.sh     # 校验应用结构、签名与 DMG 完整性
```

如需在跨版本开发时保留 TCC 系统权限，可先在本机创建稳定自签身份。新建时请使用独立口令并妥善保管。曾用旧脚本创建签名钥匙串的用户，请在「钥匙串访问」中更换该专用钥匙串的口令。

```bash
bash scripts/create-signing-identity.sh
```

打包脚本优先使用 `IntentCapture Local Signing` 本地签名身份（也可通过 `CODESIGN_IDENTITY` 指定），未配置时自动回退为 ad-hoc 签名。

</details>

---

<div align="center">

<img src="Assets/source/IntentCaptureAppIcon-A-transparent.png" width="48" alt="iCap App 图标" />

基于 [MIT License](LICENSE) 开源 · 原作者 [**yzsyz11**](https://github.com/yzsyz11) · © 2026<br/>
<sub>你可以自由使用、修改、再分发，但必须保留原作者 yzsyz11 的版权署名。</sub>

喜欢 iCap，欢迎点一颗 ⭐ Star。遇到问题？请在 [Issues](https://github.com/yzsyz11/iCap/issues) 附上 macOS 版本、iCap 版本和复现步骤。

</div>
