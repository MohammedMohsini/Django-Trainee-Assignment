# Django Signals Demo

A minimal Django project built to answer Django Signals questions and include a custom Python class.

## How to run

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run migrations:

```bash
python manage.py migrate
```

3. Run the demo command:

```bash
python manage.py run_signal_demo
```

This command demonstrates:
- signals are synchronous by default
- signals execute in the same thread as the caller
- signals participate in the caller's database transaction when inside `transaction.atomic()`
- the `Rectangle` class iteration behavior
