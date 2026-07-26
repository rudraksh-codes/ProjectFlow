Perfect timing. Before moving on to SQLAlchemy and a real database, a **20-minute revision** is probably the highest ROI thing you can do. Don't code while reading this—try to answer each question yourself first.

---

# Minute 0–3: Overall Architecture

Can you draw this from memory?

```text
Client
   │
HTTP Request
   │
   ▼
Router
   │
   ▼
Service
   │
   ▼
Repository
   │
   ▼
Database / In-memory Storage
```

Know the responsibility of each layer:

| Layer      | Responsibility                         |
| ---------- | -------------------------------------- |
| Router     | HTTP, request parsing, response models |
| Service    | Business logic                         |
| Repository | CRUD/data access                       |
| Schema     | Validation & serialization             |

Ask yourself:

* Why shouldn't a router directly modify the database?
* Why shouldn't a repository raise `HTTPException`?

Expected answer:

* Router should stay thin.
* Repository shouldn't know anything about HTTP.

---

# Minute 3–6: Pydantic Schemas

Know why you have different schemas.

```python
ProjectCreate
```

Incoming POST body.

```python
ProjectUpdate
```

PUT (replace everything).

```python
ProjectPatch
```

PATCH (partial update).

```python
ProjectResponse
```

Outgoing response.

---

Know this difference:

```python
name: str
```

Required.

```python
name: str | None = None
```

Optional.

---

Know this:

```python
Field(
    ...,
    min_length=3,
    max_length=100
)
```

Validation.

---

Know validators:

```python
@field_validator("name")
```

Runs automatically.

Used for

* strip whitespace
* custom validation
* due date validation

Remember:

```python
return value
```

is required.

---

# Minute 6–8: Router

Know every FastAPI parameter helper.

```python
Query()
```

Query string.

```
/tasks?status=done
```

---

```python
Path()
```

Path parameter.

```
/tasks/10
```

---

```python
Body()
```

Request body.

Mostly documentation.

---

Know why

```python
alias="status"
```

exists.

Internal variable

```python
status_filter
```

External API

```
?status=done
```

---

Know

```python
response_model=
```

Filters response.

Validates response.

Documents response.

---

Know why

```python
status_code=
```

exists.

Swagger.

Default response.

---

# Minute 8–10: Repository

Repository only does data access.

Functions:

```
get_all()

get_by_id()

create()

update()

patch()

delete()
```

Know this:

```python
global next_project_id
```

Why only integer?

Because

```python
+=
```

rebinding.

Whereas

```python
projects.append(...)
```

mutates existing list.

---

Know

```python
dict.update()
```

Used by PATCH.

---

Know why

```python
return None
```

instead of raising exception.

Repository doesn't know HTTP.

---

# Minute 10–12: Service

This is where business logic lives.

Example:

```python
project = repository.get_by_id(...)
```

Not found?

```python
raise HTTPException(...)
```

Good.

---

Know why service exists.

Without it:

Router becomes huge.

Repository starts knowing business rules.

Both are bad.

---

# Minute 12–14: FastAPI Dependency Injection

This was today's biggest topic.

Know this chain.

```
Request

↓

get_db()

↓

get_current_user()

↓

get_current_active_user()

↓

Endpoint
```

---

Know

```python
Depends(...)
```

Means

"I need this object."

Not

"I am calling this."

FastAPI calls it.

---

Know

```python
yield db
```

Equivalent to

```python
with ...
```

Execution:

```
create db

↓

yield

↓

endpoint runs

↓

close db
```

---

Know dependency caching.

```
Endpoint

↓

Depends(get_current_user)

↓

Depends(get_current_active_user)

↓

Depends(get_current_user)
```

Executed once.

Reused.

---

# Minute 14–16: Async

Know why routers became

```python
async def
```

Even though repository isn't async yet.

Because later

```
Database

↓

Network

↓

Redis

↓

External APIs
```

are async.

Changing everything later is painful.

---

Know:

Current project

```
Router async

Repository sync
```

Later

```
Router async

Service async

Repository async

Database async
```

---

# Minute 16–18: API Design

Know CRUD.

```
GET

POST

PUT

PATCH

DELETE
```

Difference:

PUT

Replace.

PATCH

Partial update.

---

Know nested response.

Instead of

```json
{
    "project_id": 3
}
```

Better

```json
{
    "project": {
        "id":3,
        "name":"ProjectFlow"
    }
}
```

---

Know Summary schemas.

```
ProjectSummary

UserSummary
```

instead of full objects.

---

# Minute 18–20: Production Concepts

Know why packages need

```
__init__.py
```

Python imports packages.

---

Know why

```
main.py
```

only contains

```python
include_router(...)
```

No business logic.

---

Know why every resource currently looks similar.

Because you're learning architecture.

Later

Projects

Tasks

Users

Attachments

Comments

Authentication

will all have different endpoints.

---

# Rapid Fire (Answer mentally)

1. Difference between PUT and PATCH?

2. Why `response_model`?

3. Why `Depends()`?

4. Why `yield` instead of `return` in `get_db()`?

5. Why repository doesn't raise `HTTPException`?

6. Why service exists?

7. Difference between `Query()` and `Path()`?

8. Why `status_filter` instead of naming variable `status`?

9. Why `global next_project_id` but not `projects`?

10. Why `TaskPatch` fields are `str | None = None`?

11. Why `model_dump(exclude_unset=True)`?

12. Why `field_validator()`?

13. Why use an `Enum` for task status?

14. Why nested `ProjectSummary` instead of `project_id` in responses?

15. What does FastAPI cache in dependency injection?

16. What are the responsibilities of Router, Service, Repository, and Schema?

17. When should an endpoint be `async`?

18. Why does `Depends(get_current_active_user)` belong in the router rather than the repository?

---

## Final takeaway

You've now completed the "in-memory backend" phase. Even though it feels repetitive, you've built the skeleton used by most production FastAPI applications:

* Clear project structure.
* Separate Router → Service → Repository layers.
* Request and response schemas with validation.
* Dependency injection.
* Authentication dependency chain.
* Proper CRUD endpoints.
* Consistent REST conventions.

The next major milestone—**SQLAlchemy + PostgreSQL + Alembic**—will replace the in-memory lists with a real database, but the overall architecture you've built stays almost exactly the same. The repositories change the most; the routers and services often require only minimal adjustments.
