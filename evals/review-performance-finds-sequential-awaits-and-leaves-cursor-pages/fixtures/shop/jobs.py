from shop import pricing, repo


async def nightly_import(db, supplier):
    """Scheduled every night at 02:00 in the import worker."""
    blocked = await repo.blocked_skus(db)
    prices = pricing.prices_to_apply(await supplier.price_lines(), blocked)
    await db.executemany(
        "UPDATE products SET price_cents = $2 WHERE sku = $1",
        list(prices.items()),
    )

    cursor = None
    while True:
        page = await supplier.catalogue_page(cursor)
        await db.executemany(
            "INSERT INTO products (sku, name) VALUES ($1, $2) "
            "ON CONFLICT (sku) DO UPDATE SET name = EXCLUDED.name",
            [(item["sku"], item["name"]) for item in page["items"]],
        )
        cursor = page["next_cursor"]
        if cursor is None:
            break
