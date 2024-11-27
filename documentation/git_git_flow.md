# Git and Git Flow Setup for the Project

## 1. Initial Git Setup

When you set up the project for the first time, you need to configure Git with your user details to allow commits. You can configure Git globally (for all repositories) or locally (for this specific project).

    Global Git Configuration (applies to all projects): Run the following commands to set your global Git user details:

    bash

git config --global user.name "Your Name"
git config --global user.email "you@example.com"

Replace "Your Name" with your actual name and "you@example.com" with your email address.

Verify Configuration: You can check your Git configuration by running:

    git config --global --list

For local configuration (repository-specific), use:

    git config --list

## 2. Installing Git Flow

After setting up Git, install Git Flow to use the branching model. Git Flow helps manage development, feature, release, and hotfix branches more efficiently.

    Install Git Flow on Ubuntu (WSL):

    sudo apt-get update
    sudo apt-get install git-flow

Initialize Git Flow in the Project: Navigate to your project folder and initialize Git Flow:

    git flow init

        The default settings for branches (master for production and develop for development) will be suggested. Press Enter to accept the defaults.
        Git Flow will create the following branches:
            master (production-ready code)
            develop (integration branch for development)
            feature/*, release/*, hotfix/* for specific types of work.


## renhame branch:

    git branch -m master main

-m move

update the remote:

delete old master:
    
    git push origin --delete master

push new branch to remote:

    git push origin main

Set the upstream tracking branch, i.e. change the remote ref's name

    git branch --set-upstream-to=origin/main main

Verify the New Setup

    git status
    git branch -vv

delte remote branch:

    git push origin --delete version2022

delete remote branch:

    git branch -D master


to create an orphan branch:


    git checkout --orphan orphan-branch

this basically is similar to a checkout, so we need to delete all before we continue, it might take a while:

    git clean -fdx

verify you are in the new branch

    git status

Very important commit before as else it'll delete the previous branch:

    git add .
    git commit --allow-empty -m "Initial commit on PAWversion"
    git push origin <orphan branch name>

check the remote branch was created:
    
    git branch -r



Forcing changing the head:

curl -X PATCH -H "Authorization: token ghp_REMOVED>" \
-d '{"default_branch":"main"}' \
https://api.github.com/DBonbon/fommes.git

curl -X PATCH -H "Authorization: token <your-token>" \
-d '{"default_branch":"main"}' \
https://api.github.com/repos/<your-username>/<repository>

curl -X PATCH -H "Authorization: token ghp_4cWtB$-....>" \
-d '{"default_branch":"main"}' \
https://api.github.com/DBonbon/fommes.git

Create a New Branch version2022 Based on Remote main: Create a new branch locally based on the remote main branch:

    git checkout -b version2022 origin/main




## 3. Using Git Flow

    Start a Feature Branch: To create a new feature branch:

git flow feature start feature-name

Replace feature-name with a meaningful name for your feature. This will create a new branch based on develop.

Finish a Feature Branch: Once your feature is complete, finish the branch with:

git flow feature finish feature-name

This merges the feature back into develop.

Create and Finish a Release Branch: When preparing a release, start a release branch:

**Start**
git flow release start release-name

After finalizing the release:

    git flow release finish release-name

This merges the release into both master and develop, and tags the release.

Hotfixes: For urgent production fixes:


    git flow hotfix start hotfix-name

**Finish the hotfix:**

bash

    git flow hotfix finish hotfix-name

This document ensures that Git and Git Flow are set up properly when starting the project and provides basic usage guidelines for working with Git Flow branches.
