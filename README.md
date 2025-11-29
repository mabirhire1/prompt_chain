```markdown
# Customer Support Prompt Chain

A lightweight 5-step AI prompt chain for classifying and responding to bank customer queries.

## Features
- Intent detection
- Category classification (8 banking categories)
- Missing information extraction
- Professional customer response generation
- Clean, minimal output

## Requirements
- Python 3.8+
- `openai` (`pip install openai`)
- `python-dotenv` (`pip install python-dotenv`)

## Setup
1. Create `.env` file:
```env
OPENROUTER_API_KEY=sk-or-...
```
2. Get free API key at [openrouter.ai](https://openrouter.ai)

## Run
```bash
python prompt-chain.py
```

## Output Example
```
=================================================

Enter Customer Query: my bank card is stolen  

Running prompt chain...

==================================================

==================================================

STEP 1: **Customer intent:** Report stolen bank card and likely request blocking/replacement assistance.

STEP 2: **Card Services**

*(Primary match: Reporting a stolen card, blocking it, and requesting replacement fall directly under card-related services. No other categories strongly align.)*

STEP 3: **Card Services**

*(Primary match: Reporting a stolen card, blocking it, and requesting replacement fall directly under card-related services. No other categories strongly align.)*

STEP 4: **Customer Query:** my bank card is stolen  
**Selected Category:** **Card Services**  

*(Primary match: Reporting a stolen card, blocking it, and requesting replacement fall directly under card-related services. No other categories strongly align.)*

### Additional Information:
- **Subcategory:** Lost/Stolen Card Reporting  
- **Priority Level:** **High** (Immediate action required to prevent fraud and secure customer's account)  
- **Key Actions/Next Steps:**  
  1. **Block the card immediately** to prevent unauthorized use (via phone: [Bank's 24/7 Card Block Line, e.g., 1-800-XXX-XXXX], mobile app, or online banking).  
  2. **Gather details:** Confirm card type (debit/credit), last 4 digits (if safe to share), date/time of theft, any recent transactions or suspicious activity.  
  3. **Order replacement:** New card typically mailed within 3-5 business days; temporary card option if available at branches.  
  4. **Fraud check:** Review recent transactions for unauthorized charges; customer not liable if reported promptly (per Reg E/FCBA).  
  5. **Additional support:** Advise monitoring account alerts, enabling two-factor authentication, and reporting to local police if theft involved.  
- **Escalation:** Route to Card Fraud Team if suspicious activity detected.  
- **Response Template Snippet:** "I'm sorry to hear your card was stolen. Let's block it right away to protect you. Have you noticed any unauthorized transactions?"

STEP 5: I'm sorry to hear your bank card was stolen—that's stressful, but we'll get it sorted quickly to protect your account.

**First, let's block it immediately to stop any unauthorized use:**
- Call our 24/7 Card Block Line at **1-800-555-1234** (fastest option).
- Or use our mobile app/online banking: Log in > Cards > Block Card.

To assist with replacement and a fraud review, could you share:
- Debit or credit card?
- Last 4 digits (if safe)?
- When/where it was stolen?
- Any suspicious transactions?

We'll order a free replacement (mailed in 3-5 business days; temporary card available at branches). You're not liable for fraud if reported promptly. Have you filed a police report? Also, enable account alerts and 2FA for extra security.

Reply here or call **1-800-555-6789**—I'm here to help!
```
## Supported Categories
- Account Opening
- Billing Issue
- Account Access
- Transaction Inquiry
- Card Services
- Account Statement
- Loan Inquiry
- General Information

Ready for integration into chatbots or support systems.
```
