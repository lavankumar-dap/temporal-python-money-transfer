import asyncio

from temporalio.client import Client
from temporalio.worker import Worker

from money_transfer.workflow import MoneyTransferWorkflow, withdraw, deposit, refund

TASK_QUEUE = "MONEY_TRANSFER_TASK_QUEUE"


async def main() -> None:
    client = await Client.connect("localhost:7233")
    worker = Worker(
        client,
        task_queue=TASK_QUEUE,
        workflows=[MoneyTransferWorkflow],
        activities=[withdraw, deposit, refund],
    )
    print(f"Worker started on task queue: {TASK_QUEUE}")
    await worker.run()


if __name__ == "__main__":
    asyncio.run(main())
