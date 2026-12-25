# Portfolio

The portfolio of Gayashan Indrasankha. Built with [Astro](https://astro.build) and TypeScript, and served as static HTML.

## Run it

Needs Node.js 24.

```sh
npm install
npm run dev       # http://localhost:4321
npm run build     # type-checks, then writes the site to dist/
npm run preview   # serves dist/
```

## Update it

| To change | Edit |
| --- | --- |
| Intro, availability, experience, education, skills, links | `src/data/profile.ts` |
| Projects, their order, case studies and source links | `src/data/projects.ts` |
| Screenshots | `src/assets/projects/` |
| CV | `public/Gayashan-Indrasankha-CV.pdf` (keep the file name) |
| Colours, type and layout | `src/styles/global.css` |
| Link preview image | `public/social-card.jpg` (1200 × 630) |

To add a project, add an entry to `projects.ts`. Its case study page is created from that entry. `onHome` decides whether it appears large, small or not at all on the home page.

When a project's code is public, keep a source link next to every number, so anyone can check it. When it is private, say so and leave the link out. `status` shows a label such as "In progress" beside the name: remove it when the project is finished.

## Deploy

On Vercel, import the repository and keep the detected settings. After that, every push to `main` updates the live site. `vercel.json` holds the address rules, security headers and caching.

The production address is picked up automatically for the sitemap and link previews. To force another one, set the `SITE_URL` environment variable, for example `https://example.com`.
