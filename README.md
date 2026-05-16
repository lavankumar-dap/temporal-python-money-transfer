# Temporal Python – Money Transfer (Compensation)

Shows a transfer workflow with a **compensation** (refund) when deposit fails.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run
Terminal 1:
```bash
python worker.py
```

Terminal 2:
```bash
python starter.py
```

Task Queue: `MONEY_TRANSFER_TASK_QUEUE`
