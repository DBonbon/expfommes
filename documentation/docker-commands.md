# Docker commmands


migrations: 


docker-compose exec python python manage.py makemigrations && docker-compose exec python python manage.py migrate

    
    docker-compose exec python python manage.py makemigrations
    docker-compose exec python python manage.py migrate

logs:
עכrebuilding docker:
docker-compose build
docker-compose up -d


docker system prune




new packages.
add package to requirements, and settings if needed, run a build then af

    docker-compose exec <your_service_name> pip install django-extensions
    c pip install django-extensions
    pip show wagtail-footnotes pip show wagtail-footnotes
    first: 
    login as root:

    docker-compose exec --user root python bash 

    then chqnge permissions:
    chown -R app:app /home/app/venv
    exit
    
    login as app user:
    docker-compose exec python bash
    pip install PyJWT>=2.12.1
    pip install wagtail-autocomplete
    or run it from with:

    sudo docker-compose exec python pip install PyJWT>=2.12.1
    sudo docker-compose exec python pip install wagtail-footnotes

    
    then 
    

    migrations problems:
    
    docker-compose exec python python manage.py showmigrations


    Migrations, mainly in customuser:

    rm -rf src/customuser/migrations/*

    docker-compose exec python python manage.py makemigrations customuser
    docker-compose exec python python manage.py migrate
    

    docker exec -it shmil-python-1 printenv | grep WAGTAILADMIN_BASE_URL

    
    logs:

    docker-compose logs 
    docker-compose logs -f --tail=0 python

to enter db container shell:

    docker-compose exec db sh


To access the PostgreSQL prompt inside the container:
If psql is installed (it usually is in PostGIS images), run:

    psql -U postgres -d app

User issues:


docker-compose exec python python manage.py migrate wagtailimages zero
docker-compose exec python python manage.py migrate wagtailusers zero


then reapply:

docker-compose exec python python manage.py migrate wagtailimages
docker-compose exec python python manage.py migrate wagtailusers


docker-compose exec python ./manage.py new_page --name=S --dir=knwoledge_section

docker-compose exec python ./manage.py new_page --name=Mandate --dir=gov
docker-compose exec python ./manage.py new_page --name=GovLanding --dir=gov
docker-compose exec python ./manage.py new_page --name=SpecificationIndex --dir=gov



if issues sith permissions:

docker-compose exec python python manage.py shell

docker-compose exec python ./manage.py new_page --name=ToolIndexPage
docker-compose exec python ./manage.py new_page --name=ToolPage

docker-compose exec python ./manage.py new_page --name=SectionIndex --dir=section

remove permission:

    from django.contrib.auth.models import Permission
    
    # Attempt to find and delete the Permission object with ID 109
    try:
        permission = Permission.objects.get(id=109)
        permission.delete()
        print("Permission deleted successfully")
    except Permission.DoesNotExist:
        print("Permission does not exist")


then:

    exit()
