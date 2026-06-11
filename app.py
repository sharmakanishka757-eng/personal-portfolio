from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    hero_data = {
        "branding": "KS",
        "first_name": "Kanishka",
        "last_name": "Sharma",
        "college": "GWEC Ajmer",
        "core_skills": ["Cybersecurity", "Artificial Intelligence", "Python"],
        "body_text": "Currently interning, building, competing, and shipping things that matter.",
        "internship_title": "Active Internship",
        "internship_tags": ["Cybersecurity", "Python", "AI"]
    }
    return render_template('index.html', data=hero_data)

if __name__ == '__main__':
    app.run(debug=True, port=5000)