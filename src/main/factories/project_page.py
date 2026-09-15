# src/main/factories/project_page.py
from .base_page import BasePageFactory
from ..pages. import ProjectPage


class ProjectPageFactory(BasePageFactory):
    class Meta:
        model = ProjectPage
