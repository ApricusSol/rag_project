# LangGraph Security Alert Triage Agent

This project implements a deterministic security alert triage agent using Python and LangGraph. The agent evaluates security alerts and routes them for investigation or closure using keyword-based classification and conditional graph execution. The project compares multiple classification rules against twelve original, labelled security alerts to measure caught incidents, missed incidents, and unnecessary escalations. An additional contextual review node demonstrates how external approval information can influence routing decisions and reduce false escalations.

## Project Files

- `agent_notebook.ipynb` — Completed implementation, experiments, and saved outputs.
- `my_alerts.json` — Twelve original labelled security alerts.
- `SOURCES.md` — References used to develop the alert scenarios.
- `results_mine.csv` — Experimental results and error comparisons.

## Running the Project

Create a Python virtual environment, install the dependencies in `requirements.txt`, and open `agent_notebook.ipynb` using a Python Jupyter kernel.

Run the notebook from top to bottom. No external model, GPU, or API key is required.

## Limitations

This project uses synthetic security alerts and deterministic rules. The contextual approval lookup is simulated, and results from twelve alerts are not sufficient to establish production detection performance.
