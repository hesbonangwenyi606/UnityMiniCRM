# Solution: Company Notes Feature

## Feature Overview
Added a "Company Notes" field to the MiniCRM application to allow users to add, edit, and save notes for each company.

### Backend
- Added `notes` field to the `Company` model.
- Updated the `CompanySerializer` to include `notes`.
- Updated API endpoints to allow PATCH/PUT for the notes.

### Frontend
- Created a `CompanyNotes.vue` component.
- Integrated with the API using `crmService`.
- Notes can be added, edited, and saved directly from the company view.

### Testing
- Open the application.
- Go to Companies > Select a company.
- Add a note and save.
- Refresh the page to ensure the note persists.

### Design Decisions
- Chose a text area for notes for simplicity.
- Used Vue 3 `ref` and `v-model` for reactivity.
- Backend uses Django REST Framework PATCH request for minimal data update.

### How to Run
1. Make sure backend server is running: `python manage.py runserver`
2. Make sure frontend is running: `npm run serve`
3. Access the application and navigate to Companies to test notes feature.

