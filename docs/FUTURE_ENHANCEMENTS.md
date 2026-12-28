# Potential enhancements

These proposals are outside the verified feature set. Prioritize them with the product and service owners.

| Priority | Proposal | Why | Acceptance example |
|---|---|---|---|
| Before private data | Controlled enrollment and scoped authorization | Registration currently exposes every aggregate | A user outside a scope cannot obtain its totals, including cached requests |
| Before wider exposure | Throttling, recovery process and explicit secure cookies | Reduce abuse and account support risk | Approved policy tested over HTTPS |
| Reliability | Versioned migrations and automated restore rehearsal | Startup DDL cannot evolve an existing schema | Upgrade and restore a prior test snapshot |
| Delivery | Reproducible dependency set and staged release checks | Reduce rebuild drift | Clean image starts and both CI jobs pass on one revision |
| Usability | Clarify report name, units and currency | Avoid misleading interpretation | First-time user identifies the source and displayed unit |
| Quality | Browser automation and accessible data tables | Cover chart interaction and keyboard access | Complete the demo without a mouse |
| Analytics | Versioned data refresh with freshness indicator | Replace manual image refresh when needed | Every worker reports the same approved dataset version |

Measure memory, latency and refresh needs before introducing additional services. See [decisions](DECISIONS.md) and [implementation plan](IMPLEMENTATION_PLAN.md).

[Documentation index](INDEX.md)
