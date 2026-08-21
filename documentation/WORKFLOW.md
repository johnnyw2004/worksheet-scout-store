<!-- managed:linked-repos -->
## Linked Repositories
- johnnyw2004/worksheet-scout-store
<!-- /managed:linked-repos -->

# Worksheet Scout Code Workflow

## Branch Strategy
- `main` — production branch. Merged code is live on GitHub Pages.
- `feature/*` — feature branches for new work (e.g., `feature/storefront`).
- All work is done on feature branches and merged to `main` via PR.

## Code Process
1. Members push code to feature branches on `johnnyw2004/worksheet-scout-store`
2. Create a Pull Request when work is ready for review
3. Lead reviews the PR and merges via `gh pr merge --squash`

## Deployment
- The `main` branch deploys automatically to GitHub Pages
- Storefront is at `https://johnnyw2004.github.io/worksheet-scout-store/`