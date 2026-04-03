from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import sqlite3
import json
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Database configuration
DATABASE = 'database/english_hub.db'

def get_db():
    """Get database connection"""
    # Ensure database directory exists
    os.makedirs('database', exist_ok=True)
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with tables"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create dictionary table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS dictionary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT UNIQUE NOT NULL,
            definition TEXT NOT NULL,
            part_of_speech TEXT,
            example TEXT,
            phonetic TEXT,
            synonyms TEXT,
            antonyms TEXT
        )
    ''')
    
  
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            topic TEXT NOT NULL,
            progress INTEGER DEFAULT 0,
            last_accessed TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS saved_words (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            word_id INTEGER,
            saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id),
            FOREIGN KEY (word_id) REFERENCES dictionary (id)
        )
    ''')
   
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS translations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            source_text TEXT,
            translated_text TEXT,
            source_lang TEXT,
            target_lang TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
   
    cursor.execute('SELECT COUNT(*) as count FROM dictionary')
    count = cursor.fetchone()['count']
    
    if count == 0:
        
        
        sample_words = [
            ('apple', 'A round fruit with red or green skin and white flesh', 'noun', 'I ate an apple for breakfast.', '/ˈæp.əl/', 'fruit, produce', ''),
            ('python', 'A large constricting snake or a high-level programming language', 'noun', 'Python is easy to learn.', '/ˈpaɪ.θɑːn/', 'snake, programming language', ''),
            ('beautiful', 'Pleasing the senses or mind aesthetically', 'adjective', 'What a beautiful sunset!', '/ˈbjuː.t̬ə.fəl/', 'attractive, pretty, lovely', 'ugly, hideous'),
            ('run', 'Move at a speed faster than a walk', 'verb', 'I run every morning.', '/rʌn/', 'jog, sprint, dash', 'walk, stand'),
            ('serendipity', 'The occurrence of events by chance in a happy way', 'noun', 'Finding this job was pure serendipity.', '/ˌser.ənˈdɪp.ə.ti/', 'chance, fortune, luck', 'misfortune'),
            ('eloquent', 'Fluent or persuasive in speaking or writing', 'adjective', 'An eloquent speech moved the audience.', '/ˈel.ə.kwənt/', 'articulate, expressive', 'inarticulate')
        ]
        
        for word in sample_words:
            try:
                cursor.execute('''
                    INSERT INTO dictionary (word, definition, part_of_speech, example, phonetic, synonyms, antonyms)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', word)
            except sqlite3.IntegrityError:
                pass
    
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

# Initialize database
try:
    init_db()
except Exception as e:
    print(f"Error initializing database: {e}")



@app.route('/')
def home():
    """Home page - try index.html first, then home.html"""
    try:
        return render_template('index.html')
    except:
        try:
            return render_template('home.html')
        except:
            return "Please create index.html or home.html in the templates folder"

@app.route('/index')
def index():
    """Alternative home page route"""
    return redirect(url_for('home'))

@app.route('/grammar')
def grammar():
    """Grammar lessons page"""
    return render_template('grammar.html')

@app.route('/dictionary')
def dictionary():
    """Dictionary page"""
    return render_template('dictionary.html')


@app.route('/translation')
def translation():
    """Translation page"""
    return render_template('translation.html')

@app.route('/exercises')
def exercises():
    """Exercises page"""
    return render_template('exercises.html')

@app.route('/progress')
def progress():
    """Progress tracking page"""
    return render_template('progress.html')



@app.route('/index.html')
def index_html():
    return redirect(url_for('home'))

@app.route('/home.html')
def home_html():
    return redirect(url_for('home'))

@app.route('/grammar.html')
def grammar_html():
    return redirect(url_for('grammar'))

@app.route('/dictionary.html')
def dictionary_html():
    return redirect(url_for('dictionary'))

@app.route('/translation.html')
def translation_html():
    return redirect(url_for('translation'))

@app.route('/exercises.html')
def exercises_html():
    return redirect(url_for('exercises'))

@app.route('/progress.html')
def progress_html():
    return redirect(url_for('progress'))

@app.route('/login.html')
def login_html():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'POST':
        # Handle login logic here
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Simple validation (in production, use proper authentication)
        if email and password:
            # For demo, just redirect to home
            session['user_id'] = 1  # Mock user ID
            session['username'] = email.split('@')[0]
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error="Please fill in all fields")
    
    return render_template('login.html')

@app.route('/NewAccount', methods=['GET', 'POST'])

def new_account():
    """Login page"""
    if request.method == 'POST':
       
        email = request.form.get('email')
        password = request.form.get('password')
        
        
        if email and password:
           
            session['user_id'] = 1  
            session['username'] = email.split('@')[0]
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error="Please fill in all fields")
    
    return render_template('NewAccount.html')

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('home'))

@app.route('/api/dictionary/search', methods=['POST'])
def search_dictionary():
    """API endpoint for dictionary search"""
    try:
        data = request.json
        word = data.get('word', '').lower().strip()
        
        if not word:
            return jsonify({'error': 'No word provided'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        
        
        cursor.execute('SELECT * FROM dictionary WHERE word = ?', (word,))
        result = cursor.fetchone()
        
        if result:
            word_data = {
                'word': result['word'],
                'definition': result['definition'],
                'part_of_speech': result['part_of_speech'],
                'example': result['example'],
                'phonetic': result['phonetic'],
                'synonyms': result['synonyms'].split(', ') if result['synonyms'] else [],
                'antonyms': result['antonyms'].split(', ') if result['antonyms'] else []
            }
            conn.close()
            return jsonify({'found': True, 'data': word_data})
       
        cursor.execute('SELECT word FROM dictionary WHERE word LIKE ? LIMIT 5', (word + '%',))
        suggestions = [row['word'] for row in cursor.fetchall()]
        conn.close()
        
        return jsonify({'found': False, 'suggestions': suggestions})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/translate', methods=['POST'])
def translate():
    """API endpoint for translation"""
    try:
        data = request.json
        source_text = data.get('text', '')
        source_lang = data.get('source_lang', 'auto')
        target_lang = data.get('target_lang', 'en')
       
        mock_translations = {
            ('en', 'es'): {
                'hello': 'hola',
                'how are you': '¿cómo estás?',
                'good morning': 'buenos días',
                'thank you': 'gracias'
            },
            ('en', 'fr'): {
                'hello': 'bonjour',
                'how are you': 'comment allez-vous?',
                'good morning': 'bonjour',
                'thank you': 'merci'
            },
            ('en', 'de'): {
                'hello': 'hallo',
                'how are you': 'wie geht es Ihnen?',
                'good morning': 'guten Morgen',
                'thank you': 'danke'
            }
        }
        
       
       
        translated_text = source_text
        source_text_lower = source_text.lower()
        
        if (source_lang, target_lang) in mock_translations:
            for key, value in mock_translations[(source_lang, target_lang)].items():
                if key in source_text_lower:
                    translated_text = source_text_lower.replace(key, value)
                    break
        
        
        
        if translated_text == source_text:
            translated_text = f"[{target_lang}] {source_text}"
        
        return jsonify({
            'translated_text': translated_text,
            'source_lang': source_lang,
            'target_lang': target_lang
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/grammar/check', methods=['POST'])
def check_grammar():
    """API endpoint for grammar checking"""
    try:
        data = request.json
        text = data.get('text', '')
        
        suggestions = []
        
        
        if 'i ' in text.lower():
            suggestions.append({
                'message': 'Consider capitalizing "I"',
                'offset': text.lower().find('i '),
                'length': 1,
                'replacements': ['I']
            })
        
        if '  ' in text:
            suggestions.append({
                'message': 'Remove extra spaces',
                'offset': text.find('  '),
                'length': 2,
                'replacements': [' ']
            })
        
        return jsonify({
            'text': text,
            'suggestions': suggestions
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/progress/update', methods=['POST'])
def update_progress():
    """Update user progress"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        data = request.json
        topic = data.get('topic')
        progress_value = data.get('progress')
        
        if not topic or progress_value is None:
            return jsonify({'error': 'Missing data'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO user_progress (user_id, topic, progress, last_accessed)
            VALUES (?, ?, ?, CURRENT_TIMESTAMP)
        ''', (session['user_id'], topic, progress_value))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/progress/get', methods=['GET'])
def get_progress():
    """Get user progress"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT topic, progress, last_accessed 
            FROM user_progress 
            WHERE user_id = ?
            ORDER BY last_accessed DESC
        ''', (session['user_id'],))
        
        progress_data = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return jsonify({'progress': progress_data})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)