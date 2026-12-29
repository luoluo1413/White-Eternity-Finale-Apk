# White Eternity Finale (《白色星之梦》) 发行与热更新仓

> **仓库边界**：本仓仅用于存放《白色星之梦》（`com.luoluo.whiteeternity.fd`）的 **发行说明、热更新清单（`version.json`）、致谢列表（`credits.json`）与 Release APK 校验信息**。
> - **引擎源码不在本仓**：统一维护在 `rfvp` 主仓，与白永本篇共用同一套引擎。
> - **交付形态**：单 APK（严禁混入 `aifp_small_pack` 的 `AWBP .bin` 归档）。

## 目录说明

- `version.json`：热更新清单（字段与 `White-Eternity-Apk/version.json` 完全一致）
- `credits.json`：应用内致谢 / 反馈群信息
- `scripts/update_version_manifest.py`：根据已构建的 APK 自动计算 `apk_size_bytes` 与 `sha256` 并写入 `version.json`

## 发版前检查清单

1. 真机 E3/E4 验收通过（字体 `snow_fd.ttf`、系统栏 1.9×、标题图白边、OP 硬解音画同步、BGM 无重叠）。
2. 使用 `scripts/update_version_manifest.py` 回填真实 `apk_size_bytes`、`sha256` 与 `apk_urls`。
3. 核对 `version_code` 严格递增，确认签名证书与上一版一致。
4. 先在测试设备验证更新弹窗、下载校验与覆盖安装成功，再对外推送。

## 使用辅助脚本

```powershell
python scripts/update_version_manifest.py --apk "path\to\White-Eternity-Finale-v1.0.0.apk" --version-name "v1.0.0" --version-code 1 --url "https://..." --changelog "正式首发"
```
