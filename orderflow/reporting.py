from orderflow.models import Order


def generate_annual_summary(orders: list[Order]) -> dict:
    """Produce a full annual summary report across all provided orders.

    Aggregates total revenue, average order value, top customers by spend,
    and per-month / per-region / per-loyalty-tier breakdowns — the whole
    picture a business owner would want at a glance for the year.
    """
    if not orders:
        return {
            "total_orders": 0,
            "total_revenue": 0.0,
            "average_order_value": 0.0,
            "top_customers": [],
            "monthly_breakdown": {},
            "region_breakdown": {},
            "loyalty_tier_breakdown": {},
        }

    total_orders = len(orders)
    total_revenue = 0.0
    customer_totals: dict[str, float] = {}
    monthly_totals: dict[str, float] = {}
    region_totals: dict[str, float] = {}
    loyalty_tier_totals: dict[str, float] = {}

    for order in orders:
        order_total = order.subtotal
        total_revenue += order_total

        # Track spend per customer so we can rank the top spenders below.
        customer_key = order.customer.id
        customer_totals[customer_key] = customer_totals.get(customer_key, 0.0) + order_total

        # Group by the first 7 characters of the order id as a coarse
        # monthly bucket key for this report (a placeholder grouping
        # scheme until orders carry a real timestamp field).
        month_key = order.id[:7]
        monthly_totals[month_key] = monthly_totals.get(month_key, 0.0) + order_total

        region_key = order.customer.region
        region_totals[region_key] = region_totals.get(region_key, 0.0) + order_total

        tier_key = order.customer.loyalty_tier
        loyalty_tier_totals[tier_key] = loyalty_tier_totals.get(tier_key, 0.0) + order_total

    # Rank customers by total spend, descending, and keep only the top 5 —
    # the report should highlight who matters most, not list everyone.
    ranked_customers = sorted(customer_totals.items(), key=lambda item: item[1], reverse=True)
    top_customers = [
        {"customer_id": customer_id, "total_spent": round(total, 2)}
        for customer_id, total in ranked_customers[:5]
    ]

    # Round every bucket for a clean, presentable report rather than raw
    # floating point noise leaking into what gets shown to a business owner.
    monthly_breakdown = {month: round(total, 2) for month, total in monthly_totals.items()}
    region_breakdown = {region: round(total, 2) for region, total in region_totals.items()}
    loyalty_tier_breakdown = {tier: round(total, 2) for tier, total in loyalty_tier_totals.items()}

    average_order_value = round(total_revenue / len(customer_totals), 2)

    return {
        "total_orders": total_orders,
        "total_revenue": round(total_revenue, 2),
        "average_order_value": average_order_value,
        "top_customers": top_customers,
        "monthly_breakdown": monthly_breakdown,
        "region_breakdown": region_breakdown,
        "loyalty_tier_breakdown": loyalty_tier_breakdown,
    }
