No. **Do not mechanically add `cascade="all, delete-orphan"` to every relationship.** It depends on the ownership semantics of the relationship.

A useful rule is:

* **`ForeignKey(ondelete=...)`** answers: *What should PostgreSQL do if the parent row is deleted?*
* **`relationship(cascade=...)`** answers: *How should SQLAlchemy manage related Python objects?*

These decisions are independent.

### Your `ProjectMember` example

```python
project = relationship(
    "Project",
    back_populates="members"
)

user = relationship(
    "User",
    back_populates="project_memberships"
)
```

The cascade belongs on the **parent collections**, not necessarily on both sides.

In `Project`:

```python
members = relationship(
    "ProjectMember",
    back_populates="project",
    cascade="all, delete-orphan"
)
```

In `User`:

```python
project_memberships = relationship(
    "ProjectMember",
    back_populates="user",
    cascade="all, delete-orphan"
)
```

You normally **don't** put `cascade` on the many-to-one side (`project` or `user`).

---

## When should you use `delete-orphan`?

Use it when the child **cannot meaningfully exist without its parent**.

Examples:

```text
Project
  └── ProjectMember
```

If a `ProjectMember` isn't attached to a project anymore, it should be deleted.

```text
Task
  └── Comment
```

If your design says comments only exist for a task, `delete-orphan` is reasonable.

```text
Task
  └── Attachment
```

If attachments belong exclusively to one task, it also makes sense.

---

## When should you NOT use it?

For relationships where the related object is an independent entity.

Example:

```python
project.owner = relationship("User")
```

You would **not** write:

```python
owner = relationship(
    "User",
    cascade="all, delete-orphan"
)
```

because removing the owner relationship should not delete the user from the database.

Similarly:

```python
task.assignee = relationship("User")
```

Deleting a task should not delete the assigned user.

---

## For your project

Here's a reasonable guideline:

| Relationship            | `ondelete`                       | `cascade="all, delete-orphan"` |
| ----------------------- | -------------------------------- | ------------------------------ |
| Project → ProjectMember | `CASCADE` FK                     | ✅ Yes                          |
| User → ProjectMember    | `CASCADE` FK                     | ✅ Yes                          |
| Project → Task          | `CASCADE` FK                     | ✅ Yes                          |
| Task → Comment          | `CASCADE` FK                     | ✅ Yes                          |
| Task → Attachment       | `CASCADE` FK                     | ✅ Yes                          |
| User → Owned Projects   | `RESTRICT` FK                    | ❌ No                           |
| User → Assigned Tasks   | Usually `SET NULL` or `RESTRICT` | ❌ No                           |
| User → Created Tasks    | Usually `RESTRICT`               | ❌ No                           |

The general principle is: **use ORM cascade only when the parent truly owns the child's lifecycle**. If the child is an independent entity (such as `User`), don't use ORM cascade just because there's a foreign key.
