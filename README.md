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

GitHub Pages can host the site and the media for free.

1. Create a GitHub repository and push this project to `main`.
2. In the repository settings, set Pages to use GitHub Actions.
3. The included workflow publishes the site after each push.
4. Open `admin.html` on the Pages URL. On the Publish tab, enter the repository as `owner/name` and a fine-grained GitHub token that can edit repository contents. Save changes to commit the new copy and media.

The token stays in the browser. It is not stored in the site files.
