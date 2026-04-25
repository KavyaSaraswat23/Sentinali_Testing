import pickle

def load_data(data):
    return pickle.loads(data)  # 🚨 Arbitrary code execution risk