# Set up
```powershell
$RG = "AI-200-1"
$LOC = "eastus"
$SB = "ai200-sb-$(Get-Random)"
az group create -n $RG -l $LOC
az servicebus namespace create -g $RG -n $SB --sku Standard
# 1. Create the Service Bus queue
az servicebus queue create -g $RG --namespace-name $SB -n inference-requests

az servicebus queue create `
  -g $RG `
  --namespace-name $SB `
  -n inference-poison `
  --max-delivery-count 1


# 2. Set the Fully Qualified Domain Name (FQDN) variable and print it
$SB_FQDN = "$SB.servicebus.windows.net"
echo $SB_FQDN

# 3. Verify the queue exists and output just its name
az servicebus queue show -g $RG --namespace-name $SB -n inference-requests --query name -o tsv
$userId = az ad signed-in-user show --query id -o tsv
$scope = az servicebus namespace show -g $RG -n $SB --query id -o tsv

az role assignment create `
  --assignee-object-id "$userId" `
  --assignee-principal-type User `
  --role "Azure Service Bus Data Owner" `
  --scope "$scope"
```

py -m venv .venv
.\.venv\Scripts\Activate.ps1

pip install azure-servicebus azure-identity
python.exe -m pip install --upgrade pip