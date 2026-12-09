# Kretiv Visual Design Guideline

Version 1.2 · 9 December 2026

[Identity](#identity) · [Colour](#colour) · [Type](#type) · [Website and product](#website-and-product) · [Social and campaigns](#social-and-campaigns) · [Kiyo](#kiyo) · [Documents, decks and print](#documents-decks-and-print) · [Review and sources](#review-and-sources)

## Identity

Kretiv is a creative content agency and creative partner for businesses, entrepreneurs and agencies. Make editing and post-production craft visible through the work itself. The visual identity combines a strong typographic hierarchy with a distinctly human mark. The supplied artwork does this with heavy black headlines, bright yellow fields, cropped handwriting, monochrome cutouts and a signature wordmark. The client pack uses the same identity at a quieter intensity through yellow letterhead, a faint watermark and clear text.

Use **Kretiv** in running text and **“we create kretiv.”** for the standalone sign-off. Preserve the supplied punctuation and arrangement inside existing lockups. Keep the sign-off short and optional when the wordmark already identifies the brand.

| Use | Artwork |
|---|---|
| Light or yellow background | [Black wordmark](../assets/Black.svg) |
| Dark background | [Lemon wordmark](../assets/Lemon.svg) |
| Space for a full signature | Use a supplied With Tag variant with appropriate contrast |
| Decorative crop | Enlarge the original artwork and use a tonal tint or low opacity. Keep a complete wordmark elsewhere if the design needs brand identification |

Use vector originals for web, large print and source files where the medium supports them. Use PNG exports for raster workflows. Keep the wordmark’s proportions, rough edge, and contrast. Give it clear space from nearby type and imagery. As a working default, leave at least one-quarter of the visible mark height on all sides, and start at 96 CSS px or 25 mm wide for the standalone wordmark. Size tagged variants by the legibility of the small line at final output. These are starting measurements. Use the actual artwork bounds and inspect at intended size. Use the typography, Brown and White With Tag exports where already selected for the surface or explicitly specified.

The logo masters and all SVG, PNG and EPS variants live in `D:/Projects/Kretiv/Branding/Logo/Exports`. The square Artboard 1 shows the standalone black-on-yellow mark. Artboards 2 and 3 show two wide sign-off compositions with an oversized tonal crop.

## Colour

| Role | sRGB | Use |
|---|---|---|
| Brand Yellow | `#F0E100` | Public brand fields, selected highlights and primary brand accents for new work |
| Ink | `#111111` | Default text, strong controls and outlines |
| Paper | `#FFFEF5` | Warm product panels and calm editorial surfaces |
| White | `#FFFFFF` | Print, document canvas, reverse type and cutout edges |
| Pattern Yellow | `#F3E733` | Decorative graphics on Brand Yellow |
| Muted Ink | `#626257` | Secondary labels and explanatory text on light surfaces |
| Divider | `#D8D7C8` | Decorative rules and subtle separation on light surfaces |
| Control Outline | `#858473` | Input boundaries on Paper or White. Use Ink for required boundaries on yellow |

Brand Yellow is the dominant sampled field across all eight supplied graphics. Pattern Yellow appears in the broad artboards and first social set. The second set has its own tint, `#F2E436`. The Lemon SVG is `#F0E10C`, and live sign-in uses `#EEE600`. Preserve these values where baked into a selected asset or existing surface. Sampled black ranges from `#000000` in the campaign work to `#040707` in the square raster artboard. Ink is the recommended shared neutral for new layouts.

**Contrast.** Ink on Brand Yellow gives **13.92:1**, Ink on Paper **18.66:1**, and Muted Ink on Paper **6.09:1**. White on Brand Yellow gives **1.36:1**, so use Ink for words or functional icons there. Pattern Yellow on Brand Yellow gives **1.05:1**, suitable for texture. Use at least **4.5:1** for ordinary text, **3:1** for sufficiently large text, and **3:1** for the relevant boundaries, states and meaningful graphics where WCAG requires non-text contrast. Recheck final pairs for overlays, hover, focus and themes. [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

Use existing product status colours when they are accessible. For new light interfaces without established colours, starting dark text/icon values are red `#A82924` for error, green `#216446` for success, ochre `#705A00` for warning and blue `#195478` for information. Pair each with a label or meaningful icon. Yellow marks brand emphasis, with warning meaning supplied by the label and icon.

## Type

**Poppins** is primary. Use 400 for reading, 500–600 for labels and actions, 600–700 for section and page titles, and 800–900 for large public display when the composition needs it. **Kalam** is secondary. Use 400 for the standalone sign-off or a short human accent, and 700 where the final size needs more strength. Keep navigation, form labels, tables, legal copy, captions with critical information and long passages in the main reading face. The signature wordmark comes from artwork. [Poppins on Google Fonts](https://fonts.google.com/specimen/Poppins) · [Kalam on Google Fonts](https://fonts.google.com/specimen/Kalam)

| Example role | Suggested size / line-height | Weight |
|---|---|---|
| Public display | 40–48 / 1.05 narrow, 64–96 / 1.00–1.10 wide | Poppins 800–900 |
| Product page title | 28–40 / 1.15 | Poppins 600–700 |
| Section heading | 20–28 / 1.25 | Poppins 600–700 |
| Body and inputs | 16 / 1.5 | Poppins 400 |
| Control label and supporting text | 14 / 1.45 | Poppins 400–600 |
| Short signature line | 24–40 / 1.2 | Kalam 400 |

Web sizes above are CSS pixels at default zoom. Use sentence case for tasks and navigation. Give text room to wrap naturally at narrow widths and higher zoom. Keep wide prose around 60–72 characters per line where practical. Apply tabular numerals for amounts if the chosen face supports them and align figures consistently.

For new web builds, self-host the needed WOFF2 weights or follow the project’s font-loading convention. Declare each static face at its real weight, add a readable fallback and verify the result before and after fonts load. Existing templates may use document-safe faces. Preserve their pagination and appearance unless the brief calls for a typography migration.

## Website and product

### Public website

Use a strong headline, real evidence of craft and a clear next action. Yellow works well as a full opening field or a deliberate section break. Use Paper or White for copy, galleries and details that need slower reading. One cropped brand mark, cutout or piece of footage can own the composition. Use supplied or cleared imagery and accurate credits for public project examples.

Use large type and asymmetry at campaign scale. At small widths, recompose text, image and action in reading order. Keep copy clear of subject faces and important frame details. Use motion for a reveal, edit rhythm or interaction feedback. Provide a static reading path and respect reduced-motion preferences.

### Document Studio

Use calm paper surfaces for repeat tasks, yellow for the shell or a focal action, and Ink for the reading hierarchy. The live sign-in uses a centred warm-paper panel with a dark outline and offset shadow, stacked labelled inputs and dark pill buttons. Its current page uses Arial and Sign-in Yellow `#EEE600`. The inspected local dashboard CSS layers a brighter `#F0E100` shell and paper panels over older grey/olive rules. It includes desktop sidebar navigation, mobile top and bottom navigation, a compact menu, document lists, forms and a preview/export flow. The local source has Arial UI rules, a project display face and Poppins in its stack. Treat these as observations when working in those specific surfaces.

| Element | Recommended default for new work |
|---|---|
| Layout | 4 px spacing base with 8, 12, 16, 24, 32 and 48 px steps. Start at 16 px page gutters on small screens. Use 24–32 px in roomy shells |
| Panel | Paper or White with a simple border. A hard offset shadow suits a sign-in panel or a featured frame. Use quiet rows and dividers for dense data |
| Actions | One obvious primary action per task area. Use Ink on yellow or Paper on Ink. Use a quiet secondary action and preserve visible hover, focus, disabled and loading states |
| Inputs | Persistent label, readable value, standard input border and an inline hint or error where needed. Preserve entered values during recoverable errors |
| Records and tables | Stable alignment, readable names and IDs, right-aligned amounts, explicit statuses and filters that earn their space |
| Feedback | Show loading progress or context while waiting. Pair status with text. Empty and error states explain what the person can do next |
| Focus and touch | Use an obvious focus outline that stays visible over the actual surface. Aim for 44 × 44 CSS px targets on touch and meet WCAG 2.2 AA minimum target sizing or its applicable exceptions |

On an existing screen, preserve the design system and map roles before introducing tokens. On new screens, start from the defaults above and adjust to the task. Check narrow and wide screens, keyboard order, focus visibility with sticky navigation, zoom and reflow, real text lengths, contrast, motion preferences and the actual PDF preview/export where relevant. Verify at about 320 px width for reflow, allowing local scrolling for genuinely two-dimensional content.

## Social and campaigns

- **Set the hierarchy first.** One hook, one supporting thought, one action when the post needs it. Use a heavy Poppins headline with compact stacking, then a visibly smaller line to complete the thought.
- **Choose one lead object.** The first supplied series uses a black zipper reveal, a clipboard and a grayscale cat with glasses across three connected panels. The second set uses a taped chair and a cat sticker with white cutout edges. Make the object relate to the hook. These subjects are campaign examples.
- **Build in layers.** Begin with yellow and a low-contrast crop or loose scribble. Add the dominant headline, the monochrome subject and, where needed, a short reverse band or signature mark. A white outline helps a dark object separate from yellow. Treat contours, tape and paper as campaign texture.
- **Design to the output.** The supplied feed art is 3:4. Choose the target ratio and placement from the brief. Recompose for covers, thumbnails, stories, wide banners and grid previews. Check each frame on its own and the sequence as a whole.
- **Review at phone size.** Keep essential words and marks inside the visible crop, preserve legibility around the subject and verify contact details for any public CTA. Use meaningful captions or alt text where the channel supports them.

Example composition: a tonal mark on yellow, a three-line black headline, one grayscale cutout below or beside it, and a small original lockup in clear space. Carry the type scale and palette to subsequent slides while changing layouts to suit their role in the story.

## Kiyo

Kiyo is Kretiv’s black-cat mascot. Keep the black silhouette, Brand Yellow #F0E100 eyes and the white outline where the sticker artwork uses it. The current set uses plain foreheads. The deck uses Kiyo beside selected headings and the closing invitation. Give the character room and keep type legible. Use the [editable SVG/EPS set](../assets/Kiyo/Kiyo-SVG-and-EPS.zip) for static artwork or the [Lottie pack](../assets/Kiyo/Kiyo-Lottie.zip) for animation. Keep nonessential motion optional and preserve a static pose for reduced motion.

Use the [Kiyo Personality Guide](kiyo-personality-guide.md) across the site, assistant, product copy and social. Build new motion from the supplied pose vectors. Check continuous silhouettes at limb joins and grounded paw contact during walking. A full upright turn should show her side and back. Review new motion against the original silhouette before adoption.

## Documents, decks and print

| File family | Visual treatment |
|---|---|
| Client Pack | Use the supplied full-page A4 `LetterHead.pdf` on every page when producing this approved pack. The current masters use 20 mm side margins, around 44 mm top clearance and 11 pt Aptos body. Keep the protected letterhead, footer and watermark zones readable |
| Pitch deck | The 8 December deck uses a 16:9 format, yellow cover, oversized black headings on yellow highlights, a pale watermark on light interior slides, and Kiyo accents. Preserve the supplied hierarchy and use confirmed team titles and cleared proof |
| Agency Guide | Clear section or page titles, short opening summaries and occasional pale-yellow callouts. The current Word master uses Aptos styles, and its PDF export embeds Aptos with Calibri Bold headings |
| NDAs and agreements | Use clear numbered clauses and editable fields. Keep signature blocks together and allow space for them on the page. Follow the current template styling |
| Onboarding and thank-you letters | Use a human title, concise body and a clear next-step or handover block |
| Quotations and scopes | Match the correct template and engagement. Emphasize the document type, project reference and total or scope hierarchy. The reviewed Fallen Star quote uses Poppins, and the SOW uses Arial with yellow letterhead |
| Internal notes and decks | Use a plain, readable page for internal notes. For a branded presentation, use yellow on selected covers or section breaks and reserve light slides for detailed work, tables and comparisons |

Keep the approved artwork at page scale and confirm text avoids the header, footer and strongest watermark areas. Use the editable master for changes and proof the final PDF at size. Check unclipped pages, flow, selectable text, embedded fonts when applicable, document identifiers and numeric alignment. Use the print vendor's profile, bleed and PDF requirements for production print. A screen hex is a digital value. Check the output proof for the printed yellow.

## Review and sources

Before handoff, check the surface’s main task or message, logo variant and contrast, type roles, the intended crop or viewport, and the real exported output. Keep sources and visual examples traceable. A template example carries its own engagement and publication context.

| Source reviewed | What it established |
|---|---|
| User direction, 1 December 2026 | Primary Poppins and secondary Kalam, and a reusable Kretiv design skill. The request spelling “Popping” is interpreted as the Google Fonts family Poppins |
| Branding / Designs & Overall | Artboards 1, 2 and 3. Standalone mark, wide signature applications, dominant field and tonal pattern |
| Social Media / Static Post / 1 and / 2 | All three first-series PNGs and the two second-series artboards. Display hierarchy, monochrome collage, reversed bands, logos and 3:4 composition |
| Kretiv Client Pack | Agency Guide Word master and 4-page PDF, Client NDA, Client Services Agreement, Freelance Agreement, Freelancer NDA, Onboarding and Welcome Letter, and Thank-you Letter. Shared A4 letterhead and hierarchy |
| Fallen Star PDFs | Quotation and SOW as separate engagement-specific layouts. Compared page structures and font styles |
| Document Studio | [Live sign-in](https://app.kretiv.xyz/) viewed in-browser. Dashboard and export observations came from local `Kretiv_Studio_Web/index.html` and related local template context. The authenticated live workspace was outside the verified view |

Type scale, spacing, clear space, control styling and semantic colours are suggested starting values for new work. The supplied artwork establishes the visual identity. Existing interface and document sources establish their own version-specific choices.
