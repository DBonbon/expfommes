# src/customuser/models.py
# main/customuser/models.py
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.db import models
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django_countries.fields import CountryField

ROLES = (('regular_user', 'Regular_user'), ('collaborator', 'Collaborator'))

class User(AbstractUser):
    display_name = models.CharField(verbose_name=_("Display name"), max_length=30, 
                                   help_text=_("Will be shown e.g. when commenting"), blank=True, null=True)
    user_type = models.CharField(
        max_length=20,
        choices=[
            ('individual', 'Individual'),
            ('organization', 'Organization'),
            ('collective', 'Collective'),
        ],
        default='individual',
    )
    date_of_birth = models.DateField(verbose_name=_("Date of birth"), blank=True, null=True)
    address1 = models.CharField(verbose_name=_("Address line 1"), max_length=1024, blank=True, null=True)
    address2 = models.CharField(verbose_name=_("Address line 2"), max_length=1024, blank=True, null=True)
    zip_code = models.CharField(verbose_name=_("Postal Code"), max_length=12, blank=True, null=True)
    city = models.CharField(verbose_name=_("City"), max_length=1024, blank=True, null=True)
    country = CountryField(blank=True, null=True)
    phone_regex = RegexValidator(regex=r"^\+(?:[0-9]●?){6,14}[0-9]$", 
                                message=_("Enter a valid international mobile phone number starting with +(country code)"))
    mobile_phone = models.CharField(validators=[phone_regex], verbose_name=_("Mobile phone"), 
                                  max_length=17, blank=True, null=True)
    role = models.CharField(choices=ROLES, max_length=50, default='regular_user', 
                          help_text=_("Click below Collaborator, if you wish to join us"))
    additional_information = models.CharField(verbose_name=_("Additional information"), 
                                           max_length=4096, blank=True, null=True)
    photo = models.ImageField(verbose_name=_("Photo"), upload_to='photos/', 
                             default='photos/default-user-avatar.png')
    social_links = models.JSONField(
        verbose_name=_("Social Links"),
        default=list,
        blank=True,
        help_text=_("List of social media links")
    )
    default_locale = models.CharField(
        verbose_name=_("Default locale"),
        max_length=10,
        default="en",
        help_text=_("Language code. Must be one of the site's currently active Wagtail locales."),
    )

    def clean(self):
        super().clean()
        from wagtail.models import Locale
        from django.core.exceptions import ValidationError
        active_codes = set(Locale.objects.values_list("language_code", flat=True))
        if active_codes and self.default_locale not in active_codes:
            raise ValidationError(
                {"default_locale": _("Must be one of the site's active locales: %(codes)s") % {"codes": ", ".join(sorted(active_codes))}}
            )

    class Meta:
        ordering = ['last_name']

    def get_absolute_url(self):
        return reverse('user-detail', kwargs={'pk': self.pk})  # Changed to API endpoint

    def __str__(self):
        return f"{self.username}: {self.first_name} {self.last_name}"
    