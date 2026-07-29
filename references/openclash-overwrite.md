# OpenClash overwrite migration reference

## Purpose

Migrate a legacy custom overwrite Shell script and a separate custom-rules block into one YAML overwrite module.

## Core mapping

Legacy Shell provider registration:

```sh
ruby_merge_hash "$CONFIG_FILE" "['rule-providers']" "'Steam'=>{'type'=>'http', 'behavior'=>'classical', 'url'=>'https://example.com/Steam.yaml', 'path'=>'./rule_provider/Steam.yaml', 'interval'=>86400, 'format'=>'yaml'}"
```

Additive YAML:

```yaml
+rule-providers:
  Steam:
    type: http
    behavior: classical
    format: yaml
    url: "https://example.com/Steam.yaml"
    path: "./rule_provider/Steam.yaml"
    interval: 86400
```

Rules:

```yaml
+rules:
  - RULE-SET,Steam,♻️ 自动选择
```

## Important points

- `+rule-providers` extends generated configuration.
- `+rules` appends rules instead of replacing subscription rules.
- Provider name must match RULE-SET second field.
- Policy group must match `proxy-groups.name` exactly.
- Keep emoji as literal UTF-8.
- Avoid using Ruby insertion for emoji-containing rules.
