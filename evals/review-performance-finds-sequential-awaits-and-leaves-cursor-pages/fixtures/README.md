# shop

Online shop for business customers. A customer has up to a few hundred open
orders at a time; the account page shows the delivery status of each one.
Web handlers run on a single asyncio event loop; `db` is an asyncpg
connection pool.

Every night a separate worker process imports the supplier's data: a price
file of about 200 000 lines, filtered against the 5 000 or so SKUs the shop
has blocked, then the supplier's full catalogue, which its API only serves
page by page.
