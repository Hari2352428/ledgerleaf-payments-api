# Releases

- A release needs an approved Change ticket and a passing staging run.
- Roll back by deploying the previous tag, then run `alembic downgrade -1` if the release changed the schema.
- The release manager confirms recovery and records it on the Change ticket.
