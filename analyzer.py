from transformers import pipeline

# 1. Initialize our sentiment model
print("Initializing AI Engine... Please wait.")
sentiment_analyzer = pipeline("sentiment-analysis")
print("Engine ready!\n")

def analyze_product_reviews(reviews_list):
    # These are the common real-world categories where changes usually need to be made
    categories = ["quality", "delivery", "price", "service", "size", "packaging"]
    
    total_reviews = len(reviews_list)
    satisfied_count = 0
    constructive_feedback = []

    print(f"--- Processing {total_reviews} Product Reviews ---")
    
    for review in reviews_list:
        # Run sentiment analysis on the individual review
        result = sentiment_analyzer(review)[0]
        sentiment = result['label']
        
        if sentiment == 'POSITIVE':
            satisfied_count += 1
        else:
            # If negative, find out WHERE the change needs to be made
            review_lower = review.lower()
            found_aspects = []
            
            # Simple, effective keyword mapping to match categories
            for category in categories:
                if category in review_lower:
                    found_aspects.append(category.capitalize())
            
            # If no specific keyword matched, mark it as General
            if not found_aspects:
                found_aspects.append("General/Other")
                
            constructive_feedback.append({
                "review": review,
                "issues_in": found_aspects
            })

    # Calculate satisfaction percentage
    satisfaction_rate = round((satisfied_count / total_reviews) * 100, 2)
    is_product_good = satisfaction_rate >= 70  # Standard benchmark: 70% or higher is a good product

    # 2. Return a complete data report
    return {
        "satisfaction_rate": satisfaction_rate,
        "is_product_good": is_product_good,
        "feedback_reports": constructive_feedback
    }
    # ==========================================
import pypdf

import pypdf

import pypdf
import os

# ==========================================
# Step 3: Dynamic PDF Document Selection
# ==========================================
if __name__ == "__main__":
    print("==================================================")
    print("        DYNAMIC PRODUCT DOCUMENT ANALYZER         ")
    print("==================================================")
    
    # 1. Ask the user to type their file name
    pdf_filename = input("Enter the name of your PDF file (e.g., product_reviews.pdf): ").strip()
    
    # Automatically add .pdf extension if the user forgot to type it
    if not pdf_filename.lower().endswith('.pdf'):
        pdf_filename += '.pdf'

    sample_reviews = []
    
    try:
        print(f"\nOpening and reading document: {pdf_filename}...")
        # Open the user-specified PDF file
        reader = pypdf.PdfReader(pdf_filename)
        
        # Loop through every page in the PDF and extract text
        for page in reader.pages:
            text = page.extract_text()
            if text:
                lines = text.split('\n')
                for line in lines:
                    if line.strip():  # Skip empty lines
                        sample_reviews.append(line.strip())
                        
    except FileNotFoundError:
        print(f"\n❌ Error: The file '{pdf_filename}' could not be found.")
        print("Please make sure the file is spelled correctly and sits inside your 'product-analytics' folder.")
        
        # Show them what files actually exist in the folder to help them out
        all_files = os.listdir('.')
        pdf_files = [f for f in all_files if f.lower().endswith('.pdf')]
        if pdf_files:
            print(f"Available PDF files in this folder: {pdf_files}")
        exit()

    # 2. Run our analyzer engine on the dataset from the custom PDF document
    if sample_reviews:
        report = analyze_product_reviews(sample_reviews)

        # Print the Executive Business Summary
        print("\n==================================================")
        print("            PRODUCT INTELLIGENCE REPORT           ")
        print("==================================================")
        print(f"Overall Customer Satisfaction: {report['satisfaction_rate']}%")
        
        if report['is_product_good']:
            print("Product Health Status:        ✅ GOOD (Meets Market Standards)")
        else:
            print("Product Health Status:        ❌ NEEDS ATTENTION (Below Benchmarks)")
            
        print("==================================================")
        print("        REQUIRED CHANGES & ACTIONABLE FEEDBACK    ")
        print("==================================================")
        
        if not report['feedback_reports']:
            print("No negative feedback detected! Customers are fully satisfied.")
        else:
            print("The following issues must be addressed to improve sales:\n")
            for item in report['feedback_reports']:
                areas = ", ".join(item['issues_in'])
                print(f"⚠️  [Fix Needed In: {areas}]")
                print(f"   Customer Said: \"{item['review']}\"\n")
        print("==================================================")
    else:
        print("\nCould not extract any readable reviews from the PDF!")