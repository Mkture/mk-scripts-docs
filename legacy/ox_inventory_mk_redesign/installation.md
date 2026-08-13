# Installation · ox_inventory_mk_redesign

## 1. Copy the resource

Place `ox_inventory_mk_redesign` inside your server resources directory. Keep the folder name unchanged unless the release notes explicitly allow renaming.

## 2. Install dependencies

Follow [Dependencies](dependencies.md) before starting the resource.

## 3. Configure

Open the editable configuration files included with the release and review all framework, inventory, target, job, locale and webhook settings that apply.

## 4. Start order

```cfg
ensure ox_inventory_mk_redesign
```

## 5. Validate

- Check server console for startup errors.
- Check client F8 for NUI/native errors.
- Test the primary interaction once with a normal player account.
- Confirm permissions/admin restrictions.
- Inspect resmon while idle and while the feature is active.
