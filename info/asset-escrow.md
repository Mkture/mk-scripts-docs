# Asset Escrow

MK resources can be prepared for **FiveM Asset Escrow** while keeping customer-facing configuration editable.

## Recommended layout

```text
mk_resource/
├─ fxmanifest.lua
├─ editable/
│  ├─ config.lua
│  └─ locales.lua
├─ client/
│  └─ core.lua
└─ server/
   └─ core.lua
```

Example manifest pattern:

```lua
escrow_ignore {
    'editable/config.lua',
    'editable/locales.lua'
}
```

{% hint style="warning" %}
`escrow_ignore` only determines what remains editable. The actual obfuscation/encryption is performed by the Cfx.re Asset Escrow distribution flow, not locally by this documentation repository.
{% endhint %}
