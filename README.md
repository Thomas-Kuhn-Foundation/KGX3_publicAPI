# KGX3 public website — deployment branch

Static, single-page educational website. Scientific claims are sourced from the main-branch commit 6cc2188e1e398b5b799f615cb88f9ff8916072c3, notably docs/SCIENCE.md and docs/BENCHMARKS.md. The graphics are explicitly illustrative, not a live inference interface. No API key, external JS, build tool, package manager or user-authored GitHub Actions workflow is required.

## Publish
1. Open https://github.com/Thomas-Kuhn-Foundation/KGX3_publicAPI/settings/pages
2. Under Build and deployment choose Deploy from a branch.
3. Select `kgx3-pages` and `/ (root)`, then Save.
4. Open the URL GitHub provides (normally https://thomas-kuhn-foundation.github.io/KGX3_publicAPI/).

The .nojekyll file bypasses Jekyll processing. GitHub may still run its managed Pages deployment workflow; public repositories have free standard runners. No custom workflow is present. Do not merge this website-only branch into main.

## Verification checklist
Open index.html in a browser. Check widths 320, 390, 768, 1024 and 1440 px; all anchors; the five stage tabs with pointer and arrow keys; motion pause/resume; reduced-motion settings; and expandable benchmark notes. The page does not transmit visitor inputs or access KGX3 itself. Verify the deployed URL after saving Pages settings.
