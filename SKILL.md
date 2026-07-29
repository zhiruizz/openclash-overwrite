---
name: openclash-overwrite
description: Convert, create, review, and troubleshoot OpenClash overwrite configurations that use rule providers and RULE-SET rules. Use when a user provides an OpenClash custom Shell overwrite script containing ruby_merge_hash or ruby_arr_insert, a separate custom rules block, or an existing YAML overwrite module and wants one valid YAML module using +rule-providers and +rules. Preserve provider names, URLs, paths, intervals, formats, rule order, policy-group names, spaces, capitalization, and emoji exactly. Also use to diagnose provider-reference mismatches, accidental replacement of subscription rules, and classical provider format errors.
---

# OpenClash Overwrite

Convert legacy or split OpenClash rule-provider configuration into one additive YAML overwrite module.

## Workflow

1. Inspect all supplied configuration fragments.
2. Extract each provider from `ruby_merge_hash ... ['rule-providers'] ...` or an existing YAML `rule-providers` block.
3. Extract each `RULE-SET` entry from `rules:`, `+rules:`, custom-rule text, or `ruby_arr_insert` calls.
4. Emit one YAML document containing `+rule-providers` followed by `+rules`.
5. Validate names, ordering, indentation, provider formats, and policy-group references.
6. Return a directly pasteable YAML code block and a short note about any unresolved issue.

For a local file conversion:

```bash
python3 scripts/convert_openclash_overwrite.py --script legacy.sh --rules rules.yaml --output overwrite.yaml
```

## Output requirements

- Use `+rule-providers`, not plain `rule-providers`, unless replacement semantics are requested.
- Use `+rules`, not plain `rules`, unless replacing the complete rule list is requested.
- Remove Shell syntax from YAML output.
- Preserve provider key case exactly.
- Preserve policy-group names exactly, including emoji.
- Preserve rule order.
- Do not silently replace URLs, paths, behavior, format, or intervals.
- Do not invent RULE-SET entries for unused providers.
- Keep UTF-8 emoji literal.

## Validation checklist

1. RULE-SET provider names must match provider keys exactly.
2. Policy groups must match `proxy-groups.name` exactly.
3. No duplicate provider keys.
4. HTTP providers retain URLs and intervals.
5. File providers retain paths.
6. Classical YAML providers normally contain top-level `payload:`.
7. YAML must not contain Shell syntax.

See `references/openclash-overwrite.md` for migration details.
