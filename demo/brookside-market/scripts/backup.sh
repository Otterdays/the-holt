#!/bin/sh
# Dumps the database to a dated file.
pg_dump "$DATABASE_URL" > "backup-$(date +%F).sql"
