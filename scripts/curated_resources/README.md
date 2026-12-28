# Suggest several Curated Resources together

Agree with a FORRT curator how to share the file before preparing a large batch.
For one item, use the [submission form](https://docs.google.com/forms/d/e/1FAIpQLSfPceN5opEeauCBSvapoB-ADpH0IoT24XOLfQGaVEF0EJGFOA/viewform).

1. Copy [template.csv](template.csv) into a spreadsheet. Keep its headings and use one row per resource. Include only information suitable for publication. The source sheet has a public CSV export, including rows awaiting review.
2. Use the form's choices for the descriptive fields, including Education Level and FORRT Clusters. Separate multiple values with commas. List creators in byline order (e.g. Jane Smith, Wei Zhang). Provide a short plain-text abstract and comma-separated User Tags.
3. Put the direct teaching link in URL and the resource's own DOI in DOI. Either can be blank if the other is present. The site opens the URL. A DOI alone becomes a doi.org link. A separate DOI stays in the metadata.
4. Share a UTF-8 CSV with the curator. Keep batches and source exports out of Git.

## For curators

Save the submission as `batch.csv` and download a fresh [FORRT Database 2.0 export](https://docs.google.com/spreadsheets/d/e/2PACX-1vRgYcUP3ybhe4x05Xp4-GTf-Cn2snBCW8WOP_N7X-9r80AeCpFAGTfWn6ITtBk-haBkDqXAYXh9a_x4/pub?gid=1924034107&single=true&output=csv) as `source.csv` in Downloads. From the repository root, run with Python 3:

```sh
python3 scripts/curated_resources/prepare.py ~/Downloads/batch.csv ~/Downloads/source.csv ~/Downloads/review.csv
```

The script checks required fields, link syntax and possible duplicates within the batch and across all source rows, including excluded and pending items. It compares lower-case bare DOIs from either link field. URL matches ignore scheme, host case, default ports, fragments and trailing slashes, but retain queries. Check possible matches manually, including versions of the same work. Correct the batch and rerun. Errors block the whole export. Use a new output name if the file already exists.

Check titles, links, DOI registration, licences, tags and suitability yourself. The script cannot recognise every redirect or validate the content. Import the review CSV as plain text with formula conversion off. Confirm the header order still matches the live sheet. Append only the data rows as values, preserving any sheet formulas. The script supplies the current UTC timestamp and leaves curator fields blank. Map the form's older clusters to `FORRT_Clusters_New` for the [directory](https://forrt.org/resources/) filters.

Only a curator should mark accepted rows `Approved = TRUE`. Exclude takes precedence. The [daily generator](../../content/resources/resource.py) picks up approved rows. Never edit the generated Markdown.
