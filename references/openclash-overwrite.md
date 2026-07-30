# OpenClash overwrite reference

## Pick the correct target

`/etc/openclash/custom/openclash_custom_overwrite.sh` is a shell program. A raw YAML document in this file is never an overwrite module.

Use a configured file under `/etc/openclash/overwrite/` for a YAML module:

```ini
[YAML]
+rule-providers:
  Steam:
    type: http
    behavior: domain
    format: mrs
    url: "https://example.com/steam.mrs"
    interval: 86400

+rules:
  - RULE-SET,Steam,Proxy
```

The module UCI entry must be enabled and target the active subscription (`config='all'` or the exact configured path). A module file that is not enabled is ignored.

## Encoding compatibility

Some OpenClash/iStoreOS builds process `[YAML]` lines through shell expansion. In those builds, a Chinese or Emoji policy group can become `????`, or YAML escapes can lose their backslashes. The provider may still be added, but Mihomo then fails with:

```text
Parse config error: ... proxy [...] not found
```

Do not try to fix this by repeatedly changing the flag Emoji. First inspect the exact generated configuration:

```sh
ruby -ryaml -e "v=YAML.load_file('/etc/openclash/<active>.yaml'); p v['proxy-groups'].map { |g| g['name'] }"
grep -Ei 'overwrite|proxy .*not found|parse config error' /tmp/openclash.log | tail -80
```

If module text is corrupted, disable that module and generate an ASCII-only custom shell overwrite with the converter's `--mode shell`. It stores the providers and rules as Base64 JSON, then Ruby decodes and writes the final YAML on the router. This avoids both shell-file/YAML confusion and module-loader character loss.

## Provider validation

- `classical` and `yaml` providers require a provider document with top-level `payload:`.
- `domain`/`ipcidr` providers must use a matching source format such as `mrs`.
- A provider name must match the second `RULE-SET` field exactly.
- Add custom rules before the subscription's terminal `MATCH` rule.
- A file provider must point at an existing file under `./rule_provider/`.

## Verification

After restarting OpenClash, check:

```sh
/etc/init.d/openclash status
ruby -ryaml -e "v=YAML.load_file('/etc/openclash/<active>.yaml'); p v['rule-providers'].keys; p v['rules'].take(12)"
grep -E 'RuleSet\(|Core Start Failed|Parse config error' /tmp/openclash.log | tail -80
```

The service must be `running`; the custom providers and rules must exist in the generated configuration; the custom rules must precede `MATCH`.
