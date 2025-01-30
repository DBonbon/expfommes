# to run linode first let's test:
#
Verifying and Running the Script


1. Ensure the Linode CLI is Installed: Install the Linode CLI:

    pip install linode-cli

Test the .env Variables: Run the following command to test if all environment variables are correctly set:

source .env
echo $LINODE_API_TOKEN
echo $SSH_KEY
echo $LINODE_IMAGE
echo $LINODE_SIZE
echo $LINODE_REGION
echo $LINODE_NAME

Check for Errors in SSH Key Authorization: Ensure the SSH public key exists:

  ls /home/nuser/.ssh/fommes.pub
