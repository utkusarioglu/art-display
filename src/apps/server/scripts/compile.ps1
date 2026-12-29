gh workflow run "build_32.wfc.yaml"

Write-Host "Sleeping for 2…"
Start-Sleep 2

gh run list

$runIds = gh run list --json status,databaseId | jq -re '.[] | select(.status == "in_progress") | .databaseId' | ConvertFrom-Json

# $runIds = gh run list --json status,databaseId | jq -re '.[] | select(.status == "completed") | .databaseId' | ConvertFrom-Json

$runId = $runIds[0]

Write-Host "Run Id: $runId"

$conclusion = gh run view $runId --json conclusion --jq '.conclusion'

Write-Host "Conclusion: $conclusion"

switch ($conclusion) {
  "failure" {
      gh run view $runId --log-failed
  }
  "success" {
    gh run download $runId -D dist
  }
  default {
      Write-Host "Unexpected conclusion for run id ${runId}: $conclusion"
  }
}
