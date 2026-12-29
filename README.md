# Mini Stock Exchange

A small backend where users place buy and sell orders, orders get matched, and cash and shares move correctly.

> **Status:** in progress. The Django project is set up, and the order book is next.

## How it works

1. A user places an order, such as "buy 10 shares at $50 or less".
2. The order book looks for a matching order on the other side: best price first, then oldest first.
3. When two orders match, a trade happens. Cash goes to the seller and shares go to the buyer.
4. Whatever doesn't fill stays open until it matches or gets canceled.

## Roadmap

- [ ] **Order book:** limit orders, matching, partial fills, cancels (plain Python)
- [ ] **Orders API and ledger:** accounts, cash holds, trades, idempotency keys (DRF, Postgres)
- [ ] **Trade events:** outbox table, portfolio consumer, dead-letter topic (Kafka)
- [ ] **Extras:** recurring buys, rate limiting, leaderboard (Celery, Redis)

## Design rules

- Money is stored as whole cents, never floats.
- A trade moves cash and shares in one database transaction, so it all happens or none of it does.
- Ledger entries always add up to zero.
- The same request sent twice creates only one order.

## Stack

**Now:** Python, Django, Django REST Framework, PostgreSQL

**Planned:** Kafka, Redis, Celery, Docker

## Run it locally

You need Python 3.12+, [uv](https://docs.astral.sh/uv/) and a running Postgres server with an empty database.

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key
DB_NAME=stock_exchange
DB_USER=your-user
DB_PASSWORD=your-password
DB_HOST=127.0.0.1
DB_PORT=5432
```

Then run:

```bash
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

API docs: http://127.0.0.1:8000/api/docs/

## What I learned

Coming as each part is finished.
