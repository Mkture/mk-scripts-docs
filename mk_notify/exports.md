# Exports · mk_notify

## Public API

No public export/event is listed here unless it has been verified against the shipped release.

{% hint style="info" %}
Before publishing `mk_notify`, copy the exact public exports, callbacks and events from the resource source/manifest into this page. This avoids stale or invented API names.
{% endhint %}

Recommended format:

```lua
-- Client export example
local value = exports['mk_notify']:Example()
```

```lua
-- Server event example
TriggerEvent('mk_notify:server:example')
```
