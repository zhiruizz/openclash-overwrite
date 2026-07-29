# OpenClash Overwrite Skill

用于将 OpenClash 旧式 Shell 覆写脚本中的 `ruby_merge_hash` 规则提供者，以及分离的 `RULE-SET` 自定义规则，转换成一个使用 `+rule-providers` 和 `+rules` 的可追加 YAML 覆写模块。

## 主要功能

- 转换 `ruby_merge_hash ... ['rule-providers'] ...` 声明
- 合并独立的 `rules:` / `+rules:` 规则块
- 保留 provider 名称、URL、路径、顺序、策略组名称和 emoji
- 检查缺失 provider、未引用 provider、重复项及 classical provider 格式问题
- 避免普通 `rules:` 覆盖订阅原有规则

## 作为 ChatGPT Skill 安装

下载仓库根目录的 `skill.zip`，然后在 ChatGPT 的 Skills 页面上传。

Skill 源文件位于：

- `SKILL.md`
- `agents/openai.yaml`
- `scripts/convert_openclash_overwrite.py`
- `references/openclash-overwrite.md`
- `assets/openclash-overwrite.example.yaml`

## 本地转换

```bash
python3 scripts/convert_openclash_overwrite.py \
  --script legacy.sh \
  --rules rules.yaml \
  --output overwrite.yaml
```

当 Shell 文件末尾已经包含 `rules:` 块时，可以省略 `--rules`。

## 输出示例

```yaml
+rule-providers:
  Steam:
    type: http
    behavior: classical
    format: yaml
    url: "https://example.com/Steam.yaml"
    path: "./rule_provider/Steam.yaml"
    interval: 86400

+rules:
  - RULE-SET,Steam,♻️ 自动选择
```

## 背景

该 Skill 基于 OpenClash 覆写模块的实际迁移经验整理。关键点是在同一个 YAML 覆写模块中使用 `+rule-providers` 注册 provider，并使用 `+rules` 追加 `RULE-SET`，而不是继续依赖 Ruby 数组插入规则。
