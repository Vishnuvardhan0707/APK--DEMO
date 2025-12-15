# APK Guard Frontend

Educational APK Static Analysis Platform - Web Interface

## Overview

Clean, modern web interface for APK Guard built with Vite, HTML, CSS, and vanilla JavaScript.

## Features

- ✅ Single APK upload interface
- ✅ Real-time analysis progress
- ✅ Interactive dashboard with analysis sections
- ✅ Dedicated views for each analysis type
- ✅ Modern dark theme with gradients
- ✅ Responsive design for all devices
- ✅ Smooth animations and transitions

## Tech Stack

- **Vite** - Build tool and dev server
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with Flexbox/Grid
- **JavaScript (ES6+)** - Vanilla JS with modules
- **Fetch API** - Backend communication

## Project Structure

```
apk-guard-frontend/
├── index.html      # Main HTML structure
├── style.css       # Complete styling
├── main.js         # Application logic
├── package.json    # Dependencies
└── vite.config.js  # Vite configuration (optional)
```

## Installation

### 1. Install Node.js

Ensure you have Node.js 16+ installed:
```bash
node --version
```

### 2. Install Dependencies

```bash
cd apk-guard-frontend
npm install
```

## Running the Application

### Development Mode

```bash
npm run dev
```

The application will start at: `http://localhost:5173`

### Build for Production

```bash
npm run build
```

Built files will be in the `dist/` directory.

### Preview Production Build

```bash
npm run preview
```

## Usage Guide

### 1. Upload APK

1. Click "Choose APK File" button
2. Select an `.apk` file from your device
3. Click "Analyze APK" button
4. Wait for analysis to complete

### 2. View Analysis Results

After upload, you'll see:
- **Summary Card**: Overview of key metrics
- **Analysis Buttons**: Click to view specific sections

### 3. Analysis Sections

Click any button to view:

- **Information** - App name, package, version, SDK versions
- **Permissions** - All permissions with dangerous ones highlighted
- **Code Info** - Classes, methods, activities, services
- **Strings** - URLs, emails, phone numbers
- **API Keys** - Detected API keys and config values
- **Resources** - Images, layouts, strings count
- **Certificate** - Signing certificate and fingerprints

### 4. New Analysis

Click "🔄 New Analysis" to upload another APK.

## Configuration

### Backend URL

Edit `main.js` to change the backend URL:

```javascript
const API_BASE_URL = 'http://localhost:8000/api';
```

### Styling

Customize colors in `style.css`:

```css
:root {
    --primary-color: #6366f1;
    --bg-dark: #0f172a;
    /* ... more variables */
}
```

## Features Breakdown

### Upload Section
- Drag-and-drop file input (styled)
- File validation (.apk only)
- Upload progress indicator
- Error handling

### Dashboard
- Summary card with key metrics
- 7 analysis section buttons
- Dynamic content loading
- Loading states

### Results Display
- Section-specific rendering
- Formatted lists and grids
- Color-coded information
- Responsive layout

## Browser Support

- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+

## Troubleshooting

### Backend Connection Error

Ensure:
1. Backend server is running on `http://localhost:8000`
2. CORS is properly configured in backend
3. No firewall blocking the connection

### Port Already in Use

Vite will automatically try the next available port (5174, 5175, etc.)

Or specify a custom port:

```bash
npm run dev -- --port 3000
```

### Build Errors

Clear node_modules and reinstall:

```bash
rm -rf node_modules package-lock.json
npm install
```

## Design Philosophy

### Modern Aesthetic
- Dark theme with vibrant gradients
- Smooth animations and transitions
- Premium feel with glassmorphism effects

### User Experience
- Clear visual hierarchy
- Intuitive navigation
- Responsive feedback
- Mobile-friendly design

### Performance
- Minimal dependencies
- Optimized assets
- Fast load times
- Efficient rendering

## Security Notes

- All data is fetched from backend
- No hardcoded sensitive information
- Client-side validation only
- HTTPS recommended for production

## License

Educational and research use only.

## Author

APK Guard Development Team
