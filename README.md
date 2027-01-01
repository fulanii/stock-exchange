# Mini Stock Exchange

A small backend where users place buy and sell orders, orders get matched, and cash and shares move correctly.

> **Status:** in progress. Users can sign up, log in, and place buy and sell orders. Orders don't match yet; accounts and holdings are next.

## How it works

1. A user places an order, such as "buy 10 shares at $50 or less".
2. The order is saved in Postgres. The open orders in that table are the order book.
3. The matching code looks for a matching order on the other side: best price first, then oldest first.
4. When two orders match, a trade happens. Cash goes to the seller and shares go to the buyer.
5. Whatever doesn't fill stays open until it matches or gets canceled.

## Roadmap

- [x] **Auth:** register and log in with a token
- [x] **Stocks:** list stocks, admins can add new ones
- [x] **Orders:** place buy and sell orders, list your own
- [ ] **Accounts and holdings:** cash and shares per user, starting balances
- [ ] **Holds:** reserve cash or shares when an order is placed
- [ ] **Matching:** trades, ledger entries, partial fills
- [ ] **Cancels:** cancel an open order and release what it held
- [ ] **Read endpoints:** portfolio, trade history, order book per stock
- [ ] **Idempotency keys:** stop duplicate orders
- [ ] **Trade events:** outbox table, portfolio consumer, dead-letter topic (Kafka)
- [ ] **Extras:** recurring buys, rate limiting, leaderboard (Celery, Redis)

## API

All endpoints except register and login need an `Authorization: Token <your-token>` header.

| Method | URL | What it does |
|---|---|---|
| POST | `/api/register/` | Create a user |
| POST | `/api/login/` | Get a token |
| GET | `/api/stock/` | List stocks |
| POST | `/api/stock/` | Add a stock (admin only) |
| GET | `/api/order/` | List your orders |
| POST | `/api/order/` | Place an order |

Example order, "buy 10 shares of AAPL at $50 or less":

```json
{"ticker": "AAPL", "side": "BUY", "quantity": 10, "price_cents": 5000}
```

## Design rules

These are the rules the finished project follows. Some depend on parts that aren't built yet.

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
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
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
uv run python manage.py createsuperuser  # needed to add stocks
uv run python manage.py runserver
```

API docs: http://127.0.0.1:8000/api/docs/

Format the code:

```bash
uv run isort . && uv run black .
```

## What I learned

Coming as each part is finished.
