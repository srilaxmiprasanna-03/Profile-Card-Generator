from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/create-profile', methods=['POST'])
def create_profile():
    data = request.json

    profile = {
        "name": data.get("name"),
        "bio": data.get("bio"),
        "image": data.get("image")
    }

    return jsonify(profile)

if __name__ == '__main__':
    app.run(debug=True)