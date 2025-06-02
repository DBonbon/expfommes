# deploy notes


1. separating src and frontend for this run
2. 


## ansistrano_shared_path

this is defined by ansistrano and refers to the shared dir under formmes, 
run this to verify:

    ansible -m debug -a "var=ansistrano_shared_path" -i stages/prod.yml localhost

- Find It in Your Playbooks (deploy.yml) If not explicitly set, it follows the default Ansistrano directory structure:

ansistrano_deploy_to/
├── releases/   # Old deployments stored here
├── shared/     # Persistent files (this is ansistrano_shared_path)
└── current -> releases/x  # Symlink to latest release
