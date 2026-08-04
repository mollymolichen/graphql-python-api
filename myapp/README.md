This is a sample app to understand GraphQL schemas in Python.
Here are the commands you need to get the app up and running!

Terminal 1: Set up Flask app
On Mac or Linux: `source myapp/bin/activate`
On Windows: `source myapp/Scripts/activate`
`flask run`

Terminal 2: Run the Postgres instance (Dockerized)
`psql -h localhost -p 5432 -U postgres -d postgres`

Terminal 3: Modify the Postgres instance
On Mac or Linux: `source myapp/bin/activate`
On Windows: `source myapp/Scripts/activate`
`flask shell`