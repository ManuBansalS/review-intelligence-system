import json
import os
import time

# 1. Setup the paths relative to this script
# This ensures it always finds the 'data' folder, no matter where you run it from
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(CURRENT_DIR, '..', 'data')
OUTPUT_FILE = os.path.join(DATA_DIR, 'raw_reviews.json')

def fetch_reviews_via_mcp(location_query: str):
    # Connects to an MCP server to fetch live reviews.
    print(f"Initializing MCP Connection...")
    time.sleep(1) # Simulating network latency
    print(f"Querying MCP server for: '{location_query}'")
    
    time.sleep(1) # Simulating MCP tool execution
    
    # For our development pipeline, we simulate the MCP server response
    # This allows us to build the complex RAG system without API billing limits
    simulated_mcp_response = [
        {"author": "Alice", "rating": 5, "text": "Absolutely love the Downtown Cafe! The espresso is top-notch and the staff is always smiling. It can get a bit crowded on weekends though."},
        {"author": "Bob", "rating": 3, "text": "The coffee is good, but the Wi-Fi is painfully slow. Not a great place if you need to get remote work done. Pastries are delicious however."},
        {"author": "Charlie", "rating": 4, "text": "Cozy atmosphere and great location. Prices are slightly higher than average, but the quality justifies it. Will be back."},
        {"author": "Diana", "rating": 2, "text": "Waited 20 minutes for a simple latte. The tables were dirty. Maybe I caught them on a bad day, but I was disappointed."},
        {"author": "Eve", "rating": 5, "text": "Best matcha latte in the city! I love the vegan options. The seating area is a bit cramped, but the vibe makes up for it."},
        {"author": "Frank", "rating": 4, "text": "Great place for a quick meeting. The music isn't too loud, which is rare these days. I wish they had more gluten-free options."}
    ]
    
    return simulated_mcp_response

def save_to_data_folder(data, filepath):
    # Saves the fetched array into a JSON file in the data/ folder.
    # Create the data folder if it doesn't exist yet
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
        
    print(f"Success! Saved {len(data)} reviews to {os.path.abspath(filepath)}")

if __name__ == "__main__":
    # When you run this file directly, it will execute this block
    print("Starting Data Sourcing Pipeline...")
    
    target_location = "Downtown Cafe"
    
    # Step 1: Fetch
    reviews_data = fetch_reviews_via_mcp(target_location)
    
    # Step 2: Save
    save_to_data_folder(reviews_data, OUTPUT_FILE)