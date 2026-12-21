# Curriculum: System Design (HLD) + Low-Level Design / Machine Coding (LLD)

**For:** a Python engineer with about 2 years of experience (AI engineer background, little formal design training) targeting SDE-2 / AI-engineer interviews in India.
**Time:** about 4–5 hours a week on design, over 20 weeks (Week 1 starts Mon 18 Jan 2027; Week 20 ends Sun 6 Jun 2027).
**Written:** 21 Dec 2026. How the links were checked on that date:
- Every URL returned HTTP 200 in an automated check.
- Hello Interview pages were also checked for the "Keep Reading" paywall marker.
- Individual YouTube videos were confirmed through YouTube's oEmbed endpoint.
- The key walkthroughs were opened and read to confirm the full text is visible.

Labels:
- **free**: the full page is readable without a login.
- **preview**: the page opens, but part of it is behind a paywall (Hello Interview Premium). It is still useful for the requirements and the first sections.
- Links that failed (403, paywalled, or an empty page) were dropped. Where no free walkthrough was found, the file says so.

**How to use this file:** go to **Part C** (the week-by-week plan) and do one row a week. Parts A and B are the reference material behind each row: drill details, concept explanations and deep-dive points.

**Two facts to remember**
1. **Python is not confirmed for machine-coding rounds** at Flipkart, Swiggy, PhonePe, Razorpay or Uber. Every code sample in the reports was Java, and Atlassian is the only company that officially lets you pick your language. **Ask the recruiter which languages are allowed when the round is scheduled.** If Python is allowed, use ABCs, type hints, dataclasses, enums and locks so the evaluator sees interfaces and concurrency awareness. (Sources: question bank §5 and interview dossier §15 in this folder.)
2. **What wins a machine-coding round**, in order: code that runs with a demo `main` (not showing a run was fatal at Zeta), clean layers (Groww penalised a single-file submission), Strategy and Factory used by name, custom exceptions, a concurrency follow-up, and a live extension. Spend the first 10–15 minutes on requirements.

---

# PART A: LLD / Machine coding

## A1. Foundations, in learning order (Weeks 1–3)

### A1.1 OOP in Python (Week 1)

| Concept | Plain explanation | What to be able to write |
|---|---|---|
| Classes and objects | A class is a blueprint; an object is one thing built from it. | `class Vehicle:` with `__init__`, attributes, methods |
| Encapsulation | Keep data private; change it only through methods. | `_balance` plus a `deposit()` method that validates |
| Interfaces via `abc` | An abstract base class says "every child must have these methods". Python's version of a Java interface. | `class PricingStrategy(ABC): @abstractmethod def price(self, hours: int) -> int: ...` |
| `typing.Protocol` | A "duck-typed" interface: any class with the right methods fits, no inheritance needed. | Know it exists; use ABC in interviews because evaluators read it as an interface. |
| Inheritance vs composition | Inheritance: "is-a" (Car is a Vehicle). Composition: "has-a" (ParkingLot has Floors). **Prefer composition**; inherit only for true is-a relationships. | ParkingLot holds a list of Floor objects and a PricingStrategy object |
| `@dataclass` | Auto-writes `__init__`, `__repr__` and `__eq__` for data-holding classes. Use it for entities. | `@dataclass class Ticket: id: str; vehicle: Vehicle; entry_time: datetime` |
| `Enum` | A fixed set of named values. Use it for states and types. | `class SlotType(Enum): BIKE = 1; CAR = 2; TRUCK = 3` |
| Type hints | Labels for argument and return types. They make Python look "designed" to a Java-minded evaluator. | `def park(self, v: Vehicle) -> Ticket:`, `dict[str, Account]`, `Optional[Slot]` |
| Custom exceptions | Your own error classes give clear failures instead of crashes. | `class SlotNotAvailableError(Exception): ...` |

**Read:** Python docs [abc](https://docs.python.org/3/library/abc.html) · [dataclasses](https://docs.python.org/3/library/dataclasses.html) · [enum](https://docs.python.org/3/library/enum.html) · [typing / Protocol](https://docs.python.org/3/library/typing.html#typing.Protocol) · Real Python [Inheritance and Composition](https://realpython.com/inheritance-composition-python/) (free) · Hello Interview [OOP concepts](https://www.hellointerview.com/learn/low-level-design/in-a-hurry/oop-concepts) (free).

### A1.2 SOLID with tiny Python examples (Week 2)

| Letter | Rule in one line | Tiny Python example |
|---|---|---|
| **S** Single responsibility | One class, one reason to change. | `Ticket` holds data; `FeeCalculator` computes the fee; `TicketPrinter` prints. Not one god-class. |
| **O** Open/closed | Add new behaviour by adding a class, not by editing old ones. | New split type = new `PercentSplit(SplitStrategy)` class; no `if split_type == ...` chain edited. |
| **L** Liskov substitution | A child must work anywhere the parent works. | If `Bird.fly()` exists, `Penguin(Bird)` breaks it, so split into `FlyingBird`. |
| **I** Interface segregation | Many small interfaces beat one fat one. | `Printable` and `Scannable` ABCs, not one `Machine` with 10 methods. |
| **D** Dependency inversion | Depend on abstractions; pass them in. | `ParkingLot(pricing: PricingStrategy)`, not `self.pricing = HourlyPricing()` inside. |

**Read/watch:** Real Python [SOLID principles in Python](https://realpython.com/solid-principles-python/) (free) · Hello Interview [Design principles](https://www.hellointerview.com/learn/low-level-design/in-a-hurry/design-principles) (free) · Devaraj Umapathi [LLD playlist](https://www.youtube.com/playlist?list=PLXfjUp_bHCkwyRkEVmH5Z-qiYWjexrC6t) (Tamil, 19 videos, **code is Java**: watch for the ideas, then write the code in Python).

### A1.3 Design patterns that actually appear in machine coding (Week 2)

★ = top 5. Learn these first and say the name out loud in the interview ("I'll use Strategy here so a new pricing rule is one new class").

| Pattern | One-line idea | Where it shows up in drills | Link (free) |
|---|---|---|---|
| ★ **Strategy** | Swap an algorithm behind an interface. | Pricing, slot allocation, split type, eviction policy, driver matching, rate-limit algorithm, LLM routing | [refactoring.guru](https://refactoring.guru/design-patterns/strategy) |
| ★ **Factory** | One place decides which class to create. | `VehicleFactory.create("car")`, `LimiterFactory`, `SplitFactory` | [refactoring.guru](https://refactoring.guru/design-patterns/factory-method) |
| ★ **Observer** | When something changes, notify the subscribers. | Price alerts, order-status notifications, pub-sub, booking confirmation | [refactoring.guru](https://refactoring.guru/design-patterns/observer) |
| ★ **State** | An object behaves differently in each state; each state is a class or an enum with allowed transitions. | Order lifecycle, ride lifecycle, vending machine, circuit breaker (CLOSED/OPEN/HALF_OPEN) | [refactoring.guru](https://refactoring.guru/design-patterns/state) |
| ★ **Singleton** | Only one instance exists. | ParkingLot, in-memory DB, config. **Know it but use it sparingly**: creating one instance in `main` and passing it in is easier to test, and saying this earns credit. | [refactoring.guru](https://refactoring.guru/design-patterns/singleton) |
| Builder | Build a complex object step by step. | Building a query in the mini SQL DB, a pizza or menu-item order | [refactoring.guru](https://refactoring.guru/design-patterns/builder) |
| Decorator | Wrap an object to add behaviour without changing it. | Add logging, retry or caching around a service; add-ons on a coffee order | [refactoring.guru](https://refactoring.guru/design-patterns/decorator) |
| Command | Turn an action into an object (enables undo and queues). | Splitwise input commands, file-system shell commands, text editor undo, task queue | [refactoring.guru](https://refactoring.guru/design-patterns/command) |
| Chain of Responsibility | Pass a request along handlers until one handles it. | Logger levels, request validation, LLM gateway fallback chain, ATM cash dispensing | [refactoring.guru](https://refactoring.guru/design-patterns/chain-of-responsibility) |
| Composite (bonus) | Treat a tree of items like one item. | File system (Directory holds Files and Directories) | [refactoring.guru](https://refactoring.guru/design-patterns/composite) |

Python versions of every pattern: [refactoring.guru/design-patterns/python](https://refactoring.guru/design-patterns/python) (free). Overview page: Hello Interview [LLD patterns](https://www.hellointerview.com/learn/low-level-design/in-a-hurry/patterns) (free).

### A1.4 Concurrency in Python for LLD follow-ups (Week 3)

Almost every Indian machine-coding review asks "what if two users do this at the same time?" (reported at Flipkart, PhonePe, Swiggy and Uber).

| Tool | Plain explanation | Use it for |
|---|---|---|
| **GIL** | In standard CPython only one thread runs Python code at a time. **The GIL does NOT make your code thread-safe**: `self.balance -= amt` is read-then-write, and a thread switch can happen in between. You still need locks. Threads help with I/O waits (network, disk), not CPU-heavy work. Python 3.13 added an optional "free-threaded" build without the GIL, and 3.14 made it officially supported but still optional ([PEP 779](https://peps.python.org/pep-0779/), [docs](https://docs.python.org/3/howto/free-threading-python.html)); one sentence on this is enough in an interview. | The "why do you need a lock in Python?" question |
| `threading.Lock` | Only one thread inside the `with lock:` block at a time. | Assigning a parking slot, debiting a wallet, booking a seat |
| `threading.RLock` | A lock the same thread can take again (re-entrant). | A locked method calls another locked method of the same object |
| `threading.Condition` | Threads wait until someone signals "the thing you want is ready". | Hand-written bounded buffer, a worker waiting for tasks |
| `queue.Queue` | A thread-safe FIFO with blocking `get()`; the easiest producer/consumer tool. | Task scheduler workers, pub-sub, async logger |
| `concurrent.futures.ThreadPoolExecutor` | A ready-made pool of worker threads; submit tasks, get futures. | Parallel calls to LLM providers, worker pool in the scheduler |
| **Optimistic locking** | Don't lock; store a `version` number. On update, check "version is still 5"; if not, someone else changed it, so retry or fail. Good when conflicts are rare. | Seat booking, wallet balance in a DB (`UPDATE ... WHERE id=? AND version=?`) |
| Pessimistic locking | Lock first, then change (`SELECT ... FOR UPDATE` or `threading.Lock`). Good when conflicts are common. | Hot seats in a flash sale |
| Fine-grained locks | One lock per object (per seat, per account) instead of one global lock; more parallelism. **Always acquire two locks in a fixed order** (for example by account id) to avoid deadlock. | Wallet transfer between two accounts |

**Read:** Real Python [Intro to threading](https://realpython.com/intro-to-python-threading/) (free; covers race conditions, Lock, producer-consumer with Queue) · [What is the GIL](https://realpython.com/python-gil/) (free) · Python docs [threading](https://docs.python.org/3/library/threading.html) · [queue](https://docs.python.org/3/library/queue.html) · [concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html) · Martin Fowler [Optimistic Offline Lock](https://martinfowler.com/eaaCatalog/optimisticOfflineLock.html) · Hello Interview [LLD concurrency intro](https://www.hellointerview.com/learn/low-level-design/concurrency/intro) (free; the next three concurrency pages are preview only).

### A1.5 Project structure for a 90-minute round (Week 3)

Use this every time, so it becomes muscle memory:

```
parking_lot/
  models.py        # @dataclass entities + Enums (Vehicle, Slot, Ticket, SlotType)
  strategies.py    # ABC + implementations (PricingStrategy, HourlyPricing, AllocationStrategy)
  repositories.py  # in-memory storage: dicts behind a small class (TicketRepo.save/get)
  services.py      # business logic (ParkingService.park / unpark), holds locks
  exceptions.py    # SlotNotAvailableError, InvalidTicketError
  main.py          # demo driver: runs the full happy path + 2 edge cases, prints output
  test_service.py  # 3–5 pytest tests (or asserts in main if short on time)
```

A single folder of files is fine; nested packages waste time. Repositories with dicts let you say "swap this for Postgres later". Tests: the [pytest getting started](https://docs.pytest.org/en/stable/getting-started.html) page is enough.

### A1.6 How to run the 90 minutes

| Minute | Do this |
|---|---|
| 0–10 | **Clarify.** Read the problem aloud. Ask: which features are must-have and which are optional? Scale? In memory or DB? Command-line input or method calls? Concurrency expected? Write the must-have list as comments at the top of `main.py`. |
| 10–20 | **Sketch.** List entities (nouns become classes), actions (verbs become service methods), variation points (become Strategy ABCs) and states (become Enums). Tell the interviewer the plan in 60 seconds. |
| 20–65 | **Code the happy path first**: models, then one strategy, then the service, then `main.py`. Run it often. |
| 65–75 | **Edge cases.** Custom exceptions, invalid input, empty or full conditions. |
| 75–85 | **Concurrency + extras.** Add a lock around shared state; add one optional feature. |
| 85–90 | **Demo.** Run `main.py`, show the output, and list "what I'd add next". |
| Review (30 min) | Explain: why these classes, where you'd add feature X (point to the exact new class), where the race condition is and how the lock fixes it. |

Hello Interview's [LLD delivery framework](https://www.hellointerview.com/learn/low-level-design/in-a-hurry/delivery) (free) teaches the same flow. Free full worked examples with video: [Elevator](https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/elevator) ([video](https://www.youtube.com/watch?v=fODT0ldeBiU)), [Connect Four](https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/connect-four) ([video](https://www.youtube.com/watch?v=9UI4ikKP3Ws)), [Amazon Locker](https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/amazon-locker) ([video](https://www.youtube.com/watch?v=s6nGkoGJhXk)).

**Self-scoring rubric** (from question bank §5): runs end-to-end 30% · extensibility 20% · entity modelling 15% · edge cases 10% · concurrency 10% · readability 10% · tests 5%. "Hire" bar for extensibility: a new strategy or type is under 10 lines and touches no existing class.

---

## A2. The 14 drills (one a week, Weeks 3–16)

**How to do each drill**
1. Set a 90-min timer and build it from the requirements below without looking at any solution.
2. Then spend 30 min comparing with the reference and writing down 3 things you missed.
3. Answer the concurrency and extension follow-ups out loud (record yourself).

**Main reference repo:** [ashishps1/awesome-low-level-design](https://github.com/ashishps1/awesome-low-level-design) (about 28.6k stars, updated Dec 2026). It has Python solutions under `solutions/python/`. Treat them as one reasonable answer, not the answer. **Practice problem statements:** [workat.tech machine-coding practice](https://workat.tech/machine-coding/practice) (free; written in the Indian machine-coding style).

### Drill 1: Parking lot (Week 3)
- **Typical ask (India):** multi-floor lot; slot types for bike, car and truck (Razorpay asked SUV vs hatchback); park returns a ticket; unpark computes the fee; show free slots per floor and type.
- **Core classes:** `ParkingLot`, `Floor`, `Slot`, `Vehicle` (+ `VehicleType` enum), `Ticket`, `ParkingService`, `TicketRepository`.
- **Patterns:** Strategy (slot allocation: nearest first; pricing: hourly or flat), Factory (vehicle creation), Singleton (lot; mention it, pass one instance).
- **Concurrency follow-up:** two cars grab the same slot at once. Lock per floor or per slot type around "find + mark occupied", and explain why a global lock is simpler but slower.
- **Extensions:** EV charging slots; a new vehicle type; multiple entry gates (now concurrency is real); reservation in advance; a different weekend price.
- **Links:** [workat.tech problem](https://workat.tech/machine-coding/practice/design-parking-lot-qm6hwq4wkhp8) · [Python reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/parkinglot).

### Drill 2: Splitwise / expense sharing (Week 4)
- **Typical ask:** users and groups; add an expense split EQUAL, EXACT or PERCENT; show balances per user; often driven by text commands (`EXPENSE u1 1000 4 u1 u2 u3 u4 EQUAL`); Swiggy gave 2 hours for SDE-2.
- **Core classes:** `User`, `Group`, `Expense`, `Split` (ABC) → `EqualSplit` / `ExactSplit` / `PercentSplit`, `BalanceSheet` (`dict[user][user] -> amount`), `ExpenseService`, `CommandParser`.
- **Patterns:** Strategy or polymorphism (split types), Factory (`SplitFactory.create(type)`), Command (each input line is a command).
- **Concurrency follow-up:** two expenses update the same balance pair at once; lock on the balance sheet, or one lock per group.
- **Extensions:** **simplify debts** (min cash flow: put net balances in two heaps of creditors and debtors and settle greedily); expense history; rounding (100/3); a new split type, which should be one new class.
- **Links:** [workat.tech problem](https://workat.tech/machine-coding/practice/splitwise-problem-0kp2yneec2q2) · [Python reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/splitwise).

### Drill 3: Snake & Ladder (Week 5)
- **Typical ask:** configurable board size, snakes and ladders read from input; N players take turns; a dice roll moves the player; first to the last cell wins.
- **Core classes:** `Board`, `Snake` / `Ladder` (or a single `Jump` with start and end), `Player`, `Dice` (ABC; `NormalDice`, `CrookedDice`), `Game` (turn queue via `collections.deque`).
- **Patterns:** Strategy (dice type, win rule), Factory (board from config).
- **Concurrency follow-up:** usually "run many games in parallel"; each `Game` owns its state, so there is no shared state, and you should say that clearly.
- **Extensions:** multiple dice; extra turn on a 6, three 6s cancel the turn; a snake head on a ladder start (validation); keep playing until one player is left.
- **Links:** [workat.tech problem](https://workat.tech/machine-coding/practice/snake-and-ladder-problem-zgtac9lxwntg) · [Python reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/snakeandladdergame). Warm-up if you have time: [Tic-tac-toe](https://workat.tech/machine-coding/practice/design-tic-tac-toe-smyfi9x064ry) (O(1) win check with row, column and diagonal counters).

### Drill 4: LRU / LFU cache with pluggable eviction (Week 6)
- **Typical ask:** `get(key)` and `put(key, value)` in O(1); fixed capacity; eviction policy swappable (LRU, LFU, FIFO). PhonePe asked a multilevel cache with LFU; Microsoft asked pluggable eviction; Zomato asked LFU/LRU.
- **Core classes:** `Cache[K, V]` (holds `Storage` + `EvictionPolicy`), `EvictionPolicy` (ABC: `key_accessed`, `key_added`, `evict_key`), `LRUPolicy` (doubly linked list + dict, or `OrderedDict`), `LFUPolicy` (key→freq, freq→ordered keys, min_freq), `DictStorage`.
- **Patterns:** Strategy (eviction), generics via `TypeVar`/`Generic`, Factory (policy by name).
- **Concurrency follow-up:** make `get` and `put` thread-safe with one `Lock` (a `get` also changes LRU order, so it is a write too). Bonus: mention striped locks (N shards, each with its own lock).
- **Extensions:** TTL per key; multi-level cache (L1 small and fast, L2 bigger; read-through and write-through); hit/miss stats; write your own linked list (interviewers may forbid `OrderedDict`).
- **Links:** [Python reference (LRU only)](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/lrucache). Also solve LeetCode 146 (LRU) and 460 (LFU) as DSA practice. No free LFU reference was found, so design it yourself.

### Drill 5: In-memory key-value store / mini SQL DB with indexes (Week 7)
- **Typical ask (Razorpay's most-reported MC; workat.tech SDE II/III):** create a table with typed columns; insert, update, delete; select with `WHERE col = value`; add a secondary index so filtered reads are fast. KV variant: `put`/`get`/`delete`, search by attribute value, type checking per attribute.
- **Core classes:** `Database`, `Table`, `Column` (name, type enum, constraints), `Row` (dict), `Index` (`dict[value] -> set[row_id]`), `QueryEngine` / `Filter`.
- **Patterns:** Builder (query), Strategy (filter or comparison operators), Factory (column type validators).
- **Concurrency follow-up:** concurrent writes to the same row → per-table lock, or a readers-writer idea (many readers, one writer); explain the "update the index and the row together" atomicity.
- **Extensions (expect one added mid-round):** a unique constraint; `ORDER BY`; range queries (a sorted index via `bisect`); simple transactions (`BEGIN`/`COMMIT`/`ROLLBACK` using a change log).
- **Links:** [workat.tech key-value store problem](https://workat.tech/machine-coding/practice/design-key-value-store-6gz6cq124k65). No Python reference solution exists, so this drill builds design skill.

### Drill 6: Food ordering (Week 8)
- **Typical ask (Flipkart MC):** restaurants with menus, serviceable areas and capacity; customer places an order; the system picks a restaurant by a strategy (lowest price, highest rating); order status flows; rating updates the restaurant's average.
- **Core classes:** `Restaurant`, `MenuItem`, `Order`, `OrderStatus` enum, `Customer`, `RestaurantSelectionStrategy` (ABC), `OrderService`, `RatingService`.
- **Patterns:** Strategy (restaurant selection), State (order: PLACED → ACCEPTED → PREPARING → OUT_FOR_DELIVERY → DELIVERED / CANCELLED), Observer (notify the customer on status change).
- **Concurrency follow-up:** a restaurant has capacity 5 and two orders arrive for the last slot; lock per restaurant around "check capacity + reserve".
- **Extensions:** a discount or coupon engine (Strategy again); filter and sort chains (rating > 4, veg only); split one cart across restaurants; cancel with a refund.
- **Links:** [Python reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/fooddeliveryservice).

### Drill 7: BookMyShow (movie booking with seat locking) (Week 9)
- **Typical ask (Amazon SDE-2, Flipkart):** cities → theatres → screens → shows; seats with types and prices; the user selects seats, they are **held for N minutes**, then payment confirms or the hold expires.
- **Core classes:** `Movie`, `Theatre`, `Screen`, `Show`, `Seat`, `SeatStatus` enum (AVAILABLE / HELD / BOOKED), `Booking`, `SeatLockProvider` (holds `seat_id -> (user, expiry)`), `BookingService`, `PaymentService` (stub).
- **Patterns:** Strategy (pricing, payment method), State (booking status), Observer (notify on confirmation), Singleton (lock provider).
- **Concurrency follow-up (the main point of this drill):** two users click the same seat. Lock per show, check all requested seats are AVAILABLE, mark HELD with an expiry, release the lock. Expired holds are released lazily on next check or by a cleanup thread. Explain the optimistic alternative (a version number on the seat).
- **Extensions:** hold timeout; partial failure (one seat of three taken → all or nothing); cancellation and refund; a new seat type; offers.
- **Links:** [Python reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/movieticketbookingsystem) · Hello Interview [BookMyShow LLD](https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/bookmyshow) (preview).

### Drill 8: Cab booking / ride sharing (Week 10)
- **Typical ask (Swiggy SDE-2, Flipkart, Meesho carpool):** riders request a ride from A to B; match the nearest available driver; ride states; the fare is computed by distance, time and type; ratings.
- **Core classes:** `Rider`, `Driver` (location, status), `Location`, `Ride`, `RideStatus` enum, `MatchingStrategy` (ABC; `NearestDriver`), `FareStrategy`, `RideService`.
- **Patterns:** Strategy (matching, fare/surge), State (ride: REQUESTED → ACCEPTED → STARTED → COMPLETED / CANCELLED), Observer (driver location updates, notifications).
- **Concurrency follow-up:** two ride requests match the same driver at once; atomically flip the driver AVAILABLE → BUSY under a per-driver lock (or compare-and-set), and on failure try the next driver.
- **Extensions:** surge pricing; ride types (auto, mini, sedan); a shared ride with multiple riders; driver cancellation and re-match; "find drivers within 2 km" (mention grid or geohash bucketing).
- **Links:** [Python reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/ridesharingservice).

### Drill 9: Digital wallet (idempotent transfer) (Week 11)
- **Typical ask (Flipkart 90 min + 30 min review; PhonePe tags LeetCode 2043):** create a wallet; top up; transfer A → B; transaction history; offers or cashback.
- **Core classes:** `User`, `Wallet` / `Account` (balance as **integer paise, never float**), `Transaction` (id, from, to, amount, status, `idempotency_key`), `TransactionStatus` enum, `WalletService`, `TransactionRepository`.
- **Patterns:** Strategy (offers or cashback rules), Command (each transaction), Observer (notify on credit).
- **Concurrency follow-up:** simultaneous transfers from the same wallet → per-account locks, **acquired in sorted account-id order** to avoid deadlock (A→B and B→A at once). Check balance and debit inside the lock.
- **Idempotency follow-up:** the client retries after a timeout, so the same `idempotency_key` must return the first result and not debit twice. Store `key -> transaction` and check it before doing any work. Read the Stripe post below.
- **Extensions:** reversal or refund; daily limits; the statement sorted by time or amount; failed transaction states.
- **Links:** [Python reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/digitalwalletservice) · Stripe [Designing robust APIs with idempotency](https://stripe.com/blog/idempotency) (free).

### Drill 10: Rate limiter, thread-safe (Week 12)
- **Typical ask (Atlassian, Swiggy bar-raiser; a possible new Atlassian screen: code a single-client limiter in 20–25 min, then design it for many clients):** `allow(client_id) -> bool`; configurable limits per client; algorithm swappable.
- **Core classes:** `RateLimiter` (facade), `RateLimitAlgorithm` (ABC), `TokenBucket` (capacity, refill rate, tokens, last_refill), `SlidingWindowLog` (deque of timestamps), `SlidingWindowCounter`, `FixedWindow`, `LimiterFactory`, `RuleConfig`.
- **How the two main algorithms work:**
  - Token bucket: refill `tokens = min(cap, tokens + elapsed * rate)`, then allow if `tokens >= 1` and subtract 1. It allows short bursts.
  - Sliding window log: drop timestamps older than the window, then allow if `len < limit`. Exact, but uses more memory.
- **Patterns:** Strategy, Factory, Singleton (registry of limiters).
- **Concurrency follow-up:** two threads read `tokens = 1` and both pass. Fix with one lock per client bucket (a dict of locks, created safely under a global lock). Inject a clock to test timing.
- **Extensions:** per-endpoint rules; memory growth (evict idle clients); distributed version (Redis + Lua, which is Week 10 HLD).
- **Links:** Hello Interview [Rate limiter LLD](https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/rate-limiter) (preview; requirements and class design are visible). No Python reference solution in the repo; write your own.

### Drill 11: In-memory file system with wildcard paths (Week 13)
- **Typical ask (Uber, 3 posts; LeetCode 1166 / 588):** `mkdir -p`, `ls`, `cd`, `pwd`, create, read and write a file, delete; **paths with wildcards** like `/a/*/c` or `/logs/*.txt`.
- **Core classes:** `Node` (ABC: name, parent), `File(Node)` (content), `Directory(Node)` (`children: dict[str, Node]`), `FileSystem` (root, cwd, `resolve(path)`), `PathParser`, `Command` objects for the shell version.
- **Patterns:** Composite (Directory contains Nodes), Command (shell commands), Strategy (wildcard matcher: `fnmatch` or your own `*` / `?` matching).
- **Wildcard idea:** split the path by `/`, then DFS level by level; at each segment, if it has `*`, match every child name with `fnmatch.fnmatch(name, pattern)`, otherwise do a dict lookup. Results are a list of matching nodes.
- **Concurrency follow-up:** two threads `mkdir` the same path, or write to a file one is reading → a per-directory lock (lock-coupling down the tree), or one global RWLock for simplicity. Juspay asked a thread-safe tree-locking problem, so this is real.
- **Extensions:** `mv` and `cp`; file size and `du`; permissions; `find` by name pattern; `..` and `.` handling.
- **Links:** refactoring.guru [Composite](https://refactoring.guru/design-patterns/composite). Hello Interview [File system LLD](https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/file-system) (preview). No Python reference solution.

### Drill 12: Task scheduler with worker threads (Week 14)
- **Typical ask (Uber, CRED, Flipkart):** submit a task to run now, at time T, or every N seconds; a pool of K workers executes tasks; retry on failure; cancel a task.
- **Core classes:** `Task` (id, callable, run_at, interval, retries, status), `TaskStatus` enum, `Scheduler` (a min-heap by `run_at` + `threading.Condition`), `WorkerPool` (K threads reading from a `queue.Queue`, or `ThreadPoolExecutor`), `RetryPolicy` (Strategy: fixed or exponential backoff).
- **How it works:** the scheduler thread sleeps on `condition.wait(timeout=next_run_at - now)`. When woken (by time or by a new earlier task), it pops due tasks and puts them on the work queue. Workers run them; recurring tasks are re-pushed with `run_at += interval`.
- **Patterns:** Command (task), Strategy (retry policy), Observer (on-complete callbacks).
- **Concurrency follow-up (this whole drill is concurrency):** the heap is shared, so it is guarded by the Condition's lock; graceful shutdown (sentinel `None` per worker); a task that hangs (timeout); never run the same task twice (status check under the lock).
- **Extensions:** priorities; task dependencies (A after B, a topological order); a max-concurrency limit per task type; persistence (how you'd store tasks in a DB).
- **Links:** Python docs [queue](https://docs.python.org/3/library/queue.html) · [threading (Condition)](https://docs.python.org/3/library/threading.html) · [concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html). No Python reference solution (the repo's `taskmanagementsystem` is a task-tracker app with assignees and due dates, not a scheduler with worker threads).

### Drill 13: LLM gateway with routing and fallback (Week 15), your AI-engineer edge
- **Typical ask (AI startups, AI-engineer roles; also listed as an HLD prompt):** one `complete(request)` API in front of several LLM providers; route by rule (cheapest, fastest, model name, tenant); if a provider fails or times out, fall back to the next; track cost and tokens per tenant; per-tenant rate limit.
- **Core classes:** `LLMProvider` (ABC: `complete(prompt, params) -> Response`), `OpenAIProvider` / `AnthropicProvider` / `MockProvider` (use mocks in the interview), `RoutingStrategy` (ABC; `CostBased`, `LatencyBased`, `RoundRobin`), `FallbackChain`, `RateLimiter` (reuse Drill 10), `UsageTracker`, `Cache` (exact-match; semantic cache as an extension), `Gateway`.
- **Patterns:** Strategy (routing), Chain of Responsibility (fallback), Decorator (wrap a provider with retry, timeout, logging or caching), Factory (provider from config), Observer (usage events).
- **Concurrency follow-up:** the usage counters are updated by many request threads, so lock or use per-tenant counters; make parallel "hedged" requests to two providers with `ThreadPoolExecutor` and take the first result.
- **Extensions:** a circuit breaker per provider (Drill 14); streaming responses; PII redaction before sending; a budget cap per tenant; semantic cache (embed the prompt, then nearest-neighbour lookup).
- **Links (concept only):** LiteLLM [routing docs](https://docs.litellm.ai/docs/routing) show real routing strategies and fallbacks. No reference solution; this drill is your portfolio talking point.

### Drill 14: Circuit breaker (Week 16)
- **Typical ask (Uber: "trips on request count"):** wrap calls to a flaky service; after N failures (or X% of the last M calls) go OPEN and fail fast; after a cool-down go HALF_OPEN and let a few trial calls through; success → CLOSED, failure → OPEN.
- **Core classes:** `CircuitBreaker` (state, counters, `call(fn, *args)`), `CircuitState` enum, `TripPolicy` (Strategy: consecutive failures, failure-rate window), `Clock` (inject for tests), `CircuitOpenError`.
- **Patterns:** State (CLOSED / OPEN / HALF_OPEN with legal transitions), Strategy (trip policy), Decorator (`@circuit_breaker` on a function), Proxy idea.
- **Concurrency follow-up:** many threads call at once; counters and state changes must be under a lock; in HALF_OPEN allow only K trial calls (a counter under the lock), not everyone.
- **Extensions:** a sliding-window failure rate; per-endpoint breakers; metrics and events on state change (Observer); combine with retry and backoff (and explain why retries without a breaker can overload a struggling service).
- **Links:** Martin Fowler [CircuitBreaker](https://martinfowler.com/bliki/CircuitBreaker.html) (free, includes the state diagram). No Python reference solution.

**Bonus drills if you finish early** (all free): [Elevator, Hello Interview](https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/elevator) (Groww asked multi-building) · [Vending machine (Python reference)](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/vendingmachine) (Swiggy, Microsoft) · [Pub-sub (Python reference)](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/pubsubsystem) + [workat.tech distributed queue](https://workat.tech/machine-coding/practice/design-distributed-queue-cuudq0sk0v14) · [Logger (Python reference)](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/loggingframework) (PhonePe) · [Trello (workat.tech)](https://workat.tech/machine-coding/practice/trello-problem-t0nwwqt61buz).

---

# PART B: HLD (high-level system design)

## B1. Fundamentals, in learning order

**MUST** = must-know for SDE-2 in India (asked directly or needed in almost every prompt). **Good** = know the idea and when to use it. The "When" column says which week teaches it (Part C). Fundamentals are taught alongside the prompt that needs them, not all at once.

| # | Concept | One-line plain explanation | Level | When |
|---|---|---|---|---|
| 1 | Client-server | Clients (app, browser) send requests; servers do the work and reply. | MUST | Wk 7 |
| 2 | DNS | The internet's phone book: turns `swiggy.com` into an IP address. | Good | Wk 7 |
| 3 | HTTP / REST | Requests with verbs (GET, POST, PUT, DELETE) on resources (`/orders/42`); stateless; status codes. | MUST | Wk 7 |
| 4 | gRPC | Fast, typed service-to-service calls (protobuf over HTTP/2); good inside the backend. | Good | Wk 7 |
| 5 | WebSockets | A long-lived two-way connection, so the server can push anytime (chat, live tracking). | MUST | Wk 7, 13, 16 |
| 6 | SSE (server-sent events) | A one-way server→client stream over HTTP (live scores, **LLM token streaming**). | Good | Wk 7, 18 |
| 7 | Latency numbers + back-of-envelope | Memory ≈ 100 ns, SSD read ≈ 100 µs, same-datacentre round trip ≈ 0.5 ms, cross-continent ≈ 150 ms. 1 day ≈ 86,400 s ≈ 10⁵ s, so 1 M requests/day ≈ 12 QPS. Estimate QPS, storage and bandwidth in 3 minutes. | MUST | Wk 7 |
| 8 | Load balancer | Spreads requests across many servers (round robin, least connections); does health checks. | MUST | Wk 7 |
| 9 | Vertical vs horizontal scaling | Vertical = a bigger machine (simple, has a ceiling). Horizontal = more machines (needs stateless services + an LB). | MUST | Wk 7 |
| 10 | Stateless services | Servers keep no user data in memory between requests (sessions go to Redis or the DB), so any server can serve anyone. | MUST | Wk 7 |
| 11 | Caching | Keep hot data in fast memory (Redis). **Cache-aside**: read the cache → on a miss read the DB → fill the cache. **Write-through**: write the cache and the DB together. **Eviction**: LRU/LFU + TTL. Problems to name: stale data, thundering herd, hot keys. | MUST | Wk 8 |
| 12 | CDN | Copies of static files (images, video, JS) on servers near users. | Good | Wk 8 |
| 13 | SQL vs NoSQL | SQL (Postgres, MySQL): relations, transactions, joins; the default for money and orders. NoSQL (DynamoDB, Cassandra, MongoDB): huge scale, simple key lookups, flexible schema; good for chat messages and feeds. Pick by access pattern, not hype. | MUST | Wk 8 |
| 14 | Indexes | A sorted lookup structure (B-tree) so queries skip full scans. Reads get faster, **writes get slower** (the index must be updated too); this "why do writes cost more" question is asked. | MUST | Wk 8 |
| 15 | Replication (leader–follower) | One leader takes writes and copies them to followers that serve reads. Gains: read scale + failover. Cost: **replication lag** (followers can be slightly stale). | MUST | Wk 8 |
| 16 | Sharding / partitioning | Split data across machines by a **partition key** (user_id, city). Bad keys cause hot shards. | MUST | Wk 8 |
| 17 | Consistent hashing | Put servers and keys on a ring so adding or removing a server moves only a small share of keys. Used by caches and Cassandra/Dynamo. | MUST | Wk 8, 20 |
| 18 | CAP + consistency models | During a network partition you choose consistency (refuse or serve correct data) or availability (serve possibly stale data). Strong vs eventual vs read-your-writes consistency. Payments and seat booking → strong; likes and feeds → eventual. | MUST | Wk 8 |
| 19 | Message queues and Kafka | Producers write events; consumers process them later (decoupling, absorbing spikes). Kafka: topics split into **partitions** (order is guaranteed only within a partition, so choose the key carefully); **consumer groups** (each partition is read by one consumer in the group, so scale = number of partitions); **at-least-once** delivery (duplicates possible, so consumers must be idempotent); **DLQ** (dead-letter queue) for messages that keep failing. Consumer lag is a common Indian follow-up. | MUST | Wk 11 |
| 20 | Idempotency keys | The client sends a unique key with a request; the server stores key → result, so retries don't double-charge or double-book. | MUST | Wk 11, 15 |
| 21 | Rate limiting | Cap requests per user or IP per time window (token bucket, sliding window), usually at the API gateway, with the state in Redis. | MUST | Wk 10 |
| 22 | Distributed locks | A lock shared across many servers (Redis `SET key val NX PX ttl`, or ZooKeeper). Needs a TTL (the holder may crash) and a **fencing token** (a slow holder may wake up after its lock expired). | Good (MUST for booking/flash-sale prompts) | Wk 12 |
| 23 | Unique ID generation | IDs across many servers without collisions: UUID (random, unordered), DB ranges per server, or **Snowflake** (timestamp + machine id + sequence; roughly time-sorted). | MUST | Wk 9 |
| 24 | Blob storage | Big files (images, video, documents) go in object storage (S3-like); the DB stores only the URL and metadata. Clients upload directly with pre-signed URLs. | Good | Wk 16 |
| 25 | Search: inverted index / Elasticsearch | Map each word → list of documents containing it (like a book index); Elasticsearch adds ranking, fuzzy match and filters. Kept in sync from the main DB via events (CDC). | Good | Wk 19 |
| 26 | Geo-indexing: geohash / quad-tree | Turn lat/long into a string prefix (geohash) or a tree of map squares (quad-tree) so "drivers within 2 km" is a fast lookup. Redis has GEO commands. | Good (MUST for food delivery / Uber) | Wk 13 |
| 27 | Observability | **Logs** (what happened), **metrics** (counts, latency p50/p99, error rate), **traces** (one request's path across services). Google SRE's "four golden signals": latency, traffic, errors, saturation. | Good | Wk 15 |
| + | Microservice patterns (Saga, CQRS, circuit breaker) | Saga = a multi-step transaction across services with undo steps; CQRS = separate read and write models; circuit breaker = Drill 14. Listed as recurring themes in Indian HLD reports. | Good | Wk 13, 15 |

**Free reading for the fundamentals** (all opened 21 Dec 2026):
- Hello Interview "System Design in a Hurry" (free): [Introduction](https://www.hellointerview.com/learn/system-design/in-a-hurry/introduction) · [How to prepare](https://www.hellointerview.com/learn/system-design/in-a-hurry/how-to-prepare) · [Delivery framework](https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery) · [Core concepts](https://www.hellointerview.com/learn/system-design/in-a-hurry/core-concepts) · [Key technologies](https://www.hellointerview.com/learn/system-design/in-a-hurry/key-technologies) · [Patterns overview](https://www.hellointerview.com/learn/system-design/in-a-hurry/patterns)
- Hello Interview concept deep dives (free): [Networking essentials](https://www.hellointerview.com/learn/system-design/core-concepts/networking-essentials) · [API design](https://www.hellointerview.com/learn/system-design/core-concepts/api-design) · [Data modeling](https://www.hellointerview.com/learn/system-design/core-concepts/data-modeling) · [Caching](https://www.hellointerview.com/learn/system-design/core-concepts/caching) · [Sharding](https://www.hellointerview.com/learn/system-design/core-concepts/sharding) · [Consistent hashing](https://www.hellointerview.com/learn/system-design/core-concepts/consistent-hashing) · [CAP theorem](https://www.hellointerview.com/learn/system-design/core-concepts/cap-theorem) · [Kafka](https://www.hellointerview.com/learn/system-design/deep-dives/kafka) · [Redis](https://www.hellointerview.com/learn/system-design/deep-dives/redis) · [Elasticsearch](https://www.hellointerview.com/learn/system-design/deep-dives/elasticsearch) · [Proximity search (geohash / quad-tree)](https://www.hellointerview.com/learn/system-design/deep-dives/proximity-search). Hello Interview's "numbers to know", "DB indexing" and all `patterns/*` pages are **preview only**; use the alternatives below. For indexes, use [Use The Index, Luke: Anatomy of an index](https://use-the-index-luke.com/sql/anatomy) (B-tree structure) and the Postgres docs [Indexes intro](https://www.postgresql.org/docs/current/indexes-intro.html), which also notes that indexes add overhead to writes.
- ByteByteGo, Alex Xu's book chapters readable free online: [Scale from zero to millions of users](https://bytebytego.com/courses/system-design-interview/scale-from-zero-to-millions-of-users) · [Back-of-the-envelope estimation](https://bytebytego.com/courses/system-design-interview/back-of-the-envelope-estimation) · [A framework for system design interviews](https://bytebytego.com/courses/system-design-interview/a-framework-for-system-design-interviews) · [Consistent hashing](https://bytebytego.com/courses/system-design-interview/design-consistent-hashing)
- Latency numbers: [Jeff Dean's "numbers every programmer should know" (gist)](https://gist.github.com/jboner/2841832) · systemdesign.one [Back of the envelope](https://systemdesign.one/back-of-the-envelope/) · [What happens when you type a URL](https://systemdesign.one/what-happens-when-you-type-url-into-your-browser/) (DNS, TCP, HTTP in one story) · [Consistent hashing explained](https://systemdesign.one/consistent-hashing-explained/) · [Consistency patterns](https://systemdesign.one/consistency-patterns/)
- Distributed locks: Redis docs [Distributed locks](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/) · Martin Kleppmann [How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html) (explains fencing tokens).
- Observability: Google SRE book [Monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/) (four golden signals).
- Videos: Hello Interview YouTube [Basics playlist](https://www.youtube.com/playlist?list=PL5q3E8eRUieVFeK1oLahJ8KONkAxDpqk2) and [System Design Walkthroughs playlist](https://www.youtube.com/playlist?list=PL5q3E8eRUieWtYLmRU3z94-vGRcwKr9tM) · Hello Interview [Redis deep dive](https://www.youtube.com/watch?v=fmT5nlEkl3U) · Tamil: Devaraj Umapathi [System Design playlist](https://www.youtube.com/playlist?list=PLXfjUp_bHCkxXuSWogGKnDNLk0sSEdxSF) (13 basics videos).
- Big free reference (skim, don't read cover to cover): [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer) (about 381k stars).

## B2. The interview framework

Same 7 steps every time. Atlassian's official guide says it scores how you explore the problem, the questions you ask, and how you reason about reliability and cost, and its follow-ups get harder step by step.

| Step | What you do | 45-min round | 60-min round |
|---|---|---|---|
| 1. Requirements | 3–5 **functional** requirements ("users can …"); then **non-functional**: scale (DAU, QPS), latency, availability vs consistency, durability. Write them down. Say what is out of scope. | 5 min | 5–7 min |
| 2. Estimates | QPS (average and peak), storage per year, bandwidth. Keep it rough; skip or shorten if the interviewer says so. | 2–3 min | 5 min |
| 3. API | 3–5 endpoints: `POST /bookings {show_id, seat_ids, idempotency_key}`. Mention pagination and auth. | 5 min (with step 4) | 5 min |
| 4. Data model | Core entities and fields; SQL or NoSQL and **why**; partition key; key indexes. | (with step 3) | 5–8 min |
| 5. High-level diagram | Client → LB / API gateway → services → cache → DB → queue → workers. Walk one request end to end. Satisfy every functional requirement first. | 10–12 min | 12–15 min |
| 6. Deep dives | The 1–3 hardest parts (seat locking, fan-out, geo-matching, exactly-once payment). Offer options, compare, pick one. | 15 min | 15–20 min |
| 7. Bottlenecks and wrap-up | Hot keys, single points of failure, retries and backoff, monitoring, cost, what you'd do next. | 3–5 min | 5 min |

Read Hello Interview's free [delivery framework](https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery) and ByteByteGo's free [4-step framework chapter](https://bytebytego.com/courses/system-design-interview/a-framework-for-system-design-interviews); they say the same thing in two styles.

**SDE-2 bar (what changes from SDE-1):** you drive the conversation without prompting, you name trade-offs on your own ("cache-aside means stale reads for up to TTL; fine for menus, not for wallet balance"), and you go deep on at least one component with numbers.

## B3. The 12 practice prompts, in order (one a week, Weeks 9–20)

**How to do each prompt**
1. Design it yourself on paper or [excalidraw](https://excalidraw.com) for 45 min using the framework, out loud.
2. Then read or watch the walkthrough.
3. Then write a 10-line "what I missed" note.

From Week 14 on, do at least two of these as mocks with a friend or peer.

### P1. URL shortener (Week 9)
Asked at Swiggy SDE-2 and Microsoft SDE-II (Bengaluru).
- **Deep dives interviewers probe:**
  1. How to generate the short code: hash + collision check vs a counter + base62 vs pre-allocated ID ranges per server (Snowflake idea). Why counter + base62 avoids collisions.
  2. Read-heavy (100:1): cache popular codes in Redis; the CDN or LB in front.
  3. 301 vs 302 redirect (301 is cached by browsers and loses analytics; 302 keeps the click count).
  4. Custom aliases and expiry; analytics through an async queue, not on the redirect path.
  5. Storage choice: a simple KV/NoSQL keyed by short code; estimate 5 years of URLs.
- **Free walkthroughs:** Hello Interview [Bitly](https://www.hellointerview.com/learn/system-design/problem-breakdowns/bitly) (free) · ByteByteGo [Design a URL shortener](https://bytebytego.com/courses/system-design-interview/design-a-url-shortener) (free) · systemdesign.one [URL shortening](https://systemdesign.one/url-shortening-system-design/) (free).

### P2. Rate limiter, distributed (Week 10)
A generic top-5 prompt; Atlassian has an LLD and a multi-client variant.
- **Deep dives:**
  1. Algorithm choice: token bucket (allows bursts) vs sliding-window log (exact, memory-heavy) vs sliding-window counter (approximate, cheap) vs fixed window (edge bursts).
  2. Where it lives: the API gateway or middleware vs inside each service.
  3. Shared state in Redis: **atomic check-and-decrement with a Lua script** (or `INCR` + `EXPIRE`); why read-then-write from app servers is racy.
  4. Keys and rules: per user, IP or API key; rules config; return `429` + `Retry-After` headers.
  5. Failure mode: Redis down, so fail open or fail closed? Multi-region counters (eventually consistent).
- **Free walkthroughs:** Hello Interview [Distributed rate limiter](https://www.hellointerview.com/learn/system-design/problem-breakdowns/distributed-rate-limiter) (free) · ByteByteGo [Design a rate limiter](https://bytebytego.com/courses/system-design-interview/design-a-rate-limiter) (free).

### P3. Notification service: push, SMS, email, promos (Week 11)
Asked at Amazon SDE-2 Bengaluru, Swiggy SDE-3 and Razorpay.
- **Deep dives:**
  1. A queue or topic per channel (push, SMS, email) so a slow SMS vendor doesn't block push; workers per channel.
  2. Retries with exponential backoff → **DLQ** after N failures; vendor failover.
  3. **Dedup / idempotency** (the same event must not notify twice under at-least-once delivery).
  4. User preferences and opt-out, quiet hours, templating; **rate limits per user** so promos don't spam.
  5. Scheduled and bulk campaigns (fan-out to millions → batch, throttle); delivery status tracking.
- **Free walkthrough:** AlgoMaster [Design a scalable notification service](https://blog.algomaster.io/p/design-a-scalable-notification-service) (free). Hello Interview's [notification system](https://www.hellointerview.com/learn/system-design/problem-breakdowns/notification-system) is preview only; read the free requirements part. Also read the Hello Interview [Kafka deep dive](https://www.hellointerview.com/learn/system-design/deep-dives/kafka) this week.

### P4. BookMyShow / event ticketing (Week 12)
Asked at Amazon SDE-2 and Flipkart.
- **Deep dives:**
  1. **No double booking:** a temporary seat **hold with a TTL** (Redis `SET seat NX EX 600`, or a DB row with `status=HELD, expires_at`) → confirm on payment → release on expiry.
  2. Optimistic (version column) vs pessimistic (`SELECT … FOR UPDATE`) locking; distributed lock + fencing token.
  3. A hot show (a big movie release): virtual waiting room / queue, so the DB isn't overwhelmed.
  4. Payment flow with idempotency; what happens if payment succeeds after the hold expired.
  5. Search and browse (by city, movie, date) served from cache or search index, separate from booking (read vs write paths).
- **Free walkthroughs:** Hello Interview [Ticketmaster](https://www.hellointerview.com/learn/system-design/problem-breakdowns/ticketmaster) (free; the best one for this prompt) · ByteByteGo [Hotel reservation system](https://bytebytego.com/courses/system-design-interview/hotel-reservation-system) (free; a Vol 2 chapter; covers double booking, idempotency, optimistic vs pessimistic locking).

### P5. Food delivery + live order tracking (Swiggy / Zomato) (Week 13)
Asked at Amazon SDE-2 and Swiggy SDE-2 (live tracking, 2025; order splitting, 2026).
- **Deep dives:**
  1. Restaurant discovery near the user: **geohash / quad-tree**, filters, cached rankings.
  2. Order state machine + **rider dispatch** (match the nearest free rider, atomically flip the rider's status; re-match on decline).
  3. **Live tracking:** rider app sends location every ~5 s → ingestion → pub/sub → customer via **WebSockets or SSE** (vs polling); store only the latest location in Redis GEO.
  4. ETA calculation; surge or peak-hour load.
  5. Payments and multi-service consistency (Saga: order ↔ payment ↔ restaurant; compensating steps on failure). The Swiggy order-splitting variant: a parent order with child orders.
- **Free walkthroughs:** Hello Interview [Uber](https://www.hellointerview.com/learn/system-design/problem-breakdowns/uber) (free; rider-driver matching and location updates map directly onto dispatch) · Hello Interview [Gopuff](https://www.hellointerview.com/learn/system-design/problem-breakdowns/gopuff) (free; local delivery and inventory near the user) · Hello Interview [Proximity search deep dive](https://www.hellointerview.com/learn/system-design/deep-dives/proximity-search) (free). No free Swiggy-specific walkthrough was found; combine these three.

### P6. Flash sale (Flipkart Big Billion Day style) (Week 14)
Asked at Flipkart SDE-2: "no over- or underselling".
- **Deep dives:**
  1. **No overselling:** atomic decrement of stock in Redis (`DECR`, or a Lua script that checks `>0` and decrements), with the DB as the source of truth; or a conditional DB update `UPDATE stock SET qty=qty-1 WHERE id=? AND qty>0`.
  2. **Reservations with expiry** (cart hold for N minutes) and reconciliation if payment fails, so you don't undersell.
  3. Traffic spike: a virtual waiting room or queue, a token per user, a CDN for static pages, pre-warmed caches.
  4. Abuse: bots and per-user limits (one unit each); idempotent order creation.
  5. Hot-key problem (one product, millions of reads/writes): split the stock into N buckets across keys.
- **Free walkthroughs:** Hello Interview [Shopify inventory reservations ("in the wild")](https://www.hellointerview.com/learn/system-design/in-the-wild/shopify-inventory-reservations) (free; a real reservation system) + re-read the contention section of [Ticketmaster](https://www.hellointerview.com/learn/system-design/problem-breakdowns/ticketmaster). Hello Interview's [flash sale](https://www.hellointerview.com/learn/system-design/problem-breakdowns/flash-sale) breakdown is preview only.

### P7. Payments: idempotency + ledger (Razorpay / PhonePe / Paytm) (Week 15)
Asked at Paytm ("payment system with idempotency") and Flipkart (BNPL). Likely at any fintech.
- **Deep dives:**
  1. **Idempotency key** on `POST /payments`; store key → result; safe client retries.
  2. **Double-entry ledger**: every movement is two rows (debit one account, credit another) and the sums always balance; the ledger is append-only.
  3. Payment state machine (CREATED → PROCESSING → SUCCEEDED / FAILED); talking to an external PSP/bank that times out → mark "unknown" and **reconcile** later with the bank's settlement file.
  4. Webhooks to merchants with retries and signatures; exactly-once *effect* = at-least-once delivery + idempotent processing.
  5. Strong consistency (SQL transactions) for money; money as integers; audit; observability (payment success rate as the key metric).
- **Free walkthroughs:** Pragmatic Engineer [Designing a payment system](https://newsletter.pragmaticengineer.com/p/designing-a-payment-system) (free; Alex Xu's Vol 2 chapter: ledger, reconciliation, retries + DLQ, exactly-once) · Stripe [Idempotency](https://stripe.com/blog/idempotency) (free). Hello Interview's [payment system](https://www.hellointerview.com/learn/system-design/problem-breakdowns/payment-system) is preview only.

### P8. Chat (WhatsApp) (Week 16)
Asked at Paytm.
- **Deep dives:**
  1. Persistent **WebSocket** connections; a "chat server registry" mapping which user is connected to which server; routing a message across servers (pub/sub such as Redis).
  2. Offline users: store, then deliver on reconnect; push notification; delivery receipts (sent / delivered / read).
  3. Message store: a write-heavy, time-ordered NoSQL store partitioned by `chat_id` (Cassandra-style); message IDs that sort by time (Snowflake).
  4. Group chat fan-out (small groups: fan-out on write); media through **blob storage + CDN** (the client uploads with a pre-signed URL).
  5. Ordering within a chat; presence (online / last seen) as a separate lightweight service.
- **Free walkthroughs:** Hello Interview [WhatsApp](https://www.hellointerview.com/learn/system-design/problem-breakdowns/whatsapp) (free) · ByteByteGo [Design a chat system](https://bytebytego.com/courses/system-design-interview/design-a-chat-system) (free).

### P9. News feed (Twitter / Instagram style) (Week 17)
Asked at Meesho (Twitter news feed).
- **Deep dives:**
  1. **Fan-out on write** (push the post into each follower's feed cache; fast reads, slow for celebrities) vs **fan-out on read** (pull at read time) vs **hybrid** (push for normal users, pull for celebrities).
  2. Feed storage: a per-user list of post IDs in Redis; hydrate post details from a cache.
  3. Pagination with a cursor (not offset); ranking (chronological vs scored).
  4. Writes go through a queue so the post API stays fast; media via blob + CDN.
  5. Counters (likes) at scale: approximate or sharded counters.
- **Free walkthroughs:** Hello Interview [Facebook news feed](https://www.hellointerview.com/learn/system-design/problem-breakdowns/fb-news-feed) (free) · ByteByteGo [Design a news feed system](https://bytebytego.com/courses/system-design-interview/design-a-news-feed-system) (free).

### P10. Stock-price alert system (Uber, reported by 5 candidates) (Week 18)
Reported follow-ups: push vs pull, Kafka, keep the DB off the hot path, sharding, DLQ, idempotency keys.
- **Deep dives:**
  1. Price ticks arrive on a Kafka topic **partitioned by stock symbol**; alert evaluators consume it.
  2. **Keep the DB off the hot path:** load active alerts into memory per symbol, **sorted by threshold** (e.g. two sorted lists, "above X" and "below X"), so each tick is a binary search, not a DB scan. Shard evaluators by symbol.
  3. Push vs pull: push notifications (and WebSocket/SSE if the app is open) vs the client polling; why push wins.
  4. **Exactly one alert per crossing:** a "triggered" flag set with a conditional update + an idempotency key per (alert, crossing); re-arm when the price moves back; DLQ for failed sends; dedup in the notification service (reuse P3).
  5. Hot symbols (a market-open spike): more partitions, batching ticks, back-pressure.
- **Free walkthroughs:**
  - **Main:** Programming Applied AI [Design a system to notify users when a stock price crosses a threshold](https://programmingappliedai.substack.com/p/design-a-system-to-notify-users-when) (free; requirements, estimates, APIs, Kafka, alert evaluation, idempotency). It is a blog, not an official answer.
  - **Also:** puncsky [Designing smart notification of stock price changes](https://github.com/puncsky/system-design-and-architecture/blob/master/en/162-designing-smart-notification-of-stock-price-changes.md) (free, short; a ticker → watcher → queue → notifier pipeline).
  - **Prompt:** Hello Interview community question [Stock price alerts](https://www.hellointerview.com/community/questions/stock-price-alerts/cmd219wwh00iiad08p20bmm7s) (tagged Uber, Bloomberg, Amazon, Google).
  - **Optional:** Hello Interview [Facebook live comments](https://www.hellointerview.com/learn/system-design/problem-breakdowns/fb-live-comments) (free; real-time push to many clients).
  - Hello Interview's Robinhood and camelcamelcamel breakdowns are preview only. The "sorted thresholds in memory" point (deep dive 2) is the one to add yourself.

### P11. Tagging system across Jira / Confluence / Bitbucket (Atlassian, 7 of 13 reports) (Week 19)
Reported asks: tag items across products; tag changes show in all products; DB schema + high-level architecture; **popular tags**; API endpoints, pagination, queries.
- **Deep dives:**
  1. **Schema:** `tags(tag_id, name, tenant_id)`, `tag_mappings(tag_id, product, entity_id, tenant_id, created_at)`, with indexes on `(tenant_id, tag_id)` for "items with this tag" and `(product, entity_id)` for "tags on this item". This is a many-to-many relationship. Shard by tenant.
  2. **One shared Tag service** that all products call (vs each product storing tags); products send events, and a tag change propagates through events so caches update everywhere.
  3. **Popular / trending tags:** count with streaming (Kafka → counters per time window), keep a top-K per tenant in Redis sorted sets; approximate counting (count-min sketch) at huge scale.
  4. **Search by tag and combined tags** (AND/OR) + autocomplete on tag names: an inverted index (Elasticsearch); cursor pagination.
  5. Permissions: only show items the user can see (filter after retrieval or index ACLs); multi-tenant isolation.
- **Free material:** No free Atlassian-specific walkthrough could be opened (the Medium, LeetCode and PracHub write-ups could not be opened). Use: Hello Interview [Top-K](https://www.hellointerview.com/learn/system-design/problem-breakdowns/top-k) (free; popular tags) · Hello Interview [Facebook post search](https://www.hellointerview.com/learn/system-design/problem-breakdowns/fb-post-search) (free; inverted index, search by term) · Hello Interview [Elasticsearch deep dive](https://www.hellointerview.com/learn/system-design/deep-dives/elasticsearch) (free) · Hello Interview [Data modeling](https://www.hellointerview.com/learn/system-design/core-concepts/data-modeling) (free).

### P12. Distributed cache / key-value store (Week 20)
Asked at Microsoft SDE-2 ("distributed LRU cache") and Uber ("in-memory cache"). It ties the whole course together.
- **Deep dives:**
  1. **Partitioning with consistent hashing** + virtual nodes; what happens when a node joins or leaves.
  2. **Replication** (N copies) and **quorum** (`R + W > N` for read-your-writes); leader-based vs leaderless.
  3. Eviction (LRU/LFU, your Drill 4!) + TTL; memory limits per node.
  4. Hot keys (replicate the hot key, or a local L1 cache on clients); thundering herd on a miss (request coalescing, a lock per key).
  5. Failure detection (heartbeats / gossip), cache invalidation from the DB (write-through vs cache-aside vs CDC events).
- **Free walkthroughs:** ByteByteGo [Design a key-value store](https://bytebytego.com/courses/system-design-interview/design-a-key-value-store) (free) · ByteByteGo [Design consistent hashing](https://bytebytego.com/courses/system-design-interview/design-consistent-hashing) (free) · Hello Interview [Redis deep dive](https://www.hellointerview.com/learn/system-design/deep-dives/redis) (free). Hello Interview's [distributed cache](https://www.hellointerview.com/learn/system-design/problem-breakdowns/distributed-cache) is preview only.

**AI-engineer extra (optional, any week after 15):** design a RAG platform or an LLM gateway as an HLD. Hello Interview [ChatGPT](https://www.hellointerview.com/learn/system-design/problem-breakdowns/chatgpt) is preview only; your Drill 13 class design + P2 rate limiter + P12 cache cover most of the LLM-gateway HLD.

## B4. Recommended reading (books), chapter by chapter

**Alex Xu, *System Design Interview Vol 1*.** Most chapters are readable free on ByteByteGo (links above). Read in this order:

| Vol 1 chapter | Why | Week |
|---|---|---|
| Ch 1 Scale from zero to millions of users | The best single intro: LB, replication, cache, CDN, stateless, sharding | 7 |
| Ch 2 Back-of-the-envelope estimation | Numbers and the QPS method | 7 |
| Ch 3 A framework for system design interviews | The 4-step flow | 8 |
| Ch 4 Design a rate limiter | P2 | 10 |
| Ch 5 Design consistent hashing | B1 #17, P12 | 8 / 20 |
| Ch 6 Design a key-value store | CAP, quorum, replication; P12 | 20 |
| Ch 7 Design a unique ID generator | Snowflake; P1 | 9 (book only; the free ByteByteGo page for this chapter did not load) |
| Ch 8 Design a URL shortener | P1 | 9 |
| Ch 10 Design a notification system | P3 | 11 (book only; the free page did not load) |
| Ch 11 Design a news feed system | P9 | 17 |
| Ch 12 Design a chat system | P8 | 16 |
| Ch 9, 13–15 (web crawler, autocomplete, YouTube, Google Drive) | Optional; only if time is left | — |

From **Vol 2** (chapters also free on ByteByteGo where linked): Hotel reservation (P4), Payment system (P7, free through the Pragmatic Engineer link), Real-time gaming leaderboard ([free](https://bytebytego.com/courses/system-design-interview/real-time-gaming-leaderboard); Groww asked a leaderboard). Proximity service and Digital wallet are useful too, but their free pages did not load.

**Martin Kleppmann, *Designing Data-Intensive Applications* (DDIA).** The 2nd edition came out in March 2026, co-written with Chris Riccomini ([announcement](https://martin.kleppmann.com/2026/03/24/designing-data-intensive-applications-2e.html)), and it **renumbers the chapters**, so find chapters **by title**. Do not read it cover to cover for interviews. Read these after Week 10, one chapter every 2–3 weeks, as depth for the "why" questions:
1. **Replication** (leader–follower, replication lag, read-your-writes): the most useful chapter for interviews.
2. **Partitioning** (1st edition title; in the 2nd edition look for the sharding/partitioning chapter): key-range vs hash partitioning, rebalancing, secondary indexes.
3. **Transactions**: isolation levels, lost updates, write skew. This is what really happens under seat booking and wallets.
4. **Storage and Retrieval**: B-trees vs **LSM trees / SSTables** (asked at Indian companies), and why indexes slow writes.
5. **Stream Processing**: Kafka-style logs, exactly-once, CDC (useful for P3, P10 and P11).
6. Skim if time is left: **The Trouble with Distributed Systems** (clocks, fencing tokens) and **Consistency and Consensus** (linearizability).

---

# PART C: The 20-week plan (about 4–5 h a week of design)

**Shape:**
- Weeks 1–3: LLD foundations.
- Weeks 3–16: one LLD drill a week.
- Weeks 7–8: HLD fundamentals.
- Weeks 9–20: one HLD prompt a week (with the fundamentals it needs).
- Weeks 17–20: on the LLD side, timed re-dos and mocks.

Applications start around month 3–4 (April). By Week 12 (5 Apr) you will have done 10 LLD drills and 4 HLD prompts.

**Standard weekly split, from Week 7:**
- **LLD 2 h:** 90-min timed build + 30-min compare and notes.
- **HLD 3 h:** 1 h concepts reading, 45 min your own design out loud, 1 h walkthrough, 15 min "what I missed" note.

**Reading labels in each week:**
- **MAIN** resources fit inside the 4–5 hours.
- **If time** resources are extra; skip them in a busy week.
- **DDIA chapters are an optional extra outside the 5 hours** (weekend reading if you enjoy it).

Keep one notebook page per drill or prompt. Re-read the notes in Week 17–20.

### Week 1 (18 Jan): OOP in Python. LLD 4.5 h
- **Concepts:** classes, encapsulation, ABC interfaces, composition over inheritance, `@dataclass`, `Enum`, type hints, custom exceptions (A1.1).
- **Resources:** Hello Interview [OOP concepts](https://www.hellointerview.com/learn/low-level-design/in-a-hurry/oop-concepts) · Real Python [Inheritance and Composition](https://realpython.com/inheritance-composition-python/) · Python docs [abc](https://docs.python.org/3/library/abc.html), [dataclasses](https://docs.python.org/3/library/dataclasses.html), [enum](https://docs.python.org/3/library/enum.html).
- **Practice:** model a Library: `Book` and `Member` (dataclasses), `BookStatus` (Enum), a `FinePolicy` ABC with two implementations, `LibraryService.borrow/return`, a custom `BookNotAvailableError`, and `main.py` that runs it.
- **Self-test:** "Why use composition instead of inheritance for ParkingLot → Floors? When is inheritance right?"

### Week 2 (25 Jan): SOLID + design patterns. LLD 4.5 h
- **Concepts:** the 5 SOLID rules (A1.2); top-5 patterns Strategy, Factory, Observer, State and Singleton, then skim Builder, Decorator, Command and Chain of Responsibility (A1.3).
- **Resources:** Real Python [SOLID](https://realpython.com/solid-principles-python/) · Hello Interview [Design principles](https://www.hellointerview.com/learn/low-level-design/in-a-hurry/design-principles) and [Patterns](https://www.hellointerview.com/learn/low-level-design/in-a-hurry/patterns) · [refactoring.guru Python examples](https://refactoring.guru/design-patterns/python) · Tamil: Devaraj [LLD playlist](https://www.youtube.com/playlist?list=PLXfjUp_bHCkwyRkEVmH5Z-qiYWjexrC6t) (SOLID and pattern videos; Java code, so rewrite it in Python).
- **Practice:** write each top-5 pattern from memory in 15–25 lines of Python. Refactor the Week 1 Library so a new fine rule is one new class (Open/closed) and members get notified when a reserved book returns (Observer).
- **Self-test:** "Show me an `if/elif` chain you would replace with Strategy, and say which SOLID rule that satisfies."

### Week 3 (1 Feb): Concurrency + the 90-min method + Drill 1, Parking lot. LLD 5 h
- **Concepts:** GIL (and why you still need locks), `Lock`, `RLock`, `Condition`, `queue.Queue`, `ThreadPoolExecutor`, optimistic vs pessimistic locking, lock ordering (A1.4); project layout + the 90-minute timetable (A1.5, A1.6).
- **Resources:**
  - MAIN: Real Python [threading](https://realpython.com/intro-to-python-threading/) · Hello Interview [LLD delivery](https://www.hellointerview.com/learn/low-level-design/in-a-hurry/delivery).
  - If time: [GIL](https://realpython.com/python-gil/) · the [Elevator](https://www.youtube.com/watch?v=fODT0ldeBiU) video, to see a full round's flow.
- **Practice:** (1) write a 20-line script where 10 threads do `balance -= 1` 1,000 times each without a lock, see it break, then fix it with a lock. (2) **Drill 1: Parking lot**, timed 90 min ([problem](https://workat.tech/machine-coding/practice/design-parking-lot-qm6hwq4wkhp8)).
- **Self-test:** "Python has a GIL, so why does your `park()` need a lock?"

### Week 4 (8 Feb): Drill 2, Splitwise. LLD 4 h
- **Concepts:** Strategy for split types, Factory, a Command-style input parser, simplify debts with two heaps.
- **Resources:** [workat.tech Splitwise](https://workat.tech/machine-coding/practice/splitwise-problem-0kp2yneec2q2) · [Python reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/splitwise).
- **Practice:** Drill 2, 90 min; then add "simplify debts" in 30 min.
- **Self-test:** "Add a SHARE split type (2:1:1). Which files change?" (Answer: only one new class + one line in the Factory.)

### Week 5 (15 Feb): Drill 3, Snake & Ladder (+ Tic-tac-toe warm-up). LLD 4 h
- **Concepts:** game loop, `deque` turn queue, Dice as Strategy, input validation, config-driven board.
- **Resources:** [workat.tech Snake & Ladder](https://workat.tech/machine-coding/practice/snake-and-ladder-problem-zgtac9lxwntg) · [Python reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/snakeandladdergame) · [Tic-tac-toe](https://workat.tech/machine-coding/practice/design-tic-tac-toe-smyfi9x064ry).
- **Practice:** Drill 3, 75 min; Tic-tac-toe with an O(1) win check, 45 min.
- **Self-test:** "How does your design support a crooked dice that only rolls even numbers, without editing `Game`?"

### Week 6 (22 Feb): Drill 4, LRU/LFU cache with pluggable eviction. LLD 4.5 h
- **Concepts:** doubly linked list + hashmap, LFU frequency buckets, generics, a single lock for get and put.
- **Resources:** [Python LRU reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/lrucache); also solve LeetCode 146 and 460.
- **Practice:** Drill 4 with your own linked list (no `OrderedDict`), then add LFU as a second policy and a thread-safety test (8 threads hammering get/put).
- **Self-test:** "Why is `get()` a write operation in an LRU cache, and what does that mean for locking?"

### Week 7 (1 Mar): Drill 5, In-memory KV/SQL DB · HLD fundamentals I. LLD 2 h + HLD 3 h
- **LLD:** Drill 5 ([workat.tech KV store](https://workat.tech/machine-coding/practice/design-key-value-store-6gz6cq124k65)); add a secondary index plus one mid-round change (a unique constraint).
- **HLD concepts (B1 #1–10):** client-server, DNS, HTTP/REST, gRPC, WebSockets, SSE, latency numbers, back-of-envelope, load balancers, horizontal scaling, stateless services.
- **Resources:**
  - MAIN: ByteByteGo [Scale from zero to millions](https://bytebytego.com/courses/system-design-interview/scale-from-zero-to-millions-of-users) + [Back-of-the-envelope](https://bytebytego.com/courses/system-design-interview/back-of-the-envelope-estimation).
  - If time: Hello Interview [Networking essentials](https://www.hellointerview.com/learn/system-design/core-concepts/networking-essentials) (long; read the WebSockets/SSE part) · [Latency numbers gist](https://gist.github.com/jboner/2841832) · Tamil: Devaraj [System Design playlist](https://www.youtube.com/playlist?list=PLXfjUp_bHCkxXuSWogGKnDNLk0sSEdxSF) (spread over Weeks 7–9).
- **Practice:** estimate QPS, storage per year and bandwidth for "Swiggy: 3 M orders/day, each order 2 KB + 5 status updates" on paper in 5 minutes.
- **Self-test:** "When do you choose WebSockets over polling over SSE? Give one product example for each."

### Week 8 (8 Mar): Drill 6, Food ordering · HLD fundamentals II + framework. LLD 2 h + HLD 3 h
- **LLD:** Drill 6 ([Python reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/fooddeliveryservice)); the order State enum with legal transitions.
- **HLD concepts (B1 #11–18):** caching (cache-aside, write-through, eviction, CDN), SQL vs NoSQL, indexes, replication, sharding, consistent hashing, CAP + consistency models; the 7-step framework (B2).
- **Resources:**
  - MAIN: Hello Interview [Core concepts](https://www.hellointerview.com/learn/system-design/in-a-hurry/core-concepts) (covers all of the above briefly) + [Delivery framework](https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery).
  - If time: [Caching](https://www.hellointerview.com/learn/system-design/core-concepts/caching) · [Sharding](https://www.hellointerview.com/learn/system-design/core-concepts/sharding) · [Consistent hashing](https://www.hellointerview.com/learn/system-design/core-concepts/consistent-hashing) · [CAP](https://www.hellointerview.com/learn/system-design/core-concepts/cap-theorem) · [Use The Index, Luke](https://use-the-index-luke.com/sql/anatomy) · ByteByteGo [Framework chapter](https://bytebytego.com/courses/system-design-interview/a-framework-for-system-design-interviews).
- **Practice:** for 5 data types (wallet balance, chat messages, restaurant menu, user sessions, order history), write SQL or NoSQL, cache or not, and strong or eventual consistency, with one line of reasoning each.
- **Self-test:** "Explain to a friend why adding an index makes writes slower, and why leader–follower replication can show a user stale data."

### Week 9 (15 Mar): Drill 7, BookMyShow LLD · P1, URL shortener. LLD 2 h + HLD 3 h
- **LLD:** Drill 7 with a seat hold + TTL + a per-show lock ([Python reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/movieticketbookingsystem)).
- **HLD concept:** unique ID generation (UUID vs ranges vs Snowflake), base62.
- **HLD prompt:** P1 URL shortener. Design it yourself for 45 min, then Hello Interview [Bitly](https://www.hellointerview.com/learn/system-design/problem-breakdowns/bitly) + ByteByteGo [URL shortener](https://bytebytego.com/courses/system-design-interview/design-a-url-shortener).
- **Self-test:** "Counter + base62 vs hash + collision check: which do you pick at 1,000 writes/s across 10 servers, and how do you avoid two servers issuing the same counter value?"

### Week 10 (22 Mar): Drill 8, Cab booking · P2, Distributed rate limiter. LLD 2 h + HLD 3 h
- **LLD:** Drill 8 ([Python reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/ridesharingservice)); atomic driver AVAILABLE → BUSY.
- **HLD concepts:** rate limiting at the gateway; Redis atomicity (single-threaded, Lua scripts).
- **Resources:**
  - MAIN: P2 walkthrough, Hello Interview [Distributed rate limiter](https://www.hellointerview.com/learn/system-design/problem-breakdowns/distributed-rate-limiter).
  - If time: Hello Interview [Redis deep dive](https://www.hellointerview.com/learn/system-design/deep-dives/redis) ([video](https://www.youtube.com/watch?v=fmT5nlEkl3U)) · ByteByteGo [Rate limiter](https://bytebytego.com/courses/system-design-interview/design-a-rate-limiter).
- **Optional book (outside the 5 h):** start DDIA **Replication** (by title; see B4).
- **Self-test:** "Two app servers both read `tokens=1` from Redis and both allow. How do you fix it?"

### Week 11 (29 Mar): Drill 9, Digital wallet · P3, Notification service. LLD 2 h + HLD 3 h
- **LLD:** Drill 9 with idempotent transfer and sorted lock order ([Python reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/digitalwalletservice), Stripe [idempotency](https://stripe.com/blog/idempotency)).
- **HLD concepts:** message queues, Kafka partitions, consumer groups, at-least-once delivery, DLQ, idempotency keys.
- **Resources:** Hello Interview [Kafka deep dive](https://www.hellointerview.com/learn/system-design/deep-dives/kafka) · P3 walkthrough: AlgoMaster [notification service](https://blog.algomaster.io/p/design-a-scalable-notification-service).
- **Self-test:** "Kafka gives at-least-once delivery. How do you make sure a user gets the 'order delivered' SMS exactly once?"

### Week 12 (5 Apr): Drill 10, Rate limiter LLD · P4, BookMyShow HLD. LLD 2 h + HLD 3 h
- **LLD:** Drill 10 with token bucket + sliding-window log behind a Strategy, a per-client lock and an injected clock. (Week 10's HLD rate limiter gives you the answer to the "now make it distributed" follow-up.) Hello Interview [rate limiter LLD](https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/rate-limiter) (preview).
- **HLD concepts:** distributed locks (TTL, fencing tokens), optimistic vs pessimistic locking at DB level, virtual waiting room.
- **Resources:**
  - MAIN: P4 walkthrough, Hello Interview [Ticketmaster](https://www.hellointerview.com/learn/system-design/problem-breakdowns/ticketmaster).
  - If time: Redis [distributed locks](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/) · Kleppmann [distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html) · ByteByteGo [Hotel reservation](https://bytebytego.com/courses/system-design-interview/hotel-reservation-system).
- **Self-test:** "A seat hold expires at 10:00:00 and payment succeeds at 10:00:02. What does your system do?"

### Week 13 (12 Apr): Drill 11, File system with wildcards · P5, Food delivery + live tracking. LLD 2 h + HLD 3 h
- **LLD:** Drill 11 (Composite + `fnmatch` wildcard DFS; [Composite](https://refactoring.guru/design-patterns/composite)).
- **HLD concepts:** geohash / quad-tree, WebSockets vs SSE for tracking, Saga for order ↔ payment.
- **Resources:**
  - MAIN: P5 walkthrough, Hello Interview [Uber](https://www.hellointerview.com/learn/system-design/problem-breakdowns/uber).
  - If time: Hello Interview [Proximity search](https://www.hellointerview.com/learn/system-design/deep-dives/proximity-search) · [Gopuff](https://www.hellointerview.com/learn/system-design/problem-breakdowns/gopuff).
- **Optional book:** DDIA **Partitioning / Sharding** (by title).
- **Self-test:** "10 lakh (1 M) riders send a location every 5 s. What is the write QPS, and where do you store the latest location?" (≈200k writes/s → Redis GEO, sharded by city.)

### Week 14 (19 Apr): Drill 12, Task scheduler with workers · P6, Flash sale. LLD 2 h + HLD 3 h
- **LLD:** Drill 12 (heap + `Condition` + `queue.Queue` workers + retry backoff; Python docs [queue](https://docs.python.org/3/library/queue.html), [threading](https://docs.python.org/3/library/threading.html)).
- **HLD concepts:** atomic stock decrement, reservations with expiry, hot keys (splitting stock across keys), waiting rooms.
- **Resources:** P6: Hello Interview [Shopify inventory reservations](https://www.hellointerview.com/learn/system-design/in-the-wild/shopify-inventory-reservations) + the Ticketmaster contention section.
- **First mock:** do P6 as a mock with a peer (45 min) before reading the walkthrough.
- **Self-test:** "100 units, 1 M users clicking at 12:00:00. Walk me through how you sell exactly 100."

### Week 15 (26 Apr): Drill 13, LLM gateway · P7, Payments + ledger. LLD 2 h + HLD 3 h
- **LLD:** Drill 13 (providers behind an ABC, routing Strategy, fallback chain, reuse your rate limiter; concept: [LiteLLM routing](https://docs.litellm.ai/docs/routing)). This drill doubles as your AI-engineer story.
- **HLD concepts:** double-entry ledger, reconciliation, webhooks, exactly-once effect; observability (logs, metrics, traces, the four golden signals: [SRE book](https://sre.google/sre-book/monitoring-distributed-systems/)).
- **Resources:**
  - MAIN: P7 walkthrough, Pragmatic Engineer [Designing a payment system](https://newsletter.pragmaticengineer.com/p/designing-a-payment-system).
  - If time: Stripe [idempotency](https://stripe.com/blog/idempotency) (re-read from Week 11).
- **Optional book:** DDIA **Transactions** (by title).
- **Self-test:** "The bank times out on a ₹5,000 charge. Did the money move? What does your system do now, and later?"

### Week 16 (3 May): Drill 14, Circuit breaker · P8, Chat (WhatsApp). LLD 2 h + HLD 3 h
- **LLD:** Drill 14 (State enum CLOSED/OPEN/HALF_OPEN, limited trial calls under a lock; [Fowler](https://martinfowler.com/bliki/CircuitBreaker.html)). Plug it into your Drill 13 gateway.
- **HLD concepts:** blob storage + pre-signed URLs + CDN; the connection registry for WebSockets.
- **Resources:** P8: Hello Interview [WhatsApp](https://www.hellointerview.com/learn/system-design/problem-breakdowns/whatsapp) + ByteByteGo [Chat system](https://bytebytego.com/courses/system-design-interview/design-a-chat-system).
- **Self-test:** "User A is connected to server 3 and user B to server 7. Trace one message from A to B, including when B is offline."

### Week 17 (10 May): LLD timed re-do · P9, News feed. LLD 2 h + HLD 3 h
- **LLD:** re-do **Splitwise or BookMyShow** from a blank folder in 90 min with no notes, then score yourself with the rubric (A1.6). The target is to finish all must-haves with 15 min to spare.
- **HLD concepts:** fan-out on write vs read vs hybrid, cursor pagination, feed caches in Redis, sharded counters.
- **HLD:** P9.
  - MAIN: Hello Interview [FB news feed](https://www.hellointerview.com/learn/system-design/problem-breakdowns/fb-news-feed).
  - If time: ByteByteGo [News feed](https://bytebytego.com/courses/system-design-interview/design-a-news-feed-system).
- **Self-test:** "A celebrity with 50 M followers posts. Fan-out on write or on read, and why?"

### Week 18 (17 May): LLD mock (new problem) · P10, Stock-price alert. LLD 2 h + HLD 3 h
- **LLD:** a mock with a peer on an unseen problem: [Elevator](https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/elevator) or [Vending machine](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/vendingmachine). Have the peer ask the concurrency and an extension follow-up.
- **HLD concepts:** Kafka partitioning by key (symbol), in-memory sorted indexes to keep the DB off the hot path, push vs pull, dedup with conditional updates, back-pressure.
- **HLD:** P10. Design it fully yourself first.
  - MAIN: compare with [Programming Applied AI's walkthrough](https://programmingappliedai.substack.com/p/design-a-system-to-notify-users-when).
  - If time: [puncsky's article](https://github.com/puncsky/system-design-and-architecture/blob/master/en/162-designing-smart-notification-of-stock-price-changes.md) · Hello Interview [FB live comments](https://www.hellointerview.com/learn/system-design/problem-breakdowns/fb-live-comments).
- **Optional book:** DDIA **Storage and Retrieval** (LSM vs B-tree).
- **Self-test:** "1 M alert rules and 50k price ticks/s. Why must the DB stay off the hot path, and what replaces it?"

### Week 19 (24 May): LLD re-do of the weakest drill · P11, Atlassian tagging system. LLD 2 h + HLD 3 h
- **LLD:** re-do the drill with your lowest rubric score (usually 11, 12 or 5), timed.
- **HLD concepts:** inverted index / Elasticsearch, top-K counting, many-to-many schema design.
- **Resources:**
  - MAIN: Hello Interview [Top-K](https://www.hellointerview.com/learn/system-design/problem-breakdowns/top-k) (popular tags).
  - If time: [FB post search](https://www.hellointerview.com/learn/system-design/problem-breakdowns/fb-post-search) · [Elasticsearch](https://www.hellointerview.com/learn/system-design/deep-dives/elasticsearch) · [Data modeling](https://www.hellointerview.com/learn/system-design/core-concepts/data-modeling).
- **Self-test:** "Write the tag tables and the two indexes. What query is each index for?"

### Week 20 (31 May): Final mocks · P12, Distributed cache/KV. LLD 2 h + HLD 3 h
- **LLD:** a full mock machine-coding round, 90 + 30 min review, on an unseen problem (logger: [Python reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/loggingframework); or pub-sub: [workat.tech distributed queue](https://workat.tech/machine-coding/practice/design-distributed-queue-cuudq0sk0v14)).
- **HLD concepts:** consistent hashing with virtual nodes, replication + quorum (R + W > N), hot keys, thundering herd, gossip and heartbeats.
- **HLD:** P12 as a 60-min mock with a peer.
  - MAIN: ByteByteGo [Key-value store](https://bytebytego.com/courses/system-design-interview/design-a-key-value-store).
  - If time: ByteByteGo [Consistent hashing](https://bytebytego.com/courses/system-design-interview/design-consistent-hashing).
- **Optional book:** DDIA **Stream Processing** (skim).
- **Self-test:** "With N=3 replicas, which R and W give read-your-writes? What happens to your cache when one node dies?"

---

## If an interview is booked early (the shortest path)

- **LLD, 5 drills:** Parking lot → Splitwise → LRU cache → BookMyShow (seat locking) → Rate limiter. Always cover: the project layout, Strategy + Factory, a lock, and a demo `main`.
- **HLD, 5 prompts:** URL shortener → Rate limiter → BookMyShow → Notification service → Food delivery. Before them, read the Hello Interview "in a hurry" [core concepts](https://www.hellointerview.com/learn/system-design/in-a-hurry/core-concepts) + [key technologies](https://www.hellointerview.com/learn/system-design/in-a-hurry/key-technologies) pages (one evening).
- **Company tilt:** fintech (Razorpay, PhonePe, Paytm, CRED) → add the wallet drill + P7 payments. Uber → file system with wildcards + circuit breaker + P10 stock alert. Atlassian → rate limiter (code, then scale it) + P11 tagging. Flipkart → P6 flash sale + a BNPL-style drill.

## Gaps and caveats
- **Python acceptance** in Indian machine-coding rounds is unconfirmed (see the top of this file). Ask the recruiter.
- **Preview-only pages:** Hello Interview Premium gates many pages (parking-lot, BookMyShow, rate-limiter and file-system LLD; payment, notification, flash-sale, distributed-cache, Robinhood, job-scheduler HLD; numbers-to-know; DB indexing; all `patterns/*`). Every week above has a free main resource; Premium is optional.
- **No free Atlassian-specific walkthrough was found** for the tagging system. For the stock-price alert, only blog-level free walkthroughs were found (substack + puncsky), not a Hello Interview or ByteByteGo one. The deep-dive points for both are built from candidate reports in this folder (`interviews_bigtech_mnc.md` §5 and §11).
- **ByteByteGo:** some chapter pages (notification, unique ID, proximity, payment, digital wallet) did not load as free pages on 21 Dec 2026. They are marked "book only".
- **DDIA 2nd edition chapter numbers were not checked**, so chapters are referenced by title.
