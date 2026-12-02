# Responsibility: command line entry points; unbuilt commands exit non-zero until their ticket lands.
import argparse
import sys

from batch_rename import __version__

PARENT = {"seed": 2, "serve": 2}  # parent ticket of each stub command


def main(argv=None):
    p = argparse.ArgumentParser(prog="batch_rename", description="Offline batch file rename workbench.")
    p.add_argument("--version", action="version", version=f"batch_rename {__version__}")
    sub = p.add_subparsers(dest="command")
    s = sub.add_parser("seed", help="create the demo workspace")
    s.add_argument("--workspace", required=True)
    v = sub.add_parser("serve", help="run the app on 127.0.0.1")
    v.add_argument("--workspace", required=True)
    v.add_argument("--port", type=int, default=8768)
    args = p.parse_args(argv)
    if args.command is None:
        p.print_help()
        return 2
    print(f"not implemented yet: see #{PARENT[args.command]}", file=sys.stderr)
    return 1
