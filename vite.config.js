import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// GitHub Pages serves from /<repo-name>/, so set base to match.
// If deploying to a custom domain or Vercel, switch this back to '/'.
export default defineConfig({
  base: '/cream-centre-booklet/',
  plugins: [react()],
})
