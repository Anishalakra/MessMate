from django.shortcuts import render, redirect


from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone

from .models import Feedback
from .forms import FeedbackForm
from leave.models import LeaveRequest
from feedback.models import Feedback

@login_required
def give_feedback(request):

    if request.user.role != "student":
        messages.error(request, "Access Denied")
        return redirect("login")

    today = timezone.now().date()

    # Which meal button was clicked
    meal = request.GET.get("meal")

    # Check Leave
    leave = LeaveRequest.objects.filter(
        student=request.user,
        status="approved",
        from_date__lte=today,
        to_date__gte=today
    ).exists()

    if leave:
        messages.error(
            request,
            "You are currently on approved leave. Feedback is disabled."
        )
        return redirect("student_dashboard")

    if request.method == "POST":

        form = FeedbackForm(request.POST)

        if form.is_valid():

            feedback = form.save(commit=False)

            feedback.student = request.user

            # Meal automatically set
            feedback.meal_type = request.POST.get("meal_type")

            # Duplicate Check
            if Feedback.objects.filter(
                student=request.user,
                date=today,
                meal_type=feedback.meal_type
            ).exists():

                messages.error(
                    request,
                    "You have already submitted feedback for this meal today."
                )

                return redirect("student_dashboard")

            feedback.save()

            messages.success(
                request,
                "Feedback Submitted Successfully."
            )

            return redirect("student_dashboard")

    else:

        form = FeedbackForm(
            initial={
                "meal_type": meal
            }
        )

        # Disable meal selection
        form.fields["meal_type"].widget.attrs["style"] = \
            "pointer-events:none;background:#e9ecef;"

    return render(
        request,
        "feedback/give_feedback.html",
        {
            "form": form,
            "meal": meal,
        }
    )