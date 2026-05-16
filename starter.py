import asyncio

from temporalio.client import Client

from money_transfer.workflow import MoneyTransferWorkflow, TransferRequest

TASK_QUEUE = "MONEY_TRANSFER_TASK_QUEUE"


async def main() -> None:
    client = await Client.connect("localhost:7233")
    req = TransferRequest(from_account="A-100", to_account="B-200", amount=250.0)

    result = await client.execute_workflow(
        MoneyTransferWorkflow.run,
        req,
        id=f"transfer-{int(asyncio.get_event_loop().time() * 1000)}",
        task_queue=TASK_QUEUE,
    )
    print("Workflow result:", result)


if __name__ == "__main__":
    asyncio.run(main())
