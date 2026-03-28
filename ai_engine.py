from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_ddr(inspection_text, thermal_text):
    prompt = (
        "You are an expert in building inspections.\n\n"
        "Follow these guidelines strictly:\n"
        "- Do not assume or fabricate information\n"
        "- If any detail is missing, write 'Not Available'\n"
        "- Clearly highlight any conflicting observations\n"
        "- Avoid repeating the same issue\n"
        "- Keep the language simple and client-friendly\n\n"
        "Prepare a structured Diagnostic Data Report (DDR) with:\n"
        "1. Property Issue Summary\n"
        "2. Area-wise Observations\n"
        "3. Probable Root Cause\n"
        "4. Severity Assessment (include reasoning)\n"
        "5. Recommended Actions\n"
        "6. Additional Notes\n"
        "7. Missing or Unclear Information\n\n"
        f"Inspection Report:\n{inspection_text}\n\n"
        f"Thermal Report:\n{thermal_text}"
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content