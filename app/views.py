from django.shortcuts import render,get_object_or_404
from .models import Disease
from django.db.models import Q
from django.http import JsonResponse
import json


def homepage(request):
    return render(request, 'homepage.html')


def signIn(request):
    return render(request, 'signin.html')


def signUp(request):
    return render(request, 'signup.html')


def dietRender(request):
    return render(request, 'diet.html')


# --- Helper Functions ---
def split_clean(text):
    """Convert comma-separated text into a clean list"""
    if isinstance(text, str):
        return [item.strip() for item in text.split(',') if item.strip()]
    elif isinstance(text, list):
        return text
    return []


def get_user_role(request):
    """Helper to detect role from logged-in user"""
    if request.user.is_authenticated:
        # If you extended user with a `role` field (CustomUser)
        return getattr(request.user, "role", "user")

        # OR if you use a separate relation like UserRole
        # return getattr(request.user.userrole, "role", "user")

        # OR if you’re using groups
        # if request.user.groups.filter(name="Doctor").exists():
        #     return "doctor"
    return "user"


# --- Views ---
def index(request):
    query = request.GET.get("searchquery", "").strip()
    diseases = Disease.objects.filter(disease_name__icontains=query) if query else Disease.objects.none()

    # Process each disease
    for d in diseases:
        d.symptom_list = split_clean(d.symptoms)
        d.indication_list = split_clean(d.indication)
        d.contra_list = split_clean(d.contraindication)
        d.causes_list = split_clean(d.causes)
        d.eat_list = d.what_to_eat or []
        d.avoid_list = d.what_to_avoid or []

    return render(request, "index.html", {
        "diseases": diseases,
        "query": query,
        "role": get_user_role(request),   # ✅ pass role
    })


def disease_detail(request, disease_name=None):
    if disease_name:
        # Fetch single disease safely
        disease = get_object_or_404(Disease, disease_name=disease_name)

        # Pre-process fields
        disease.symptom_list = split_clean(disease.symptoms)
        disease.indication_list = split_clean(disease.indication)
        disease.contra_list = split_clean(disease.contraindication)
        disease.causes_list = split_clean(disease.causes)
        disease.eat_list = disease.what_to_eat or []
        disease.avoid_list = disease.what_to_avoid or []

        return render(request, "userRoles.html", {
            "disease": disease,
            "role": get_user_role(request),
        })
    else:
        # No disease_name -> show all diseases
        diseases = Disease.objects.all()
        return render(request, "userRoles.html", {
            "diseases": diseases,
            "role": get_user_role(request),
        })



def autocomplete(request):
    query = request.GET.get("term", "").strip()
    result = []

    if query:
        diseases = Disease.objects.filter(
            Q(disease_name__icontains=query) |
            Q(symptoms__icontains=query)
        )[:10]

        for d in diseases:
            result.append(d.disease_name)

            try:
                symptom_list = d.symptoms if isinstance(d.symptoms, list) else json.loads(d.symptoms)
                for sym in symptom_list:
                    if query.lower() in sym.lower():
                        result.append(sym)
            except Exception:
                pass

    return JsonResponse(list(set(result)), safe=False)
