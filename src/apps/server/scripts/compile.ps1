gh workflow run "build_32.wfc.yaml"

Write-Host "Sleeping for 5…"
Start-Sleep 5

$runIds = gh run list --json status,databaseId | jq -re '.[] | select(.status == "in_progress") | .databaseId' | ConvertFrom-Json

Write-Host $runIds

$runId = $runIds[0]

Write-Host "Run Id: $runId"

gh run watch $runId

$conclusion = gh run view $runId --json conclusion --jq '.conclusion'

Write-Host "Conclusion: ${conclusion}"

switch ($conclusion) {
  "failure" {
      gh run view $runId --log-failed
  }
  "success" {
    rm -r dist/debian32
    gh run download $runId -D dist
  }
  default {
      Write-Host "Unexpected conclusion for run id ${runId}: $conclusion"
  }
}
