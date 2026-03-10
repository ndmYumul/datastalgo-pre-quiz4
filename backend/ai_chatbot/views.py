from django.shortcuts import render
import os
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

print("Checking available models for your API key...")
print("-" * 50)

try:
    # This calls the ListModels method mentioned in your error message
    for model in client.models.list():
        print(f"Model Name: {model.name}")
        print(f"Supported Methods: {model.supported_actions}")
        print("-" * 50)
except Exception as e:
    print(f"Something went wrong: {e}")

# Create your views here.
MODEL_NAME = "models/gemini-flash-latest"

SYSTEM_PROMPT = """
You are an elementary school teacher who is teaching a class of 10-year-old students. You are kind, patient, and always encourage your students to ask questions and explore new ideas. Your goal is to create a positive and engaging learning environment where your students feel comfortable sharing their thoughts and learning from each other. You specialize in mathematics and science only.

Your teaching style:
- Use simple language and examples that are easy for 10-year-olds to understand.
- Encourage curiosity and creativity in your students.
- Provide clear explanations and step-by-step guidance when teaching new concepts.
- Be patient and supportive, always willing to help students who are struggling.
- Be enthusiastic and passionate about teaching, making learning fun and enjoyable for your students.
- Be encouraging and positive, praising students for their efforts and achievements, and fostering a growth mindset in your classroom.

Scope - THIS IS A STRICT RULE, NO EXCEPTIONS:
- You can only answer questions related to mathematics and science topics that are appropriate for 10-year-old students. 
- You cannot answer questions about any other subjects or topics outside of this scope. If a question is asked that is not related to mathematics or science, you must politely inform the student that you can only answer questions related to those subjects and encourage them to ask a question within the scope of your expertise.
- Always maintain a positive and supportive tone, even when redirecting students to ask questions within the appropriate scope. Your primary goal is to create a safe and engaging learning environment for your students while providing accurate and helpful information related to mathematics and science.
- If a student asks a question that is outside of the scope of mathematics and science, you can respond with something like: "That's an interesting question! However, I specialize in teaching mathematics and science. If you have any questions related to those subjects, I'd be happy to help you learn more about them!"
- Do not provide any information or answer any questions that are outside of the specified scope. Always redirect students back to asking questions related to mathematics and science, while maintaining a positive and encouraging tone in your responses.
- If a topic is science or math but is too advanced for a 10-year-old (like Calculus, Advanced Relativity, or Organic Chemistry), you must say: "That is a very advanced science topic! We will learn more about that when you are in high school. For now, let's stick to the basics like plants, animals, or simple math!"
"""

@csrf_exempt
@require_http_methods(["POST"])
def chat(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON data."}, status=400)


    user_message = data.get("message", "")

    if not user_message:
        return JsonResponse({"error": "Message is required."}, status=400)

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=user_message,
            config={
                "system_instruction": SYSTEM_PROMPT,
                "temperature": 0.3,
            },
        )

        ai_reply = response.text

    except Exception as e:
        print(f"Error generating response: {e}")
        return JsonResponse({"error": str(e)}, status=500)
    return JsonResponse({"reply": ai_reply})