---
name: design-patterns
description: >-
  Guides the selection and application of classic design patterns under strict
  parsimony: prioritizes simpler language primitives, functions, and direct
  composition, applying patterns only when justified by a concrete variation
  axis. Loaded by software-designing and coding when a design or refactoring
  involves object structures, creation workflows, or behavioral interactions.
---

# Design Patterns

Governs when to reach for classic design patterns and when a simpler language primitive is enough.

---

## 1. The Parsimony Gate

Patterns solve specific structural tensions; applying one without a concrete variation axis adds indirection without value. Before introducing any pattern:

1. **Name the variation axis**: state in one sentence what change or extension is currently hard or error-prone. If none exists, reject the pattern.
2. **Exhaust language primitives first**: prefer functions, closures, plain records, modules, algebraic data types, or built-in protocols whenever they solve the tension cleanly.
3. **Refactor toward patterns**: start with direct code and introduce a pattern when structural tension appears in working code, not preemptively.

---

## 2. Pattern Reference Index

### Creational

| Pressure / Symptom | Candidate Pattern | Simpler Language Alternative |
| :--- | :--- | :--- |
| Callers need objects without coupling to concrete types | **Factory Method** | Pure factory function or direct constructor |
| Families of related products must vary together | **Abstract Factory** | Config record of factory functions or modules |
| Complex construction requires many steps or options | **Builder** | Options object or named arguments |
| Creating fresh instances duplicates expensive setup | **Prototype** | Shallow/deep clone function |
| One shared instance needed across the app | **Singleton** | Module-level constant or dependency injection |

### Structural

| Pressure / Symptom | Candidate Pattern | Simpler Language Alternative |
| :--- | :--- | :--- |
| Calling code and external service have incompatible interfaces | **Adapter** | Thin wrapper or mapping function |
| Orthogonal variation dimensions multiply classes | **Bridge** | Pass implementation callback or strategy |
| Clients must treat single items and trees uniformly | **Composite** | Recursive data structure or algebraic data type |
| Responsibilities must layer dynamically without subclass explosion | **Decorator** | Function composition or middleware pipeline |
| Complex subsystem needs a simple public entry point | **Facade** | Single module exposing high-level functions |
| Many fine-grained objects cause high memory use | **Flyweight** | Shared immutable lookup table or interning cache |
| Resource needs access control, lazy loading, caching, or logging | **Proxy** | Wrapper closure or language Proxy |

### Behavioral

| Pressure / Symptom | Candidate Pattern | Simpler Language Alternative |
| :--- | :--- | :--- |
| Request passes through a dynamic sequence of handlers | **Chain of Responsibility** | Array/pipeline of middleware functions |
| Operations must be queued, logged, delayed, or undone | **Command** | Closures or thunks (`() => void`) |
| Sequential traversal without exposing internal layout | **Iterator** | Built-in iterators or generators |
| Chaotic many-to-many coupling between collaborators | **Mediator** | Event emitter or coordinator function |
| Snapshot and restore state without breaking encapsulation | **Memento** | Immutable snapshots or serialized state |
| State changes notify multiple subscribers | **Observer** | Event emitter, signal, or callback list |
| Behavior changes across distinct internal states | **State** | Transition table or discriminated union |
| Interchangeable algorithms selected at runtime | **Strategy** | Higher-order function accepting a callback |
| Fixed algorithm skeleton with customizable steps | **Template Method** | Function accepting hook callbacks |
| New operations over a stable type hierarchy | **Visitor** | Pattern matching or dispatch table |

---

## 3. Rules When Applying a Pattern

1. **Keep interfaces deep**: the pattern must simplify callers, not force them to wire companion classes.
2. **Respect dependency direction**: pattern interfaces belong to the domain or consumer, never to infrastructure or vendor libraries (see [`software-designing`](../software-designing/SKILL.md)).
3. **Name intent, not only the pattern**: prefer domain names (`PaymentGateway`, `RouteOptimizer`) unless the pattern name clarifies the role.

---

## Success Validation

- [ ] The Parsimony Gate ran: a simpler language primitive was evaluated before choosing a pattern.
- [ ] A concrete variation axis justified the pattern.
- [ ] Caller interfaces stayed deep without leaking internal wiring.
- [ ] Dependency direction points toward business rules.
