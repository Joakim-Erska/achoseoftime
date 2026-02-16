from azure.data.tables import TableClient
from azure.identity import DefaultAzureCredential
from datetime import datetime
import os

def log_to_table(name, choice):
    table_url = os.getenv("https://rggittestboxtime.table.core.windows.net/choosetime")
    table_name = os.getenv("chosetime")

    credential = DefaultAzureCredential()

    table = TableClient(
        endpoint=table_url,
        table_name=table_name,
        credential=credential
    )

    entity = {
        "PartitionKey": name,
        "RowKey": datetime.utcnow().isoformat(),
        "Choice": choice
    }

    table.create_entity(entity)
