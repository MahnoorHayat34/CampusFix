from django.views.generic import DetailView, ListView

from .models import Ticket


class TicketListView(ListView):
    model = Ticket
    template_name = "ticket_list.html"
    queryset = Ticket.objects.select_related("category", "reporter")
    ordering = ["-created_at", "-pk"]


class TicketDetailView(DetailView):
    model = Ticket
    template_name = "ticket_detail.html"
