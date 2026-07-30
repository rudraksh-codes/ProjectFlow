The difference is **where the default value is generated**.

## `default=...` → Python generates the value

```python
created_at: Mapped[datetime] = mapped_column(
    DateTime(timezone=True),
    default=lambda: datetime.now(UTC)
)
```

When you do:

```python
user = User(email="a@test.com")
session.add(user)
session.commit()
```

SQLAlchemy runs:

```python
datetime.now(UTC)
```

and sends:

```sql
INSERT INTO users (created_at)
VALUES ('2026-07-29 10:30:00+00');
```

The timestamp comes from **your Python application**.

---

## `server_default=func.now()` → PostgreSQL generates the value

```python
updated_at: Mapped[datetime] = mapped_column(
    DateTime(timezone=True),
    server_default=func.now(),
    nullable=False
)
```

Now SQLAlchemy sends:

```sql
INSERT INTO users (...)
VALUES (...);
```

without specifying `updated_at`.

PostgreSQL itself executes:

```sql
NOW()
```

and stores the current timestamp.

So the timestamp comes from **the database server**.

---

## Why use `server_default` for `updated_at`?

Actually, the common production pattern is:

```python
created_at = mapped_column(
    DateTime(timezone=True),
    server_default=func.now(),
    nullable=False
)

updated_at = mapped_column(
    DateTime(timezone=True),
    server_default=func.now(),
    onupdate=func.now(),
    nullable=False
)
```

This has two advantages:

* PostgreSQL sets the initial value.
* PostgreSQL/SQLAlchemy updates `updated_at` automatically on every update.

---

## What does `onupdate=func.now()` do?

Suppose the row is:

| id | updated_at |
| -- | ---------- |
| 1  | 10:00      |

You modify:

```python
user.email = "new@test.com"
session.commit()
```

SQLAlchemy generates something equivalent to:

```sql
UPDATE users
SET
    email = 'new@test.com',
    updated_at = NOW()
WHERE id = 1;
```

So `updated_at` becomes:

| id | updated_at |
| -- | ---------- |
| 1  | 10:45      |

without you writing:

```python
user.updated_at = datetime.now(...)
```

---

## Which should you use?

For production applications, the usual recommendation is:

```python
created_at = mapped_column(
    DateTime(timezone=True),
    server_default=func.now(),
    nullable=False
)

updated_at = mapped_column(
    DateTime(timezone=True),
    server_default=func.now(),
    onupdate=func.now(),
    nullable=False
)
```

This lets the database be the authoritative source of timestamps, which is more consistent if there are multiple application servers or clients writing to the database.

Using:

```python
default=lambda: datetime.now(UTC)
```

is not wrong, but it depends on the application's system clock rather than the database's clock. In production, using `server_default=func.now()` for timestamp columns is generally preferred.
