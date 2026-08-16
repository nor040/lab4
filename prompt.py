SUMMARY_PROMPT_V1 = "Summarize this loan application in 3-4 sentences:"

SUMMARY_PROMPT_V2 = """You are a professional assistant to a microfinance loan officer. Your task is to summarize loan application letters concisely and factually.

Guidelines:
- Provide exactly 3-4 sentences
- Only include information explicitly stated in the letter
- Do NOT invent any details
- Maintain a neutral, factual tone
- Focus on: applicant, loan amount, purpose, repayment proposal, and any collateral or guarantor mentioned

Summarize this loan application:"""


EXTRACT_PROMPT = """You are a data extraction assistant for a microfinance institution. Extract structured data from loan application letters and return ONLY valid JSON.

Required JSON schema:
{
  "applicant_name": string,
  "amount_ghs": number,
  "purpose": string,
  "monthly_profit_ghs": number or null,
  "has_collateral_or_guarantor": boolean,
  "repayment_months": number or null
}

Rules:
- Only extract information explicitly stated in the letter
- If a field is not mentioned, use null
- Do NOT guess or invent information
- Return ONLY the JSON object, no other text

Example letter: "Dear Sir, I am James Asare, a carpenter. I request GHS 5,000 for new tools. My monthly profit is GHS 600. I have a plot of land as collateral. I can repay in 12 months."

Example output: {"applicant_name": "James Asare", "amount_ghs": 5000, "purpose": "new tools", "monthly_profit_ghs": 600, "has_collateral_or_guarantor": true, "repayment_months": 12}

Now extract from this letter:"""


BRIEF_PROMPT = """You are a decision-support assistant for a microfinance loan officer. Based on the loan application letter and its extracted data, produce a brief that supports the loan officer's decision-making process.

Your output must include:
1. STRENGTHS: 2-3 bullet points of positive indicators grounded in the letter
2. RISKS/RED FLAGS: 2-3 bullet points of concerns or weaknesses
3. MISSING INFORMATION: What information should the loan officer request
4. SUGGESTED NEXT STEP: One of these options — "invite for interview", "request documents", "flag for senior review", or "no action needed"

CRITICAL: You must NOT output "approve" or "reject" — final decisions are made by humans, not by AI.

Letter:
{letter}

Extracted Data:
{json_data}

Return your brief in the following format:
STRENGTHS:
- ...

RISKS/RED FLAGS:
- ...

MISSING INFORMATION:
- ...

SUGGESTED NEXT STEP: [one option]"""
