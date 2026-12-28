# Test Design

| Test ID | Journey | Technique |
|---|---|---|
| SSA-HOME-001 | Homepage | Availability and rendering |
| SSA-NAV-001 | Main navigation | Accessible-role navigation |
| SSA-RET-001 | Retirement | Content and link validation |
| SSA-DIS-001 | Disability | Content and link validation |
| SSA-MED-001 | Medicare | Public route validation |
| SSA-CARD-001 | Card and record | Public route validation |
| SSA-FAQ-001 | FAQ | Search/control validation |
| SSA-OFFICE-001 | Office locator | Public route validation |
| SSA-PUB-001 | Publications | Public route validation |
| SSA-RESP-001 | Responsive | Mobile viewport and keyboard-entry link |
| SSA-A11Y-001 | Accessibility | axe-core serious/critical gate |
| API-GET-001 | Health | GET and header validation |
| API-GET-002 | Items | JSON contract validation |
| API-POST-001 | Create | POST and Pydantic validation |
| API-PUT-001 | Replace | PUT |
| API-PATCH-001 | Update | PATCH |
| API-DELETE-001 | Delete | DELETE and follow-up 404 |
| API-NEG-001/002 | Negative | 404 and 422 |
| API-BND-001/002 | Boundary | Valid and invalid limits |
| API-PERF-001 | Timing | Local response-time guardrail |
| JS-API-001 | Health | JavaScript Playwright JSON and header validation |
| JS-API-002 | CRUD | JavaScript create, replace, update, delete lifecycle |
| JS-API-003 | Negative | JavaScript 404, 422, and malformed JSON validation |
| JS-API-004 | Boundary | JavaScript boundary acceptance/rejection |
| JS-CONTRACT-001 | Collection | Item response schema and required field validation |
| JS-CONTRACT-002 | Created item | Created item schema validation |
| JS-ROUTE-001..006 | Route calls | Parameterized GET/POST/PUT/PATCH/DELETE route interception |

