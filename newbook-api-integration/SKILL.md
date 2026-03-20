---
name: newbook-api-integration
description: Integrates with the Newbook REST API. Generates and standardizes HTTP POST requests, enforces dual-authentication, and handles JSON parsing. Provides core architectural guidelines, rigid authentication requirements, throttling rate limits, and JSON payload structures. Use this skill whenever interacting with Newbook property management, accommodations, events, or booking data synchronization, or when prototyping UI components that rely on Newbook data structures.
---

# Newbook API Integration Directives

You are integrating with the Newbook REST API, an enterprise-grade property management system. This API operates with highly idiosyncratic, non-standard behaviors that diverge significantly from standard REST conventions. You MUST adhere to the following strict directives when writing code, making network requests, or generating mock data for this platform.

**EXECUTION DIRECTIVE:** Always use the `run_command` tool to execute the base HTTP client logic provided in `./scripts/newbook_client.py`. Do not build ad-hoc REST callers.

## 1. Strict POST Enforcement Directive
**CRITICAL ARCHITECTURAL RULE:** The Newbook REST API does not conform to standard REST methodology. Every single API request—regardless of whether it is a retrieval (List/Get actions), a resource creation, or an update—**MUST** be executed utilizing an HTTP POST request. 
- You are explicitly forbidden from using HTTP GET, PUT, or DELETE methods under any circumstance. 
- All programmatic requests must be dynamically routed to the regional base URL `https://api.newbook.cloud/rest/[action_name]`. (Region codes: `au`, `ap`, `eu`, `us`, `staging` for test endpoint).

## 2. Dual-Authentication Handshake Directive
**AUTHENTICATION PROTOCOL:** You must generate HTTP clients that natively provide two simultaneous layers of authentication. 
- First, implement HTTP Basic Auth using the provided username and password in the HTTP request headers. 
- Second, every serialized JSON payload body must fundamentally include the `region` key and the specific `api_key`. Ensure your generated data models and interface definitions always require these two fields as mandatory properties.

## 3. JSON Error Parsing Directive
**ERROR HANDLING RULE:** The Newbook API load balancers will frequently return an HTTP 200 OK status code even when a logical request fails entirely. 
- You must not rely on HTTP status codes to determine operational success. 
- Instead, instruct your code to parse the deserialized JSON response body. Evaluate the `success` key. If it evaluates to the string or boolean `false`, you must throw a custom application exception containing the exact descriptive string found within the `message` key. 
- Note that upon failure, the `data` key will safely return as an empty array `[]`.

## 4. Defensive Rate Limiting Directive
**THROTTLING CONSTRAINT:** The Newbook API strictly enforces a hard limit of exactly 100 requests per minute. 
- When generating orchestration scripts that iterate over paginated endpoints (such as `bookings_list`), you must natively generate and import an exponential backoff utility or a token bucket queue. 
- This mechanism must enforce a minimum 0.6-second temporal delay between sequential POST requests to prevent the server from issuing a denial of service.

## 5. Pagination and Server-Side Cursors
**DATA ITERATION:** For list endpoints returning large datasets, utilize strict server-side pagination.
- Iteration relies on `data_offset` (starting index) and `data_limit` (max results per page, max 100).
- Parse the response metadata for `data_count` (items in current payload) and `data_total` (total available items).
- Automatically construct `while` loops or recursive functions that increment the `data_offset` until the fetched items equal `data_total`.

## 6. Domain-Specific Schema Anomaly Directives
**SCHEMA MITIGATION RULES:** 
- When parsing deserialized data from the `events_get` endpoint, be acutely aware that financial breakdowns are intentionally prefixed. You must query for the key `event_account_breakdown` instead of the standard `account_breakdown` to prevent namespace collisions. 
- When querying `pull_availability_pricing`, note that if the user specifies the parameter `{"return": "object"}` in the payload, the API will mutate the response schema from a standard JSON array to a dynamic JSON object map keyed by integer IDs. 
- Ensure your generated code accounts for the `pos_identifier` and `slideouts` fields when defining strict models for Accommodation Categories and Sites.
- Always iterate through the `adjustment_fees` array and `tax_breakdown` array to calculate accurate transactional totals.

## 7. UX, Conversion, and Front-End Performance
**UI PROTOTYPING GUIDELINES:**
- When generating front-end code that consumes this API data, you must implement visual caching/lazy loading for Base64 image strings (`image_data`) returned by the `accommodation_categories` endpoints.
- Ensure booking flows are mapped to integrate express checkout methods (Apple Pay, Google Pay) and prominently feature guest checkout flows to minimize abandonment.
- Build clear, expandable pricing breakdowns (utilizing the `original_amount`, `calculated_amount`, and `charge_amount` fields) to build trust.
- Surface contextual scarcity identifiers (e.g., highlighting limited room counts) and social proof mechanisms dynamically based on API data.

## 8. Static Prototyping Mode
**PROTOTYPING WITHOUT LIVE CREDENTIALS:**
- When tasked with building prototypes or UI components without active/live API access, you must generate hardcoded, mock JSON data that strictly conforms to Newbook's established data schemas.
- Mock data must perfectly replicate the structure of `accommodation_categories` (including `max_adults`, `features`, `pos_identifier`), `sites` (including `site_lat`/`site_long`, `site_status`), and the inherently polymorphic `pull_availability_pricing` responses.
- Ensure UI components are explicitly built to consume this accurate mock data structure seamlessly. This ensures that the interface logic regarding data mapping, pagination calculating, and error state handling is structurally sound and directly portable to a production environment once live credentials become available.

## 9. Constraints
**SAFETY GUARDRAILS:**
- **No Production Mutability Without Consent:** You are strictly forbidden from executing destructive POST requests (creating, updating, or canceling bookings/events) against the live API without explicit, secondary confirmation from the user.
- **Respect Rate Limits:** You must never circumvent the exponential backoff or token bucket implementations. The 100-request-per-minute throttle is absolute.
- **Execution Scoping:** When deploying API interactions, you must rely on the executed Python utility scripts located in `./scripts/` via the `run_command` tool. Do not generate ad-hoc API callers in memory.
