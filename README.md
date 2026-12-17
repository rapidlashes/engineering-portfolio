# Portfolio

## Publish on GitHub Pages
1. On GitHub, create a public repository named `rapidlashes.github.io`.
2. Choose "Add file" > "Upload files", drag in everything inside this folder, and commit.
3. Open Settings > Pages. Set Source to "Deploy from a branch", branch `main`, folder `/ (root)`.
4. After a few minutes the site is live at https://rapidlashes.github.io

## Add documents
1. Black out ID numbers, date of birth, home address, referees' contacts and certificate serial numbers first.
2. Run `python tools/make_pages.py your-cv.pdf cv`
3. Paste the printed list into `pages:` in `content.js`.
4. Upload the new images and `content.js`. Never upload the original PDF.

Visitors get no download button, but anything shown in a browser can still be screenshotted or saved by a determined person.
