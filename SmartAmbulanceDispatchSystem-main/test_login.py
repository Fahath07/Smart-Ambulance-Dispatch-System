import pandas as pd

def test_login():
    users_df = pd.read_csv("users.csv")
    users_df = users_df.fillna('')
    
    print("Testing login with admin/admin123:")
    user = users_df[(users_df['username'] == 'admin') & (users_df['password'] == 'admin123')]
    
    if not user.empty:
        user_dict = user.iloc[0].to_dict()
        print("Login successful!")
        print(f"User: {user_dict}")
    else:
        print("Login failed!")
        print("Available users:")
        print(users_df[['username', 'password']].head())

if __name__ == "__main__":
    test_login()