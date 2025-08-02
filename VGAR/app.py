from flask import Flask, render_template_string, request
import os

app = Flask(__name__)

# Map bike models to their image paths
BIKE_IMAGES = {
    'R15': '/static/images/r15.png',
}

template = """
<!DOCTYPE html>
<html>
<head>
  <title>Virtual Garage</title>
  <style>
    body { font-family: 'Segoe UI', sans-serif; background-color: #121212; color: #f2f2f2; text-align: center; }
    .container { margin: 2em auto; width: 80%; }
    form { background-color: #1f1f1f; padding: 2em; border-radius: 10px; }
    label, input, select, button { display: block; margin: 1em auto; padding: 0.5em; width: 80%; border: none; border-radius: 5px; }
    button { background-color: #00ff88; color: #000; cursor: pointer; }
    .gallery { display: flex; justify-content: center; flex-wrap: wrap; gap: 2em; }
    .design-card { 
      background: #1f1f1f; 
      padding: 1em; 
      border-radius: 10px; 
      border: 2px solid #00ff88;
      text-align: center;
    }
    .design-card h3 { margin: 0 0 1em 0; color: #00ff88; }
    .gallery img { width: 300px; border-radius: 8px; }
    .preview {
      margin: 1em auto;
      background: #222;
      border-radius: 8px;
      width: 320px;
      padding: 1em;
    }
    .preview img {
      width: 300px;
      border-radius: 8px;
      border: 2px solid #00ff88;
    }
  </style>
  <script>
    function updatePreview() {
      var model = document.getElementById('model').value;
      var color = document.getElementById('color').value;
      var imgSrc = {
        'R15': '/static/images/r15.png',
      }[model];
      document.getElementById('bikePreview').src = imgSrc;
      applyColorFilter(color);
    }
    
    function applyColorFilter(color) {
      var preview = document.getElementById('bikePreview');
      var filter = '';
      
      switch(color.toLowerCase()) {
        case 'red':
          filter = 'hue-rotate(0deg) saturate(1.5) brightness(1.1)';
          break;
        case 'blue':
          filter = 'hue-rotate(240deg) saturate(1.3) brightness(1.05)';
          break;
        case 'green':
          filter = 'hue-rotate(120deg) saturate(1.4) brightness(1.1)';
          break;
        case 'purple':
          filter = 'hue-rotate(280deg) saturate(1.3) brightness(1.05)';
          break;
        case 'orange':
          filter = 'hue-rotate(30deg) saturate(1.4) brightness(1.1)';
          break;
        case 'pink':
          filter = 'hue-rotate(320deg) saturate(1.3) brightness(1.05)';
          break;
        case 'yellow':
          filter = 'hue-rotate(60deg) saturate(1.4) brightness(1.2)';
          break;
        case 'cyan':
          filter = 'hue-rotate(180deg) saturate(1.3) brightness(1.05)';
          break;
        default:
          filter = 'none';
      }
      
      preview.style.filter = filter;
    }
  </script>
</head>
<body>
  <div class="container">
    <h1>🏁 Virtual Bike Garage</h1>
    <form action="/customize" method="post">
      <label for="model">Select Your Bike:</label>
      <select name="model" id="model" onchange="updatePreview()">
        <option value="R15" selected>R15</option>
      </select>
      <div class="preview">
        <img id="bikePreview" src="{{ bike_image }}" alt="Bike Preview">
      </div>
      <label for="color">Choose Color Theme:</label>
      <select name="color" id="color" onchange="updatePreview()">
        <option value="">Select Color</option>
        <option value="red">Red</option>
        <option value="blue">Blue</option>
        <option value="green">Green</option>
        <option value="purple">Purple</option>
        <option value="orange">Orange</option>
        <option value="pink">Pink</option>
        <option value="yellow">Yellow</option>
        <option value="cyan">Cyan</option>
      </select>
      <button type="submit">Generate Designs</button>
    </form>
    {% if images %}
      <h2>Your Custom Designs</h2>
      <div class="gallery">
        <div class="design-card">
          <h3>Original Design</h3>
          <img src="{{ images[0] }}" alt="Original Bike Design" style="filter: none;">
        </div>
        <div class="design-card">
          <h3>{{ color|title }} Custom Design</h3>
          <img src="{{ images[1] }}" alt="Custom Bike Design" id="customDesign">
        </div>
      </div>
      <script>
        // Apply color filter to the custom design
        var customDesign = document.getElementById('customDesign');
        var selectedColor = '{{ color }}';
        var filter = '';
        
        switch(selectedColor.toLowerCase()) {
          case 'red':
            filter = 'hue-rotate(0deg) saturate(1.5) brightness(1.1)';
            break;
          case 'blue':
            filter = 'hue-rotate(240deg) saturate(1.3) brightness(1.05)';
            break;
          case 'green':
            filter = 'hue-rotate(120deg) saturate(1.4) brightness(1.1)';
            break;
          case 'purple':
            filter = 'hue-rotate(280deg) saturate(1.3) brightness(1.05)';
            break;
          case 'orange':
            filter = 'hue-rotate(30deg) saturate(1.4) brightness(1.1)';
            break;
          case 'pink':
            filter = 'hue-rotate(320deg) saturate(1.3) brightness(1.05)';
            break;
          case 'yellow':
            filter = 'hue-rotate(60deg) saturate(1.4) brightness(1.2)';
            break;
          case 'cyan':
            filter = 'hue-rotate(180deg) saturate(1.3) brightness(1.05)';
            break;
          default:
            filter = 'none';
        }
        
        if (customDesign) {
          customDesign.style.filter = filter;
        }
      </script>
    {% endif %}
  </div>
  <script>
    // Set preview on page load
    updatePreview();
  </script>
</body>
</html>
"""

def generate_bike_designs(model, color):
    # Create different colored versions based on the selected color
    base_image = BIKE_IMAGES.get(model, '/static/images/r15.png')
    
    # For now, return the base image with different styling
    # In a real implementation, you would generate actual colored images
    return [
        base_image,  # Original
        base_image   # Custom colored version (would be processed)
    ]

@app.route('/', methods=['GET'])
def index():
    bike_image = BIKE_IMAGES['R15']
    return render_template_string(template, bike_image=bike_image)

@app.route('/customize', methods=['POST'])
def customize():
    model = request.form['model']
    color = request.form['color']
    images = generate_bike_designs(model, color)
    bike_image = BIKE_IMAGES.get(model, '/static/images/sample1.png')
    return render_template_string(template, images=images, bike_image=bike_image)

if __name__ == '__main__':
    app.run(debug=True) 