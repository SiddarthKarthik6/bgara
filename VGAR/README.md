# Virtual Bike Garage 🏁

A Flask web application for customizing motorcycle designs with color themes.

## Setup Instructions

### 1. Add the R15 Image
To use the Yamaha R15 image:
1. Save the R15 image as `r15.png` in the `static/images/` folder
2. The image should be a high-quality PNG of the Yamaha R15 motorcycle

### 2. Run the Application
```bash
python app.py
```

### 3. Access the Application
Open your browser and go to: **http://127.0.0.1:5000**

## Features
- 🏍️ Yamaha R15 motorcycle customization
- 🎨 Real-time color preview with 8 different color options
- 📱 Responsive design with modern UI
- 🖼️ Side-by-side comparison of original and customized designs

## Color Options Available
- Red
- Blue  
- Green
- Purple
- Orange
- Pink
- Yellow
- Cyan

## Deployment
The app is configured for Vercel deployment with all necessary files:
- `vercel.json` - Vercel configuration
- `requirements.txt` - Python dependencies
- `api/index.py` - API endpoint for Vercel
- `runtime.txt` - Python version specification 