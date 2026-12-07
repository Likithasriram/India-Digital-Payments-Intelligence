# RBI reporting integration test

Run from the repository root with the project virtual environment:

```powershell
.\.venv\Scripts\python.exe docker\rbi-reporting-integration\run_integration.py --approve-docker-resources
```

The script checks port 3307 and the Docker image first. It pulls `mysql:8.0.44` only if needed, creates one uniquely named container, imports the cleaned CSV into an isolated database, and runs the reviewed reporting migration, checks, rollback, and redeployment. It generates a random temporary root password in memory; it never reads production credentials or prints this password. It removes only its uniquely named container and Compose network. It does not remove images or volumes. Results are written to `outputs/audit/rbi_docker_integration_<timestamp>.json`.

`--approve-docker-resources` is an explicit acknowledgement before an image pull or container creation. Without it, the script performs read-only preflight only.
