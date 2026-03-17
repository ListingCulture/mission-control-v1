# Secret protection key troubleshooting

Use this page when gateway tokens or board webhook secrets stop working after `SECRET_PROTECTION_KEY` changes, is missing, or is configured inconsistently across deployments.

## Typical symptoms

- Gateway check-in or authenticated gateway actions start failing after a deploy or config change.
- Webhook deliveries that previously worked begin returning `403` or other auth-related failures.
- The backend starts correctly, but runtime secret resolution fails only for rows that were written after secret protection was enabled.
- One backend instance works while another does not, usually because they are using different `SECRET_PROTECTION_KEY` values.

## What the key does

When `SECRET_PROTECTION_KEY` is set, newly written gateway tokens and webhook secrets are protected at rest before being stored in the database.

Important rules:

- Existing plaintext rows remain readable.
- Newly protected rows depend on the same key for future decryption.
- Changing the key is effectively a credential-rotation event.
- Removing the key after protected rows already exist will strand those protected rows until the original key is restored or the affected secrets are rotated.

## Fast triage checklist

1. Confirm whether `SECRET_PROTECTION_KEY` is currently set in the running backend environment.
2. Confirm whether the value matches the one used when the affected secrets were last created or updated.
3. Confirm all backend instances use the same value.
4. Identify whether the failure affects:
   - only newly updated gateway tokens / webhook secrets, or
   - all secrets, including older plaintext rows.
5. If the problem began right after a deploy, treat config drift as the most likely cause.

## Common failure modes

### 1) Key missing in one environment

Symptoms:

- Secrets created in one environment stop working in another.
- A local/staging deploy works, but production does not.

Fix:

- Restore the expected `SECRET_PROTECTION_KEY` value to the affected environment.
- Restart backend processes so the corrected environment is loaded.
- Re-test a known affected gateway or webhook.

### 2) Key changed unexpectedly

Symptoms:

- Previously working protected secrets stop resolving after a config edit, secret-manager change, or host migration.

Fix:

- Restore the previous key value if it is available.
- Restart the backend.
- If the old key cannot be restored, rotate the affected gateway tokens and webhook secrets by writing fresh values while the intended stable key is configured.

### 3) Mixed keys across multiple backend instances

Symptoms:

- Intermittent failures.
- Requests succeed or fail depending on which backend instance handled them.

Fix:

- Standardize `SECRET_PROTECTION_KEY` across all backend instances.
- Redeploy/restart the full backend fleet.
- Re-test until behavior is consistent.

## Recovery workflow

Use this order of operations:

1. Stop changing config.
2. Determine the last known good `SECRET_PROTECTION_KEY`.
3. Restore that value everywhere the backend runs.
4. Restart backend processes.
5. Validate with:
   - a known gateway that uses a stored token
   - a webhook path that uses a stored secret
6. If recovery succeeds, schedule controlled rotation for any secrets you want rewritten under a new stable key.
7. If recovery does not succeed because the old key is unavailable, rotate the affected secrets manually.

## Prevention

- Set `SECRET_PROTECTION_KEY` before real operator use, not midway through rollout if you can avoid it.
- Keep the value in a stable secret manager or equivalent deployment secret store.
- Do not treat the key like a routine config knob.
- During deploy review, explicitly check that all backend instances will receive the same value.
- When moving environments or hosts, migrate the key along with the database-backed application state.

## Related docs

- [Deployment](../deployment/README.md)
- [Operations](../operations/README.md)
- [Configuration reference](../reference/configuration.md)
- [Security reference](../reference/security.md)
