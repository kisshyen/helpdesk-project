from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .models import Ticket, ActivityLog
from .forms import TicketForm, TicketUpdateForm, CommentForm


@login_required
def ticket_list(request):
    all_tickets = Ticket.objects.all()
    counts = {
        "total": all_tickets.count(),
        "open": all_tickets.filter(status="open").count(),
        "in_progress": all_tickets.filter(status="in_progress").count(),
        "resolved": all_tickets.filter(status="resolved").count(),
        "closed": all_tickets.filter(status="closed").count(),
        "high": all_tickets.filter(priority="high").exclude(status__in=["resolved", "closed"]).count(),
    }

    tickets = all_tickets.order_by("-created_at")
    q = request.GET.get("q", "")
    status = request.GET.get("status", "")
    if q:
        tickets = tickets.filter(Q(title__icontains=q) | Q(description__icontains=q))
    if status:
        tickets = tickets.filter(status=status)
    return render(request, "tickets/ticket_list.html", {
        "tickets": tickets,
        "q": q,
        "status": status,
        "statuses": Ticket.Status.choices,
        "counts": counts,
    })


@login_required
def ticket_create(request):
    form = TicketForm(request.POST or None)
    if form.is_valid():
        ticket = form.save(commit=False)
        ticket.requester = request.user
        ticket.save()
        ActivityLog.objects.create(
            ticket=ticket, user=request.user, message="Created the ticket"
        )
        return redirect("ticket_detail", pk=ticket.pk)
    return render(request, "tickets/ticket_form.html", {"form": form})


@login_required
def ticket_detail(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    comment_form = CommentForm()
    update_form = TicketUpdateForm(instance=ticket)

    if request.method == "POST":
        if "add_comment" in request.POST:
            comment_form = CommentForm(request.POST)
            if comment_form.is_valid():
                comment = comment_form.save(commit=False)
                comment.ticket = ticket
                comment.author = request.user
                comment.save()
                ActivityLog.objects.create(
                    ticket=ticket, user=request.user, message="Added a comment"
                )
                return redirect("ticket_detail", pk=pk)

        elif "update_ticket" in request.POST:
            # Remember the old values BEFORE the form changes the ticket
            old_status = ticket.get_status_display()
            old_priority = ticket.get_priority_display()
            old_assignee = str(ticket.assignee) if ticket.assignee else "Unassigned"

            update_form = TicketUpdateForm(request.POST, instance=ticket)
            if update_form.is_valid():
                update_form.save()

                new_status = ticket.get_status_display()
                new_priority = ticket.get_priority_display()
                new_assignee = str(ticket.assignee) if ticket.assignee else "Unassigned"

                if old_status != new_status:
                    ActivityLog.objects.create(
                        ticket=ticket, user=request.user,
                        message=f"Changed status from {old_status} to {new_status}",
                    )
                if old_priority != new_priority:
                    ActivityLog.objects.create(
                        ticket=ticket, user=request.user,
                        message=f"Changed priority from {old_priority} to {new_priority}",
                    )
                if old_assignee != new_assignee:
                    ActivityLog.objects.create(
                        ticket=ticket, user=request.user,
                        message=f"Changed assignee from {old_assignee} to {new_assignee}",
                    )
                return redirect("ticket_detail", pk=pk)

    return render(request, "tickets/ticket_detail.html", {
        "ticket": ticket,
        "comment_form": comment_form,
        "update_form": update_form,
    })