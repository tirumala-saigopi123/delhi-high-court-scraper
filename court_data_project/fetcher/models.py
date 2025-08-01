from django.db import models

class CaseDetail(models.Model):
    case_type = models.CharField(max_length=20)
    case_number = models.CharField(max_length=20)
    filing_year = models.CharField(max_length=10)
    parties = models.TextField()
    filing = models.CharField(max_length=50)
    hearing = models.CharField(max_length=50)
    pdf = models.URLField()

    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.case_type} {self.case_number} ({self.filing_year})"