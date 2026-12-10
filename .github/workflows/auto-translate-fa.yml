name: Auto Translate Docs to Persian

on:
  schedule:
    - cron: '0 */6 * * *'
  workflow_dispatch:

permissions:
  contents: write

jobs:
  translate:
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/docs-fa'
    steps:
      - name: Checkout docs-fa branch
        uses: actions/checkout@v4
        with:
          ref: docs-fa

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Install Google GenAI SDK
        run: pip install google-genai

      - name: Run Persian Translation Agent
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
        run: python docs/_dev/auto_translate_fa.py

      - name: Commit and Push Translated Docs
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@https://github.com"
          git add docs/
          if ! git diff --staged --quiet; then
            git commit -s -m "docs(fa): automated batch translation to Persian"
            git push
          else
            echo "No new translations to commit."
          fi
