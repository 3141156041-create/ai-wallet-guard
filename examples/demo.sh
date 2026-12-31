#!/bin/sh
# Try ai-wallet-guard with a throwaway ledger
DB=$(mktemp -d)/ledger.json
ai-wallet-guard --db "$DB" budget --daily 20 --monthly 300
ai-wallet-guard --db "$DB" add --tool cursor --model claude-sonnet --in 120000 --out 30000
ai-wallet-guard --db "$DB" add --tool chat --model deepseek-chat --in 50000 --out 20000
ai-wallet-guard --db "$DB" sub add --name unused-ai-pro --price 145 --used-days 0
ai-wallet-guard --db "$DB" report
