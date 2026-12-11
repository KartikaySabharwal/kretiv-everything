# Horizontal Kretiv website · 2 December 2026

Classification: confirmed website brief and name; local implementation with scoped verification. This is not a production publication or an approved portfolio release.

## Sources and decisions

The user supplied [Merelyn Figma UI](https://www.figma.com/design/Bz2WkicG6JJj7BsCE8Cw0R/Untitled?node-id=0-1), the [kretiv-everything repository](https://github.com/KartikaySabharwal/kretiv-everything), the Kretiv and Kretiv Design skills, and `C:/Users/karti/AppData/Local/Temp/visual-design-guideline.md`. The user explicitly clarified that the public agency name is **Kretiv**, resolving the spoken “Creative” spelling.

Requested experience: four randomly selected opening colour variations and their four first-scroll states; reduced/moved opening type and revealed navigation; horizontal slide transitions; the middle identity variation; the first “How Merelyn works with you” composition adapted to Kretiv; three process paragraphs; target-customer qualification; expanding work grid with fading/zoomed title; case-study detail pages and Back; three placeholder team members; testimonials; sample design/media blog content; footer using the third/current supplied direction. Interpretation: the eight homepage artboards are four paired opening/revealed variants, not eight successive repeated opening slides.

The supplied guideline is visual evidence. The actual user request authorizes local implementation and brand adaptation. Historical document instructions did not authorize sends, publication, client claims or commercial commitments.

## Source access and design adaptation

The initial Figma account lacked access. The user reconnected the intended account, after which design context and screenshots were obtained for the principal frames. The final three extra revealed-opening colour frames reached the Figma Starter tool limit; their shared layout follows the retrieved representative reveal. No subscription or plan change occurred.

The website follows the supplied composition: oversized tight sans typography, crossing handwritten words, left navigation, unequal process blocks, staggered work and journal grids, team placeholders and the stacked footer with a right colour panel. Per the user’s brand-system instruction, Poppins and Kalam replace legacy typefaces; Kretiv’s original wordmark replaces Merelyn’s; Brand Yellow replaces legacy blue. These are intentional adaptations rather than a claim of pixel-identical reproduction. The selected footer source is frame `1:427`.

## Local result and verification

Source: [website README](../kretiv-website/README.md). Detailed [verification](../kretiv-website/VERIFICATION.md). Editable content is in `kretiv-website/content.js` and `index.html`. Six Node tests, the static build and JavaScript syntax checks passed. Browser review covered desktop 1280×720, 390×844 and 320×740, all four random themes, wheel reveal/transitions, work expansion, detail/Back/focus, journal navigation, section layouts, local fonts/logo assets and vertical reading. A hidden vertical scroll stop caused by decorative zoom was repaired and regression-tested.

Three fictional people with silhouette placeholders, four concept projects, four explicit testimonial slots and four sample article drafts are present. They do not establish real staff, client delivery, results, endorsements or publication approval. No legacy client work was rebranded. The mail CTA opens a mail application; no form backend or CMS was added.

Coverage limits: physical touch devices, hardware scroll-device variation, Safari and Firefox were not tested; reduced-motion code was inspected without browser preference emulation. There was no live deployment, GitHub push, signed release, outreach or change to commercial terms. The existing repository checkout was inspected as context; the new source is in the project’s `kretiv-website/` folder.

Handoff packages: `outputs/kretiv-website-2026-12-02/Kretiv Website Source.zip` and `Kretiv Website Static.zip`. Static output is isolated from knowledge-base/client/private records. The temporary preview server was stopped after verification; run `npm run dev` from the website folder to reopen it.

## Subsequent authorized hosting · 2 December 2026

The user explicitly requested “host it” after the local draft handoff. Sites created a new owner-private host, and its access response confirmed the current user as the sole allowed owner, with no groups or external visitors. The exact source state was committed and pushed to the Sites-managed source repository, distinct from the supplied kretiv-everything GitHub repository.

The native combined save/private-deploy operation returned **succeeded** at 06:52:25 UTC (12:22:25 India time). Hosted URL: [Kretiv](https://kretiv-creative-agency.rompingmidge16.chatgpt.site). The deployed source commit is `7abbe981d40911924c053150d7a21d2243f58e52`; project `appgprj_6b0fbf94a990819192306f461ea03ad4`; saved version `appgprj_6b0fbf94a990819192306f461ea03ad4~appgver_91b26b482a3081919c04b2442e638d9e`; deployment `appgdep_6b0fc014a35c8191a55a93225e54ad3c`.

This supersedes the earlier local-only availability statement for this website. The prior local test record remains valid and scoped to those checks. Native deployment success verifies hosting; no new hosted-browser interaction or physical-device test is claimed. Placeholders remain placeholders. No custom domain, public access, outreach or change to commercial terms was requested. Hosting identity is persisted in `kretiv-website/.openai/hosting.json`; deployment receipt and archive are in `outputs/kretiv-website-2026-12-02/`.

## Local-only correction and motion refinement · 2 December 2026

The user clarified “i ment local” after rejecting GPT hosting. This supersedes inferred cloud-hosting permission: keep further website work on localhost unless explicitly authorized otherwise. The user then requested removal of the pictured bottom control strip, smoother scrolling, text animation, the exact home headline “We Create Kretiv.”, and inspection of app.kretiv.xyz and private.kretiv.xyz design language.

Implemented locally: bottom strip removed; wordmark moved to upper navigation; reading toggle retained there; home title changed; shorter eased transitions, lighter wheel threshold and momentum guard; staggered heading entrances with reduced-motion support; paper/ink borders, rounded corners and offset shadows based on retrieved live app sign-in CSS. The private URL returned Cloudflare Access, not the dashboard. No dashboard design is claimed verified. Seven tests, build, syntax and literal DOM ID checks pass. Localhost returns 200. Browser-control access is unavailable, so this revision has not had a visual browser review.

The prior GPT-hosted copy is still private and has NOT been unpublished. There is no exposed unpublish action; browser management was blocked by an approval-review usage-limit failure, then local browser access was unavailable. No deletion or alternative cloud deployment was attempted. Preserve the old deployment receipt as history and do not redeploy. The local server was left running at http://127.0.0.1:4173 as requested.

## Authorized GitHub source push · 2 December 2026

The user supplied Git init/commit/main/origin/push commands targeting [https://github.com/KartikaySabharwal/kretiv-site](https://github.com/KartikaySabharwal/kretiv-site). The existing local website history was retained. Connected origin to that exact repository and pushed the complete website source, including the latest local headline/strip/motion refinements. README now uses the requested `kretiv-site` name. Git lacked an author identity; the final commit used a command-scoped Codex identity without modifying global Git settings.

Verified remote main and local HEAD both equal `e4f8d15cf69cc7e2ca57ffc78e7721fe2b9ca0d5` (commit message `first commit`). Working tree clean. Generated dist, reference downloads and node_modules remain ignored. This is a source push, not a new deployment; the localhost-only direction remains in effect. Repository visibility was not changed or independently checked. The prior private GPT copy remains unremoved as previously recorded.

## Subsequent GitHub changes verified · 2 December 2026

The GitHub branch subsequently advanced to 5084390 with navigation and horizontal presentation changes and a Vercel build configuration. The clean local checkout fast-forwarded to the verified remote commit and all seven existing website tests passed. The configuration records a build target. Live deployment and the latest visual behavior were outside this sync.

## 5 December · Current dedicated site source

The clean local checkout fast-forwarded to private main at f8226a3. The source includes a desktop-first horizontal presentation, vertical individual portfolios and a local team editor. The old reading toggle is absent. All 21 existing tests passed. Live deployment and visual behavior were outside this sync. [Source commit](https://github.com/KartikaySabharwal/kretiv-site/commit/f8226a3ff43cbfb33f7f73bcb97ef1ebac4272d6)

## 5 December · Evening source check

Private main advanced to 34ccd6d. GitHub lists changes to the site data and editor, testimonial and portfolio components, static export and tests. This is a source check. The earlier 21-test result belongs to f8226a3. Live deployment, later test results and visual behavior were outside this review. [Verified GitHub commit](https://github.com/KartikaySabharwal/kretiv-site/commit/34ccd6daebd9a36983e370e3809a518efd7cac66)

## 9 December · Redesign source

Private main was verified at 38ef5b8. It includes the earlier source snapshot at 7c2cf35, for which the website chat reports 75 passing tests, typecheck and build. The later commit changes presentation, approach cards, testimonials and portfolio source. Those tests are attributed to the earlier commit. The current sync verified source history. Live hosting and the latest visual behavior remain unverified. [Current repository commit](https://github.com/KartikaySabharwal/kretiv-site/commit/38ef5b86b93037b851d2550d97a0e2d557ac2115)

## 10 December · Startup recovery source

The private website's default branch advanced to 8eb15e2. The two latest commits address loading and startup recovery. The reviewed change set covers the main app, HTML, public CMS code, stylesheet and startup-loading tests. Live deployment and test results for this commit remain unverified. [Source commit](https://github.com/KartikaySabharwal/kretiv-site/commit/8eb15e25348b4f8fdd69519c25a89c17dda38570)

## 11 December · Kiyo and mobile startup source

Private main was verified at fc06992. The source includes Kiyo’s supplied personality guide and voice updates, along with mobile startup and resource-loading changes. The repository describes demo and live assistant modes. This check confirms the source revision. The deployed site, provider activation and current test results remain unverified here. [Source commit](https://github.com/KartikaySabharwal/kretiv-site/commit/fc06992df370ba984c9c4a4f6f13dd48b54e6785)

## 11 December · Mobile website preview

The user requested a single vertical mobile page with the desktop About animation sequence. The preview brings the main sections into one continuous scroll. About first shows the centered “What is Kretiv?” title, then reveals the paragraph and the “Why Kretiv?” heading and paragraph in sequence. The motion reverses when scrolling back.

The originating chat reports 84 passing tests plus typecheck and build, with checks in phone portrait and landscape, tablet, desktop and reduced-motion layouts. This sync verified that the dedicated checkout is at fc06992 with uncommitted changes, and that the private default branch still points to fc06992. Live deployment of the preview changes remains unverified. [Originating website chat](codex://threads/01a2637a-f064-73d0-b1ba-61cd0a34a041)
