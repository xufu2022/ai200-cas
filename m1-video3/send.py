import json
import os
import uuid
from azure.identity import DefaultAzureCredential
from azure.servicebus import ServiceBusClient, ServiceBusMessage

NAMESPACE = os.environ["SB_FQDN"]  # ai200-sb-xxxx.servicebus.windows.net
QUEUE = "inference-requests"

job = {
    "document_id": "doc-001",
    "document_url": "https://pdfobject.com/pdf/sample.pdf",
    "model": "gpt-4.1-mini",
    "operation": "summarize",
}

message = ServiceBusMessage(
    body=json.dumps(job),
    message_id=str(uuid.uuid4()),
    correlation_id="req-2026-11-15-001",
    content_type="application/json",
    application_properties={"priority": "normal", "source": "ai-api"},
)

credential = DefaultAzureCredential()
client = ServiceBusClient(fully_qualified_namespace=NAMESPACE, credential=credential)
sender = client.get_queue_sender(queue_name=QUEUE)

try:
    sender.send_messages(message)
finally:
    sender.close()
    client.close()

print(f"sent message_id={message.message_id}")