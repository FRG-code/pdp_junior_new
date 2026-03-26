from django.urls import reverse_lazy
from django.views.generic import TemplateView, FormView, ListView, DetailView
from django.contrib import messages

from app.forms import ContactForm
from app.models import Course, Mentor, Student, TeamMember, Review


class IndexView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['courses'] = Course.objects.filter(is_active=True)[:6]
        ctx['mentors'] = Mentor.objects.all()[:4]
        ctx['reviews'] = Review.objects.filter(is_active=True)[:6]
        ctx['stats'] = {
            'students': 1200,
            'courses': 8,
            'mentors': 15,
            'graduates': 850,
        }
        return ctx


class CourseListView(ListView):
    model = Course
    template_name = 'courses.html'
    context_object_name = 'courses'
    queryset = Course.objects.filter(is_active=True)


class CourseDetailView(DetailView):
    model = Course
    template_name = 'course_detail.html'
    context_object_name = 'course'


class MentorsView(ListView):
    model = Mentor
    template_name = 'mentors.html'
    context_object_name = 'mentors'


class PortfolioView(ListView):
    model = Student
    template_name = 'portfolio.html'
    context_object_name = 'students'

    def get_queryset(self):
        qs = super().get_queryset()
        course_id = self.request.GET.get('course')
        if course_id:
            qs = qs.filter(course_id=course_id)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['courses'] = Course.objects.filter(is_active=True)
        return ctx


class TeamView(ListView):
    model = TeamMember
    template_name = 'team.html'
    context_object_name = 'team_members'


class ContactView(FormView):
    template_name = 'contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('index')

    def form_valid(self, form):
        form.save()
        messages.success(self.request, "Arizangiz qabul qilindi! Tez orada siz bilan bog'lanamiz.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['courses'] = Course.objects.filter(is_active=True)
        return ctx
