from django.shortcuts import render
from django.conf import settings
import openai

# Create a client using the new OpenAI API
client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)

def ai_search(request):
    result = None
    if request.method == "POST":
        query = request.POST.get("query")
        if query:
            try:
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are an agricultural assistant."},
                        {"role": "user", "content": query}
                    ],
                    temperature=0.7,
                    max_tokens=500
                )
                result = response.choices[0].message.content
            except Exception as e:
                result = f"Error: {str(e)}"

    return render(request, "ai_search.html", {"result": result})
