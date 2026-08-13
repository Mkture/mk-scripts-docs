# Getting Started

## Standard install order

```cfg
# Framework / shared dependencies
ensure ox_lib
ensure oxmysql
ensure ox_inventory
ensure ox_target

# MK resource
ensure mk_resource
```

{% hint style="warning" %}
Only keep the dependencies your specific resource actually requires. Always follow that resource's **Dependencies** page.
{% endhint %}

## Recommended checks

- No startup errors in server console.
- No missing SQL migrations.
- Correct resource name after extraction.
- Editable config completed before first production boot.
- OneSync enabled when the resource manages networked entities/population.
