Yes. That's essentially correct. The important distinction is **whether the relationship is one-to-many or many-to-one**.

## `attachments`

```python
attachments = relationship(
    "Attachment",
    back_populates="task"
)
```

Assume the database contains:

### Task

| id | title     |
| -- | --------- |
| 1  | Fix login |

### Attachment

| id | filename  | task_id |
| -- | --------- | ------- |
| 5  | error.png | 1       |
| 6  | logs.txt  | 1       |
| 7  | notes.pdf | 2       |

When you load a task:

```python
task = session.get(Task, 1)
```

then

```python
task.attachments
```

returns a **list** of `Attachment` objects:

```python
[
    Attachment(id=5, filename="error.png", task_id=1),
    Attachment(id=6, filename="logs.txt", task_id=1)
]
```

It doesn't return just the IDs. It returns the corresponding ORM objects (representing the matching rows).

---

## `created_by`

```python
created_by = relationship(
    "User",
    back_populates="created_tasks",
    foreign_keys=[created_by_id]
)
```

Suppose:

### Task

| id | title     | created_by_id |
| -- | --------- | ------------- |
| 1  | Fix login | 3             |

### User

| id | name  |
| -- | ----- |
| 2  | Bob   |
| 3  | Alice |

Then:

```python
task = session.get(Task, 1)
```

and

```python
task.created_by
```

returns a **single** `User` object:

```python
User(
    id=3,
    name="Alice"
)
```

Again, it's the full ORM object representing that row, not just the `created_by_id`.

---

## Why is one a list and the other a single object?

Because of the cardinality.

### One Task → Many Attachments

```text
Task
 └── Attachment
 └── Attachment
 └── Attachment
```

So:

```python
task.attachments
```

is a **list**.

---

### One Task → One Creator

```text
Task
   │
   ▼
 User
```

So:

```python
task.created_by
```

is a **single `User` object**.

---

## Think of `relationship()` as an automatic JOIN

When you write:

```python
task.created_by
```

it's conceptually similar to:

```sql
SELECT *
FROM users
WHERE id = task.created_by_id;
```

When you write:

```python
task.attachments
```

it's conceptually similar to:

```sql
SELECT *
FROM attachments
WHERE task_id = task.id;
```

SQLAlchemy performs these lookups for you and returns ORM objects instead of raw query results.
