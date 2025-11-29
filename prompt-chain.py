# prompt-chain.py
import os
import requests
from openai import OpenAI
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

# Initialize the OpenRouter client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY", "")
)

if not client.api_key:
    raise ValueError("OPENROUTER_API_KEY not found in .env file!")

# === Category list ===
CATEGORIES = [
    "Account Opening",
    "Billing Issue", 
    "Account Access",
    "Transaction Inquiry", 
    "Card Services", 
    "Account Statement",
    "Loan Inquiry", 
    "General Information"
]

def call_api(prompt: str) -> str:
    """Call the OpenRouter API with error handling."""
    try:
        response = client.chat.completions.create(
            model="x-ai/grok-4.1-fast:free",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=0.3
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
            return f"[API ERROR]: {str(e)}" 

def run_prompt_chain():
    """Run the 5-step prompt chain."""
    print("="*50)
    customer_query = input("\nEnter Customer Query: ").strip() 
    if not customer_query:
        print("No message entered. Exiting.")
        return 
    print("\nRunning prompt chain...\n")
    print("="*50)

# --- Step 1: Interpret_Intent ---
    step_1_prompt = f"""Analyze customer query and extract the intent summary   
Customer Query: "{customer_query}"
Provide a concise summary of the customer's intent.
"""
    step_1_output = call_api(step_1_prompt)

# --- Step 2: Map Possible Categories ---
    step_2_prompt = f"""Based on the Customer Query: "{customer_query}" 
Intent analysis: {step_1_output}   
Available categories: {', '.join(CATEGORIES)}.
Identify up to three possible categories."""
    step_2_output = call_api(step_2_prompt)
        
# --- Step 3: Select Best category---
    step_3_prompt = f"""From the list of possible categories: {step_2_output}
Customer Query: {customer_query}
Select the most appropriate category."""
    step_3_output = call_api(step_3_prompt)

# --- Step 4: Extract Details ---
    step_4_prompt = f"""Based on the Customer Query: {customer_query}     
Selected Category: {step_3_output} 
Add any other missing information. 
    """
    step_4_output = call_api(step_4_prompt)
  
# --- Step 5: Response ---
    step_5_prompt = f"""Craft a customer service response based on
Intent: {step_1_output}, 
Selected Category: {step_3_output}, 
Add more details: "{step_4_output}"
Generate a brief, helpful customer support response."""
    step_5_output = call_api(step_5_prompt)
   
    return [
        step_1_output, 
        step_2_output, 
        step_3_output, 
        step_4_output, 
        step_5_output
    ]

def intent_summary(prompt):
    """Call AI to understand customer intent"""
    return call_api(prompt)

def map_possible_categories(prompt):
    """Call AI to map to possible categories"""
    return call_api(prompt)

def select_best_category(prompt):
    """Call AI to select the best category"""
    return call_api(prompt)

def extract_details(prompt):
    """Call AI to extract more details"""
    return call_api(prompt)

def generate_response(prompt):
    """"Call AI to generate support response"""
    return call_api(prompt)

if __name__ == "__main__":
    results = run_prompt_chain()
    if results:
         print("\n" + "="*50)
         for i, step_output in enumerate(results, 1):
             print(f"\nSTEP {i}: {step_output}")
