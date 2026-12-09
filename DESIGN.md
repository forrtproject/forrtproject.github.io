# Designing pages for forrt.org

How pages on forrt.org should look and behave, for anyone changing a template, a style or the layout of a page, on any part of the site. The site uses the Doors design, which came out of community feedback on the earlier site and a design brief; this guide holds what still applies from both, together with the principles learnt from applying Doors across the site's templates.

Styles live in `assets/css/`, with colours and type defined once in `tokens.css`. Shared page parts are in `layouts/partials/` and `layouts/shortcodes/`.

## 1. Character

- FORRT is an organisation with several facets, run by a community. Pages should feel lively and communal: not sleek or corporate, not a newspaper, blog or severe institution, and not dark, menacing or heavy.
- The site has one idea of its own, the castle and its doors, which runs across pages without becoming tiresome. It must not depend on content that has to be refilled constantly.
- Avoid the generic template look: no ivory-serif-and-rust formula, no tracked capitals as labels above headings, no hairline-ruled columns as the main organising device, no grids of identical, empty cards. Directory cards with their own picture or logo and an action (§4) are not that. Short schedule labels, such as MORNING and AFTERNOON in a programme, are the exception: tracked capitals help there.
- Pictures, colour and cards make pages inviting and easier to skim. Keep them where they help, and show pictures large enough to see (an announcement's picture, a team's photo). Do not strip them out to make pages plainer or more uniform; the rules below are about clarity, not about removing character.
- Real content only: no invented statistics, quotes or examples.

## 2. Lead with what visitors came for

- The page's main tool, list or action appears in the first screen at 390 px and at 1440 px. Background, history and acknowledgements come after it.
- Move information down, or put it behind a disclosure with a plain label ("About the glossary project, and how to cite it"). Do not delete it to make the page shorter.
- "How to cite" is a visible section of its own wherever a page asks to be cited.
- Keep images that explain something, such as the Replication Hub diagram, even when the page would look more uniform without them. When such a diagram shows the parts of a section, such as the clusters diagram, make it the way in to those parts: each part links to its page, with readable labels and a keyboard route.
- Colour and size, not only position, make the order of importance clear, on phones too.

## 3. One clear next step

- Each screen leads with its main action, or with up to three equal ones that share one style. Any further action is quieter: smaller, outlined or a plain link.
- Action labels say what the visitor will do ("Teach with open materials", "Explore replications"), not what FORRT has.
- Prefer routes into FORRT's own pages. Mark a link with the external-link icon where leaving forrt.org would surprise visitors, such as in menus and in lists of FORRT pages. Links that clearly lead elsewhere, such as a button to a resource's own website, need no icon.
- Every kind of submission starts at `/submit/`, which sends people on to the right form. Do not call submitting "contributing": contributors join the work and are listed as such.

## 4. Calm, specific pages

Every repeated device has to earn its place. In practice:

- Pills and chips are for controls: filters, toggles, language switches. A list of links is a plain list, unless each link brings a preview of where it leads: related glossary terms, which show the start of each definition, are cards like the glossary's own. One exception: an item may carry one quiet tag for a category that visitors filter by on the same page, such as a resource's purpose.
- Search and filters belong on long lists (the glossary, the resources directory, Reversals). A list of fewer than about twenty items needs neither, and a longer one may do without when another clear route through it exists, such as a contents list.
- Tags: a tag links to the tags page only when at least five pages and at most a quarter of the tagged pages share it (`layouts/partials/functions/tag_counts.html`). Rarer tags are plain keywords; tags on more pages are not shown, because they no longer tell pages apart.
- In directories of cards (§4, About pages), show descriptions in full. Cut one only when it runs past six lines: show four lines and a "more" button. Dense term lists such as the glossary keep their short previews, and break into chapters under large letters on the area's pale ground, so a long run of cards has landmarks. Never hide just a line or two behind "more". Without JavaScript the full text shows.
- Cards for actions are the brick cards of `action_cards`. Lists of tools are rows: a linked title and a sentence, not boxes. Lists of things a visitor opens and reads, such as posts and articles, are cards with their picture (the news list, Educators' Corner); an education article without a picture of its own gets a plain door on education's colour (§6), which repeats nothing the card already says. Newsletter issues have no pictures of their own, so the archive shows them as month bricks, one brick colour to a year. A collection of materials that belongs to one area, such as the lesson plans, may be pale cards in that area's colour, as many to a row as fit, each a linked title, with a note on what the link opens only where the cards differ.
- Not everything is a card. Cards are for things a visitor picks between or acts on: articles, teams, partners, resources, materials, publications. Running content, such as plans, lists of points and explanations, stays as text, even on an area's pale colour, and so do long uniform lists unless the box carries information: Reversals' effects and Contributors are rows with a hairline between them, so a long entry makes a taller row and leaves no gap beside it.
- A list of more than about thirty items has something to skim by: filters with counts, groups under headings, or, for names and terms people look up by their first letter, letters to jump by. Titles of resources or articles are not looked up that way, so they get filters and search, not letters. One unbroken run of hundreds of links is a wall, however tidy. A colour that carries meaning (an outcome, an area) or a summary at the top (Reversals' board of outcomes) also helps a long list to be skimmed. Hairline rules alone are not enough (§1).
- Directories of organisations, teams and projects (Partnerships, Teams, Get involved) are pale cards or pictured entries, two or more to a row on a wide screen, so they are easy to skim. Each ends in a button for its action, such as "Visit website" or "Join the team's Slack channel".
- Framed boxes (cards, panels, toolbars) keep space inside them and between them; text never runs up against a box's edge.

## 5. Links look like links

- A link is visible as a link without hovering: in running text by its underline, elsewhere by the link colour and its place, such as a list, a title or a row of links. A row or card that is clickable as a whole still marks its title as the link.
- Links in running text are underlined at rest: a 1 px line in 70% of the link's colour, set 0.2 em below the text. On hover and keyboard focus the line turns solid and 2 px thick. This covers paragraphs and lists in an article, introductions and notes, breadcrumbs, and links inside a sentence in the footer. The values are the `--u-` tokens in `tokens.css`. Citations and glossary terms keep their dotted underline.
- These links outside running text have no underline at rest and take the solid 2 px underline on hover and keyboard focus. Most show the link colour or their area's colour; a few stand on a tinted tile or panel that marks them instead, such as Reversals' contents list and the jump tiles on Stories. They are: contents lists, the glossary's term list and the clusters' side list; titles of publications, announcement cards, glossary term cards, previous/next cards and clusters, and names on the community wall; publication action links (`Free copy`, `Project`, `Get PDF`); rows of jump links; text toggles such as "Show Abstract" and "more"; the home page's door columns, noticeboard and "Take part" list; and the footer's rows of links.
- In a contents or side list, the page or section being read is marked in bold, dark text, never by an underline, even on hover.
- Framed buttons, pills, chips, bricks and boxed disclosures are never underlined at rest. A title inside a card may underline on hover or focus.
- Keyboard focus also shows a 3 px outline around the link or its card: dark ink, or white on a dark panel.
- Things that are not links never look like buttons or chips. An unlinked related term is plain text.
- Buttons in a row have a gap between them, on every screen size.

## 6. Colour carries meaning

- FORRT works in four areas of equal standing: Education & Pedagogy, Meta-Science & Research, Social Justice & DEIA, and Community & Sustainability. Each has its colour: education `--edu` (green), research `--res` (dark blue), social justice `--jus` (purple), community `--com` (brown). Pages and cards that belong to an area use its colour and its pale background (`--edu-bg` and so on), and so do the articles of an area's sections: Educators' Corner and Pedagogies are education's. Area colours appear only for their areas.
- The 11 FORRT clusters are not areas. Each keeps a colour of its own, and together they span the spectrum (`layouts/partials/clusters/colors.html`), so the clusters can be told apart. Strong cluster colours are for small marks, such as the square beside a resource's cluster, and for the door-shaped mark that holds a cluster's icon in white: large in a cluster page's head, small on a resource's "About this resource" card. Backgrounds in a cluster's colour stay pale. A cluster's own page, and a resource's card, take the colour and icon of the cluster from the clusters diagram.
- Replication outcomes (Reversals) have a scale of their own, from green for replicated to wine for reversed, with grey for no status (`--out-*` in `tokens.css`). An effect's chip, its outcome's tile on the board and that outcome's part of each discipline's bar share the colour; the rows themselves stay on the page's ground.
- The Disciplines page colours its five kinds of resource (General, Open Data, Open Methods, Open Outputs, Open Education) with the `--kind-*` tokens in `tokens.css`, which stay clear of the area colours and of that page's wine field bricks. A resource's label names its kind, so the colour is a second cue, not the only one.
- Rows of action bricks run through four brick colours of their own (`--brick1` to `--brick4`: wine, olive, slate and ochre), chosen to stay clear of the area colours. They add variety and carry no meaning, so a page with no colour of its own, such as Tags, Disciplines or the resources directory, may use them for its lead entry points (outside an article, through the `brick-row` class). Where each brick stands for something that has a colour of its own, such as the Replication Hub's stages, it takes that colour instead. Do not use shades of one colour for variety: they read as more and less important.
- `--hot` (orange) is for highlights, `--urgent` (red) only for urgency. White is a clean ground.
- Colour is fresh but not loud: no large areas of saturated colour, no intense full-bleed colour, no dark band across the page, no grey-and-beige, and no beige highlights.

## 7. Type and reading

- Newsreader for headings, Source Sans 3 for text. Arabic pages use Noto Naskh Arabic for headings and Noto Sans Arabic for text, self-hosted and loaded only where Arabic text appears. Newsreader has no Cyrillic, so Bulgarian pages set headings as well as text in Source Sans 3, whose Cyrillic face loads only where Cyrillic text appears; a Latin name in a Bulgarian line then stays in the same face. Chinese uses the reader's system fonts. Body text is 18 px, and 17 px on phones (760 px and below) and in the summaries of list entries; Arabic text is set larger, at 21 px and 20 px on phones. Nothing is smaller than 15 px, except small print, which may be 14 px: footnotes, credits, legal lines, counts ("Showing 12 of 436") and metadata such as dates.
- No italics anywhere outside references, including menus, captions, labels and quotes. A publication's venue is part of its reference, so a journal name on a publication card is italic. Emphasis is semi-bold.
- Headings, buttons and labels are in sentence case.
- Paragraphs keep to a measure of about 640 px (`--measure` in `article.css`), so reading lines average about 75 characters, and no rendered line reaches 100. The reading column is for prose; tables, tools, programmes and directories may use the full width.
- On a wide page, prose never stands alone in the narrow column with an empty band beside it. When a full-width list follows, the list starts beside the prose or flows around it (Teams). Otherwise something useful sits beside the prose, such as a contents card, an image, the article's authors with their photos, the ways to take part (Nowhere Lab), or the search of a list long enough to need one (Community, §4). A date alone is not enough: on news, Educators' Corner and Pedagogies articles the card also names the authors (`reading_card.html`). Nothing beside or around the prose says the same thing twice: the card names the authors so the byline beside it does not, and the section is linked by the breadcrumb and the heading of the cards at the end, not again in the card. The measure is for the length of lines, not a reason to leave half the screen empty.
- Nor does prose stand alone in the middle of the screen on the reading layout. A page with no contents, dates or contact for its side card gets the other pages of its menu group there instead (`section_nav_card.html`), without those its text already links; phones have the menu for that and leave the card out. Pages outside the menu groups (Submit, Imprint, the authors index, 404), or with fewer than two unlinked peers left to list, stand alone.
- Use the FORRT logo as supplied. Century Schoolbook is not a web font here.
- On desktop, an open header menu is a card under its button, with its first column beneath the button's label, staying inside the header row. It has at most three columns; four groups sit two by two so headings align. Its overview link sits in a top bar above the columns, set semi-bold.

## 8. Shared parts to reuse

Before writing a new component, check these:

| Need | Use |
|---|---|
| A page with a lead image beside its title | `page_hero.html`, through `hero_image` in front matter (AWoP, Citational Justice, AI in Metascience) |
| A set of actions as cards | `{{< action_cards >}}` |
| Search and a count over a long list | `{{< list_filter >}}`, with `noun` for the count ("Showing 12 of 436 effects") |
| Contents on a phone | `toc_phone.html`: an open, labelled list; a list of more than six sections shows the first five, with a button for the rest |
| Names with links | `name_list.html` |
| Keywords on a resource | `resource_keywords.html` |
| Previous and next | `pager.html`: Previous on the left, Next on the right; at the end of an article, `read_next.html` shows them with related articles as the news list's cards |
| Information to keep but not lead with | a `details` disclosure with a plain label |

Images in the first screen are not lazy-loaded.

## 9. Phones

- Show the same information as on desktop, in a different order if needed. Hide a part only when it repeats something already on the screen; for example, the home page's secondary actions are hidden at 760 px and below.
- Tap targets are at least 44 px, including small close buttons. A small visible control can have a larger invisible tap area.
- A toolbar may stay on screen while a long list scrolls. On a phone only one row of it stays, its search row or a letter index (Contributors), so the list keeps most of the screen. A row that scrolls sideways fades at its edge so that what lies past it is seen to be there.
- Do not repeat navigation: hide a "Go to" menu where the side contents card already lists the same sections.
- The phone menu keeps the chosen section visible, opens its submenu directly below it, and has a visible way to close it.

## 10. Words

- Write plain, specific text, and explain a feature in one sentence ("Tags link pages and resources across the site on the same topic."). No marketing phrases, no exclamation marks. Text written for the site itself (templates, labels, buttons, help text) is in British English; content keeps its authors' spelling.
- In headings, labels and buttons, every word names what is there or what happens. Delete a word, and if nothing is lost, leave it out: "The 11 clusters", not "The 11 clusters as a list". Words about the format or the act of showing ("as a list", "overview of", "below", "click here") go, unless they tell two views of the same thing apart, as for the list that stands in for the contributor network.
- Shortening text that its authors wrote, such as a tool's description, goes in its own PR for the authors to review.
- Resource entries, glossary terms, cluster pages and other generated pages get their wording from spreadsheets and documents (see `AGENTS.md`). Change their presentation in the templates, and their wording at the source.

## 11. Motion

- Prefer motion that runs once and ends within five seconds, such as a preview when a diagram scrolls into view. It needs no pause control.
- Longer or looping animation can be paused with a mouse, a keyboard and on touch. Its control stays hidden at rest and appears on hover, focus or tap; once paused, the animation stays paused.
- Animation never overlaps or hides text.
- Reduced-motion settings are respected, and every animated part has a static version that works without WebGL or JavaScript.

## 12. Accessibility and the technical floor

- Text has a contrast of at least 4.5:1, large text at least 3:1.
- Keyboard focus is always visible; pages have a skip link, landmarks and alt text on images. Escape closes menus, and an opened desktop menu takes the next Tab stop.
- No page scrolls sideways at 390, 1024 or 1440 px, nor at 390, 760, 1024 and 1440 px with text enlarged to 200%.
- Images, canvases and text never collide at any width, including the breakpoints either side of 760, 1000, 1240 and 1320 px, with the fonts loaded.
- No script errors and no broken images.

No check tests this automatically, so look at changed pages at 390 and 1440 px, and run an accessibility checker such as axe on them.

## Proposing a design change

1. Branch from `rebrand-doors` until the launch, then from `main`. Put each change that someone would judge on its own in its own PR.
2. Open the PR description with what changes for visitors. Then show, for each change, a before-and-after crop of the affected part at 390 px and at 1440 px, with one line above it saying what changed. Full-page screenshots side by side are too hard to compare.
3. List the choices that a reviewer may want to reverse under **Decisions to review**, including any place where the change departs from this guide, with the reason. When the same departure comes up a second time, change the guide instead.
4. Run the checks in `AGENTS.md`, look at the changed pages and run an accessibility checker as §12 says, and say which passed.
5. For a larger review, have people or models rate a handful of representative pages from screenshots at both widths, and also try the live build to find problems that screenshots hide. Treat their suggestions as input: record which you accept and why, and judge them against this guide.
