from django.db import models


class WorkExperience(models.Model):
    position = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    start_year = models.CharField(max_length=20)
    end_year = models.CharField(max_length=20, blank=True, null=True)
    description = models.TextField()

    class Meta:
        verbose_name = "Praxe"
        verbose_name_plural = "Praxe"

    def __str__(self):
        return f"{self.position} – {self.company}"


class Education(models.Model):
    school = models.CharField(max_length=200)
    field = models.CharField(max_length=200)
    start_year = models.CharField(max_length=20)
    end_year = models.CharField(max_length=20, blank=True, null=True)
    details = models.TextField(blank=True)

    class Meta:
        verbose_name = "Vzdělání"
        verbose_name_plural = "Vzdělání"

    def __str__(self):
        return f"{self.field} – {self.school}"


class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    link = models.URLField(blank=True, null=True)

    class Meta:
        verbose_name = "Projekt"
        verbose_name_plural = "Projekty"

    def __str__(self):
        return self.title


class Skill(models.Model):
    category = models.CharField(max_length=100)  # např. Denně, Pravidelně, Další
    name = models.CharField(max_length=200)

    class Meta:
        verbose_name = "Dovednost"
        verbose_name_plural = "Dovednosti"

    def __str__(self):
        return f"{self.category}: {self.name}"


class Message(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Zpráva"
        verbose_name_plural = "Zprávy"

    def __str__(self):
        return f"{self.name} <{self.email}> – {self.created:%Y-%m-%d %H:%M}"

