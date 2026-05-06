# Cream Centre · Hyderabad — 3D Booklet

A 10-page interactive 3D booklet for Cream Centre Hyderabad, built with React Three Fiber.

**Live:** https://designramen.github.io/cream-centre-booklet/

## Stack

- React 18 + Vite
- React Three Fiber + Three.js (skinned-mesh page bending)
- @react-three/drei (Float, Environment, OrbitControls)
- jotai for page state
- Tailwind CSS

## Local development

```bash
npm install
npm run dev
```

Opens on http://localhost:5173/.

## Build

```bash
npm run build
```

Outputs to `dist/`. The deploy workflow at `.github/workflows/deploy.yml` builds and publishes to GitHub Pages on every push to `main`.

## Pages

| Spread | Left | Right |
|---|---|---|
| Cover | — | Cover |
| 1 | Lab Certificate | 68 Years · Origins (Italy + Channa) |
| 2 | 68 Years · Craft (Masala + Paneer) | 68 Years · Signature (Bangalore Nachos) |
| 3 | A Memory | Loved by Generations |
| Back | Closing (Hyderabad collage) | — |

Page textures live in `public/textures/` as `page-01.jpg` through `page-08.jpg`.

## Credits

- Book mesh implementation based on [wass08/r3f-animated-book-slider-final](https://github.com/wass08/r3f-animated-book-slider-final)
- Cream Centre brand and content © Cream Centre · India's Iconic Veg Restaurant Since 1958
