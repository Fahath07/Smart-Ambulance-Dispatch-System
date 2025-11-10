from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import pandas as pd
from geopy.distance import geodesic
from sklearn.neighbors import NearestNeighbors
import numpy as np

app = Flask(__name__)
app.secret_key = 'ambulance_dispatch_secret_key_2024'

# Load data
df = pd.read_csv("mock_data.csv")
ambulances = df[df["entity_type"] == "ambulance"].reset_index(drop=True)
hospitals = df[df["entity_type"] == "hospital"].reset_index(drop=True)

def find_nearest_ambulance(lat, lon):
    coords = ambulances[["latitude", "longitude"]].values
    nbrs = NearestNeighbors(n_neighbors=1, metric="haversine").fit(coords)
    distances, indices = nbrs.kneighbors(np.radians([[lat, lon]]))
    idx = indices[0][0]
    amb = ambulances.iloc[idx]
    km = distances[0][0] * 6371
    return amb, round(km, 2)

def select_destination_hospital():
    available = hospitals[hospitals["beds_available"] > 0]
    if available.empty:
        return None
    return available.sort_values("beds_available", ascending=False).iloc[0]

def authenticate_user(username, password):
    try:
        users_df = pd.read_csv("users.csv")
        users_df = users_df.fillna('')
        user = users_df[(users_df['username'] == username) & (users_df['password'] == password)]
        if not user.empty:
            user_dict = user.iloc[0].to_dict()
            user_dict['ambulance_id'] = user_dict.get('ambulance_id', '')
            user_dict['hospital_id'] = user_dict.get('hospital_id', '')
            return user_dict
        return None
    except Exception as e:
        print(f"Login error: {e}")
        return None

def register_user(username, password, name, contact, user_type, district):
    try:
        users_df = pd.read_csv("users.csv")
        users_df = users_df.fillna('')
        
        if username in users_df['username'].values:
            return False, "Username already exists"
        
        new_user = {
            'user_type': user_type,
            'username': username,
            'password': password,
            'name': name,
            'contact': contact,
            'ambulance_id': '',
            'hospital_id': '',
            'district': district
        }
        
        users_df = pd.concat([users_df, pd.DataFrame([new_user])], ignore_index=True)
        users_df.to_csv("users.csv", index=False)
        
        return True, "Registration successful"
    except Exception as e:
        return False, f"Registration error: {e}"

@app.route('/')
def index():
    if 'user_type' in session:
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/register', methods=['POST'])
def register_post():
    username = request.form.get('username', '').strip()
    password = request.form.get('password', '').strip()
    name = request.form.get('name', '').strip()
    contact = request.form.get('contact', '').strip()
    user_type = request.form.get('user_type', '').strip()
    district = request.form.get('district', '').strip()
    
    if not all([username, password, name, contact, user_type, district]):
        return render_template('register.html', error='All fields are required')
    
    success, message = register_user(username, password, name, contact, user_type, district)
    
    if success:
        return render_template('login.html', success=message)
    else:
        return render_template('register.html', error=message)

@app.route('/login', methods=['POST'])
def login():
    try:
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        if not username or not password:
            return render_template('login.html', error='Please enter both username and password')
        
        user = authenticate_user(username, password)
        
        if user is not None:
            session['user_type'] = user['user_type']
            session['username'] = user['username']
            session['name'] = user['name']
            session['ambulance_id'] = user.get('ambulance_id', '')
            session['hospital_id'] = user.get('hospital_id', '')
            return redirect(url_for('dashboard'))
        
        return render_template('login.html', error='Invalid username or password')
    except Exception as e:
        return render_template('login.html', error=f'Login error: {str(e)}')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    if 'user_type' not in session:
        return redirect(url_for('index'))
    
    user_type = session['user_type']
    if user_type == 'citizen':
        return render_template('citizen_dashboard.html')
    elif user_type == 'driver':
        return render_template('driver_dashboard.html')
    elif user_type == 'hospital':
        return render_template('hospital_dashboard.html')
    elif user_type == 'admin':
        return render_template('admin_dashboard.html')
    
    return redirect(url_for('index'))

@app.route('/dispatch', methods=['POST'])
def dispatch_ambulance():
    if 'user_type' not in session or session['user_type'] != 'citizen':
        return jsonify({'success': False, 'error': 'Unauthorized'})
    
    data = request.get_json()
    lat = float(data['latitude'])
    lon = float(data['longitude'])
    
    amb, distance_km = find_nearest_ambulance(lat, lon)
    hospital = select_destination_hospital()
    
    response = {
        'ambulance': {
            'id': amb['id'],
            'name': amb['name'],
            'registration': amb['registration_number'],
            'district': amb['district'],
            'contact': amb['contact'],
            'distance': distance_km
        },
        'hospital': {
            'name': hospital['name'] if hospital is not None else 'No beds available',
            'beds': int(hospital['beds_available']) if hospital is not None else 0,
            'district': hospital['district'] if hospital is not None else '',
            'contact': hospital['contact'] if hospital is not None else ''
        } if hospital is not None else None,
        'success': True
    }
    
    return jsonify(response)

@app.route('/admin/stats')
def admin_stats():
    if 'user_type' not in session or session['user_type'] != 'admin':
        return jsonify({'success': False, 'error': 'Unauthorized'})
    
    users_df = pd.read_csv("users.csv")
    stats = {
        'total_ambulances': len(ambulances),
        'total_hospitals': len(hospitals),
        'available_beds': hospitals['beds_available'].sum(),
        'total_users': len(users_df)
    }
    return jsonify(stats)

if __name__ == '__main__':
    app.run(debug=True)