# AWS Database Selection – Lesson Checklists

## 1. Service-at-a-glance

- **RDS / Aurora** → Relational, SQL, strong ACID, transactions
- **DynamoDB** → Key-value / document, massive scale, millisecond latency
- **ElastiCache** → In-memory cache, ultra-fast repeated reads, *not* system of record
- **Redshift** → Data warehouse, large historical data, analytical queries
- **Neptune** → Graph database, relationship-centric queries and traversals

---

## 2. Core Decision Framework

When choosing a database, walk through:

### 2.1 Data Model
- Tables, relations, joins → **RDS / Aurora**
- Key-value or document () → **DynamoDB**
- Highly connected graph (friends, follows, edges) → **Neptune**

### 2.2 Access Pattern
- Simple key lookups at scale → **DynamoDB**
- Complex joins, aggregations in OLTP app → **RDS / Aurora**
- Very frequent, hot reads of short-lived data → **ElastiCache**
- Long-running analytical/BI queries over big history → **Redshift**
- Many “hops” (friends-of-friends, path queries) → **Neptune**

### 2.3 Consistency & Transactions
- Need strong ACID, multi-row/multi-table transactions:
  - Financial ledger, orders, core business rules → **RDS / Aurora**
- Mostly single-item operations, can tolerate eventual consistency:
  - Shopping carts, high-scale event-style workloads → **DynamoDB**

### 2.4 Latency & Scale
- Global, high throughput, single-digit ms access → **DynamoDB**
- Ultra-low-latency cached reads (sessions, feature flags, hot data):
  - **ElastiCache** (often in front of DynamoDB or Aurora)
- Heavy analytic scans over TBs of data, minutes-long queries → **Redshift**

### 2.5 Operational Model
- Prefer **managed services** to avoid:
  - OS management
  - Manual failover infra
  - Manual backups & patching
- Remember the split:
  - **AWS handles**: infrastructure, scaling mechanisms, backups, patching.
  - **You handle**: schema/data model, indexes, access patterns, queries, and choosing the right service.

---

## 3. Canonical Workload → Service Mapping

Use these as “anchor” examples:

1. **E-commerce shopping cart**
   - Pattern: key-value (), high traffic, low latency.
   - **Primary DB**: **DynamoDB**
   - Optional: **ElastiCache** in front for even faster reads.

2. **Financial ledger / core transactions**
   - Pattern: strong correctness, ACID, SQL, multi-row updates.
   - **Primary DB**: **Aurora / RDS (e.g. Aurora PostgreSQL)**

3. **User session store**
   - Pattern: short-lived, read-heavy, can be regenerated if lost.
   - **Primary store for active sessions**: **ElastiCache**
   - Backed by: durable DB (e.g. DynamoDB or Aurora) for user/profile data.

4. **Terabytes of historical logs and analytics**
   - Pattern: large scans, aggregations, dashboards, BI tools.
   - **Primary DB**: **Redshift**

5. **Social network / relationship graph**
   - Pattern: users, relationships, friends-of-friends, path queries.
   - **Primary DB**: **Neptune**

6. **Precomputed recommendations per user**
   - Pattern: , frequent reads, periodic batch writes.
   - **Durable primary store**: **DynamoDB**
   - Optional: **ElastiCache** for extra-low-latency reads.

---

## 4. Quick Yes/No Checks

- **Does it need SQL, joins, and strong ACID?**
  - Yes → Start with **Aurora / RDS**
- **Is it simple key or document access at huge scale?**
  - Yes → Start with **DynamoDB**
- **Is it hot, short-lived data read very often?**
  - Yes → Put it in **ElastiCache** (backed by another DB)
- **Is it big, historical analytics?**
  - Yes → **Redshift**
- **Is it about traversing relationships/hops?**
  - Yes → **Neptune**

---

## 5. Managed Service Trade-offs Cheat Sheet

When migrating from a host-bound DB (e.g. PostgreSQL on EC2) to a managed AWS database:

- **Benefits (less operational complexity)**
  - No OS maintenance or manual patching
  - Built-in backup and restore tools
  - Automated or assisted scaling options
  - Managed high availability / failover mechanisms

- **Still your responsibility**
  - Choosing the right service (Aurora, DynamoDB, etc.)
  - Schema / data model design
  - Indexes and query patterns
  - Capacity configuration and cost awareness
  - Application-level error handling and retries
