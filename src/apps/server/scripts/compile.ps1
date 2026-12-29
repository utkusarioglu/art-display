gh workflow run "build_32.wfc.yaml"
# gh run list

Write-Host "Sleeping for 10…"
Start-Sleep 10

$runId = $(gh run list --json status,databaseId | jq -re '.[] | select(.status == "in_progress") | .[0].databaseId')


# $runIds = gh run list --json status,databaseId | jq -re '.[] | select(.status == "completed") | .databaseId' | ConvertFrom-Json
# gh run watch $runId

$runId = $runIds[0]

Write-Host "Run Id: $runId"

$conclusion = gh run view $runId --json conclusion --jq '.conclusion'

Write-Host $conclusion

switch ($conclusion) {
  "failure" {
      gh run view $runId --log-failed
  }
  "success" {
    # $db_id = $(gh run list --json 'databaseId' | jq -r '.[0].databaseId')
    gh run download $runId -D dist
    # mv dist/debian32/art dist/art
    # rm -r dist/debian
  }
  default {
      Write-Host "Unexpected conclusion for run id $runId: $conclusion"
  }
}

# $db_id = $(gh run list --json 'databaseId' | jq -r '.[0].databaseId')
# gh run download $db_id -D dist
# mv dist/debian/__main__ dist/art
# rm -r dist/debian
