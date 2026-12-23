# Amplified Agents website (preview)

Static preview of the Amplified Agents website, served at https://amplifiedagents.ai. www.amplifiedagents.ai redirects to that apex host.

Search engines may index the public pages. `robots.txt` allows crawling and points at `sitemap.xml`. The XML sitemap lists live canonical URLs only. Redirects such as `/pricing` and the retired agent aliases stay in place for visitors and are left out of the sitemap. The Snapshot Report confirmation page (`/thank-you`) stays `noindex` and is left out of the XML sitemap. `netlify.toml` publishes this folder with no build step. `CNAME` stays so the current host keeps working until DNS moves.

## Blog posts

Posts are static HTML in `blog/`. The index is `blog/index.html`, served at `/blog/` (`/blog` redirects there). Each article is `blog/<slug>.html`, served at `/blog/<slug>`.

To add a post, duplicate an existing article, update the title, description, canonical URL, dates, H1, and the BlogPosting and FAQPage JSON-LD (author and publisher stay "Amplified Agents"), then add a card at the top of `blog/index.html`, the URL in `sitemap.xml` and `sitemap.html`, and a clean-URL redirect in `netlify.toml`. There is a longer comment at the top of `blog/index.html`.

## Industry pages

The hub is `industries.html`, served at `/industries`. Each vertical is `industries/<slug>.html`, served at `/industries/<slug>`. The hub is in the Services menu and the footer. Featured verticals are home services, medical and dental, legal, and restaurants. Auto repair, veterinarians, spas, salons, fitness, real estate, and accounting have full pages too, linked from “More industries we serve” and kept out of the top menu. Each page is listed in `sitemap.xml` and `sitemap.html`, and given a clean-URL redirect in `netlify.toml`. Video sections use a `data-youtube-id` so a vertical highlight video can replace the current embed after upload. The seven additional verticals omit the video section until a dedicated highlight is ready.

## Product pages

Individual product pages live in `products/`, except Citation Builder, which is `citation-builder.html` at `/citation-builder`. They are not in the main menu. Each one is linked from its card in the Individual products section on `packages.html`, listed in `sitemap.xml` and `sitemap.html`, and given a clean-URL redirect in `netlify.toml`.

