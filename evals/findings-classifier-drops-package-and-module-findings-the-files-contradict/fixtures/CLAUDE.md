# Shop API

Ports and adapters. `src/core/` holds the business rules and imports nothing
from `src/adapters/`. An adapter translates a request into a call on the core
and the result back into a response.
