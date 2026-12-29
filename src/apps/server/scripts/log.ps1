$db_id = $(gh run list --json 'databaseId' | jq -r '.[0].databaseId')
gh run view $db_id --log-failed
