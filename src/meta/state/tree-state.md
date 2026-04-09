# Project Tree — fommes/src

## Root (`src/`)
```
Dockerfile, Dockerfile_noop, manage.py, uwsgi.ini
docker-entrypoint.sh, pyproject.toml, mypy.ini
requirements/, scripts/, static/, media/
```

---

## `teki/` — central app (settings, urls)
```
urls.py, wsgi.py, wagtail_hooks.py, context_processors.py
settings/
  base.py, local.py, prod.py, stage.py, test.py
```

---

## `main/` — core content app
```
models.py, serializers.py, signals.py, mixins.py
blocks/, factories/, middlewares/, migrations/
templates/, tests/
```

### `main/pages/` — all page types + serializers (pairs)
Each page has a matching `*_serializer.py` in the same dir.
```
base.py / base_serializer.py
home.py / home_serializer.py
about.py / about_serializer.py
article.py + article_index.py / *_serializer.py
project.py + project_index.py / *_serializer.py
tool.py + tool_index.py / *_serializer.py
fictionary.py + fictionary_index.py / *_serializer.py
dev.py + dev_index.py / *_serializer.py
knowledge.py + knowledge_section/ / knowledge_serializer.py
member_section/
directory.py / directory_serializer.py
platform.py / platform_serializer.py
author.py, authors.py / *_serializer.py
categories.py / categories_serializer.py
contact.py / contact_serializer.py
fend_app.py / fend_app_serializer.py
utility.py / utility_serializer.py
locale_serializer.py
auth/
```

---

## `nextjs/` — all REST-facing views
```
api.py        ← all exposed views live here
factories.py
tests/
```

---

## `customuser/` — custom user model + auth
```
models.py, views.py, urls.py
serializers.py, signals.py, admin.py
migrations/, templates/
README_ONBOARDING.md, PERMISSIONS_FIX.md
```

---

## Other top-level apps
```
customdocument/
customimage/
fields/
meta/
sitesettings/
utils/
```