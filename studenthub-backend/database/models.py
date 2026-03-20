from django.db import models

class Subject(models.Model):

    name = models.CharField(max_length=200)
    semester = models.IntegerField()

    def __str__(self):
        return self.name


class Resource(models.Model):

    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)

    file = models.FileField(upload_to="resources/", null=True, blank=True)
    link = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.title