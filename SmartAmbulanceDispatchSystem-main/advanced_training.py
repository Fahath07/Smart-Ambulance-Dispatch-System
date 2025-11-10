import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import joblib

def generate_training_data():
    """Generate synthetic training data for demand prediction"""
    np.random.seed(42)
    
    # Generate historical emergency data
    districts = ['Chennai', 'Coimbatore', 'Madurai', 'Salem', 'Vellore']
    hours = list(range(24))
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    
    training_data = []
    
    for _ in range(1000):  # 1000 historical records
        record = {
            'district': np.random.choice(districts),
            'hour': np.random.choice(hours),
            'day': np.random.choice(days),
            'weather': np.random.choice(['Clear', 'Rain', 'Fog']),
            'traffic_level': np.random.randint(1, 6),  # 1-5 scale
            'emergency_count': np.random.poisson(3)  # Poisson distribution for emergencies
        }
        training_data.append(record)
    
    return pd.DataFrame(training_data)

def train_demand_prediction_model():
    """Train model to predict emergency demand"""
    
    # Generate training data
    df = generate_training_data()
    
    # Encode categorical variables
    le_district = LabelEncoder()
    le_day = LabelEncoder()
    le_weather = LabelEncoder()
    
    df['district_encoded'] = le_district.fit_transform(df['district'])
    df['day_encoded'] = le_day.fit_transform(df['day'])
    df['weather_encoded'] = le_weather.fit_transform(df['weather'])
    
    # Features and target
    X = df[['district_encoded', 'hour', 'day_encoded', 'weather_encoded', 'traffic_level']]
    y = df['emergency_count']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train model
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Save model and encoders
    joblib.dump(model, 'demand_prediction_model.pkl')
    joblib.dump(le_district, 'district_encoder.pkl')
    joblib.dump(le_day, 'day_encoder.pkl')
    joblib.dump(le_weather, 'weather_encoder.pkl')
    
    # Evaluate
    score = model.score(X_test, y_test)
    print(f"Model R² Score: {score:.3f}")
    
    return model

def train_response_time_model():
    """Train model to predict ambulance response time"""
    
    # Generate synthetic response time data
    np.random.seed(42)
    data = []
    
    for _ in range(500):
        distance = np.random.uniform(0.5, 20)  # km
        traffic = np.random.randint(1, 6)
        time_of_day = np.random.randint(0, 24)
        
        # Response time based on distance and traffic
        base_time = distance * 2  # 2 min per km base
        traffic_factor = traffic * 0.5
        time_factor = 1.2 if 7 <= time_of_day <= 9 or 17 <= time_of_day <= 19 else 1.0
        
        response_time = base_time * traffic_factor * time_factor + np.random.normal(0, 2)
        response_time = max(response_time, 2)  # Minimum 2 minutes
        
        data.append({
            'distance_km': distance,
            'traffic_level': traffic,
            'hour': time_of_day,
            'response_time_min': response_time
        })
    
    df = pd.DataFrame(data)
    
    # Train model
    X = df[['distance_km', 'traffic_level', 'hour']]
    y = df['response_time_min']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    joblib.dump(model, 'response_time_model.pkl')
    
    score = model.score(X_test, y_test)
    print(f"Response Time Model R² Score: {score:.3f}")
    
    return model

if __name__ == "__main__":
    print("Training Advanced ML Models...")
    
    print("\n1. Training Demand Prediction Model...")
    demand_model = train_demand_prediction_model()
    
    print("\n2. Training Response Time Model...")
    response_model = train_response_time_model()
    
    print("\n✅ All models trained and saved!")