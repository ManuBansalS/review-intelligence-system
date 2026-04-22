import json
import os

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(CURRENT_DIR, '..', 'data')

# Point these to wherever you unzipped the massive Yelp files
YELP_BUSINESS_FILE = os.path.join(DATA_DIR, 'yelp_academic_dataset_business.json')
YELP_REVIEW_FILE = os.path.join(DATA_DIR, 'yelp_academic_dataset_review.json')
OUTPUT_FILE = os.path.join(DATA_DIR, 'raw_reviews.json')

def find_business_id(target_name: str):
    """Scans the massive business.json line-by-line to find a matching ID."""
    print(f"Searching for business: '{target_name}'...")
    
    try:
        with open(YELP_BUSINESS_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                business = json.loads(line)
                # Simple exact match (you can make this a fuzzy search later!)
                if target_name.lower() in business.get('name', '').lower():
                    print(f"Found '{business['name']}' with ID: {business['business_id']}")
                    return business['business_id']
    except FileNotFoundError:
        print("Error: Yelp business file not found. Did you unzip it into the data/ folder?")
        return None
        
    print("Business not found in dataset.")
    return None

def extract_reviews_for_business(business_id: str, max_reviews: int = 100):
    """Scans the gigabyte-sized review.json line-by-line to get reviews for our target ID."""
    print(f"Extracting up to {max_reviews} reviews for ID: {business_id}...")
    extracted_reviews = []
    
    try:
        with open(YELP_REVIEW_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                review = json.loads(line)
                if review.get('business_id') == business_id:
                    # Clean up the data structure for our RAG pipeline
                    clean_review = {
                        "author": review.get("user_id"),
                        "rating": review.get("stars"),
                        "text": review.get("text")
                    }
                    extracted_reviews.append(clean_review)
                    
                    if len(extracted_reviews) >= max_reviews:
                        break # Stop searching once we have enough
    except FileNotFoundError:
         print("Error: Yelp review file not found.")
         
    return extracted_reviews

if __name__ == "__main__":
    # Note: You have to pick a restaurant that actually exists in the Yelp dataset!
    # For example, "Starbucks" or a specific local spot in the dataset's cities.
    target_restaurant = "Abby Rappoport" 
    
    target_id = find_business_id(target_restaurant)
    
    if target_id:
        real_reviews = extract_reviews_for_business(target_id, max_reviews=50)
        
        # Save it to the exact same output file so your RAG pipeline works identically!
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            json.dump(real_reviews, f, indent=4)
            
        print(f"Success! Saved {len(real_reviews)} REAL reviews to {OUTPUT_FILE}")