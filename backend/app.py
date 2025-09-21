
from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import tempfile
import PyPDF2

app = Flask(__name__)
CORS(app)

def extract_text_from_pdf(pdf_path):
    text = ""
    with open(pdf_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() or ""
    return text

@app.route('/api/upload', methods=['POST'])
def upload_resume():
    if 'resume' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    file = request.files['resume']
    if not file.filename.endswith('.pdf'):
        return jsonify({'error': 'Only PDF files are supported'}), 400
    with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp:
        file.save(tmp.name)
        text = extract_text_from_pdf(tmp.name)
    os.unlink(tmp.name)

    # --- Simple AI-powered analysis logic ---
    # Heuristic: extract skills (look for common tech words), projects (look for 'project'), keywords (top words)
    import re
    from collections import Counter
    SKILL_WORDS = ['python', 'java', 'c++', 'machine learning', 'data', 'sql', 'react', 'flask', 'aws', 'docker', 'linux', 'javascript', 'html', 'css', 'tensorflow', 'pytorch', 'nlp', 'cloud', 'git']
    text_lower = text.lower()
    skills = [skill for skill in SKILL_WORDS if skill in text_lower]
    projects = re.findall(r'project[:\s-]+([\w\s,\-]+)', text, re.IGNORECASE)
    words = re.findall(r'\b\w{4,}\b', text_lower)
    keywords = [w for w, _ in Counter(words).most_common(10)]

    # Simple rating: count of skills + projects
    rating = min(10, len(skills) + len(projects) / 2 + 5 if text else 0)

    # Suggestions
    suggestions = {}
    if len(skills) < 5:
        suggestions['skills'] = 'Add more technical skills.'
    else:
        suggestions['skills'] = 'Skills section looks good.'
    if not projects:
        suggestions['projects'] = 'Add at least one project with details.'
    else:
        suggestions['projects'] = 'Consider using more action verbs in project descriptions.'

    # Generate 2-line summary (very basic)
    summary = 'Experienced professional with skills in ' + ', '.join(skills[:3]) + '.'
    if projects:
        summary += f' Notable project: {projects[0][:50]}.'

    return jsonify({
        'highlights': skills,
        'projects': projects,
        'keywords': keywords,
        'rating': round(rating, 1),
        'suggestions': suggestions,
        'summary': summary
    })

if __name__ == '__main__':
    app.run(debug=True)
