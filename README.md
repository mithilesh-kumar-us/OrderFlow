# OrderFlow

A small order-processing app used purely as a **test target** for [Mini CodeRabbit](../Mini%20Coderabbit).
Not a real product — every module exists to give the reviewer something realistic to reason about.

## Why it's shaped this way

`billing.generate_invoice()` depends on `pricing.calculate_discount()` returning a currency
amount, not a fraction. That dependency crosses a file boundary the same way the design memo's
own motivating example does ("if a PR edits `calculate_discount()`, the reviewer needs to know
it feeds a billing job three files away") — this repo exists so that scenario is real, not
hypothetical, when we open test PRs against it.

## Structure

- `orderflow/models.py` — `Customer`, `Product`, `OrderItem`, `Order`
- `orderflow/pricing.py` — discount + tax calculation
- `orderflow/inventory.py` — stock tracking
- `orderflow/billing.py` — invoice generation (depends on `pricing.py`)
- `orderflow/notifications.py` — order confirmation message (depends on `billing.py`)
- `orderflow/main.py` — wires a demo order through the whole flow
- `tests/` — pytest coverage for pricing and billing

## Run it

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m orderflow.main
pytest
```
