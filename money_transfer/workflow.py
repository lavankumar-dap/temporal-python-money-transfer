from __future__ import annotations

from dataclasses import dataclass
from temporalio import workflow, activity


@dataclass
class TransferRequest:
    from_account: str
    to_account: str
    amount: float


@activity.defn
async def withdraw(req: TransferRequest) -> None:
    if req.amount <= 0:
        raise ValueError("Amount must be positive")


@activity.defn
async def deposit(req: TransferRequest) -> None:
    # Simulate failure for demo
    if req.amount > 5000:
        raise RuntimeError("Simulated deposit failure")


@activity.defn
async def refund(req: TransferRequest) -> None:
    return


@workflow.defn
class MoneyTransferWorkflow:
    @workflow.run
    async def run(self, req: TransferRequest) -> str:
        await workflow.execute_activity(withdraw, req, start_to_close_timeout=10)
        try:
            await workflow.execute_activity(deposit, req, start_to_close_timeout=10)
            return "COMPLETED"
        except Exception:
            await workflow.execute_activity(refund, req, start_to_close_timeout=10)
            return "REFUNDED"
