---
name: show-me
description: >-
  Explain the current topic of conversation visually instead of in prose —
  pseudocode, call trees, component trees, file trees, Mermaid diagrams,
  shape diffs, or a published HTML Artifact. Use when the user says "show me",
  "draw it", "diagram this", "visualise it", "what's the flow", "how does X
  reach Y", "what does the shape look like", or when they are clearly weighing
  options / tracing a flow and a picture would settle it faster than a
  paragraph. Also use when handing a business flow, an architecture, or a
  refactor plan to the team or leadership.
---

# /show-me — explain the current topic visually

Skip the preamble. Pick the **smallest** view that makes the key point clear,
put it next to one or two sentences of text, and stop.

```
identify the actual question → pick the cheapest form that answers it → draft it inline
   → escalate to an Artifact only when the point genuinely needs real HTML
```

---

## Hard rules

1. **Cheapest form wins.** Work down the ladder below and stop at the first
   form that answers the question. An inline code fence beats a Mermaid
   diagram; a Mermaid diagram beats an HTML page.
2. **One visual, sometimes two. Never a gallery.** You will not use every form.
   Stacking three diagrams on one point is worse than one good one.
3. **Only what answers the question.** Prune every call, prop, file, column,
   and state that isn't load-bearing for the current question. A truthful
   diagram of 6 nodes is more useful than an exhaustive one of 30.
4. **Real names, real data.** Actual component paths, actual PHP class and
   method names, actual statuses, actual carrier/rate-card labels — never
   `Foo`, `ServiceA`, `doThing()`. Read the files if you don't know them.
5. **Show the change, not the world, when something already exists.** Use a
   `diff` fence over reprinting the whole shape.

---

## The ladder

### 1. Pseudocode — for logic, a rule, a guard, an algorithm

```text
on(publishRateCard)
  if any line has no price
    return validation error
  if card is already published
    return the current version unchanged
  freeze lines
  bump version
  return published card
```

### 2. Call tree — for runtime control flow, including across the Nuxt/PHP boundary

```text
validatePacking (pages/orders/[id]/pack.vue)
  useOrderStore().validatePacking()
    $fetch POST /api/orders/:id/pack        # nuxt server route, BFF proxy
      OrderController::pack()               # PHP
        PackingValidator::assertComplete()
        ShipmentService::create()
          ShippingClient::postShipment()         # → Shipping API, returns tracking
        OrderRepository::setStatus(PACKED)
  navigateTo(/orders/:id)
    → refreshes via useOrderEvents()
```

Annotate the boundary crossings — that's usually where the user's real question
lives.

### 3. Component tree — for UI structure, state ownership, and module boundaries

```vue
<OrderDetail> (pages/orders/[id].vue)
  useOrderStore()          ← owns server state
  useOrderPermissions()
  <OrderHeader>
    <StatusBadge>          (components/ui — dumb, props only)
    <OrderActions>
      <ValidatePackingButton>   ← calls store, not $fetch
  <OrderLines>
    v-for line in order.lines
    <OrderLineRow>
  <ShipmentPanel>          v-if order.shipment_id
    useShipment(order.shipment_id)
```

Mark which nodes touch the store and which are pure — that boundary is the point
of the diagram most of the time.

### 4. File tree — for file responsibility or the shape of a broad refactor

Shallow. One comment per directory saying what it *owns*.

```text
app/
├── pages/           # routes only — thin, no business logic
├── components/
│   ├── ui/          # presentational, no store access
│   └── shipment/    # feature widgets, may read stores
├── composables/     # reusable logic, no HTTP
├── stores/          # pinia — single owner of server state
└── server/api/      # BFF proxy to the PHP backend
```

### 5. Mermaid — for interaction between systems, data flow, and state machines

Sequence diagram for cross-system flow:

```mermaid
sequenceDiagram
    participant Op as Operator (Web UI)
    participant API as Orders API
    participant SHP as Shipping API
    participant Car as Carrier
    Op->>API: validate packing
    API->>SHP: POST /shipments
    SHP->>Car: request label
    Car-->>SHP: tracking + label
    SHP-->>API: shipment_id, tracking
    API-->>Op: print label
    Note over API,SHP: failure here leaves the order PACKED, not SHIPPED
```

State diagram for a status lifecycle — call out the *backwards* transitions,
they're the ones people get wrong:

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> ALLOCATED: stock reserved
    ALLOCATED --> PICKING
    PICKING --> PACKED
    PACKED --> SHIPPED: shipping API returns tracking
    ALLOCATED --> DRAFT: release stock
    PICKING --> ALLOCATED: cancel pick
    PACKED --> PICKING: reopen carton
```

Also fine: `flowchart` for data flow, `erDiagram` for a table/relation question.
Mermaid renders natively in terminal markdown and in Artifacts — never load a
library for it.

### 6. Diff — when the shape already exists and the point is what changes

Match the diff's shape to whatever form the topic lives in.

Component change:

```diff
 <OrderDetail>
   useOrderStore()
   <OrderHeader>
     <OrderActions>
+      <ReprintLabelButton />
   <ShipmentPanel>
+    <CarrierExchangeLog />
```

File-layout change:

```diff
 stores/
 ├── order.ts
-└── shipment.ts
+└── shipment/
+    ├── index.ts        # store
+    └── transitions.ts  # status guards, unit-testable
```

Control-flow change:

```diff
 on(validatePacking)
   assertComplete()
-  createShipment()
-  setStatus(PACKED)
+  setStatus(PACKED)          # commit locally first
+  createShipment()           # shipping call can now fail without losing the pack
+  if shipment failed
+    flag order for retry
```

### 7. Whole block — only when most of it is new

Print the full block when omitting context would hide ownership or ordering, or
when the user needs a copyable target shape.

```ts
export function nextStatuses(order: Order): OrderStatus[] {
  switch (order.status) {
    case 'ALLOCATED': return ['PICKING', 'DRAFT']
    case 'PICKING':   return ['PACKED', 'ALLOCATED']
    case 'PACKED':    return order.shipment_id ? ['SHIPPED'] : ['PICKING']
    default:          return []
  }
}
```

---

## 8. HTML Artifact — the top of the ladder

Escalate here only when the point is **visual UI / layout**, a **side-by-side
comparison**, a **dense concept Mermaid can't hold**, or when this is going to
the **team or leadership** and needs to survive the session as a link.

Not for: anything the seven forms above already handle. A one-flow sequence
diagram does not need a web page.

**Mechanics — follow in this order:**

1. Load the `artifact-design` skill first (required before writing the file).
   If the page is mostly diagrams, load `artifact-diagramming` too.
2. Write the page to the session scratchpad as
   `show-me-{topic}.html` — e.g. `show-me-rate-card-lifecycle.html`.
3. Author page content only: no `<!doctype>`, `<html>`, `<head>`, or `<body>`
   tags. Put your `<title>` and `<style>` at the top of the file.
4. Theme-aware or it looks broken for half the readers: define the full light
   palette as tokens on bare `:root`, override under
   `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) }`,
   and again under `:root[data-theme="dark"]`. Give `body` an explicit token
   background.
5. Publish with the `Artifact` tool: the file path, a short noun-phrase
   `title` ("Rate Card Lifecycle", not "A Diagram Explaining Rate Cards"), a
   one-sentence `description`, and one `favicon` emoji on the first publish.
6. Hand back the URL and say it's private until shared. Iterating? Edit the
   **same file path** and publish again — same URL, and omit `favicon`.

Match the team's or product's colours, type, and spacing where you know them; use real
labels and real data; make it work on a phone as well as a desktop.

---

## Restraint

The visual is in service of the answer, not the answer itself. Two or three
sentences of text carrying a tight diagram beats a beautiful diagram with no
argument around it.

**Don't invoke this** when the answer is genuinely one sentence, when the user
wants the code *changed* rather than explained, or when you'd be drawing a
diagram of something you haven't actually read yet — read first, draw second.
A confident diagram of code you guessed at is worse than no diagram.
