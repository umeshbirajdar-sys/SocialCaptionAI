
from django.shortcuts import render
from django.conf import settings
from google import genai
from .models import Caption
from django.shortcuts import get_object_or_404, redirect
from django.db.models import Count
import csv
from django.http import HttpResponse
from django.contrib.auth import login
from .forms import RegisterForm

def home(request):
    context = {}

    if request.method == "POST":

        prompt = request.POST.get("prompt", "").strip()
        platform = request.POST.get("platform", "")
        tone = request.POST.get("tone", "")

        if not prompt:
            context["error"] = "Please enter your topic."

        elif not settings.GEMINI_API_KEY:
            context["error"] = "Gemini API key is not configured."

        else:
            try:
                client = genai.Client(
                    api_key=settings.GEMINI_API_KEY
                )

                ai_prompt = f"""
                Generate a social media caption.

                Topic: {prompt}
                Platform: {platform}
                Tone: {tone}

                Requirements:
                - Write an engaging caption.
                - Match the requested tone.
                - Include relevant hashtags.
                - Keep the caption suitable for the platform.
                """

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=ai_prompt
                )

                result = response.text

                client.close()

                Caption.objects.create(
                    prompt=prompt,
                    platform=platform,
                    tone=tone,
                    generated_caption=result,
                    hashtags=""
                )

                context["generated_caption"] = result
                context["hashtags"] = ""

            except Exception:
                context["error"] = (
                    "AI generation failed. Please try again later."
                )

    return render(request, "captions/index.html", context)

def history(request):
    captions = Caption.objects.all().order_by('-created_at')

    return render(
        request,
        "captions/history.html",
        {"captions": captions}
    )

def delete_caption(request, caption_id):

    if request.method == "POST":
        caption = get_object_or_404(Caption, id=caption_id)
        caption.delete()

    return redirect('history')

def dashboard(request):

    total_captions = Caption.objects.count()

    platform_stats = Caption.objects.values(
        'platform'
    ).annotate(total=Count('id'))

    tone_stats = Caption.objects.values(
        'tone'
    ).annotate(total=Count('id'))

    recent_captions = Caption.objects.order_by(
        '-created_at'
    )[:5]

    context = {
        'total_captions': total_captions,
        'platform_stats': platform_stats,
        'tone_stats': tone_stats,
        'recent_captions': recent_captions,
    }

    return render(request, 'captions/dashboard.html', context)

def export_captions_csv(request):

    captions = Caption.objects.all().order_by('-created_at')

    response = HttpResponse(
        content_type='text/csv'
    )

    response['Content-Disposition'] = (
        'attachment; filename="social_captions.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        'Prompt',
        'Platform',
        'Tone',
        'Generated Caption',
        'Hashtags',
        'Created At'
    ])

    for caption in captions:
        writer.writerow([
            caption.prompt,
            caption.platform,
            caption.tone,
            caption.generated_caption,
            caption.hashtags,
            caption.created_at
        ])

    return response

def register(request):

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')

    else:
        form = RegisterForm()

    return render(
        request,
        'captions/register.html',
        {'form': form}
    )