from urllib.parse import urlencode

repo_name = "ESS363"
dname = "Assignments/01_planetary_atmospheres"
mname = "a1_planetary_atmospheres"

server_names = ["https://utoronto.syzygy.ca", "https://jupyter.utoronto.ca"]
hub_location = ["jupyter/", ""]

aname = f"{mname}_assignment.ipynb"
server_roots = ["lab/tree", "lab/tree"]

repo = f"https://github.com/uliw/{repo_name}"

for i, host in enumerate(server_names):
    params = urlencode({
        "repo": repo,
        "urlpath": f"{server_roots[i]}/{repo_name}/{dname}/{aname}?autodecode",
        "branch": "main",
    })
    url = f"{host}/{hub_location[i]}hub/user-redirect/git-pull?{params}"

    print("Assignment:")
    print(url)
    if i == 0:
        print("\n --------- Backup server --------- \n")
