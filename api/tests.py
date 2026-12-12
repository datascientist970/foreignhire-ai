from django.test import TestCase
from django.urls import reverse

from .models import Candidate, Job


class JobModelTests(TestCase):
    def test_job_defaults_and_str(self):
        job = Job.objects.create(
            title="AI Engineer",
            description="Build ML systems",
            requirements="Python, Django",
        )
        self.assertEqual(str(job), "AI Engineer")
        self.assertEqual(job.department, "Engineering")
        self.assertEqual(job.location, "Remote")


class CandidateModelTests(TestCase):
    def test_candidate_defaults_and_str(self):
        job = Job.objects.create(
            title="Data Scientist",
            description="Analyse data",
            requirements="Python, SQL",
        )
        candidate = Candidate.objects.create(
            name="Test Candidate",
            email="candidate@example.com",
            job=job,
            fit_score=87.5,
        )
        self.assertFalse(candidate.is_shortlisted)
        self.assertEqual(str(candidate), "Test Candidate - 87.5%")
        self.assertEqual(job.candidates.count(), 1)


class PageTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)

    def test_dashboard_page_loads(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)
