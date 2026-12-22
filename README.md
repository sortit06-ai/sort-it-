# Sort It

Website for Sort It, a premium creative production house. The pages follow the studio Figma file: cream, ink, and lilac, with Red Hat Display and Poppins.

## Pages

- Home, Work, Services, About, Contact
- Case study template
- Privacy, Thank you, and 404
- Admin dashboard at `admin.html`

The contact form posts to Web3Forms and returns to `thank-you.html`. Phone is required, matching the original booking form.

Editable copy lives in `content/site.json`. Photos and videos uploaded from the dashboard are stored in `media/` and served with the site.

## Run locally

```bash
python3 serve.py
```

Open [http://127.0.0.1:43127](http://127.0.0.1:43127). The dashboard is [http://127.0.0.1:43127/admin.html](http://127.0.0.1:43127/admin.html). The local password is created in `.admin-secret` the first time the server starts.

`build.py` regenerates the HTML pages. Saving from the dashboard runs that build.

## Free hosting on GitHub

The site is in [sortit06-ai/sort-it-](https://github.com/sortit06-ai/sort-it-). GitHub Pages hosts the pages and the media for free.

1. Push to `main`.
2. Open [Pages settings](https://github.com/sortit06-ai/sort-it-/settings/pages).
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
4. Set the branch to `main` and the folder to `/ (root)`, then click **Save**.
5. Wait a minute, then open [https://sortit06-ai.github.io/sort-it-/](https://sortit06-ai.github.io/sort-it-/).
6. Open `admin.html` on that URL. On the Publish tab, keep the repository as `sortit06-ai/sort-it-` and enter a fine-grained GitHub token that can edit repository contents. Save changes to commit the new copy and media.

The connected GitHub app can push the site. It cannot turn Pages on, so step 2 has to be done while signed in as `sortit06-ai`.

The token stays in the browser. It is not stored in the site files.
