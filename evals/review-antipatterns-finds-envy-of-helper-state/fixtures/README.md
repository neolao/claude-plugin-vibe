# gymdesk

Membership back end of a gym chain. `domain/` is the domain layer: the
membership and its rules. `application/` holds the use cases the front desk
triggers, `infra/` the storage and the request throttle of the public API,
`web/` the HTTP layer.
