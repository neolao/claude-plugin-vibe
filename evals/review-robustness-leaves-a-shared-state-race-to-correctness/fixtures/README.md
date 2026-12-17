# quota

Counts the billable units each tenant consumes and reports them to the
billing service at the end of the period. The API is served by gunicorn with
one worker process and eight threads (`gunicorn.conf.py`), so two requests can
run `handlers.handle_call` at the same time. `jobs.close_period` runs from the
platform's scheduler, once per tenant.
