# 🏠 Minecraft-Style 3D Cottage Floor Plan

A Three.js-based interactive 3D visualization of a modern one-story cottage floor plan (~127 m²) rendered in a Minecraft/voxel aesthetic.

![Floor Plan Preview](preview.png)

## Features

- **Interactive 3D View**: Rotate, zoom, and pan to explore the floor plan from any angle
- **Minecraft Aesthetic**: Pixelated textures and blocky geometry for that classic voxel look
- **Room Labels**: Each room displays its name and area in square meters
- **Hover Information**: Hover over any room to see detailed information
- **Furniture Layout**: Simplified furniture representations show room functionality
- **Landscaping**: Decorative trees, bushes, and pergola-covered terraces

## Room Layout

| Room | Area (m²) |
|------|-----------|
| Covered Terrace (North) | 7.4 |
| Bedroom 3/Office | 10.9 |
| Living Room | 23.5 |
| Master Bedroom | 15.8 |
| Bathroom (Shared) | 5.1 |
| Hall | 6.8 |
| Pantry | 2.4 |
| Kitchen-Dining | 16.7 |
| Bathroom (Master) | 4.3 |
| Walk-in Closet | 3.2 |
| Bedroom 2 | 12.4 |
| Vestibule | 5.2 |
| Laundry/Utility | 3.6 |
| Technical Room | 5.0 |
| Master Bedroom 2 | 15.8 |
| Covered Terrace (South) | 7.4 |
| **Total** | **~127** |

## Quick Start

### Option 1: Python Server (Recommended)

```bash
python3 serve.py
```

This will start a local server and automatically open your browser to the floor plan.

### Option 2: Open Directly

Simply open `cottage-floorplan.html` in any modern web browser. Note: Some browsers may have CORS restrictions with local files.

### Option 3: Any HTTP Server

```bash
# Using Python
python3 -m http.server 8000

# Using Node.js (if installed)
npx serve .

# Using PHP (if installed)
php -S localhost:8000
```

Then open http://localhost:8000/cottage-floorplan.html

## Controls

| Control | Action |
|---------|--------|
| **Left Drag** | Rotate the view |
| **Right Drag** | Pan the camera |
| **Scroll** | Zoom in/out |
| **R Key** | Reset camera to default position |

## Technical Details

- **Framework**: Three.js r128
- **Rendering**: WebGL with shadow mapping
- **Dependencies**: None (all loaded via CDN)
- **Browser Support**: Chrome, Firefox, Safari, Edge (modern versions)

## Floor Plan Design

The cottage features:

- **Entrance Zone**: Vestibule leading to central hall
- **Living Area**: Open-plan living room with access to north terrace
- **Kitchen-Dining**: Combined kitchen and dining area with adjacent pantry
- **Private Zone (Left)**: Bedroom 2, Bedroom 3/Office, shared bathroom
- **Master Suite (Right)**: Two master bedrooms with en-suite bathroom and walk-in closet
- **Utility Zone**: Laundry room and technical/boiler room near entrance
- **Outdoor**: Two covered terraces (north and south)

## Customization

The floor plan can be customized by modifying the `rooms` array in the HTML file:

```javascript
const rooms = [
    { name: 'Room Name', x: 0, z: 0, w: 5, d: 4, color: 0xFF0000, area: 20 },
    // ... more rooms
];
```

Parameters:
- `name`: Display name for the room
- `x, z`: Position coordinates (meters)
- `w, d`: Width and depth (meters)
- `color`: Hex color for the floor
- `area`: Area in square meters

## License

MIT License - Feel free to modify and use for your projects.
