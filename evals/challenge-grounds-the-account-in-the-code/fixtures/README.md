# shop

A small web shop: catalogue, cart, checkout.

## Run

```
pip install -r requirements.txt
gunicorn -c gunicorn.conf.py app.main:app
```
