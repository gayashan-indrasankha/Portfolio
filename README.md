# Portfolio

The portfolio of Gayashan Indrasankha. Built with [Astro](https://astro.build), TypeScript and [three.js](https://threejs.org), and served as static HTML.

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
| Intro, availability, how I work, education, earlier work, skills, links | `src/data/profile.ts` |
| BizFlows, the six projects, their order, case studies and source links | `src/data/projects.ts` |
| Screenshots | `src/assets/projects/` |
| 3D models | `models/scenes.py`, then bake them again (below) |
| CV | `public/Gayashan-Indrasankha-CV.pdf` (keep the file name) |
| Colours, type and layout | `src/styles/global.css` |
| Link preview image | `public/social-card.jpg` (1200 × 630) |

To add a project, add an entry to `projects` in `projects.ts`. Its place on the home page and its case study are created from that entry. It also needs a 3D model and a still picture with the same name as its `slug`.

When a project's code is public, set `repo` and keep a source link next to every number, so anyone can check it. While it is private, leave `repo` out. The site then says the code is shown in interviews.

## 3D models

Every project has a small scene that shows how its system works, in four steps. `steps` in `projects.ts` names them, and `s.marks` in `models/scenes.py` holds the second when each one starts.

The scenes are written in Python and made with [Blender](https://www.blender.org) 5.3. Blender paints the light and shadows into the textures, so a phone only has to draw the result.

| File | Holds |
| --- | --- |
| `models/kit.py` | Shapes, colours, movement, light, baking and export |
| `models/things.py` | Things used in several scenes, such as buses, laptops and people |
| `models/scenes.py` | One function for each project |
| `models/build.py` | The commands below |

```sh
cd models
blender -b --factory-startup -P build.py -- look lifeos   # a quick picture, saved here
blender -b --factory-startup -P build.py -- make lifeos   # bakes it into src/assets/models/lifeos.glb
```

These settings are optional: `AT="2,8"` takes the pictures at those seconds, `OUT` names another folder for pictures and textures, and `LABEL_FONT` points to a TTF for the signs in the scenes. The site's scenes use Sofia Sans Semi Condensed at weight 750.

The page shows a still picture first (`src/assets/models/*.webp`). `src/three/stage.ts` then loads a model shortly before it scrolls into view. The still stays where 3D isn't available, and when the visitor saves data. For visitors who turn motion off, a model holds still until a step is pressed.

After changing a model, make its still again: run `npm run dev`, open that project's page, and enter `copy(await stage.still('lifeos'))` in the browser console. Paste the result into the address bar, save the picture, and convert it to `src/assets/models/lifeos.webp`.

## Deploy

On Vercel, import the repository and keep the detected settings. After that, every push to `main` updates the live site. `vercel.json` holds the address rules, security headers and caching.

The production address is picked up automatically for the sitemap and link previews. To force another one, set the `SITE_URL` environment variable, for example `https://example.com`.
