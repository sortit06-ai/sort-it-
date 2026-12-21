# Sort It

Website for Sort It, a premium creative production house. The pages follow the studio Figma file: cream, ink, and lilac, with Red Hat Display and Poppins.

## Pages

- Home, Work, Services, About, Contact
- Case study template
- Privacy, Thank you, and 404

The contact form posts to Web3Forms and returns to `thank-you.html`. Phone is required, matching the original booking form. Studio email, phone, city, social links, project stills, crew names, and privacy copy are still placeholders from the design.

## Run locally

```bash
python3 build.py
python3 serve.py
```

Open [http://127.0.0.1:43127](http://127.0.0.1:43127).

`build.py` regenerates the HTML pages. Edit that file, not the generated pages, if you want a change to survive the next build.

## Still to replace

- `hello@yourdomain.com`, `+00 00000 00000`, and `City, Country`
- Instagram, Vimeo, YouTube, and LinkedIn links
- Project stills, showreel, crew portraits, and client logos
- Privacy policy copy, which the design marks as unwritten
