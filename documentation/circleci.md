# Circle CI


cat ~/.ssh/shmil.org | clip.exe

ssh-keygen -t rsa -b 4096 -C "your_email@example.com"

cd ~/.ssh

ls

you note:

id_rsa  id_rsa.pub

Run the following command to view the public key:

    cat ~/.ssh/id_rsa.pub

Run the following command to view the private key

    cat ~/.ssh/id_rsa


delete a project:

a. generate a token from the user settings
to run this:curl -X DELETE \
-H "Circle-Token: YOUR_CIRCLECI_TOKEN" \
https://circleci.com/api/v1.1/project/<vcs-type>/<username>/<project-name>/follow


curl -X DELETE \
-H "Circle-Token: CCIPAT_REMOVED" \
https://circleci.com/api/v1.1/project/github/DBonbon/shmil/follow


nuser@YFriedman:/mnt/c/Users/yrfri/pycharmProjects/shmil0/shmil$ curl -X DELETE \
-H "Circle-Token: CCI...88" \
https://circleci.com/api/v1.1/project/github/DBonbon/shmil/follow
{
  "message" : "Not Found"
}
