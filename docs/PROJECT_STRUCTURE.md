# Repository map

Start with the entry point for the behavior you want to change. Paths below are relative to the repository root.

| Path | Role |
|---|---|
| [app.py](../app.py) | Flask instance, startup SQL, request hooks and routes |
| [analytics_summit.py](../analytics_summit.py) | CSV loader, `metrics`, nested `group` and cached script |
| [local_db.py](../local_db.py) | Windows PostgreSQL bootstrap and `run` wrapper |
| [test_flow.py](../test_flow.py) | Executable Flask client integration scenario |
| [portal](../templates/portal.html) | Combined forms and visibility controls |
| [welcome](../templates/welcome.html) | Personalized entry page and logout |
| [superstore](../templates/superstore.html) | Dashboard markup, responsive styles and chart logic |
| [stylesheet](../static/style.css) and [landscape](../static/landscape.svg) | Account form layout and background |
| [data/superstore.csv](../data/superstore.csv) | Sample facts included in the image |
| [requirements.txt](../requirements.txt) | Direct Python dependencies |
| [Dockerfile](../Dockerfile), [compose.yaml](../compose.yaml) | Image and local services |
| [.dockerignore](../.dockerignore), [.gitignore](../.gitignore) | Separate build and tracking exclusions |
| [ci.yml](../.github/workflows/ci.yml), [docker-check.yml](../.github/workflows/docker-check.yml) | Independent checks |
| [SETUP.txt](../SETUP.txt) | Historical ZIP integration instructions. Use [current setup](LOCAL_SETUP.md) for this checkout. |

Private configuration, local database storage, virtual environments and bytecode are outside the source inventory. Use `git ls-files` to inspect tracked paths. Start at the [index](INDEX.md) for documentation.

[Documentation index](INDEX.md)
