# Supported JSON Schema Subset

The local validator does not implement full JSON Schema.

It currently supports only the keywords used by this repo's draft `v0` packet envelopes:

- `type`
- `additionalProperties`
- `required`
- `properties`
- `items`
- `minItems`
- `const`
- `enum`

If a schema introduces any other keyword, validation should fail until the validator is intentionally expanded.

This keeps green tests from pretending we support generic JSON Schema when we do not.
