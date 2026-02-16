import azure.functions as func
from table_logger import log_to_table

def main(req: func.HttpRequest) -> func.HttpResponse:
    data = req.get_json()

    name = data.get("name")
    choice = data.get("choice")

    log_to_table(name, choice)

    return func.HttpResponse("OK", status_code=200)

