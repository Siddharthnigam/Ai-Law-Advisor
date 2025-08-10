from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinLengthValidator


class LegalCategory(models.Model):
    """Model for legal categories like Criminal Law, Civil Law, etc."""
    
    CATEGORY_CHOICES = [
        ('CRIMINAL_LAW', 'Criminal Law'),
        ('CIVIL_LAW', 'Civil Law'),
        ('FAMILY_LAW', 'Family Law'),
        ('EMPLOYMENT_LAW', 'Employment Law'),
        ('CONTRACT_LAW', 'Contract Law'),
        ('PROPERTY_LAW', 'Property Law'),
        ('CONSUMER_PROTECTION', 'Consumer Protection'),
        ('IMMIGRATION_LAW', 'Immigration Law'),
        ('TAX_LAW', 'Tax Law'),
        ('CONSTITUTIONAL_LAW', 'Constitutional Law'),
    ]
    
    name = models.CharField(max_length=50, choices=CATEGORY_CHOICES, unique=True)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Legal Categories"
    
    def __str__(self):
        return self.get_name_display()


class LegalSection(models.Model):
    """Model for specific legal sections within categories"""
    
    category = models.ForeignKey(LegalCategory, on_delete=models.CASCADE, related_name='sections')
    title = models.CharField(max_length=200)
    section_number = models.CharField(max_length=50)
    description = models.TextField()
    penalties = models.TextField(blank=True, null=True)
    examples = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['category', 'section_number']
    
    def __str__(self):
        return f"{self.category.name} - Section {self.section_number}: {self.title}"


class UserQuery(models.Model):
    """Model for user legal queries"""
    
    PRIORITY_CHOICES = [
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
        ('URGENT', 'Urgent'),
    ]
    
    STATUS_CHOICES = [
        ('PENDING', 'Pending Analysis'),
        ('PROCESSING', 'Processing'),
        ('COMPLETED', 'Completed'),
        ('REQUIRES_REVIEW', 'Requires Human Review'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='queries')
    title = models.CharField(max_length=200)
    description = models.TextField(validators=[MinLengthValidator(50)])
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='MEDIUM')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    
    # ML Classification Results
    predicted_category = models.ForeignKey(
        LegalCategory, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='predicted_queries'
    )
    confidence_score = models.FloatField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "User Queries"
    
    def __str__(self):
        return f"{self.user.username} - {self.title[:50]}"


class LegalAdvice(models.Model):
    """Model for generated legal advice"""
    
    ADVICE_TYPE_CHOICES = [
        ('AUTOMATED', 'AI Generated'),
        ('HUMAN_REVIEWED', 'Human Reviewed'),
        ('EXPERT_OPINION', 'Expert Opinion'),
    ]
    
    query = models.OneToOneField(UserQuery, on_delete=models.CASCADE, related_name='advice')
    advice_type = models.CharField(max_length=20, choices=ADVICE_TYPE_CHOICES, default='AUTOMATED')
    
    # Main advice content
    summary = models.TextField()
    detailed_advice = models.TextField()
    applicable_sections = models.ManyToManyField(LegalSection, blank=True)
    
    # Possible outcomes and next steps
    possible_outcomes = models.TextField(blank=True, null=True)
    recommended_actions = models.TextField(blank=True, null=True)
    
    # Cultural and contextual considerations
    cultural_notes = models.TextField(blank=True, null=True)
    
    # Disclaimer and limitations
    disclaimer = models.TextField(default="This is AI-generated legal information, not legal advice. Consult a qualified lawyer for specific legal matters.")
    
    # Interactive elements
    clarifying_questions = models.JSONField(default=list, blank=True, help_text="AI-generated clarifying questions for better understanding")
    follow_up_needed = models.BooleanField(default=False, help_text="Whether follow-up questions are needed")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Advice for: {self.query.title[:50]}"
    
    def has_clarifying_questions(self):
        return bool(self.clarifying_questions and len(self.clarifying_questions) > 0)


class UserFeedback(models.Model):
    """Model for user feedback on legal advice"""
    
    RATING_CHOICES = [
        (1, 'Very Poor'),
        (2, 'Poor'),
        (3, 'Average'),
        (4, 'Good'),
        (5, 'Excellent'),
    ]
    
    advice = models.ForeignKey(LegalAdvice, on_delete=models.CASCADE, related_name='feedback')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    rating = models.IntegerField(choices=RATING_CHOICES)
    helpful = models.BooleanField(default=True)
    comments = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['advice', 'user']
    
    def __str__(self):
        return f"Feedback by {self.user.username} - Rating: {self.rating}"