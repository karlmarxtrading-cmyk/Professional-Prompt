# PROFESSIONAL VIBE CODING
## From idea to production
**Jago Prompt Professional Academy • Masterclass**

**AI is brilliant. Humans are the experts.** Learn the Mursofi Canon, eight steps for building a website with AI. Beginners and professionals can direct a software project, supervise implementation, assess evidence and decide on release without learning every programming language first.

> Simple on the outside. Solid on the inside. Scalable for the future.
> A useful website meets a human need, protects data, remains maintainable and passes the relevant tests.

## Learning map
| Chapters | What you will master |
| 1–3 | The goal of professional vibe coding, responsibilities and maturity |
| 4–5 | Sixteen standards, SOLID and architectural choices |
| 6–7 | User experience, data, security, cost and operations |
| 8–9 | The eight steps and their links to quality |
| 10–12 | Fifty gates, test methods and GO/HOLD |
| 13–14 | Dynanca and a simulated release decision |
| 15–17 | Templates, prompts and repairs that preserve existing behaviour |
| 18–20 | Practice project, assessment, glossary and further reading |

Start with the outcome, work through the eight steps and consult the gates during practice. You can look up their names as you go. Learn which claims need evidence and when a release decision is warranted.

The sequence and responsibilities follow the Mursofi Canon in `LES AI -1(3).html`. Jago Prompt’s owner supplied the engineering standards, fifty gates and test cycle. The examples, teaching commentary and rubrics expand that material. This classroom framework confers no institutional certification and makes no claim about the results of past projects.

## 1. What professional vibe coding aims to achieve
### 1.1 What does professional practice mean?
In everyday use, vibe coding means describing an intention in natural language so that AI can write or modify software. At Jago Prompt we use a **structured, evidence-based practice**.

You can delegate coding while keeping responsibility for understanding users, defining correctness, judging quality, weighing consequences, controlling expenditure and accepting the result.

A maths teacher may have never written a database query. The teacher can still define which questions are free or premium, how scores work, when explanations appear, how progress persists and which answers are correct. The agent can propose and implement a solution. The teacher must check that it serves the class.

**Judge the work by the value people can obtain from functioning, accountable software.** Line count tells you very little.

### 1.2 What can an attractive interface conceal?
Two sites look identical. Both show sign-in, a catalogue, payment controls and a dashboard. Site A merely displays a success message, loses work on closing the browser and fails to enforce ownership of records.

Site B checks access on the server, persists progress, verifies payment status, explains errors and runs tests against recurring defects. Selling A as an operating service would put users at risk. B has a stronger foundation and must still pass its remaining release gates.

### 1.3 Three questions for every project
| Question | Examine |
| Are we building what people need? | Fit and user value |
| Have we built it correctly? | Implementation, architecture, security and behaviour |
| Is there enough evidence for real use? | Tests, operations and release decisions |

A small, well-tested product with a few well-chosen features can answer all three. A large codebase can miss every one.

### 1.4 Closing a skills gap responsibly
AI can explain terminology, source code and error reports, draft a PRD, write code and prepare tests. Directing an agent still leaves gaps in specialist expertise. Involve qualified practitioners when the stakes require it.

```text
Human need
    -> discussion with AI
    -> human understanding and decision
    -> testable requirements
    -> agent implementation
    -> actual checks
    -> better product and stronger human skills
```
Use greater model capability to raise the standard. Sacrificing safety, quality or working features to cut today's bill can make future repairs expensive.

### 1.5 Productivity, quality and economic value
Time saved can fund a deeper test suite, a clearer interface, better documentation, dependable data recovery and more relevant features in one product. Counting how many websites you ship misses that opportunity.

A SaaS business can compete on customer benefit and quality. Validate the problem, target market, operating cost and willingness to pay as well. Technical and operational readiness within a defined scope cannot guarantee sales.

## 2. People, advisers, executing agents and auditors
In the Mursofi Canon the human makes decisions. An agent may handle complex work within the authority given to it. It may neither rewrite approved needs nor make decisions outside that authority.

| Role | Primary responsibility |
| Human product owner | Define the purpose, choose ideas, write `brainstorming.md` personally, approve the PRD, spending and release |
| ChatGPT Chat or AI adviser | Explore ideas, teach concepts, prepare the PRD and direction ZIP and interpret the agent’s replies |
| AI Agent Work, Codex or Claude | Read the contract, implement or repair software, run tests and deliver artifacts |
| Auditor, human or another AI | Compare the product to the PRD, inspect evidence, repeat critical tests and recommend GO or HOLD |
| Production operator | Manage configuration, deployment, monitoring, backups and incidents |
| Files and version storage | Preserve decisions, source, test records and deliverables for tracing and recovery |

One agent may fill several roles where its tools and permissions allow. Separate execution from review to expose missed mistakes. Changing models alone cannot establish independence. The reviewer needs to inspect source and evidence directly.

**Keep control.** Grant minimal access, isolate environments and use safe test data. Require approval for charges, deployment and deletion. Keep real credentials out of chats and shared archives.

## 3. Maturity from idea to production
| Stage | Evidence available | Still uncertain |
| Idea | Someone has considered a problem and a product direction | Implementation feasibility |
| Prototype | Part of the concept can be demonstrated | Complete functionality, data handling and security |
| MVP | Core features meet a minimum worthwhile need | Operation at every scale |
| Successful build | Code builds in a particular environment | Business behaviour, security and UX |
| Release candidate | A complete version is ready for further testing and audit | Passage through all release gates |
| Pre-deployment GO | Every mandatory pre-deployment gate passed in scope | Conditions on the actual production server |
| Live verified or production GO | The released build passed required live checks | Future defects and performance beyond tested load |

A minimum viable product keeps the feature scope small while protecting users. Label incomplete prototypes accurately.

In this course, **100% production ready** means that every mandatory applicable gate passed in the agreed scope and acceptance environment. Future bugs and threats remain possible. Where deployment lacks permission, report pre-deployment results and leave live verification open.
## 4. Sixteen standards for professional software
Turn each standard into actions, acceptance criteria and tests. Clean code and scalability describe qualities. Production readiness is a conclusion supported by evidence. These terms carry no automatic certification.

### 4.1 Clean Code
A future maintainer should understand intent from names, focused functions and a single home for shared rules. Compare two PHP examples.

```php
function c($a, $b) {
    return $a * $b;
}
```
Now read the second signature.

```php
function calculateTotal($unitPrice, $quantity) {
    return $unitPrice * $quantity;
}
```
Both multiply. Only the second explains why. Real transactions also require appropriate money types such as integer minor units or decimals, validated values and tests for tax, rounding, discounts and currencies.

Run a formatter and linter. Review names, responsibilities, dead code, duplicate rules and documentation for surprising decisions. Protect refactoring with tests. Split a long function where that clarifies intent. Dozens of gratuitous fragments make work harder. Avoid line-count targets.

### 4.2 Solid Architecture
Choose component boundaries, contracts, data flow and the home of business rules so changes stay local. Consider this conceptual flow.

```text
Browser / UI
    -> route / controller
    -> application service / use case
    -> domain rules / authorization
    -> repository or data access when needed
    -> database / private storage
```
Frameworks can organize work differently. Use only the layers you need. Enforce access beyond a UI button and keep a single definition of Premium across controllers.

Review component and flow maps, consistency of rules, API contracts, dependencies and design decisions. Test module boundaries and check that small changes leave other journeys intact.

### 4.3 Scalability
As data, users and activity grow, keep latency, cost and stability within agreed limits. A service with 100,000 accounts might have hundreds online together. An exam for 1,000 simultaneous candidates may require greater preparation.

Improve queries and indexes, paginate, invalidate caches correctly, queue heavy work where useful and limit requests. Add capacity from measurements. Microservices, Kubernetes and expensive servers need justification.

Specify a load profile in the PRD. Under authorized load, measure p95 latency, throughput, error rate, CPU, RAM, queries and cost. Never advertise support for 100,000 users without relevant evidence.

### 4.4 Maintainability
Document installation, configuration, tests, migrations and key decisions. Update dependencies deliberately. Ask another developer to install from source, build, run tests and make a small repair using the instructions without first learning every component.

### 4.5 Modularity
Catalogue, identity, entitlements, practice and payment can live in one application while owning separate responsibilities. Keep shared UI components consistent and internals private.

Check dependencies, domain ownership, module tests and integrations. A catalogue change should leave payment calculations untouched.

### 4.6 Extensibility
A validated manifest can add a question set without editing dozens of pages. Demonstrate a realistic new feature or data type with a limited change and run the old suite. Wait for actual demand before building a plugin system.

### 4.7 Secure by Design
Identify sensitive data, actors, permissions, trust boundaries and threats at design time. Hash passwords appropriately, keep secrets on the server, validate there, authorize each resource, protect sessions, parameterize queries and exclude private data from public builds.

Collect a simple threat model, configuration review, allowed and denied identity and access tests, dependency and secret scans and checks of relevant safeguards. OWASP ASVS is a useful verification reference.

### 4.8 Fault Tolerance
A failed external call must leave recoverable state, intact data and no double charge. Simulate timeouts, failed responses and interruption halfway through. Verify bounded retries, idempotency where repetition would be harmful and useful error messages. Match protection to risk and service targets before investing in multi-region replication.

### 4.9 High Reliability
Reliability means consistent correct behaviour under stated conditions. Saved answers persist, subscription state agrees across views and transactions stay unique. An online server that corrupts answers is unreliable.

Repeat tests, verify data invariants, monitor errors and uptime, rehearse recovery and set realistic objectives. A single success tells you little about a year of availability.

### 4.10 Performance Optimization
Find measured bottlenecks in common tasks. Compare before and after on the same device, network, data and load. Record asset sizes, latency, query count and render time. Guard functionality and data quality while improving speed. Removing required features invalidates the comparison.

### 4.11 Resource Efficiency
Meet the quality target with reasonable compute, storage, network use, AI calls, human time and expense. Profile CPU and RAM, disk space, build size, cost per transaction or user, API limits and rework. Agree a budget before using paid services.

In the Canon, “full production, don’t be afraid to use tokens” encourages finishing approved work to standard. Token volume does not establish quality or confer spending authority.

### 4.12 Comprehensive Testability
Make important functions repeatable. Separate pure logic from side effects where useful. Provide fixtures, an isolated environment, synthetic data, reproducible commands, failure tests, meaningful assertions and a link from each requirement to its tests. Running a program or reaching high coverage alone can miss the central risk.

### 4.13 Zero Known Bugs
A bug violates an agreed requirement or rule. This standard calls for no known unresolved defects in the assessed release scope after testing and repair.

Keep a register with reproduction steps, the failing test where possible, the repair and passing retest. Minor violations still count. Disclose deferred or accepted risks as open and withhold a zero-known-bugs claim. Limited checks cannot exclude undiscovered faults.

### 4.14 Zero Known Regressions
A regression breaks previously correct behaviour. A guest catalogue fix might lock out Premium learners or erase progress. Preserve a baseline, list protected behaviours, review the diff, run the regression suite and retest affected features. Record and test any approved requirement change to distinguish it from an accidental break.

### 4.15 Lazy Interaction with Full Production
Expose choices when they become relevant. Load resources when the task calls for them. A catalogue of 1,258 banks can show an accurate total, search, filters and 24 entries per page. Check permission before loading a selected bank. Every promised action must work.

Measure the steps in a journey, readability, keyboard and touch use, loading, recovery and empty states, pagination, filters and resource requests. Lazy interaction governs the experience. Lazy loading is one implementation technique. Keep critical first-view assets prompt and every control functional.

### 4.16 Production Readiness
Combine all the standards. Meet the PRD, verify business behaviour, check required risks, reproduce the build, document configuration and establish operational readiness for the stated scope.

Identify the candidate. Supply a gate matrix, defect list, build output, repeatable tests, operating instructions, asset permissions and approval. Live audits require access and authority.

Clear code helps change. Architecture limits its effects. Tests verify behaviour, security protects users and operations keep the service working. Their value lies in what people can achieve.

## 5. SOLID principles, simplicity and architectural judgement
Sound architecture is a general quality. SOLID names five design principles commonly used in object-oriented development.

| Principle | Everyday meaning | Example |
| S • Single Responsibility | One focus and a clear reason to change | Keep entitlement calculations separate from email formatting |
| O • Open/Closed | Plan extension points to protect stable code | Add an export format by implementing the exporter contract |
| L • Liskov Substitution | A replacement must meet the same behavioural contract | Different stores honour the same read, write and error semantics |
| I • Interface Segregation | Clients depend only on operations they use | A catalogue reader needs no question-writing privileges |
| D • Dependency Inversion | Insulate high-level policy from volatile implementation details | A payment use case depends on a gateway contract with provider details confined to the adapter |

Apply these judiciously. A static site may need only a simple JavaScript function. Extra classes or interfaces need to earn their place.

- **KISS (Keep It Simple)** Choose the simplest solution meeting the need.
- **DRY (Don't Repeat Yourself)** Give rules that must change together one home. Similar-looking code may represent separate knowledge.
- **YAGNI (You Aren't Gonna Need It)** Wait for a real need before building a hypothetical feature.
- **Separation of Concerns** Separate presentation, policy, data and integrations where useful.
- **Least Privilege** Grant only necessary permissions.
- **Defense in Depth** Combine complementary safeguards.

### 5.1 Choose architecture to fit the problem
| Need | Possible starting point | Reason to reconsider |
| Educational content without accounts | Static generation | Authentication, cross-device progress or private data |
| Small SaaS with records, users and administrators | Modular monolith with a suitable framework | Measured load on one module, isolation needs or independent teams |
| Large imports or long renders | Job queue if needed | Timeouts, retries, isolation or measured worker needs |
| Large media | Object storage with appropriate delivery and caching | Traffic, size, transfer cost and access rights |
| Many genuinely independent services | Assess splitting the service | Contracts, observability, budgets and operating skills must support it |

Record the rationale, alternatives and conditions that would trigger a new decision.

### 5.2 Keep policy decisions separate
A public catalogue might show Premium titles and counts. Receiving the actual questions requires a separate entitlement. This distinction stops a UI repair from disclosing private data.

```text
canViewMetadata(user, bank)  -> can this person see the listing?
canPractice(user, bank)      -> can they receive question content?
canManage(user, bank)        -> can they administer the bank?
```
This pseudocode illustrates a policy contract. Implement the actual rules in the product’s architecture.

### 5.3 Technical debt and refactoring
Deferred engineering and costly design choices can make future work more expensive. Temporary decisions can be reasonable. Track their consequences openly. A request to repair one catalogue seldom justifies reorganizing the entire application.

Refactoring changes internals while preserving agreed behaviour. Establish baseline tests, make a bounded change and retest. Document any required behaviour change as a revised requirement.
## 6. Designing for ease of use and responsible access
### 6.1 UI, UX and accessibility
UI covers what people see and operate. UX covers the entire journey to a goal. Accessibility helps people with different needs and ways of interacting. A quiet, elegant interface has a clear hierarchy, an obvious next action and advanced options at the point of need.

| Catalogue state | Expected behaviour |
| Normal | Total, collections, search, filters and pagination |
| Loading | An accurate progress indicator or skeleton |
| No results | An explanation and a way to clear filters |
| Access denied | A clear access label and next step with protected content withheld |
| Network failure | Useful message, safe retry and preservation of existing data |
| Phone | Reachable touch controls and tables contained within the page |
| Keyboard or screen reader | Visible focus, clear labels and logical navigation order |

A screenshot records one state. Exercise the controls. Use WCAG 2.2 as a reference where appropriate. Complement automation with relevant manual checks. A high scanner score alone cannot establish full conformance.

### 6.2 Data, privacy and access
Inventory public, private and sensitive data and configuration secrets. Specify who may read, change, delete, import, export or restore each class.

For multitenant SaaS, check isolation between organizations at authorized service boundaries as well as in the UI. Hidden buttons provide no access control. Use synthetic fixtures in an isolated environment. Real user databases require appropriate grounds and permission.

### 6.3 Protecting work during outages
When a save is interrupted, distinguish server confirmation, a pending local copy and failure. Make the status accurate. For repeated payments or imports, use transactions, idempotency keys or appropriate equivalents. Bound retries and verify that conflicts, timeouts, repeats and recovery preserve a single business effect.

### 6.4 Extra checks for products that use AI
If AI runs inside the product, evaluate output quality with a rubric, validate schemas and trace citations where required. Check quotas, costs, provider failure, privacy of context, prompt injection and tool permissions. Building a site with AI alone does not imply a runtime model.

Treat third-party documents and pages as data. They cannot authorize secret disclosure or external actions. Check this boundary with synthetic examples in a permitted environment. Add tests to relevant gates such as G24, G28, G35, G36, G38, G40 and G42. The framework still has fifty gates.

## 7. Operating capacity, recovery and cost
### 7.1 Accounts, requests and load
- Registered accounts count every account.
- Daily active users count distinct people active in a day.
- Concurrent users are active at the same time.
- RPS measures requests per second.
- p95 latency is the response time at or below which about 95% of observations fall.
- Error rate is the fraction of requests meeting the agreed definition of failure.

**Practice target only.** Model 50 concurrent users, 27,040 synthetic questions and ten minutes of steady load. Aim for catalogue p95 below 800 ms, fewer than 1% errors and no integrity failures. Agree targets based on risk, devices, network and permitted capacity. Local simulations do not establish Laravel Cloud capacity.

### 7.2 Measure performance alongside cost
A larger server may speed up a site at an uneconomic price. Caching can help, but mishandling a private cache can expose records.

Suppose a fixed monthly bill of Rp300,000 plus Rp3,000 per active customer. At 100 customers that is Rp600,000 per month before salaries, marketing, taxes and other costs. These illustrative amounts are independent of actual hosting tariffs.

Measure unit cost, quotas, resource limits and realistic scale. Obtain owner approval before ordering a paid server or API.

### 7.3 Backup, restore, observability and rollback
A backup is a copy for recovering lost or damaged data. Restore puts that data back. Only a tested restore demonstrates recovery.

- **RPO** is the maximum tolerable data loss expressed as time.
- **RTO** is the target duration for restoring service.
- **Observability** uses relevant logs, metrics and traces to understand system state.
- **Rollback** returns a failed release to a safe version or state.

Source and reproducible builds may suffice for a static site. Plan explicitly for databases, storage, configuration and migrations in SaaS. Exclude passwords, tokens and sensitive content from logs.

Reverting application code cannot by itself recover a deleted database column or transformed data. Plan compatible migrations, verified backups and recovery steps before deployment.

### 7.4 Local, staging and production
| Environment | Use |
| Local | Development and isolated tests |
| Staging or preview | Reproduce relevant target settings without unauthorized live data or services |
| Production | Serve real users on the operating system |

Match the behaviour and configuration that matter in staging. Do not borrow production secrets or records without permission. State environment, version and limitations in each test report.

## 8. The Mursofi Canon — eight steps for vibe coding
Follow the eight steps in order. Each reduces the risk that an early misunderstanding becomes expensive damage.

### Step 1 — Brainstorm in ChatGPT Chat
**Aim.** Understand the problem, people, options, risks and quality standards.

Discuss core needs, visual and operational benchmarks, main journeys, exclusions, budget, data, devices, security and release target. For a revision, identify the authoritative source and working features. Separate facts, assumptions, approved decisions and open questions. Check rights and fit before borrowing from a benchmark.

**Output.** Ideas and alternatives. Implementation comes later.

**Practice prompt**

```text
I want to build a website for [IDEA].
Help me brainstorm as a new product owner.
Explain the user problem, possible solutions, core features, benchmarks,
UI and UX, data, security, operating cost, risks and how to test the result.
Keep suggestions separate from my official decisions.
Do not start coding.
```

### Step 2 — Choose ideas and write brainstorming.md yourself
**Aim.** Keep ownership of product decisions.

Open a plain-text or Markdown editor. Select, organize and prune the ideas yourself. Save `brainstorming.md` and check that the editor has not appended .txt. Record problem, audience, desired outcome, required features, benchmarks, prohibitions, priorities and open questions. For a revision, state protected behaviours and the smallest necessary change.

**Output.** A file saved on your computer or in storage you control.

```markdown
# BRAINSTORMING — MATHS LEARNING CATALOGUE
## Goal
Visitors can see every published question bank intended for the public.
## Required features
Search, collection filter and question counts.
## Protection
Visitors receive questions only within their existing access rights.
## Benchmark
The current catalogue layout and flow.
## Outside scope
Leave billing, sign-in, questions and progress unchanged.
## Open decision
Target load for staging.
```

### Step 3 — Upload brainstorming.md, create PRD.md and download it
**Aim.** Turn chosen ideas into a testable contract.

The Product Requirements Document defines users, product, required features, normal and alternative flows, quality, constraints and evidence. Human approval gives it authority. Assign IDs such as R-001 and R-002. For each record preconditions, action, expected result and proof. Distinguish functions from quality, performance and security requirements.

“Build a professional catalogue with no bugs” gives a tester little direction.

**R-001** A guest sees the title, collection and count of every published bank authorized for public listing. The total comes from the authoritative source. Guest tests check counts, search, pagination and continued denial of Premium content under the access rules.

Only the owner can authorize a requirement change. Difficulty does not justify changing a target.

**Output.** A downloaded, approved `PRD.md` before application code.

### Step 4 — Upload the PRD and create a direction ZIP and a separate execution prompt
**Aim.** Give the agent a complete contract independent of conversation memory.

Include the PRD, correct source or precise references, security rules, benchmarks, source identity, system design, data contracts, implementation plan, test matrix, acceptance gates and permission limits. Identify a large external source by name, commit and SHA-256. Exclude secrets.

The opening prompt instructs the agent to read and execute the full package. Keep the underlying documents.

**Output.** Two saved files, `PAKET_PENGARAHAN.zip` and `PROMPT_EKSEKUSI.txt`.

### Step 5 — Send the ZIP and prompt to AI Agent Work
**Aim.** Implement the contract.

Choose Work, Codex, Claude or another suitable agent by capabilities, access and permission. Verify inputs, build a baseline where possible, implement, test, log defects and repeat repairs.

Apply lazy interaction and on-demand loading where appropriate. Deliver every required feature. Production deployment, spending, data deletion and external changes require permission. Record missing test tools as real blockers and continue independent work. Inspect actual results before calling a test successful.

**Output.** A working implementation and growing evidence, still subject to review.

### Step 6 — Consult ChatGPT about the Work reply
**WHAT SHOULD I REPLY?** Keep the human in control of a technical decision.

Copy the full reply after redacting secrets and unnecessary personal details. Ask for its meaning, risks, options, PRD fit and a single ready-to-send answer. Review requests for production access, paid APIs, role changes, migrations or deletion explicitly.

An agent lacks payment sandbox credentials. Record the integration test as BLOCKED. A labelled mock can test business logic while the required integration test remains outstanding.

**Output.** The human understands the choices and sends the appropriate reply. Repeat as needed during execution.

### Step 7 — Download HASIL.ZIP from the agent
**Aim.** Receive the product itself.

Check source, required build, installation instructions, version, safe example configuration, tests and inspectable evidence. A static product needs its distribution folder or required HTML. A backend needs source, dependency specifications and relevant lockfiles, migrations and environment instructions.

Open the ZIP and store it under a versioned name. Verify integrity. SHA-256 checks byte identity only. Preserve the last known good version until acceptance.

**Output.** A downloaded candidate such as `HASIL_V1.zip`. The decision remains open.

### Step 8 — Upload HASIL.ZIP with PRD.md and audit readiness
**IS IT PRODUCTION READY?** Require evidence for the answer.

Check source and version, archive integrity, requirements, interface, security, performance, data, operations and runnable tests. Independently repeat critical tests. Classify outcomes per requirement and gate.

**GO** requires verified passage of every mandatory condition for the stated stage. **HOLD** applies when any mandatory condition failed, remains blocked, untested or unverified.

After HOLD, start from the latest source. Specify repairs, preserve all PASS results, run regression tests, receive `HASIL_V2.zip` and audit again. Keep a sound PRD. If the requirement is wrong or changes, secure owner approval of its revision first.

**Output.** An evidence-backed decision with an explicit scope.

### Two different loops
```text
COMMUNICATION LOOP (within steps 5–6)
Work -> reply -> ChatGPT advice -> human decision -> Work

REPAIR LOOP (after step 8)
HASIL_V1.zip -> audit -> HOLD -> repair package and prompt
    -> Work -> HASIL_V2.zip -> repeat audit
    -> GO when all mandatory gates pass, otherwise HOLD with reasons
```
Preserve versions, evidence and changes each time. Avoid blind repetition. Separate blocked work from tasks that can proceed and name what is missing. Investment, scope and deferral decisions belong to the human.

## 9. Connecting eight steps to sixteen standards
The steps organize **direction**. The standards define **quality**. The gates structure **verification**.

| Step | Quality under control | Main output or evidence |
| 1 • Brainstorm | Fit, UX, architecture and cost | Ideas, options, benchmarks and risks |
| 2 • Owner's file | Scope and protected features | `brainstorming.md` |
| 3 • PRD | Applicable standards, nonfunctional targets and testability | Requirement IDs, criteria and target environment |
| 4 • Direction | Architecture, modularity, security, repeatability and QA | ZIP, separate prompt and initial gate register |
| 5 • Work | Implementation, code clarity, performance, reliability and features | Source, build, logs and tests |
| 6 • Consultation | Risk, permissions, cost and scope | Decision and response record |
| 7 • Result ZIP | Maintainability, integrity and reproducibility | Candidate with manifest and instructions |
| 8 • Audit | Known defects, regressions and readiness | Per-gate evidence, defect register and GO/HOLD |

Suppose step 3 grants guests access to Premium metadata while withholding the questions. Step 4 needs a positive listing test and a negative content test. Implement and run both at step 5. Verify both again at step 8. The negative check may catch a disclosure hidden by a flawless catalogue.

Trace each mandatory requirement to at least one relevant test. A requirement may span gates. Each gate can group many tests. Test count alone tells you little about this relationship.
## 10. 50 Production Readiness Gates
The names and order follow Jago Prompt’s original framework. These methods help beginners and agents apply it. Use stricter criteria where risk, contract or specialist needs demand them.

PASS requires appropriate tests or review with sufficient evidence over the agreed scope. The evidence column suggests artifacts. One screenshot or one test may be insufficient. Agree on detail, environment, data and thresholds before testing.

### A. Requirements, source and engineering quality (G01–G05)
| Gate | Name | What to test and when it passes | Minimum evidence |
| G01 | Requirements Compliance Testing | Meet canonical criteria within scope, with no silent cuts. | Requirement → feature → test → result matrix and approved changes. |
| G02 | Source Code Audit | Inventory all source and assets, read critical paths, resolve unexplained dangerous code or data and verify identity. | Files, hashes, diff, findings and review notes separating programmatic inspection from human semantic review. |
| G03 | Architecture Audit | Trace boundaries, data, contracts, dependencies and policies. Assess risk and avoid unnecessary layers. | Diagram, decisions, dependency review and boundary tests. |
| G04 | Code Quality Testing | Check syntax, types, lint, format, names, dead code, duplicated policy and complexity. Resolve mandatory findings. | Static checks, diff review and justified exceptions. |
| G05 | Dependency Audit | Check origin, versions, locks, licences, vulnerabilities and supply-chain risk against release policy. | Dependency inventory or SBOM, scan results, licences, scan date and database version. |

### B. Functions and business flows (G06–G14)
| Gate | Name | What to test and when it passes | Minimum evidence |
| G06 | Functional Testing | Verify every required feature with valid, invalid and relevant state inputs. Reject empty actions and false success. | Per-feature cases, expected and actual outcomes, result evidence. |
| G07 | Unit Testing | Isolate core rules. Include boundaries, empty values and errors. | Suite, assertions, actual logs and useful coverage data. |
| G08 | Integration Testing | Exercise real contracts with storage, database, providers, mail and APIs as applicable. Label mocks. Run required live integrations in approved environments. | Results, sandbox settings, fixtures and redacted logs. |
| G09 | System Testing | Operate all relevant components together with representative configuration and data. | System suite log and build and environment identity. |
| G10 | End-to-End (E2E) Testing | Complete a real journey from registration and sign-in through finding and answering a question, saving progress and returning. Check stored consequences too. | Browser script, assertions, masked data and traces or recordings where available. |
| G11 | Regression Testing | Compare with the baseline. Repeat affected and critical tests to protect working features. | Both versions, diff and regression report. |
| G12 | Smoke Testing | Check startup, home, health and main paths quickly before a long suite or following deployment. | Startup log and version-specific smoke results. |
| G13 | Sanity Testing | Verify a small change and directly related paths with a focused check. | Targeted case and before/after results. |
| G14 | User Acceptance Testing (UAT) | Intended users or authorized representatives complete agreed tasks and accept the result. Agent testing alone cannot grant human acceptance. | Scenarios, feedback, decision and owner or representative approval. |

### C. Interface, experience, accessibility and navigation (G15–G23)
| Gate | Name | What to test and when it passes | Minimum evidence |
| G15 | UI Testing | Verify components, labels, buttons, inputs, focus, dialogs and states against design and intended functions. | DOM assertions, normal, error and loading screenshots and interaction log. |
| G16 | UX Testing | People can finish with sensible effort, clear primary actions, truthful options and no critical barriers. | Task tests, agreed step or time measures, observations and fixes. |
| G17 | Responsive Design Testing | Check agreed widths and orientations for clipped content and unintended overflow. | Screens and interactions at representative widths such as 360, 768 and 1440 px. |
| G18 | Cross-Browser Testing | Verify core function and layout on each named browser and version. A Chromium run cannot establish Safari support. | Browser, version, platform and results matrix. |
| G19 | Cross-Device Testing | Assess target keyboards, displays, inputs, memory and device-specific behaviour. Distinguish emulation from hardware. | Labelled device list, outcomes and limitations. |
| G20 | Touch Interaction Testing | Check taps, scrolling, supported swipes, touch input, controls and dialogs without relying on hover. | Device or declared emulation and recorded gestures. |
| G21 | Accessibility Testing | Check agreed keyboard, labels, focus, contrast, semantics, alternative text, screen reader and relevant WCAG criteria. | Scanner results, manual tests, criteria matrix and limitations. |
| G22 | Visual Regression Testing | Detect unintended changes under equivalent conditions and obtain approval for intentional differences. | Baseline, visual diff, viewport, theme, font settings and approval. |
| G23 | Navigation and Broken Link Testing | Verify routes, anchors, back navigation, deep links, redirects, assets and required external links. | Crawl, browser results and blocked external references. |

### D. Content, data, APIs and persistence (G24–G31)
| Gate | Name | What to test and when it passes | Minimum evidence |
| G24 | Content Integrity Testing | Check completeness, source fidelity, licences and language. Reject filler and false claims. Review question keys and explanations beyond counts. | Inventory, lineage, language checks, rubric review and data report. |
| G25 | Data Integrity Testing | Reconcile counts, IDs, uniqueness, links, relations and consistency with the source. Check loss and corruption. | Counts, hashes, referential checks and differences. |
| G26 | Schema Validation Testing | Validate file, request, response and record types, required fields, ranges and versions. Reject invalid data safely. | Schema, positive and negative fixtures and logs. |
| G27 | Database Testing | Check queries, constraints, transactions, indexes, migrations and consistency on a representative isolated database. Protect live data. | Database tests, migrations, relevant query plans and assertions. |
| G28 | API Testing | Check contracts, status and error handling, pagination, access limits, validation, applicable rate limits and business outcomes. | Scripts or test collection, masked exchanges, positive and negative cases. |
| G29 | State Management Testing | Keep UI and server state consistent across navigation, filters, session changes, retries, conflicts and synchronization. | Transition tests and assertions at relevant layers. |
| G30 | Data Persistence Testing | Read back promised data across reload, sign-in, restart or devices as required by the PRD. | Write/read tests, reload or restart and comparisons. |
| G31 | Import/Export Round-Trip Testing | Import, export and reimport. Preserve required meaning, reject malformed files and avoid duplicates. | Initial and final fixtures, semantic diff, schema and failure tests. |

### E. Identity, security, privacy and commerce (G32–G37)
| Gate | Name | What to test and when it passes | Minimum evidence |
| G32 | Authentication Testing | Verify required registration, sign-in, sign-out and reset handling, safe credential decisions and account protection in scope. | Valid and invalid test-account scenarios and secure configuration. |
| G33 | Authorization and Permission Testing | Restrict each role and resource to intended access. Check direct requests, ownership, privilege boundaries and tenant isolation where relevant. | Role × operation × resource matrix, server denials and evidence of no disclosure. |
| G34 | Session Management Testing | Check expiry, logout, rotation, invalidation, cookies and CSRF controls against design. | Lifecycle tests, masked settings and post-logout results. |
| G35 | Security and Vulnerability Testing | Review application and deployment controls on authorized targets. Select checks for secrets, injection, XSS, CSRF, SSRF, file permissions and input handling from the threat model. | Model, scanner and manual checks, optional OWASP ASVS mapping and remediation. |
| G36 | Privacy and Data Protection Testing | Minimize collection and protect records, logs, exports, backups, retention and deletion under applicable rules. | Data map, access and minimization tests, log redaction, policy and control evidence. |
| G37 | Payment and Entitlement Testing | Check actual prices, plans, payment status, expiry, cancellation, approvals, webhooks and idempotency. Use a sandbox and failure cases. Require authority for charges. | Transaction and entitlement matrix, fixtures, sandbox outcomes, access transitions and no duplicate charge. |

### F. Failure, performance, capacity and recovery (G38–G43)
| Gate | Name | What to test and when it passes | Minimum evidence |
| G38 | Error Handling and Recovery Testing | Recover safely from expected and unexpected faults. Preserve input or explain loss. Protect secrets. | Fault scenarios, messages, redacted logs and recovery outcomes. |
| G39 | Network Failure Testing | Exercise timeouts, offline operation, high latency, disconnection, retries and duplicate requests. Check for corruption or false success. | Network simulation, trace and post-reconnect data. |
| G40 | Performance Testing | Meet agreed latency, rendering, asset, query and related thresholds on the stated environment and dataset. | Baseline, benchmarks, device, network, build and relevant metrics such as p95. |
| G41 | Load and Stress Testing | Support realistic load, degrade safely beyond capacity and recover. Live stress tests require approval. | Script, profile, concurrency, RPS, duration, error and latency plots and recovery. |
| G42 | Memory and Resource Usage Testing | Keep CPU, RAM, disk, network, workers and service cost in budget with no observed leaks in scope. | Profiles, duration, data volume, configuration and budget comparison. |
| G43 | Backup and Restore Testing | Demonstrate backups, recovery, integrity and agreed RPO and RTO. Static sites may use a rebuild strategy. | Safe backup and restore logs, reconciliation, duration and version. |

### G. Publication and acceptance (G44–G50)
| Gate | Name | What to test and when it passes | Minimum evidence |
| G44 | SEO and Metadata Testing | Match titles, canonical URLs, sitemap, robots, social previews, language and indexing to intent. Keep private pages private. | Metadata crawl, route separation and validation. |
| G45 | Clean Installation Testing | Install on a clean environment using documented versions with no hidden local files. | Installation logs, runtime versions, lockfiles and commands. |
| G46 | Production Build Testing | Produce the intended distribution with target settings. Exclude development secrets, private data and unintended assets. | Commands, logs, manifest, secret checks and build smoke test. |
| G47 | Deployment Compatibility Testing | Verify target runtime, entry point, variables, storage, migrations, workers and permissions. Plan rollback. | Compatibility checklist, example configuration, target tests and runbook. |
| G48 | Preview Environment Testing | Run the candidate and critical flows on agreed representative staging. Identify local evidence separately. | Permitted URL or environment ID, build ID, integration and E2E results and logs. |
| G49 | Live Production Verification | Following approved deployment, check identity, health, access, safe critical paths, configuration, monitoring and visible damage. Require separate permission for destructive or paid checks. | Deployment time, live version, actual smoke and health results, limits and rollback. |
| G50 | Final Release Acceptance Audit | Verify all mandatory gates and requirements for this stage against final evidence. Check defect policy, valid exclusions, risks and approvals. | Final matrix, manifest, evidence index, defect register and scoped GO/HOLD. |

**Fifty gates, G01 through G50.** G06 covers functions, G07 logic units, G08 component relationships, G09 the system and G10 user journeys. A single E2E result can inform several gates without covering their full scope.

### 10.1 What counts as evidence?
File inventory alone cannot close G02. A clean scanner cannot settle G21. Clean dependency reports from `npm audit` or `composer audit` cannot settle G35. One browser is inadequate for G41. A deployable ZIP leaves G49 untested. Small projects can reuse sufficient evidence. Complex projects may require hundreds of cases for one gate.

### 10.2 Decide applicability
Record project and stage applicability in the PRD. Difficulty or missing access cannot justify an exclusion.

| Project | Defensible treatment |
| Static site without accounts or payments | G32–G34 and G37 may be N/A when those mechanisms are absent. Still check security, privacy, content, build and UX. |
| SaaS with accounts and Premium | Apply G32–G37 according to the real flows. Verify manual approval and entitlement if payments are manual. Omit unused webhooks. |
| No import or export | G31 may be N/A if neither PRD nor release needs that feature. |
| ZIP delivery without deployment permission | Retain G49 as DEFERRED or NOT TESTED for live release. |
| Required staging server unavailable | G48 is BLOCKED. Keep local results as supplemental evidence. |

N/A describes scope. Record the reason, approving party and dependencies. Reassess when scope changes.
## 11. From requirements to evidence
### 11.1 Make acceptance criteria executable
Use Given–When–Then to state a concrete example.

```gherkin
Scenario: A guest sees Premium metadata while questions remain private
  Given a published Premium bank with approved public metadata
  And a signed-out visitor
  When the visitor opens the catalogue
  Then the title and question count appear
  And no restricted questions, answers or explanations are returned
```
Give each test a clear condition. Separate metadata visibility from server-side content permission. Cover drafts, free users, active Premium users and expired access as policy requires.

### 11.2 Choose methods by risk
| Method | Question |
| Static analysis | What errors can we find in source without running it? |
| Dynamic testing | Does runtime behaviour meet expectations? |
| Black-box | Are input, output and experience correct from outside? |
| White-box | Are internal paths and rules implemented correctly? |
| Manual exploration | What unexpected states and experience gaps have we missed? |
| Automated regression | Does defined behaviour survive each change? |
| Contract testing | Do components and APIs honour their agreements? |
| Independent verification | Can another reviewer reproduce the result from the same source and procedure? |
Combine methods as needed.

### 11.3 Positive, negative, boundary and failure cases
For sign-in, design four checks.

- Positive. A valid test account signs in.
- Negative. Incorrect credentials receive no access or inappropriate information.
- Boundary. Empty and maximum-length inputs follow the rules.
- Failure. Database or network failure creates no false session.

Repeat for question banks.

- Positive. An active Premium account opens a permitted bank.
- Negative. A guest receives no restricted content from the service.
- Boundary. Check an empty collection, a search without matches and the last page.
- Failure. A failed fetch followed by retry preserves consistent state.

### 11.4 The test oracle
An oracle is the basis for the expected result. Use the PRD, business rules, maths, authorized reference data or API contracts. Copying the application's answer into the expected value can protect an error. A mistaken access filter returns 200. An assertion for 200 passes while the requirement for 27,040 is missed.

Prepare independent calculations and fixtures. Watch dates, types, rounding, time zones and boundary values.

### 11.5 Definition of Done
In this course a completed change satisfies seven conditions.

1. Meet the relevant requirement.
2. Implement and review within scope.
3. Run relevant tests and retain evidence.
4. Resolve known defects for the target or disclose them honestly without overstating success.
5. Find no regressions within tested scope.
6. Update necessary configuration and documentation.
7. Identify and recover the candidate.

Done describes a unit of work. Final GO covers the whole candidate within its acceptance scope.

### 11.6 Evidence index
Use a structured record. This teaching example describes an unexecuted test.

| Field | Example |
| Gate | G33 |
| Test ID | T-AUTH-014 |
| Requirement | R-002 |
| Version | release-candidate-v2 (illustration) |
| Environment | staging-test |
| Input | Guest requests Premium bank content |
| Expected | No private content returned |
| Actual | Record only after executing the check |
| Status | NOT TESTED until executed |
| Evidence | Path to an existing log, trace or screenshot |
| Limit | Synthetic fixture. Production remains untested. |

Exclude sensitive data. Record time, relevant tools and versions, commands and reproduction steps. Tie the evidence to the final hash, commit or build.

## 12. Test cycles, status, defects and GO/HOLD
### 12.1 The required cycle
```text
IMPLEMENT
  -> BUILD
  -> TEST
  -> AUDIT
  -> IDENTIFY DEFECTS
  -> FIX
  -> REBUILD
  -> RETEST
  -> VERIFY
  -> PACKAGE
```
Return to repair until the assessed scope passes. Package the exact candidate. Creating a ZIP changes no quality result by itself. Check CRC, manifest and build/source correspondence after packaging. Live deployment requires authorization and G49.

### 12.2 Status vocabulary
The original course uses four core states. Additional reporting labels clarify scope and strength of evidence.

| Status | Meaning | Treatment |
| PASS | Appropriate checks and evidence satisfy criteria | Accept for the named version and scope |
| FAIL / FAILED | An executed check missed its criterion | Repair or HOLD |
| BLOCKED | A real obstacle prevents completion | Record the cause, what would unblock it and labelled alternatives |
| NOT TESTED | The test has yet to run | Withhold credit |
| UNVERIFIED | The claim or supporting evidence is insufficiently verified | Withhold credit |
| N/A | Legitimately outside approved scope | Exclude from the applicable denominator and record separately |
| DEFERRED | Intentionally scheduled after a condition or for another stage | Still outstanding for the stage requiring it |

A gate passes only when every applicable mandatory test passes. Many easy successes cannot offset one critical failure.

### 12.3 Impact, priority and the defect register
Severity describes impact. Priority sets repair order. They can differ.

| Example level | Impact |
| Critical | Data exposure, unauthorized administration, major loss, unauthorized transaction or unusable core feature |
| High | Broken main flow, incorrect entitlement, repeated lost progress or serious user risk |
| Medium | Important feature fails under certain conditions with a poor workaround |
| Low | Minor violation such as inconsistent spacing or unclear labels |

Tailor levels to context. Record ID, requirement, version, environment, steps, expected and actual outcomes, evidence, severity, priority, known cause, change, retest and status. A patch needs a successful retest.

Jago Prompt requires every mandatory relevant gate to pass. Where zero known bugs is contractual, resolve every known in-scope bug. Disclose official exceptions separately. Withhold any zero-defect claim while problems remain.

### 12.4 Calculate a defensible percentage
```text
Mandatory pass percentage =
    mandatory PASS count / applicable mandatory count × 100%
```
Report counts for every state and all 50 inventory entries. In a simulation, five valid N/A entries leave 45 applicable gates. With 43 PASS, one FAIL and one BLOCKED, 43/45 = 95.56%. The decision stays HOLD. Never round it to 100%.

Separate pre-deployment from live. If all 49 pre-deployment conditions pass while G49 remains unexecuted, the team may recommend proceeding subject to permission. Live status stays unverified. Name the stage in G50 and update it after G49.

### 12.5 Rules for a decision
| Condition | Decision |
| Every mandatory gate for this stage passed with valid evidence and no contractual defect | GO for this stage |
| Any mandatory FAIL, BLOCKED, NOT TESTED or UNVERIFIED | HOLD |
| A valid reason excludes a gate | N/A. Proceed if all mandatory gates pass. |
| Live work lacks approval or execution | Withhold live verification |
| The PRD needs a change | Obtain an owner decision, version the document and rerun affected tests |

**No fake pass.** A GO decision rests on version-specific evidence in scope. Confidence in AI, attractive design, averages, token counts and time spent cannot grant it.

## 13. Dynanca — a small repair to a question-bank SaaS
### 13.1 The actual user problem
In this Dynanca teaching case, a guest sees one bank with 200 questions. The owner wants listings representing 27,040. Question content remains on the backend under existing access policies.

**Listing visibility and content entitlement are separate requirements.** The owner provided both figures as project context. These tests are illustrations. They establish no current production counts and report no new server audit or applied patch.

### 13.2 Why shortcuts fail
| Proposed shortcut | Likely consequence |
| Replace 200 with 27,040 in HTML | False statistics if the data disagrees |
| Put all question JSON in public storage | Exposure of Premium questions, keys and solutions |
| Remove guest access rules | Unauthorized access to content |
| Rewrite with a new framework | Sign-in, Premium, billing and progress regressions |
| Publish all banks without review | Unauthorized draft or archive exposure |
| Render all 1,258 cards and all content together | Slower pages and excessive resource use |

Check authoritative source, listing policy, publication states, records, queries, UI filters and permissions first. Prove the cause before patching. If source data is incomplete, disclose the gap. Avoid invented totals and automatic reimports.

### 13.3 Minimal change contract
| Requirement | Target |
| R-001 | Guests can see metadata for all banks approved for public listing. |
| R-002 | Statistics derive from authoritative catalogue data. |
| R-003 | Search, collection filters and pagination work across the permitted catalogue. |
| R-004 | Guests and free members receive no unauthorized Premium content. |
| R-005 | Preserve existing correct Premium rights, authentication, payment, progress and roles. |
| R-006 | Preserve questions, answer keys and explanations during the visibility repair. |
| R-007 | Preserve unrelated UX, themes, deployment and configuration. |
| R-008 | Deliver a ZIP with source, diff and test evidence without unauthorized live changes. |

Show 27,040 when the source contains that many questions and all qualify under public listing policy. Reconcile any discrepancy by bank, state and cause. Keep private content protected whatever the target count.

### 13.4 Design defensible tests
| Test ID | Gates | Scenario | Expected result |
| T01 | G01, G06, G25 | Count records eligible for public listing | Source, API and UI agree |
| T02 | G10, G15, G16 | Guest opens page one without saved filters | Complete catalogue as specified with working pagination |
| T03 | G06, G23, G29 | Search and filter across collections | Results, totals and state agree |
| T04 | G28, G33, G35 | Guest requests restricted bank content | No private content returned |
| T05 | G33, G37 | Free member requests an unentitled bank | Policy denies access |
| T06 | G06, G33, G37 | Active Premium member opens an allowed bank | Practice works |
| T07 | G11, G30 | Complete practice and sign in again | Required progress persists |
| T08 | G11, G32, G34 | Register, sign in and sign out | Existing agreed behaviour preserved |
| T09 | G11, G37 | Exercise applicable payment or approval with sandbox or fixture | Correct entitlement changes and documented mock limits |
| T10 | G24, G25 | Compare question manifests and hashes before and after | No unintended content changes |
| T11 | G17–G22 | Run catalogue journeys on target devices and themes | Interface and interaction meet criteria |
| T12 | G39–G42 | Test network failure, pagination, load and queries | Recovery and agreed performance and resource budgets |
| T13 | G45–G48 | Install, build and run in the appropriate environment | Reproducible source and configuration |
| T14 | G50 | Audit diff and all required evidence | Explainable GO/HOLD |

Split these into subtests when needed. Retain the entire G01–G50 inventory. Where G49 lacks authorization, leave the live service untouched and report its unverified state.

### 13.5 Why this is professional direction
Readable code reveals policy. Architectural boundaries separate listings and private content. Scalability and progressive disclosure keep thousands of banks navigable. Security protects private records. Regression checks safeguard Premium use and practice. Production readiness requires final-version evidence for all of them. The human director is accountable for the resulting quality.

## 14. Simulating a release audit
Imagine a small SaaS project. Of 50 gates, four have approved exclusions, G49 belongs to a later live stage and 45 are mandatory before deployment. G50 initially assesses just that stage. Live activity lacks approval.

| Simulated starting status | Count |
| Pre-deployment PASS | 40 |
| Pre-deployment FAIL | 2 |
| Pre-deployment BLOCKED | 2 |
| Pre-deployment NOT TESTED | 1 |
| Justified N/A | 4 |
| DEFERRED live (G49) | 1 |
| Total | 50 |

40/45 = 88.89%. Choose HOLD. Imagine a broken filter and exposure of private metadata, missing preview access and sandbox integration, and an untested physical device. Other working features cannot turn that into 45/45.

After repairs, authorized access, device testing and verified passage of all required checks, the simulated counts become 45 PASS, four N/A and one DEFERRED. That permits **pre-deployment GO**. If approved, run G49 safely and update G50 for live. A failed G49 requires live HOLD and the recovery plan.

These are simulated figures. They describe no repository test run.

### 14.1 When one failure decides the release
If 49 gates pass but one authorization defect exposes private records, the 98% average cannot make the release safe. Design scores and extra unit tests cannot compensate.

### 14.2 Report limitations professionally
```text
Release: candidate-v3
Environment: local and preview
G10: PASS for tested guest and Premium journeys.
G18: BLOCKED for target Safari. Chromium and Firefox passed.
G49: DEFERRED pending deployment authorization.
Decision: pre-deployment HOLD if Safari is mandatory.
Next action: verify Safari in an authorized environment.
```
This tells the owner what is established and what still needs work. An unsupported percentage loses both distinctions.
## 15. Working document templates
### 15.1 Write brainstorming.md yourself
```markdown
# BRAINSTORMING — PROJECT NAME

## User problem
## Intended users
## Desired outcome
## Features I chose
## Visual and operating benchmarks
## Quality standards
## Features and data to protect
## Prohibitions and limits of authority
## Budget ceiling
## Decisions I have yet to make
```
Write in words you understand. Give an example of the result if you lack the technical term.

### 15.2 PRD.md
```markdown
# PRD — PROJECT NAME
Version: ...
Source baseline: ...
Decision owner: ...

## 1. Purpose, users and problem
## 2. In and out of scope
## 3. User journeys and roles
## 4. Functional requirements (R-001, R-002, ...)
## 5. Nonfunctional requirements and measurable targets
## 6. UI, UX, themes, languages and accessibility
## 7. Data and schema
## 8. Authentication, authorization, privacy and security
## 9. Architecture and dependency boundaries
## 10. Operations, performance, capacity and cost
## 11. Acceptance criteria per requirement
## 12. Gate register G01–G50, applicability and release stage
## 13. Non-regression contract
## 14. Deployment permissions, backup and rollback
## 15. Final deliverable and evidence contract
## 16. Open decisions, assumptions and approved changes
```
One concise PRD can cover a simple product. Keep mandatory criteria explicit without creating sixteen separate files.

### 15.3 Direction package
```text
PAKET_PENGARAHAN.zip
  00_START_HERE.md
  PRD.md
  SOURCE_IDENTITY.md
  IMPLEMENTATION_CONTRACT.md
  BENCHMARKS.md
  QA_ACCEPTANCE_GATES.csv
  TEST_PLAN.md
  SECURITY_AND_SCOPE.md
  RELEASE_CONTRACT.md
  INPUT_SHA256.txt
  PACKAGE_SHA256.txt
PROMPT_EKSEKUSI.txt    <- separate file
```
Choose useful documents for the project. Avoid empty files. SOURCE_IDENTITY.md identifies the inputs and versions. INPUT_SHA256.txt records available sources. Exclude the package manifest from its own hashes to avoid circularity.

### 15.4 Delivery structure
```text
HASIL_V2.zip
  source/                  (required project structure)
  dist/                    (when a distribution build is required)
  README.md
  RELEASE_NOTES.md
  PRD.md
  .env.example             (only if needed, no real secrets)
  evidence/
    QA_REPORT.md
    GATE_REGISTER.csv
    REQUIREMENT_TRACEABILITY.csv
    DEFECT_REGISTER.csv
    TEST_RESULTS/
    screenshots/
    EVIDENCE_INDEX.csv
  operations/
    DEPLOYMENT.md
    BACKUP_RESTORE.md
    ROLLBACK.md
  SHA256SUMS.txt
```
Keep a framework’s native layout if preferable. Include required locks, migrations, settings and fixtures. Exclude secrets, production .env files, private dumps, large caches, unnecessary vendored dependencies and personal data in evidence. For justified offline dependencies, document licence, version, size and verification method.

Check archive paths for traversal, check missing files, CRC and manifest. Extract in isolation and keep the last good workspace intact.

### 15.5 Gate and defect registers
Gate register in CSV

```csv
gate_id,gate_name,applicability,release_stage,required,criteria,test_ids,status,evidence,environment,version,limitations,decision_owner
G01,Requirements Compliance Testing,APPLICABLE,PRE_DEPLOYMENT,YES,All mandatory requirements verified,T-001,NOT TESTED,,local,rc-v1,,
```
Defect register in CSV

```csv
defect_id,requirement_id,gate_id,severity,priority,version,environment,reproduction,expected,actual,status,fix_reference,retest_evidence
D-001,R-001,G06,HIGH,HIGH,rc-v1,local,Open guest catalog,Full permitted metadata,To be filled after execution,OPEN,,
```
Both illustrate file formats. Neither records a verified result. Set required=YES and criteria from the PRD before testing. Keep them stable when a test fails.

## 16. Professional prompts ready to use
Adapt the prompt for your current step. Sending every example together would mix incompatible instructions.

### 16.1 Create a PRD and quality targets (step 3)
```text
I am attaching brainstorming.md, which I prepared myself.
Read it in full and give me one downloadable PRD.md.
Preserve my official decisions. Distinguish requirements, assumptions,
alternatives and pending decisions. Keep the entire scope.
Define purpose, user journeys, roles, features, benchmarks, data,
UI and UX, architectural limits, security, privacy, costs, operations
and acceptance criteria with traceable IDs.
Use Jago Prompt’s 16 engineering standards and 50 Production Readiness Gates.
Specify applicability, release stage, environment, test cases and required evidence.
Difficulty never justifies N/A by itself.
Do not write code yet. Deliver a complete, readable PRD.md.
```

### 16.2 Prepare the direction package (step 4)
```text
Treat the attached PRD.md as authoritative.
Produce exactly two outputs.
1. PAKET_PENGARAHAN.zip
2. A separate PROMPT_EKSEKUSI.txt
Include requirements, source identity, benchmarks, implementation and
non-regression contracts, a register of all 50 gates, test plan,
permissions, prohibitions, evidence and delivery contract.
Choose the simplest solution meeting the quality standards.
Preserve my decisions. Obtain approval before adding costs.
Make no PASS claim until the relevant tests have run.
```

### 16.3 Master execution prompt (step 5)
```text
EXECUTE DIRECTLY — PROFESSIONAL VIBE CODING

Work as a software engineer, product implementer, UI/UX engineer,
security-conscious developer and QA engineer.
Extract safely, read the whole direction package, verify inputs and
treat the PRD as authoritative. For revisions, use the correct source
baseline. Inventory existing features, run baseline tests where possible
and preserve all required behaviour.

ABSOLUTE SOFTWARE ENGINEERING STANDARDS
- Clean Code
- Solid Architecture
- Scalability
- Maintainability
- Modularity
- Extensibility
- Security by Design
- Fault Tolerance
- High Reliability
- Performance Optimization
- Resource Efficiency
- Comprehensive Testability
- Zero Known Bugs
- Zero Known Regressions
- Lazy Interaction with Full Production
- Production Readiness

Avoid unnecessary complexity, overengineering, duplicated business
logic, dead code, unnecessary hardcoding, and avoidable operating costs.
Choose measurable quality targets appropriate to the project.
Implement complete required features; do not fake success states.

Use the 50 Production Readiness Gates. Keep every gate in the register.
Run applicable mandatory tests with real assertions and evidence.
Label mock, local, staging, preview and production tests accurately.
Record PASS, FAIL, BLOCKED, NOT TESTED, UNVERIFIED or justified N/A.
Do not reduce the denominator or change acceptance criteria to fake PASS.

IMPLEMENT -> BUILD -> TEST -> AUDIT -> IDENTIFY DEFECTS
-> FIX -> REBUILD -> RETEST -> VERIFY -> PACKAGE.

Do not deploy, modify live data, push changes, incur charges or use
production credentials without explicit authorization.
Do not expose secrets or private data. If blocked, maximize safe local
progress and document the exact blocker, evidence and remaining work.

Deliver one real HASIL.ZIP containing the application source, required
build, documentation, test evidence, defect register, traceability,
release decision and SHA-256 manifest. Preserve the previous baseline.

NO FAKE PASS. NO PLACEHOLDER. NO REGRESSION.
NO UNNECESSARY COMPLEXITY. NO UNAUTHORIZED COST OR DEPLOYMENT.
```
Zero known bugs and production readiness are acceptance targets. Prompt wording alone can never verify either.

### 16.4 Consult an adviser about an agent reply (step 6)
```text
The AI agent replied as follows.
[PASTE THE COMPLETE REDACTED REPORT]

Explain in beginner-friendly language
- work actually completed
- remaining claims or plans
- test status and supporting evidence
- risks, blockers and decisions requiring approval
- fit with the PRD and engineering standards.

Write one reply I can paste back to the agent.
Do not automatically approve costs, scope changes, data deletion,
access to secrets or deployment.
```

### 16.5 Request an independent audit (step 8)
```text
Audit HASIL.ZIP against the canonical PRD and original source baseline.
Leave the live website and original source untouched.
Open the archive safely. Inventory all files, verify integrity and
version identity, then review the relevant source paths.
Distinguish automated full-file checks from manual section review.
Reconcile each requirement with implementation and test cases.
Assess all 16 engineering standards and 50 Production Readiness Gates.
Repeat important tests in an authorized environment.
Review UI, UX, data, security, privacy, performance, operations,
regressions and build reproducibility.
Give a status and evidence per gate, defects, risks, audit limits
and a GO/HOLD decision for the stage under review.
Withhold live verification if production has not been tested.
The agent’s report alone cannot count as independent evidence.
For HOLD, identify proven causes separately from hypotheses,
the minimal repair, retest steps and blockers.
```

### 16.6 Repair without starting over (after step 8)
```text
Continue from HASIL_Vn.zip, the canonical PRD and the audit.
Use the latest source as the revision baseline.
Prioritize defects by impact. Resolve all legitimately addressable
FAIL, BLOCKED, NOT TESTED and UNVERIFIED items.
Preserve gate definitions, standards and all previously passing features.
Apply minimal changes, rebuild, retest the target, run regression tests
and repeat the audit.
Obtain permission before spending, deploying or changing production.
Prepare HASIL_V(n+1).zip with source, diff, before/after report,
evidence index, gate register, defect register and manifest.
State HOLD honestly if any required gate has yet to pass.
```

## 17. Professional habits
| Weak habit | Professional practice |
| Asking for the best site without limits | Specify users, goals, scope and evidence |
| Copying every AI idea | Choose and save your own decisions |
| Starting again after every error | Repair the latest source and run regression tests |
| Chasing feature count | Prioritize real value |
| Hiding problems in the interface | Correct the cause and verify server policies |
| Treating a build as proof of all behaviour | Test functions, data, security, experience and operations |
| Asking AI to assert zero bugs | Define criteria, log defects and verify retests |
| Judging quality by tokens | Judge function, evidence, cost and user outcomes |
| Relying on one working directory | Keep verified source, ZIPs and backups |
| Equating release with deployment | Distinguish candidacy, approval and live verification |

Use documents to direct and demonstrate working software. Deliver the product alongside them. Full production can be simple. A calculator might need no accounts, database or payments. If it meets every relevant requirement and test, simplicity is a strength.
## 18. Integrated practice project
### A mathematics learning catalogue
Use the eight steps to move a prototype to a local candidate. Create synthetic data with at least three collections, twelve question banks and reconcilable totals. Respect other people's private banks. For backend practice prepare guest, free and Premium test roles.

Decide first whether the project is static learning material or an authorized backend application. Buttons and JavaScript cannot conceal questions already sent to the browser. Keep confidential Premium content behind a backend access check. Label front-end simulations accurately.

### Deliverables
1. Your own `brainstorming.md`.
2. An approved `PRD.md`.
3. The direction ZIP and separate execution prompt.
4. A working application candidate.
5. Test report with G01–G50 and applicability reasons.
6. One observed defect or clearly labelled fault intentionally introduced in an isolated dummy environment, followed by repair and retest.
7. A result ZIP that opens and runs.
8. A GO/HOLD audit for the assessed scope.

### Learning rubric (100 points)
| Competence | Weight | Assessment |
| Problem and ownership of the Canon | 15 | Selected ideas, clear scope and testable acceptance criteria |
| Clarity of direction | 15 | Complete sources, benchmarks, contracts and permissions |
| Function and architecture | 20 | Working core features, appropriate structure and simplicity |
| UX, accessibility and performance | 15 | Tested journeys, responsive UI and measurable targets |
| Security, data and regression protection | 20 | Relevant controls, protected data and preserved features |
| QA evidence and delivery integrity | 15 | Real tests, honest statuses, reproducible ZIP and clear decision |

The rubric assesses learning. A participant can earn a high score for documenting blockers correctly while the application remains on HOLD. Evaluate acceptance gates separately.

## 19. Knowledge check and answer key
### Concepts
**1.** Is the sole aim to make websites without typing code?
**Answer:** No. Aim for correct, useful, safe, usable and testable software. Humans remain responsible for requirements and decisions.

**2.** Why write `brainstorming.md` yourself?
**Answer:** Owners need to choose and understand product decisions. AI suggestions require approval before they become requirements.

**3.** How do Clean Code and Solid Architecture differ?
**Answer:** Clean Code addresses implementation clarity and quality. Solid Architecture addresses structure, boundaries and relationships. They reinforce each other.

**4.** Does modularity require many microservices?
**Answer:** No. A modular monolith can have good boundaries and simpler operations.

**5.** Do 100,000 registered users prove scalability?
**Answer:** No. Define and measure load, concurrency, data size, latency, resources and targets.

**6.** Why is hiding a Premium button insufficient?
**Answer:** The service may still receive a direct request. The server must check permissions before returning private content.

**7.** Do passing unit tests prove the absence of bugs?
**Answer:** No. They demonstrate only the behaviours exercised. Test integration, user journeys, security and other relevant risks.

**8.** How do lazy loading and lazy interaction differ?
**Answer:** The former delays resource loading until needed. The latter simplifies interaction while retaining required functions. They can work together.

**9.** How does the direction ZIP differ from HASIL.ZIP?
**Answer:** The direction ZIP contains the contract and instructions. HASIL.ZIP contains the working product and evidence.

**10.** An agent cannot run the sandbox payment test. Which status applies?
**Answer:** BLOCKED for the affected integration. Record a passing mock separately. It cannot replace mandatory sandbox proof.

### Application
**11.** The UI displays 27,040 but search finds one bank. Is the repair complete?
**Answer:** No. Verify G06, G16 and the catalogue requirements. Inspect data, API, filters and pagination.

**12.** Should a static site without accounts, payments or a database force every gate to PASS?
**Answer:** No. Give legitimate N/A reasons. Still check applicable security, content, UX, build and release gates.

**13.** A new feature works but sign-in now fails. What is the decision?
**Answer:** HOLD. G11 and related sign-in gates fail. Repair the regression and repeat both new and old flows.

**14.** All local tests pass. The owner requested a ZIP only and the production server is untested. Can we claim live verification?
**Answer:** No. Report local or pre-deployment evidence. G49 has yet to run.

**15.** Of 50 gates, five are legitimately N/A, 44 PASS and one FAIL. Give the percentage and decision.
**Answer:** 44/45 × 100% = 97.78%. HOLD if the failed gate is mandatory.

**16.** AI proposes replacing a database and rebuilding a SaaS product to change catalogue wording. How should you respond?
**Answer:** Check the cause and need. Protect the baseline and prefer a minimal repair. Require a reason for any architectural change.

**17.** There is a backup but no restore has run. Has G43 passed?
**Answer:** Recovery remains unproven. Restore safely, reconcile the data, time the process and state the limits.

**18.** Only the report changed from FAIL to PASS. Does this repair meet the standard?
**Answer:** No. An actual check and evidence for the assessed version must support the status.

**19.** Does using many tokens guarantee professional software?
**Answer:** No. Use approved resources when necessary to achieve quality. Measure results. Avoid both waste and cutting standards for token savings.

**20.** When should a repair loop return to brainstorming?
**Answer:** When the owner needs to reconsider goals or needs. If the PRD remains correct and only implementation failed, make a targeted repair from the latest source.

### Advanced challenge
Write one requirement each for data access, performance and UX. For each, design at least one relevant positive, negative, boundary or failure test, an independent expectation and evidence. Identify the gates supported. Reserve PASS until actual execution.

## 20. Glossary and references
| Term | Meaning |
| Vibe coding | Human-directed software development with AI. This course adds contracts, control and verification. |
| Product owner | Person responsible for priorities and product decisions |
| PRD | Product Requirements Document, the agreement on what to build |
| Canon | Authoritative project decisions |
| Benchmark | Reference for quality and behaviour. Check permission before copying. |
| Repository / repo | Home of source and version history |
| Source code | Program text used to build an application |
| Build | Process of producing a runnable application or distribution for a stack |
| Deployment | Placing an application version in its target environment |
| Acceptance criterion | Condition for accepting a requirement |
| Gate | Evaluation checkpoint that can group several tests |
| Test case | Specific scenario with conditions, steps and expected and actual outcomes |
| Test fixture | Controlled test data or state |
| Mock / stub | Stand-in for isolated testing. Real integration requires separate evidence. |
| Regression | A change that breaks previous behaviour |
| Entitlement | Right to a feature or content under business policy |
| Authentication | Verifying identity |
| Authorization | Determining which actions or data are allowed |
| Pagination | Splitting results into pages or batches |
| Cache | Temporary storage for faster access |
| Idempotency | Repeating an operation with the same identity avoids unintended duplicate business effects |
| Lockfile | Record of resolved dependency versions for consistent installation |
| SBOM | Inventory of software components and dependencies |
| SHA-256 | Cryptographic fingerprint for comparing file bytes |
| UAT | Acceptance testing by users or their authorized representatives |
| QA | Quality assurance, the work of maintaining and demonstrating quality |
| SLI | Indicator measuring a service |
| SLO | Agreed service-level objective |
| RPO / RTO | Target limits for data loss and recovery time |
| Rollback | Return to a safe version or state after a release problem |
| GO / HOLD | Accept or withhold a candidate for a defined scope |

### Sources and limits
1. **Mursofi, `LES AI -1(3).html`, “LES AI BERSAMA MURSOFI”.** The Mursofi Canon on eight steps for building a website with AI supplies the sequence, roles, core statuses and two loops. Its full-production discussion informs resource use. Keep the owner-written idea file and separate the direction ZIP from the execution prompt.
2. **Jago Prompt owner’s enrichment manuscript.** Source for the 16 standards, 50 gates, IMPLEMENT through PACKAGE cycle and requirement that all applicable mandatory gates pass.
3. **OWASP, Application Security Verification Standard (ASVS).** Web application security control reference. https://asvs.owasp.org/
4. **W3C Web Accessibility Initiative, WCAG 2 Overview.** Testable web accessibility criteria. https://www.w3.org/WAI/standards-guidelines/wcag/
5. **NIST SP 800-218, Secure Software Development Framework (SSDF) v1.1, 2022.** Security throughout the software lifecycle. https://csrc.nist.gov/pubs/sp/800/218/final

These three external resources supplement security and accessibility study. They neither define the Jago Prompt gates nor certify compliance. Choose versions, levels and scope for the project. Illustrated loads, costs, statuses and fixtures are practice material.

### Curriculum integration
This standalone enrichment course complements the existing AI Masterclass. The Indonesian original uses English engineering terms. Equivalent English chapters retain the eight steps. Section navigation, tables, code, glossary and questions support beginners. Preserve the site's design and verified functions. Course reading in itself performs no implementation or testing.

## Final reflection — supervising a product
Professional practice means directing technology towards the right goal, defining measurable quality, receiving an actual product and demonstrating that it is fit for use. Code volume tells you little about any of these.

The eight steps give humans control. Sixteen standards define quality. Fifty gates examine the evidence. Testing and repair turn failures into useful information.

**AI is brilliant. Humans are the experts.** Expertise means understanding purposes, making decisions, requesting proof, inspecting outcomes and taking responsibility for what you release.

> **Simple on the outside. Solid on the inside. Scalable for the future.**
>
> **NO FAKE PASS. NO PLACEHOLDER. NO REGRESSION. NO UNNECESSARY COMPLEXITY.**
