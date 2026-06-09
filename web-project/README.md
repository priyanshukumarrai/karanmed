# Karan Medical Clinic - Web Project

This project contains a high-converting landing page and a chat API for Karan Medical Clinic.

## Structure
- `frontend/`: React + Vite + Tailwind CSS landing page.
- `backend/`: FastAPI backend that interfaces with the lead conversion logic.

## Setup & Running

### Backend
1. Navigate to `backend/`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the server: `python main.py`
The API will be available at `http://localhost:8000`.

### Frontend
1. Navigate to `frontend/`
2. Install dependencies: `npm install`
3. Run the dev server: `npm run dev`
The site will be available at `http://localhost:3000`.

## Features
- **24/7 Availability Messaging:** Highlighting the clinic's round-the-clock service.
- **AI Chat Widget:** Connected to the lead conversion logic to convert inquiries into bookings.
- **Responsive Design:** Optimized for mobile and desktop patients.
- **Professional Imagery:** Features AI-generated medical assets.

## Deployment (Vercel)
A `vercel.json` is provided in the root. For Vercel deployment:
- The frontend is a standard Vite build.
- The backend can be deployed as Vercel Functions by moving `main.py` logic to an `api/` directory.
