# AI-Powered Workflow: Crop Yield Analysis Pipeline

## 1. Problem Statement
The setup and processing of agricultural sensor data for crop health analysis is traditionally a manual and time-consuming process. It involves designing complex database schemas, setting up local environments, generating representative dummy data for testing, and implementing ETL (Extract, Transform, Load) logic to derive insights from high-velocity sensor streams. This manual approach is prone to configuration errors and slows down the development of data-driven farming solutions.

**Objective**: To automate the end-to-end setup and data processing workflow using a chain of AI assistants across Chat, IDE, and CLI environments.

---

## 2. Workflow Diagram

```mermaid
graph TD
    A["Chat AI (Conceptualization)"] -- "Generates Schema & Docker Setup" --> B["JSON/Markdown Output"]
    B -- "Input for IDE Assistant" --> C["IDE Assistant (Implementation)"]
    C -- "Generates Python Scripts & SQL" --> D["Local Codebase"]
    D -- "Executed via Terminal" --> E["CLI Execution (Verification)"]
    E -- "Provides Execution Logs" --> F["Final Insight: Daily Health Report"]
```

---

## 3. Step-by-Step Instructions

### Phase 1: Conceptualization (Chat AI)
- **Tool**: Browser-based Chat AI.
- **Action**: Use a structured prompt to define the database schema and infrastructure requirements.
- **Output**: `init.sql` schema and `docker-compose.yml`.

### Phase 2: Implementation & Refinement (IDE AI)
- **Tool**: IDE Assistant (Antigravity).
- **Action**: Feed the schema and requirements into the IDE. Ask the AI to implement the data generation script (`insert_dummy_data.py`) and the ETL process (`etl_process.py`).
- **Handoff**: The output from Phase 1 (schema) serves as the context for the IDE to write functional Python code.

### Phase 3: Orchestration & Execution (CLI)
- **Tool**: Terminal / CLI.
- **Action**: Execute the unified `pipeline.py` script. The script orchestrates the Docker environment, data insertion, and transformation logic.
- **Verification**: Query the PostgreSQL database directly via CLI to verify the final "Cleaned" data.

---

## 4. Final Prompts Used

### Prompt 1: The Initial Configuration (Chat)
> "I am designing a data engineering workflow for a crop yield analysis project. Please generate a PostgreSQL schema for sensor_readings and field_metadata, and a docker-compose.yml that initializes this database. Provide the output in a clean Markdown format."

### Prompt 2: The ETL Logic (IDE)
> "Based on the database structure in init.sql and the Postgres service in docker-compose.yml, write a Python script using pandas and SQLAlchemy that performs the ETL process. It should pull data from sensor_readings, aggregate daily moisture, flag 'Dry' if < 30%, and save it into daily_field_health."

### Prompt 3: The Orchestration (IDE/CLI)
> "Now create a README and a single entry point (pipeline.py) to run the entire process in one way."

---

## 5. Proof of Execution

### Video Demonstration
[Watch the Project Execution Video](file:///Users/tijanimubarak/crop_analysis/media/demo_execution.mov)

*(Note: If viewing on GitHub, navigate to the `media/demo_execution.mov` file to play the video.)*

### CLI Output (Pipeline Success)
```text
🚀 Starting Crop Yield Analysis Pipeline

--- Running: Dummy Data Insertion ---
Successfully inserted 10 rows of dummy sensor data.

--- Running: ETL Process (Aggregation & Health Flagging) ---
Successfully processed and loaded 1 rows into daily_field_health.

✅ Pipeline execution completed successfully!
```

### Database Verification snapshot
The following query confirms the data moved from raw readings into the aggregated health table:
```sql
SELECT * FROM daily_field_health LIMIT 1;
```
| field_id | report_date | avg_moisture | health_status |
| :--- | :--- | :--- | :--- |
| fc217d0e-... | 2026-02-08 | 48.23 | Healthy |

---

## Conclusion
By chaining Chat AI for design, an IDE Assistant for implementation, and CLI for execution, we reduced a process that normally takes hours of manual coding and debugging into a cohesive, 15-minute automated workflow.
