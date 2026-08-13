# Configuration · ox_inventory_mk_redesign

Configuration should remain **editable** in the distributed release.

## Recommended sections

```lua
Config = {}

Config.Debug = false
Config.Locale = 'en'

-- Framework / bridge
Config.Framework = 'auto'

-- Resource-specific settings below
```

{% hint style="info" %}
This GitBook template intentionally does not invent option names that are not confirmed in the release package. Replace the example above with the real keys from `ox_inventory_mk_redesign` before publishing the final product documentation.
{% endhint %}

## Release checklist

- Document every customer-editable option.
- Include valid values and defaults.
- Mark restart-required settings.
- Do not expose license secrets or server tokens.
