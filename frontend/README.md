# Trekking Management Application — Frontend

Vue 3 single-page application built with Vite and Bootstrap 5.

## Tech Stack
- Vue 3 (Composition API)
- Vue Router
- Pinia (auth store)
- Bootstrap 5 + Bootstrap Icons
- Axios-less fetch wrapper (`src/services/api.js`)

## Project Structure
src/
├── components/     # Reusable UI components (admin, staff, trekker)
├── views/          # Route-level page components
├── router/         # Vue Router configuration
├── stores/         # Pinia stores (auth)
├── services/       # API fetch wrapper
└── utils/          # Helpers (debounce)

## Setup
npm install
npm run dev