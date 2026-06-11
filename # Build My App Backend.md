# Build My App Backend
## My App Idea
I'm building an AI-powered job scam detection application called TrustHire AI where users can check whether a job offer is legitimate or potentially fraudulent.
The application collects job details and recruiter information, analyzes the submission using a Python backend, calculates a trust score, and stores the assessment in Supabase so users can view their previous results.
## My Database Table
Table name: job_assessments
Fields:
- id
- full_name
- email
- job_title
- job_type
- salary
- work_location
- work_mode
- company_name
- recruiter_name
- recruiter_email
- company_website
- job_description̦
- trust_score
- risk_level
- recommendation
- created_at

I want sign-in/sign-up functionality as well. Create the necessary rules and triggers for this.
## My Supabase Credentials
DATABASE_URL = postgresql://postgres.jjcekrvhzeghdcobglqg:rahulkurra@0909@aws-1-ap-southeast-1.pooler.supabase.com:5432/postgres
DATABASE_PWD = rahulkurra@0909
If the password has special characters like `@`, `:`, `/`, `?`, `#`, `%`, `[`, or `]`, URL-encode them.
---
Build a Python FastAPI backend that connects to my Supabase PostgreSQL database.
### Files to create
- `requirements.txt`
- `.env.example`
- `.env`
- `main.py`
- `database.py`
- `test_database_connection.py`
- `check_tables.py`
Store all the SQL queries in a separate SQL file in the project, so that I can review it. Use these SQL commands when executing the table setup.
### Packages to use
- `fastapi`
- `uvicorn[standard]`
- `psycopg2-binary`
- `python-dotenv`
### What the backend should do
1. Load `DATABASE_URL` from the `.env` file
2. Connect to Supabase PostgreSQL using `psycopg2`
3. Automatically create my table when the server starts using `CREATE TABLE IF NOT EXISTS`
4. Link the table to Supabase Auth — the row ID should match the logged-in user's Auth ID
5. Automatically create a new row in my table when a user signs up for the first time (use a database trigger)
6. Add a `/` route and a `/health` route
7. Create a test script to verify the database connection without printing the password
8. Create a check script to verify the table exists and that the trigger works
### Provide Terminal commands for setting up and running the backend, based on the user's operating system
- Windows PowerShell
- macOS / Linux Terminal
### The task is complete when
1. Running `test_database_connection.py` prints: `Database connection successful`
2. Running `database.py` prints: `Database initialization completed successfully`
3. Running `check_tables.py` prints: `Table found: public.[my table name]`
4. The table is visible in the Supabase Table Editor
5. The FastAPI docs load at: `http://127.0.0.1:8000/docs`