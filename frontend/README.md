# Trekking Management Application — Frontend

Vue 3 single-page application built with Vite and Bootstrap 5.

## Tech Stack
- Vue 3 (Composition API)
- Vue Router
- Pinia (auth store)
- Bootstrap 5 + Bootstrap Icons
- Fetch-based API wrapper (`src/services/api.js`)

## Project Structure

```
src/
├── views/
│   ├── auth/        # LoginView, RegisterView
│   ├── admin/       # Dashboard, ManageTreks, TrekForm, ManageStaff, StaffForm,
│   │                # ManageTrekkers, ManageBookings, Reports, TrekkingHistory
│   ├── staff/       # DashboardView, TrekDetailView, ParticipantsView, ProfileView
│   └── trekker/     # DashboardView, ProfileView
├── components/
│   ├── AppLayout.vue
│   ├── admin/       # Table components for treks, staff, trekkers, bookings, history
│   │   └── reports/ # BookingStats, TrekStats, PopularTreks
│   ├── staff/       # AssignedTreksTable, ParticipantsTable, TrekInfoCard, TrekUpdateForm
│   └── trekker/     # AvailableTreksTable, BookingsTable
├── stores/
│   └── auth.js      # Pinia store: token, role, user identity
├── services/
│   └── api.js       # Fetch wrapper with base URL and auth header injection
├── router/
│   └── index.js     # Vue Router with per-role navigation guards
└── utils/
    └── debounce.js  # Debounce helper for search inputs
```

## Setup

```bash
npm install
npm run dev
```

## Scripts

```bash
npm run dev       # development server (Vite) — http://localhost:5173
npm run build     # production build
npm run preview   # preview production build locally
npm run lint      # run oxlint + eslint with auto-fix
npm run format    # run prettier on src/
```