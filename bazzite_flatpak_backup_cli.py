import pathlib,subprocess
pathlib.Path("flatpak_apps.txt").write_text(subprocess.check_output(("flatpak","list","--app","--columns=application"),text=True))
