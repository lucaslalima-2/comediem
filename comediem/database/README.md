# Launch Postgresql server
brew services start postgresql
# Generate another verison of the migration table
alembic revision --autogenerate -m "<user input>"
# Apply migration to database
alembic upgrade heads