from flask import Flask, render_template_string, request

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
    .gallery img { width: 300px; margin: 1em; border-radius: 8px; border: 2px solid #00ff88; }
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
      var imgSrc = {
        'R15': '/static/images/r15.png',
      }[model];
      document.getElementById('bikePreview').src = imgSrc;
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
      <input type="text" name="color" placeholder="Ex: Neon Green" required>
      <button type="submit">Generate Designs</button>
    </form>
    {% if images %}
      <h2>Your Custom Designs</h2>
      <div class="gallery">
        {% for img in images %}
          <a href="{{ img }}" target="_blank"><img src="{{ img }}" alt="Bike Design"></a>
        {% endfor %}
      </div>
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
    # For now, just return the base image as both designs
    return [
        BIKE_IMAGES.get(model, '/static/images/r15.png'),
        BIKE_IMAGES.get(model, '/static/images/r15.png')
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
    bike_image = BIKE_IMAGES.get(model, '/static/images/r15.png')
    return render_template_string(template, images=images, bike_image=bike_image)

if __name__ == '__main__':
    app.run(debug=True) 