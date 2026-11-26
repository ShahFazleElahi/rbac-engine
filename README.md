# Rbac Engine

Dependency-free, deny-by-default tenant-scoped role and permission evaluation library.

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![License MIT](https://img.shields.io/badge/License-MIT-green)

## Quick start

Python 3.10+; standard library only. Clone or extract the repository, then run from its root.

```python
from rbac import Assignment, Policy

policy = Policy({"editor": ["invoice:write"]},
                [Assignment("user-1", "tenant-a", "editor")])
decision = policy.decide("user-1", "tenant-a", "invoice:write",
                         resource_tenant_id="tenant-a")
assert decision.allowed
```

Always obtain authenticated user, tenant and resource ownership from trusted server-side state. Recreate policy after assignments change.

## Scope and limitations

Authorization primitive only, not authentication, database row-level security, a SaaS platform or a complete policy system. No persistence, explicit-deny rules, inheritance or cross-tenant admin bypass. It does not enforce filtering of collection queries: your data access layer must scope every query and write. Do not trust client-provided identities or resource tenant IDs.



## Development

```bash
python3 -m unittest discover -s tests -v
```



## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Please do not publish real credentials, customer data or sensitive reports in issues.

## License

MIT — see [LICENSE](LICENSE).
