---
name: openclash-overwrite
description: Create, convert, review, and troubleshoot OpenClash rule-provider and RULE-SET overwrites. Use when a user provides a legacy openclash_custom_overwrite.sh, custom rules, or an overwrite module and needs a safe migration, especially when a provider or rule fails to appear, a policy group is not found, or Chinese/Emoji policy-group names are corrupted.
---

# OpenClash overwrite

Choose the implementation based on the router's actual overwrite loader; do not assume every OpenClash build handles YAML module text identically.

## Workflow

1. Inspect the legacy script, custom rules, target config, and recent OpenClash log.
2. Confirm each provider name, URL, path, behavior, format, interval, and `RULE-SET` order.
3. Read `references/openclash-overwrite.md` before choosing an output mode.
4. Use a `[YAML]` module only when the device preserves the required policy-group characters in its generated config.
5. Use `openclash_custom_overwrite.sh` with an ASCII-only Ruby payload when the module loader corrupts Chinese, Emoji, or Unicode escapes.
6. Restart OpenClash and verify the generated config, the core status, and at least one matching log entry.

## Non-negotiable rules

- Never paste YAML keys such as `+rule-providers:` directly into `openclash_custom_overwrite.sh`; that file is executed as POSIX shell.
- Put YAML module content under a module file's `[YAML]` section.
- `RULE-SET` provider names must exactly equal provider keys.
- The target policy group must exactly equal `proxy-groups.name`, including every Emoji code point, space, and flag variant.
- Use `+rule-providers` and `+rules` for additive module semantics. Confirm that the resulting rules are before `MATCH`.
- Treat `????`, literal `U0001F...`, or `proxy [...] not found` in the log as an encoding failure, not a provider-download failure.
- Do not add a `RULE-SET` for an unused provider unless the user requested a routing policy.

## Conversion tool

Use the bundled converter for common legacy declarations:

```bash
python3 scripts/convert_openclash_overwrite.py --script legacy.sh --rules rules.yaml --mode yaml --output overwrite.module
```

Use `--mode shell` when policy-group text is corrupted by the `[YAML]` module loader. The shell output embeds data as ASCII Base64 and lets Ruby write UTF-8 safely on the router.

See `references/openclash-overwrite.md` for module layout, diagnostics, and verification commands.
