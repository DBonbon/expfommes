# add allauth package to this current project

1. relevant files, currently all included in the .src, backend, wagatail application. 
   1. ./src/teki/settings/base.py, local.py, prod.py
   2. ./src/main/customuser/modeles.User
   3. ./src/teki/urls.py
   4. ./src/requirements/base.txt
   
locally the projectd works with docker-compose, which run backend and nginx, check ./docker-compose.yml
the frontend runs under cd frontend && npm run dev

at prodution the backedn runs on render.com whicle the frontend from vercel, the nginx isn't included in the production architecture. 

the current task is to ensure that allauth is installed withoug breaking the current project and migration. 

A new git flow feature should be created to this end, to ensure that nothing i can alwaqys revert to te previous config. 