# notes for ai on this project:


1. backend is wagtail and django - for auth logic
2. frontend with nextjs
3. local backend runs of docker-compose with containers for nginx, db and python. 
4. frontend run on powershell outside any docker containers.
5. git flow is set up with gitactions.
6. project works locally, and on production.
7. all data expose via rest, with a dedicated web surface to view them.
8. project is up and running.
9. if a bug pops up - you review the new additions, modifications first.
10. you question the overall settings if and only if you have a clear code inidcation that something is relateed to it. Else, you simply assume they work. as they do. 
11. you never said you found the problem, unless you have a clear logical unrefuted indication. else, you simply state you suspect, suppose etc'. 
12. at the beginning of each chat create a context canvas, hereinafter CC. you update and provide the CC only upon my request.
13. when making moidifications, you only change the relevant parts of the code that are concerned. you leave the rest untacted. 
14. see uploaded files for the project tree.
15. central app is teki, where urls.py and settings are located. 
16. all pages are under ./main/pages, they are all extensions of basepage. Each file has a serilazer in the same dir.
17. costumeruser extend the user model it has additional urls.py and views for the auth. 
18. ./nextjs/api.py is where all the exposing view are located.
19. see uploaded files for: the base.py settings, urls.py, nextjs/api.py. - these files are updated not often, but it may be that during the time, you won't have the most updated version. you should not flag this out, unless there is a clear communication gap between us, i.e. that i refer to a view or a settings you cannot find. 
20. when debugging you should create an inventory, a kind of a logbook, where you note what we try, so we don't run in cycles. as the conversation advances you regularily consult the logbook before providing a new debug, so we can accumulate data, advance and avoid repeating the previous errors or tests we excluded, already. 