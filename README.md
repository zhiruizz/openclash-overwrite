# OpenClash Overwrite Skill

帮助 Codex 创建、迁移和排查 OpenClash 的 `rule-providers` 与 `RULE-SET` 覆写。

该 Skill 支持两种输出：

- `--mode yaml`：生成覆写模块的 `[YAML]` 内容，适用于策略组名称为 ASCII 或已验证不会损坏 Unicode 的设备。
- `--mode shell`：生成 ASCII-only 的 `openclash_custom_overwrite.sh`，适用于 iStoreOS/OpenClash 覆写模块会损坏中文、Emoji 或 Unicode 转义的设备。

不要把 `+rule-providers` / `+rules` 直接粘贴到 `openclash_custom_overwrite.sh`；该文件会作为 shell 脚本执行。

```bash
python3 scripts/convert_openclash_overwrite.py \
  --script legacy.sh \
  --rules rules.yaml \
  --mode shell \
  --output openclash_custom_overwrite.sh
```

详细迁移、诊断和验证方法见 [references/openclash-overwrite.md](references/openclash-overwrite.md)。
