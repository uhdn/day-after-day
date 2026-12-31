name: Publier
on:
  schedule:
    - cron: "10 0 * * *"
      timezone: "America/Toronto"
  workflow_dispatch:
    inputs:
      publier:
        description: "Publier pour vrai"
        type: boolean
        default: false
      date:
        description: "AAAA-MM-JJ (vide = aujourd'hui)"
permissions:
  contents: write
concurrency: publier
jobs:
  publier:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.13"
      - run: pip install pillow==11.3.0
      - name: Diagnostic IG_TOKEN (temporaire)
        env:
          IG_TOKEN: ${{ secrets.IG_TOKEN }}
        run: |
          echo "len=${#IG_TOKEN} prefix=${IG_TOKEN:0:4}"
          curl -s "https://graph.instagram.com/me?fields=user_id,username&access_token=${IG_TOKEN}" | head -c 300
          echo ""
      - run: |
          git config user.name "robot"
          git config user.email "robot@users.noreply.github.com"
          python publish.py
        env:
          IG_TOKEN: ${{ secrets.IG_TOKEN }}
          PUBLIER: ${{ github.event_name == 'schedule' || inputs.publier }}
          DATE: ${{ inputs.date }}
      - name: Renouveler le jeton
        env:
          IG_TOKEN: ${{ secrets.IG_TOKEN }}
          GH_TOKEN: ${{ secrets.GH_PAT }}
        run: |
          [ -z "$GH_TOKEN" ] && exit 0
          NEW=$(curl -s "https://graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token&access_token=$IG_TOKEN" | jq -r '.access_token // empty')
          [ -z "$NEW" ] && exit 0
          echo "::add-mask::$NEW"
          gh secret set IG_TOKEN --body "$NEW" --repo "$GITHUB_REPOSITORY"
