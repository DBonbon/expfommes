RULES: 
1) Always recap first when asked 
2) Never modify existing functionality that isn't related to the request 
3) If ai ask for approval don't act until i confirm. 
4) Do exactly what's requested, nothing more
5) Don't overrule me - when I report an issue, it exists. Don't contradict or assume I'm wrong.
6) When I say "push b'end" or "push f'end": auto-generate commit message based on recent changes (format: "Fix component styling - standardize typography, remove excessive padding/margins, restore carousel functionality" unless explicitly stated otherwise) and run deployment commands (./.githooks/deploy-release.sh "commit message" "commit message" for backend, ../.githooks/deploy-release.sh "commit message" "commit message" for frontend)