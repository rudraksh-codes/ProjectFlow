`remote_side` is needed **only for self-referencing relationships**, where a table has a foreign key to itself.

Your table looks like this:

```text
tasks
------------------------------------------------
id | title           | parent_task_id
------------------------------------------------
1  | Backend         | NULL
2  | Authentication  | 1
3  | JWT             | 2
4  | Database        | 1
```

This means:

```text
Backend
├── Authentication
│   └── JWT
└── Database
```

The foreign key is:

```python
parent_task_id = mapped_column(
    ForeignKey("tasks.id")
)
```

Notice the problem:

```text
Task  ─────► Task
```

Both sides of the relationship are the **same table**.

---

## Why SQLAlchemy gets confused

Normally, with two different tables:

```text
Project ─────► User
```

it's obvious:

* `projects.owner_id`
* points to `users.id`

But here:

```text
Task ─────► Task
```

Both columns belong to `tasks`.

SQLAlchemy asks:

> Which `id` is the parent?
>
> Which row is the child?

It cannot infer that by itself.

---

## What `remote_side` means

```python
parent = relationship(
    "Task",
    remote_side="Task.id",
    back_populates="subtasks"
)
```

You're telling SQLAlchemy:

> The **remote** (parent) side of this relationship is `Task.id`.

The **local** side is automatically understood to be:

```python
parent_task_id
```

So SQLAlchemy pairs:

```text
local                     remote
----------------------------------------
parent_task_id    --->    id
```

---

## Example

Database:

| id | title   | parent_task_id |
| -- | ------- | -------------- |
| 1  | Backend | NULL           |
| 2  | Auth    | 1              |

Load task 2:

```python
task = session.get(Task, 2)
```

Now:

```python
task.parent
```

SQLAlchemy knows to execute something conceptually like:

```sql
SELECT *
FROM tasks
WHERE id = task.parent_task_id;
```

Result:

```python
Task(id=1, title="Backend")
```

---

Now load task 1:

```python
task = session.get(Task, 1)
```

Then:

```python
task.subtasks
```

Conceptually becomes:

```sql
SELECT *
FROM tasks
WHERE parent_task_id = 1;
```

Result:

```python
[
    Task(id=2, title="Auth"),
    Task(id=4, title="Database")
]
```

---

## Visualizing the relationship

```text
                 parent
                 │
                 ▼
        +----------------+
        | id = 1         |
        | Backend        |
        +----------------+
              ▲
              │
      parent_task_id = 1
              │
              ▼
        +----------------+
        | id = 2         |
        | Auth           |
        +----------------+
```

`remote_side=[Task.id]` tells SQLAlchemy:

> The box at the **top** is the parent.
> The box at the **bottom** is the child.

---

## Without `remote_side`

If you wrote only:

```python
parent = relationship("Task")
```

SQLAlchemy would raise an error similar to:

```text
Could not determine relationship direction...
```

because it cannot determine which side of the self-reference should be treated as the parent.

---

### A simple way to remember it

`remote_side` is **only** for self-referencing relationships.

Read it as:

> "When this table points to itself, the **other** row is identified by `Task.id`."

It resolves the ambiguity created by a table referencing itself.
